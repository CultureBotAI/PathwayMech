# Scientific successor review of L-threonine degradation III (to methylglyoxal)

- Review: 20261220T064742Z-k12-aminoacetone-reduction-and-oxidation-evidence
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T06:47:38.145371Z
- Finished UTC: 2026-12-20T06:47:42.800012Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Purified K-12 enzymes produced the D amino alcohol from aminoacetone and from L-threonine in vitro. The GldA assignment rests on the biochemical comparison and a reviewed protein record. The pathway still lacks evidence that K-12 TynA converts aminoacetone to methylglyoxal.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d43be58d4df23bb77e2734c4fa28136b65197f7e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:THRDLCTCAT-PWY | data/pathways/l-threonine-degradation-iii.yaml | maintained | L-threonine degradation III (to methylglyoxal) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:THRDLCTCAT-PWY | 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55) |
| git diff --check | passed | True | MetaCyc:THRDLCTCAT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:THRDLCTCAT-PWY.

Purified K-12 enzymes produced the D amino alcohol from aminoacetone and from L-threonine in vitro. The GldA assignment rests on the biochemical comparison and a reviewed protein record. The pathway still lacks evidence that K-12 TynA converts aminoacetone to methylglyoxal.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:THRDLCTCAT-PWY.

The graph distinguishes reduction, spontaneous decarboxylation and proposed aerobic oxidation. The reaction balances charge and elements. A single-enzyme experiment identifies the product, and the coupled experiment connects the substrate to threonine. The NADH handoff remains a prediction. The original growth paper describes a depletion screen and an oxidative assay of the amino alcohol. The reduction paper identifies a different product. The later comparison links the amino alcohol and glycerol activities. The structural studies address recombinant glycerol complexes. Their oligomer estimates refer to specific preparations.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: MetaCyc:THRDLCTCAT-PWY.

Retain the major terminal-step finding. The reduction branch does not identify a K-12 catalyst for oxidative deamination or explain passage of aminoacetone to the periplasm. The measured activity ratio leaves the allocation of substrate between branches unresolved.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:THRDLCTCAT-PWY.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### terminal-pathway-evidence: The source-defined terminal step remains experimentally unverified in E. coli

major / open / confirmed; issue key: threonine-degradation-iii-terminal-evidence-20261213.

The K-12 reduction gives an amino alcohol that retains nitrogen. The proposed terminal oxidation would yield methylglyoxal. W-1485 and its derivative SBD-76 showed no measurable aminoacetone depletion in the reported crude-extract screen. Delivery to the periplasm and aminoacetone turnover by TynA remain unverified.

Disposition: The two K-12 enzyme fractions support an alternative reaction sequence in vitro. The SBD-76 activity ratio compares different assays and cannot establish the fraction entering either branch. The methylglyoxal observation from another isolate does not resolve the K-12 catalyst.

## Recommended Actions And Acceptance Checks

### resolve-terminal-step

Check strain-specific evidence for oxidative deamination of aminoacetone to methylglyoxal by a defined K-12 catalyst and for delivery to the relevant compartment. Distinguish those readouts from the purified reduction, the crude-extract screen and the whole-cell growth tests.

- Verify exact organism, enzyme identity, substrate/product measurement and preparation.
- Distinguish named enzyme activity from washed-cell oxygen consumption in another organism.
- Resolve or explicitly retain the compartment-transfer gap.
- Repeat native curation, required gates and scientific review after any supported change.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/l-threonine-degradation-iii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 124 top-level edges and 106 references. The graph distinguishes reduction, spontaneous decarboxylation and proposed aerobic oxidation. The reaction balances charge and elements. A single-enzyme experiment identifies the product, and the coupled experiment connects the substrate to threonine. The NADH handoff remains a prediction. |
| predecessor | reviews/structured/20261219T104733Z-k12-threonine-keto-intermediate-and-uptake/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the major terminal-step finding. The reduction branch does not identify a K-12 catalyst for oxidative deamination or explain passage of aminoacetone to the periplasm. The measured activity ratio leaves the allocation of substrate between branches unresolved. |
| projection | Final generated record page and KGX export for MetaCyc:THRDLCTCAT-PWY; .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The source mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The graph distinguishes reduction, spontaneous decarboxylation and proposed aerobic oxidation. The reaction balances charge and elements. A single-enzyme experiment identifies the product, and the coupled experiment connects the substrate to threonine. The NADH handoff remains a prediction. |
| sbd-p273 | PMID:6413491; Printed p. 273, abstract and bacterial strains. | supports | SBD-76 was selected from K-12 W-1485. The authors describe its extracellular aminoacetone observation separately from their extract conversion measurements. |
| sbd-p276 | PMID:6413491; Printed p. 276, Results and Table 3. | supports | SBD-76 culture media under two threonine conditions contained aminoacetone. The separate time-course narrative reports micromolar aminoacetone and millimolar glycine. |
| sbd-p277 | PMID:6413491; Printed p. 277, Fig. 1 caption, aminoacetone-utilization Results and Table 4. | supports | Figure 1 explicitly measures material in the medium. The separate parent and mutant preparations showed no detectable aminoacetone depletion. Omitting CoA from a mutant extract shifted product formation towards aminoacetone. |
| sbd-p278 | PMID:6413491; Printed p. 278, Discussion, threonine catabolism in SBD-76. | supports | The authors interpret the growth and extract results as evidence that aminoacetone accumulated as a by-product of threonine catabolism under the tested conditions. |
| sbd-correction | DOI:10.1128/jb.158.1.396-396.1984; Authors’ correction, p. 396, complete notice. | supports | The authors distinguish their mutant and quantitative extract assay from the separately derived cells in the earlier study. |
| sbd-enz | EcoCyc:AMACETOXID-ENZRXN; Enzymatic-Reaction/enzyme and evidence code EV-AS-NAS. | supports | EcoCyc records the TynA association as a hypothesis. This source assertion is retained on the pathway-membership edge. |
| sbd-pw | EcoCyc:THRDLCTCAT-PWY; Pathway/comment and AMACETOXID-RXN reaction entry. | supports | The source includes the terminal reaction in the proposed route and explicitly qualifies its E. coli enzyme assignment. |
| tdcc-cell-energetics | PMID:2115866; Printed p. 4291, Characterization of transport system, energy-coupling paragraph. | supports | CCCP and KCN reduced threonine uptake in whole cells. The measured process was sensitive to changes in cellular energetics. |
| sstt-transport-energetics | PMID:12097162; Pp. 72–73, WAT9 constructs and assays. Pp. 75–76, Figures 6–8 and corresponding results. | supports | The His8 preparation transported serine under an imposed sodium gradient. Valinomycin enhanced uptake through a membrane-potential effect, monensin dissipated the gradient, and threonine competed for the serine signal. |
| sstt-growth-expression | PMID:9852024; Results, Effect of tryptophan on expression of sstT, including the uptake and Northern observations reported as data not shown. | supports | Tryptophan in the growth medium lowered serine transport in WAT9/pMST3 and sstT expression in W3133-2 and WAT9/pMST321. The paper leaves open whether tryptophan or a metabolite mediates repression. |
| tyna-metal-substitution | PMID:20052994 https://pmc.ncbi.nlm.nih.gov/articles/PMC2817917/; Experimental Procedures, enzyme purification and activity assays; Results, copper removal and reconstitution, text immediately before Tables 1 and 2; Conclusions. | supports | Purified E. coli amine oxidase expressed in JM109 was assayed with β-phenylethylamine and coupled peroxide detection. Zn-substituted enzyme showed no detectable turnover (kcat detection limit 1.2 × 10⁻⁵ s⁻¹). Table 1 reports 1.05 ± 0.01 Cu per wild-type subunit. The Results report Zn inactivity. Tables 1 and 2 give no Zn stoichiometry or Zn rate row. |
| tyna-peripheral-metal-controls | PMID:20052994 https://pmc.ncbi.nlm.nih.gov/articles/PMC2817917/; Results, Roles of Peripheral Metal Sites, Solution Studies, Figure 5; Crystallographic Studies, Figure 6; Discussion of 1OAC and the two peripheral metal sites. | supports | Excess manganese, calcium, magnesium or strontium restored substantial activity and abolished the lag in EDTA-treated enzyme. Figure 5 compares 3 mM additions with untreated and EDTA-treated enzyme. The authors assign calcium to the two peripheral sites in native enzyme. Their supplementation assay does not establish the proposed one manganese per untreated subunit. At 3 mM added zinc, Figure 5 shows loss of detectable β-phenylethylamine oxidation. The peripheral-metal experiment did not localize bound zinc. The authors proposed binding near the active-site base as one possible explanation. Reoxidation of chemically reduced TPQ in Zn-substituted enzyme was a separate readout without sustained amine turnover. |
| tdh-linked-activity | EcoCyc:THREODEHYD-ENZRXN; 22.5 activity, enzyme and reaction identifiers, regulated-by, kcat and km. | supports | The activity points to THREODEHYD-RXN. Its turnover number and two substrate constants agree with the iron-loaded Tdh row of the cited 2012 paper. The metal regulation entries concern different experiments. |
| tdh-composite | MetaCyc:THREODEHYD-CPLX; 27.0 protein, nested THREODEHYD-ENZRXN and subunit list. | supports | The nested reaction is RXN-14249. It differs from the individual oxidation linked by the 22.5 activity snapshot. Both refer to Tdh. |
| tdh-decomposition | EcoCyc:RXN-14249; Reaction list and composite direction. | supports | The composite includes the oxidation and the spontaneous reaction. It contributes no fourth elementary step. |
| tdh-k12d | PMID:6780553; Pages 1809–1814, Assays I and II, Tables I, III and IV, Figs. 1 and 2. | supports | K-12D Tdh oxidized L-threonine with NAD⁺. Aminoacetone and NADH were separate readouts. The cross-linking and mass results support a tetramer. Added manganese stimulated activity while copper and nickel lowered it at the higher concentrations. |
| tdh-dh5 | PMID:41373896; Sections 2.2 and 3.5–3.8, Table 2 and Figs. 3–4. | supports | Recombinant Tdh gave distinct dimer and tetramer mass populations. The threonine series gave a Hill slope above one. The comparison does not isolate dimer turnover or establish the full sequence of the purified material. |
| tdh-k10 | PMID:7548; Original PMC233149 index for pp. 1245–1249. | supports | The linked K-10 experiments compare the post-acid aminoketone endpoint with controls and examine growth-dependent regulation. |
| tdh-k10-images | https://pmc.ncbi.nlm.nih.gov/articles/PMC233149/; Pages 1245–1247, Enzyme assays and Tables 1–3 and 5. | supports | Acid converted the keto intermediate before colorimetry. Growth with leucine raised extract activity. Adding leucine to the assay did not reproduce that effect. |
| tdh-lyase | PMID:8407827; Original PMC206760 index for pp. 6505–6511. | supports | The article distinguishes turnover of the keto intermediate by CoA lyase from the coupled synthesis of threonine. |
| tdh-lyase-images | https://pmc.ncbi.nlm.nih.gov/articles/PMC206760/; Pages 6505–6507 and 6509–6510, in vitro studies, Table 2 and Results. | supports | Tdh-generated keto intermediate remained available to the lyase after removal of Tdh. In the reverse assay, shifts in partitioning between threonine and aminoketone depended on the relative enzyme amounts. |
| tdh-keto-lifetime | PMID:8439306; Indexed abstract, residual-intermediate assay and pH dependence. | supports | The measured half-life depended on pH. Its reported range does not determine the fraction entering each branch in K-12. |
| tdh-thiol | PMID:2104757; Indexed abstract on selective iodoacetate modification and metal binding. | supports | Modification of one thiol per chain tracked inactivation and loss of manganese binding. Iodoacetamide caused little activity loss. |
| tdh-sequenced-site | PMID:2007567; Indexed abstract, peptide sequencing, zinc depletion and substitution. | supports | The peptide maps the sensitive cysteine to position 38. Zinc removal and metal exchange had different consequences. The assay distinguishes activity retained after exchange from subsequent manganese stimulation. |
| tdh-variants | PMID:9784233; Indexed abstract, wild type and C38S and C38D mutants. | supports | The authors observed one zinc per chain and distinguished stimulation of wild type by manganese and cadmium from the zinc response of C38D. They left the native catalytic ion unresolved. |
| tdh-cadmium | PMID:3056527; Indexed abstract, resin treatment and activation comparison. | supports | The treated enzyme retained basal activity. Cadmium stimulated it and competed with manganese. This experiment differs from reloading chelated enzyme. |
| tdh-reconstitution | PMID:22411989; Sections 8–10 and 15 in PMC3346116 and Results on metal loading. | supports | The diluted apoenzyme lost reconstitutability. The authors detected no activity in the cadmium preparation. Their assignment of intracellular iron is an inference. |
| tdh-rates | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ae64/3346116/5843bd17e565/zbc020120684t001.jpg; Table 1, Tdh block and footnote. | supports | The four Tdh metal preparations have different kinetic parameters. The manganese form had a much higher threonine Km than the iron form. The zinc and cobalt rows lack NAD⁺ Km values. |
| tdh-stress | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ae64/3346116/848798eaa57e/zbc0201206840001.jpg; Figure 1B and C. | supports | Iron-loaded enzyme was especially peroxide-sensitive. Different metals supported distinct residual activities. Panel C concerns crude extracts. |
| amine-isolate | PMID:5721463; PMC1198494 original index linking pp. 267–270. | supports | A separate environmental isolate supplied the evidence for aminoacetone depletion and methylglyoxal. No exact strain or E. coli oxidase was established. |
| amine-isolate-images | https://pmc.ncbi.nlm.nih.gov/articles/PMC1198494/; Printed pp. 267–270, species comparison, derivative analyses, Figs. 1–2, gas balances and Discussion. | supports | The derivative comparison identified methylglyoxal. With iodoacetate it accounted for about 70% of consumed aminoacetone. Net oxygen use varied with the extent of oxidation. The peroxide and catalase reactions were proposals. |
| amine-analogy | MetaCyc:AMINEOXID-CPLX; Protein comment on the aminoacetone proposal. | supports | The annotation distinguishes turnover of aromatic amines from the proposed aminoacetone substrate based on analogy. |
| amine-fractions | PMID:8647101; Pages 585–590, host and DNA provenance, Tables 2–3 and Figs. 3–5. | supports | The PPA207-derived enzyme expressed in TG2 yielded distinct fractions with the same mature N terminus, different titratable quinone and a Cu(II) signal in ECAO-B. The oxygen assay used phenylethylamine. |
| amine-precursor | UniProtKB:P46883; Entry 207, mature chain, modification, copper sites and location. | supports | The periplasmic protein has mature residues 31–757. Tyr496 corresponds to position 466 in the mature chain. The compartments of Tdh and TynA leave the proposed transfer unmeasured. |
| amine-native-structure | DOI:10.2210/pdb1oac/pdb; 1OAC polymer and reference sequences, assembly, TPQ466, CU801, CA802 and CA803. | supports | Both chains match the processed protein. Copper lies near three histidines and topaquinone O4. Two additional sites per chain model calcium. |
| amine-adduct | DOI:10.2210/pdb1spu/pdb; 1SPU polymer sequences, PAQ466 atom and bond records, CU800, CA801 and CA802. | supports | The modified ligand contains the hydrazinopyridine adduct at mature position 466. The nearest adduct oxygen lies farther from copper than O4 of TPQ in 1OAC. These structures do not test aminoacetone. |
| amine-boundary | MetaCyc:PWY-5386; Reaction layout for GLYOXI-RXN, direction and primary side. | supports | Methylglyoxal is a right-side primary reactant in a right-to-left reaction. This interface cannot establish its formation by TynA. |
| sstt-controls | PMID:9852024; Results and Fig. 1 caption, W3133-2, WAT9 and WAT9/pMST3. | supports | Threonine inhibited the restored serine uptake signal. Serine-elicited sodium uptake was reported without the underlying measurements. |
| sstt-purification | PMID:12097162; Printed pp. 71–76, Fig. 4, N terminus and Figs. 6–8. | supports | Purified C-terminally tagged SstT agreed with the reference over the ten residues printed in the Results. Those data do not establish its residue 301. The transport readout used serine. |
| tdcc-transport | PMID:2115866; Original PMC213253 index for Figs. 1–5 and Table 1. | supports | The transport study used induced cells, deletion and truncation controls, and separate membrane topology fusions. |
| tdcc-map | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/51a5/213253/ec7faedad8c5/jbacter00122-0169.png; Printed p. 4289, Fig. 1 and Transport assay. | supports | The map distinguishes pEC61 from pSH215. The filtration assay tracked labeled threonine. |
| tdcc-controls | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/51a5/213253/9c493ef75fb9/jbacter00122-0170.png; Printed p. 4290, Figs. 2–4 and the tdcC requirement. | supports | The time courses show anaerobic induction, complementation and reduced uptake with truncated tdcC constructs. |
| tdcc-competition | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/51a5/213253/95fe511fd546/jbacter00122-0171.png; Printed p. 4291, Table 1 and footnote, energy measurements and Fig. 5. | supports | Leucine left 60% of control transport while the prose reports roughly half inhibition. The authors infer proton coupling. The 431-residue topology model does not establish the full sequence of the assayed material. |
| liv-components | EcoCyc:ABC-15-CPLX; Protein comment and five component coefficients. | supports | LivF, LivG, LivH and LivM are shared with the LS system. The LIV-I entry contains LivJ. The cited complementation with either binding protein measured leucine. |
| liv-competition | PMID:4584809; Original PMC246482 index, pp. 1263–1265. | supports | The early work assayed effects of threonine on leucine binding and uptake. It inferred transport of threonine. |
| liv-competition-images | https://pmc.ncbi.nlm.nih.gov/articles/PMC246482/; Page 1263, Tables 3 and 4 and their footnotes. | supports | The EO 0319 fractions differed in threonine inhibition of leucine binding. The EO 0303 transport signal depended on leucine in the growth medium. These assays did not quantify threonine transport by a single binding protein. |
| liv-kinetics | PMID:37025642; Tables 1–2, Transport assay, Fig. 3A–B, mutant uptake and Discussion. | supports | B2370 retained threonine uptake after removal of the other tested carriers. Kinetics used B2394 with a plasmid bearing both binding protein genes. The authors corrected Vmax by a ratio reported without its underlying data. |
| liv-uptake-figure | https://pmc.ncbi.nlm.nih.gov/articles/PMC10070963/; Original fmicb-14-1151716-g003.jpg, panels A–B, read with the XML legend. | supports | At 50 µM threonine B2370 accumulated more label than B2394 but less than B2374. The Vmax bar is an estimate for one gene copy. |
| liv-residual | PMID:40248429; Table 1, Results and Fig. 1A–C. | supports | Other overexpressed proteins affected threonine uptake in the B2394 background. Growth tests of the auxotrophic B1895 strain measured a different phenotype. |
| liv-residual-figure | https://pmc.ncbi.nlm.nih.gov/articles/PMC12003319/; Original fmicb-16-1579813-g001.jpg, panel C, with legend. | supports | At 800 µM threonine the control retained measurable uptake. The assay helps delimit the genetic attribution at high concentration. |
| reduction-scheme | PMID:4577583; p. 432, reactions (a) and (b). Compare p. 433, net equation (c). | supports | In the proposed sequence threonine oxidation yields NADH, carbon dioxide and aminoacetone. The second equation uses aminoacetone and NADH to form the D alcohol and NAD⁺. The first equation combines oxidation with decarboxylation. |
| reduction-pair | PMID:4577583; p. 433, Materials and Methods, opening sentence. Fig. 1 caption on p. 434, A and B. / p. 434, Fig. 1B–C caption. p. 436, control result, stereochemical analysis and Table I. | supports | The two dehydrogenases were purified separately from E. coli K-12 extracts. The authors used the amino alcohol enzyme alone with aminoacetone and the pair of enzymes with L-threonine. They did not assign a gene sequence to the preparations. The two-enzyme system gave 1-amino-2-propanol from L-threonine. Table I identifies the coupled product as component IIB. With boiled threonine dehydrogenase the only ninhydrin peak was threonine, and no aminoacetone response was detected. |
| reduction-single | PMID:4577583; p. 434, Fig. 1A caption and text below the figure. p. 435, identification of peak IA. | supports | The single-enzyme experiment followed NADH oxidation at 340 nm. Peak IA gave a negative aminoacetone test. The authors identified the separated product as 1-amino-2-propanol by paper chromatography and high-voltage electrophoresis. |
| reduction-stereochemistry | PMID:4577583; p. 436, Table I, hydrochloride rows for IA, IIB and the chemically synthesized D standard. p. 437, opening Discussion. | supports | The single-enzyme and coupled products had reported specific rotations of −14° and −18°. The synthetic D hydrochloride gave −23°. The matching sign supports the authors’ D assignment. The different magnitudes do not demonstrate enantiopurity. |
| sbd-redox-screen | PMID:6413491; p. 277, below Fig. 1 and first lines of the right column. Compare p. 278, Discussion. | supports | The crude-extract screen measured residual aminoacetone and lists NAD⁺ and NADP⁺ for oxidative deamination. Neither extract gave detectable depletion. The account does not describe an NADH-driven assay for formation of the D alcohol. |
| sbd-amino-alcohol-growth | PMID:6413491; p. 278, Discussion, second full paragraph of the right column. | supports | Neither aminoacetone as sole carbon source nor the racemic amino alcohol as sole carbon or nitrogen source sustained SBD-76 growth. The authors interpreted the small extracellular aminoacetone pool as a by-product under their conditions. |
| sbd-activity-ratio | PMID:6413491; p. 273, Bacterial strains. p. 274, first column above Amino acid analyses. p. 278, Discussion, right column. | supports | SBD-76 is a K-12 W-1485 derivative. The authors assayed the amino alcohol enzyme by aminoacetone formation from the D alcohol. Its specific activity in the threonine-grown mutant was 4% of the Tdh value. This ratio compares assay activities, not the fraction of threonine entering reduction. |
| glda-function-limit | PMID:3920199; p. 173, Discussion on the two E. coli activities. p. 174, final paragraph of left column continuing at upper right. | supports | The authors favor a reductive role but leave the physiological function unresolved. Their comparison of purified proteins did not trace the fate of threonine in cells. |
| glda-gene | Entrez:948440; Entrezgene_track-info/Gene-track/Gene-track_geneid, Entrezgene_gene/Gene-ref, Entrezgene_source/BioSource/BioSource_org/Org-ref/Org-ref_db / Entrezgene_locus/Gene-commentary (NC_000913.3)/Gene-commentary_products/Gene-commentary (NP_418380.4), Gene-commentary_source/Other-source/Other-source_src/Dbtag | supports | Gene 948440 is gldA, locus b3945, in MG1655 (taxon 511145). The chromosomal record links NP_418380.4 to the Swiss-Prot identifier P0A9S5. |
| glda-protein | UniProtKB:P0A9S5; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/4, #/uniProtKBCrossReferences/26 / #/sequence/length, #/comments/13 | supports | The reviewed K-12 protein names gldA and b3945. Its RefSeq link associates NP_418380.4 with NC_000913.3. GeneID 948440 agrees with the MG1655 record. The reference has 367 residues. UniProt flags an erroneous initiation and an extended N terminus for AAC43051.1. This warning does not identify the termini of enzyme preparations from historical K-12 extracts. |
| glda-zinc-annotation | UniProtKB:P0A9S5; #/comments/4 | supports | The reviewed entry assigns one zinc ion per subunit and cites the glycerol structure study, PMID 30839292. |
| glda-binary-site | PMID:30839292; §3.3, paragraph following Fig. 2 and reference to Fig. 3. | supports | The glycerol complex places Zn²⁺ between Asp171, His254 and His271. The metal contacts glycerol. NAD⁺ was absent from this 2.8 Å structure and was modeled from a different structure. |
| glda-ternary-site | PMID:38483875; pp. 2–3, Cloning, Purification and Crystallization. p. 5, Results on the ternary complex. / Table 1, p. 4, Ions and B-factor rows. Fig. 1A and Results, p. 5. Discussion, p. 14. | supports | Full-length MG1655 GldA (residues 1–367) was expressed with an N-terminal His tag. The authors supplied zinc and NAD⁺ before crystallization and exposed the crystal to glycerol. Two zinc ions were modeled for the two chains in the asymmetric unit. Chain A binds glycerol in a nonproductive pose at the active site. Chain B lacks glycerol and has less ordered NAD⁺ at an alternative position. Neither chain contains aminoacetone. |
| glda-two-forms | PMID:359547; Europe PMC resultList.result[0].abstractText, gel filtration through the concluding sentence. / Europe PMC resultList.result[0].abstractText, opening two sentences. | supports | The K-12 preparation separated into active forms L and S with similar kinetic properties. Neither absolutely required added divalent ions. That observation alone does not establish the metal content of the purified protein. The K-12 enzyme oxidized several diols. For 1-amino-2-propanol oxidation the authors report D specificity and NAD⁺ specificity. This is substrate discrimination in the oxidation assay. |
| reduction-inputs | RHEA:16519; rh:16519/rh:substrates → rh:16517_R/rh:contains1 → rh:Participant_16517_compound_1881/rh:compound → rh:Compound_1881/rh:chebi / rh:16519/rh:substrates → rh:16517_R/rh:contains1 → rh:Participant_16517_compound_1650/rh:compound → rh:Compound_1650/rh:chebi / rh:16519/rh:substrates → rh:16517_R/rh:contains1 → rh:Participant_16517_compound_3249/rh:compound → rh:Compound_3249/rh:chebi | supports | The directed equation assigns CHEBI:58320 (ammonioacetone) to the substrate side with coefficient one. The directed equation assigns CHEBI:57945 (NADH(2-)) to the substrate side with coefficient one. The directed equation assigns CHEBI:15378 (hydron) to the substrate side with coefficient one. |
| reduction-outputs | RHEA:16519; rh:16519/rh:products → rh:16517_L/rh:contains1 → rh:Participant_16517_compound_4256/rh:compound → rh:Compound_4256/rh:chebi / rh:16519/rh:products → rh:16517_L/rh:contains1 → rh:Participant_16517_compound_3484/rh:compound → rh:Compound_3484/rh:chebi | supports | The directed equation assigns CHEBI:42677 ((2R)-2-hydroxypropylammonium) to the product side with coefficient one. The directed equation assigns CHEBI:57540 (NAD(1-)) to the product side with coefficient one. |
| glda-reaction | UniProtKB:P0A9S5; #/comments/3/reaction / #/comments/11 | supports | GldA maps to RHEA:16517, EC 1.1.1.75. The equation is written with the R alcohol and NAD⁺ on the left and aminoacetone, NADH and a proton on the right. It does not specify the prevailing direction in cells. UniProt assigns the historical D-1-amino-2-propanol oxidoreductase and glycerol dehydrogenase activities to GldA, citing the comparison in PMID 3920199. |
| aminoacetone-coenzyme-limit | PMID:5500026; p. 49, Micro-organisms and media. Table 6, p. 58. Discussion, p. 60, paragraphs on NADPH and K-12. | supports | The main preparation was distinct from the three K-12 extracts in the comparison table. The authors did not resolve the alcohol configuration in the reduction study and raised possible contamination for NADPH activity. That result cannot assign NADPH-dependent aminoacetone reduction to K-12 GldA. |
| amino-alcohol-table | PMID:3920199; Table 1, assay 4 on p. 171. Table 5, p. 174, E. coli aminopropanol oxidoreductase columns, D and L rows. | supports | The purified K-12 enzyme gave measurable oxidation of the D isomer. Both L-isomer Vmax entries were zero. The table tests alcohol oxidation and does not measure stereochemical purity of the product of reduction. |
| glda-preparations | PMID:3920199; p. 170, Bacterial strains. p. 171, Assays, Tables 1 and 2 and Table 2 footnote a. | supports | The amino alcohol enzyme came from K-12 W-1485. The comparison glycerol enzyme came from strain 424. The purification table followed NADH formation with racemic amino alcohol. That readout measures oxidation. |
| glda-biochemical-identity | PMID:3920199; p. 172, left column above Fig. 1. Figs. 1–2 and text below Fig. 2. / p. 173, Table 3 and text below it. Discussion across pp. 173–174. | supports | The final glycerol to aminopropanol activity ratio was 0.48 for both preparations. Active major and minor bands had matching mobilities, and denaturing gels gave a 38.5 kDa band for each. These are biochemical identity criteria. The two enzymes gave similar apparent Km values for the racemic alcohol, 33.7 and 33.3 mM. The glycerol values differed. The authors identify the activities with one enzyme but note a difference in heat stability. |
| amino-alcohol-k12 | PMID:5500026; Spectrophotometric enzyme assays, pp. 50–51. Table 6 on p. 58, three K-12 rows and the n.d. footnote. | supports | With the D amino alcohol, K-12 NCIB 9481, 9482 and 9483 extracts gave NAD⁺ reduction rates of 11.4, 8.5 and 7.7 nmol per mg protein per minute, respectively. The L isomer was untested in those rows. These measurements address the direction opposite to aminoacetone reduction. |
| aminoacetone-production | RHEA:25654; http://rdf.rhea-db.org/25654/rh:products -&gt; http://rdf.rhea-db.org/25653_R -&gt; http://rdf.rhea-db.org/Participant_25653_compound_1881 -&gt; http://rdf.rhea-db.org/Compound_1881/rh:chebi | supports | The directed native Rhea reaction has CHEBI:58320 on its products side with coefficient 1. |
| aminoacetone-decarboxylation | MetaCyc:THREOSPON-RXN; /ptools-xml/Reaction/spontaneous, left/Compound and right/Compound | supports | The spontaneous flag is true. The AMINO-OXOBUT and PROTON inputs yield AMINO-ACETONE and CARBON-DIOXIDE. This entry separates decarboxylation from the initiating oxidation. |
| aminoacetone-keto-fate | PMID:8407827; PMC206760, p. 6505, introduction, p. 6506, In vitro studies (ii) and p. 6507, Table 2 | supports | The text assigns CO₂ and aminoacetone to spontaneous decarboxylation. In the coupled reverse assay, the acid endpoint also counts residual keto intermediate. At fixed lyase in the first two rows, more Tdh increased threonine formation and decreased the aminoacetone readout. |
| tdh-nadh-balance | RHEA:13162; http://rdf.rhea-db.org/13162/rh:products -&gt; http://rdf.rhea-db.org/13161_R -&gt; http://rdf.rhea-db.org/Participant_13161_compound_1650 -&gt; http://rdf.rhea-db.org/Compound_1650/rh:chebi | supports | The directed native Rhea reaction has CHEBI:57945 on its products side with coefficient 1. |
| glda-size-exclusion | PMID:30839292; §2.2, cloning and purification. §3.1, protein purification and Fig. 1 caption. §3.3, asymmetric unit. | supports | The gene came from MG1655. The purified protein eluted at about 161 kDa in glycerol solution, interpreted as a tetramer. The crystal asymmetric unit had four chains. Neither observation specifies the assembly in an aminoacetone assay. |
| glda-octamer-comparison | PMID:38483875; pp. 6–7, Octameric oligomerization, Fig. 3 and comparison including 5ZXL. S1 Fig. caption on p. 15. | supports | The authors reconstruct an octamer by crystal symmetry and report about 330 kDa by size exclusion. They include the prior structure 5ZXL in their octamer comparison. The assembly need not match the number of chains in the asymmetric unit. |
| reduction-directions | https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv; Rhea 142 directions, master 16517, all four columns. | supports | The left-to-right identifier is 16518. The reverse identifier 16519 represents reduction. Entry 16520 is bidirectional. |
| glda-form-l-comparison | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A6365902+AND+SRC%3AMED&amp;format=json&amp;resultType=core; Kelley and Dekker, 1984, PMID 6365902. Europe PMC resultList.result[0].abstractText, Form L mass and substrate comparisons. | supports | The authors estimated 417 ± 20.7 kDa for Form L and 50.5 ± 2.77 kDa for a subunit. They inferred an octamer. The subunit estimate differs from the 38.5 kDa gel band reported in 1985. The D alcohol was oxidized with NAD⁺. The comparison of NADH with NADPH used hydroxyacetone. |

## Limits And Additional Notes

- The aminoacetone measurements do not resolve protonation state, a transporter or the periplasmic pool. The charged chemical term comes from the formal Rhea equations.
- The negative growth and colorimetric extract results are limited to the tested material and conditions. They do not measure purified TynA activity.
- The complete E. coli route to methylglyoxal is source-defined and still lacks direct terminal enzymology.
- The TdcC assays leave the proton-to-substrate ratio unresolved. The purified SstT experiment measured serine uptake and threonine competition. The growth-medium experiment does not identify the effector underlying the sstT expression response.
- Figure 5 compares supplemented purified enzyme. Its zinc inhibition does not establish a peripheral zinc site, and its manganese rescue does not establish native manganese stoichiometry. The assay did not use aminoacetone.
- Acid workup can measure residual keto intermediate as aminoacetone. Neither coupled synthesis nor substrate uptake specifies the fraction of cellular threonine entering the proposed terminal reaction.
- The lifetime, thiol, metal exchange, cadmium stimulation and Cys38 variant studies are used at indexed abstract scope. A preparation that retained basal activity and a reconstituted apoenzyme cannot establish the same metal occupancy.
- Both periplasmic binding genes were present in the LIV kinetic test. The direct uptake measurements do not specify threonine-dependent ATP turnover, identify a unique binding protein or demonstrate delivery to Tdh.
- The 1973 evidence comes from indexed article text, including equations, the figure caption and Table I. The original chromatograms were unavailable. Rotation supports the D assignment without establishing enantiopurity. The coupled experiment did not trace the origin of individual NADH molecules.
- The 1978 and 1984 reports were checked at abstract scope. The Form L subunit estimate differs from the band in the 1985 comparison. The preparation used for the original reduction lacks a verified sequence or oligomeric assignment. The zinc sites in glycerol complexes do not establish occupancy in that preparation.
- The 1984 NADPH comparison used hydroxyacetone. It cannot establish NADPH-dependent aminoacetone reduction in K-12. The 1970 comparison measured NAD-dependent oxidation of the D alcohol in three K-12 extracts. Its L entries were untested.
- The K-12 experiments identify aminoacetone reduction and formation of the D amino alcohol. The proposed route to methylglyoxal would require oxidative deamination and access to the relevant compartment. Neither was measured in the reduction studies.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T064742Z-k12-aminoacetone-reduction-and-oxidation-evidence
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-threonine degradation III (to methylglyoxal)
started_at: '2026-12-20T06:47:38.145371Z'
finished_at: '2026-12-20T06:47:42.800012Z'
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
summary: Purified K-12 enzymes produced the D amino alcohol from aminoacetone and
  from L-threonine in vitro. The GldA assignment rests on the biochemical comparison
  and a reviewed protein record. The pathway still lacks evidence that K-12 TynA converts
  aminoacetone to methylglyoxal.
source:
  git_revision: d43be58d4df23bb77e2734c4fa28136b65197f7e
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 383117d93bf94eb5d99515bfd5ab2d6b5bd545243c2522bc32c87d148821b68b
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 3a9d9d2974346429be8d29f00a4943babd033714ef8045e2af7f996dfe43b42f
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: bc1f8e7983457f99581055892e9512f26544fa34786f972207cfde29a4c7d935
    role: context
  - path: data/pathways/l-threonine-degradation-iii.yaml
    sha256: 60deca35209287dcedb483679929c306237468363e0b41b62cd82cd8784d1c45
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
    sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
    role: context
  - path: reviews/structured/20261219T104733Z-k12-threonine-keto-intermediate-and-uptake/review.yaml
    sha256: 7f70c8a93e13d984981cc25608cdbff11a9fedb98d735351314f48d16cbee724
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
- target_id: MetaCyc:THRDLCTCAT-PWY
  path: data/pathways/l-threonine-degradation-iii.yaml
  label: L-threonine degradation III (to methylglyoxal)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-threonine-degradation-iii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:THRDLCTCAT-PWY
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
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55)
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/l-threonine-degradation-iii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: 60deca35209287dcedb483679929c306237468363e0b41b62cd82cd8784d1c45
  summary: The record has 124 top-level edges and 106 references. The graph distinguishes
    reduction, spontaneous decarboxylation and proposed aerobic oxidation. The reaction
    balances charge and elements. A single-enzyme experiment identifies the product,
    and the coupled experiment connects the substrate to threonine. The NADH handoff
    remains a prediction.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261219T104733Z-k12-threonine-keto-intermediate-and-uptake/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: context_only
  snapshot_sha256: 7f70c8a93e13d984981cc25608cdbff11a9fedb98d735351314f48d16cbee724
  summary: Retain the major terminal-step finding. The reduction branch does not identify
    a K-12 catalyst for oxidative deamination or explain passage of aminoacetone to
    the periplasm. The measured activity ratio leaves the allocation of substrate
    between branches unresolved.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:THRDLCTCAT-PWY
  locator: .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. The source mappings are unchanged. The primary and auxiliary source files
    are distinguished by their checksums.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
  summary: The graph distinguishes reduction, spontaneous decarboxylation and proposed
    aerobic oxidation. The reaction balances charge and elements. A single-enzyme
    experiment identifies the product, and the coupled experiment connects the substrate
    to threonine. The NADH handoff remains a prediction.
- evidence_id: sbd-p273
  kind: primary_source
  reference: PMID:6413491
  locator: Printed p. 273, abstract and bacterial strains.
  summary: SBD-76 was selected from K-12 W-1485. The authors describe its extracellular
    aminoacetone observation separately from their extract conversion measurements.
  support: supports
  snapshot_sha256: eb47b1920a2f3114860209ce63416e1b2a141d795718dc88dd48b4e514f8d8bb
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sbd-p276
  kind: primary_source
  reference: PMID:6413491
  locator: Printed p. 276, Results and Table 3.
  summary: SBD-76 culture media under two threonine conditions contained aminoacetone.
    The separate time-course narrative reports micromolar aminoacetone and millimolar
    glycine.
  support: supports
  snapshot_sha256: dfc3a688f9f7c4f8554e1cf9f958a67574843a27a4016219b38837263cd357b0
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sbd-p277
  kind: primary_source
  reference: PMID:6413491
  locator: Printed p. 277, Fig. 1 caption, aminoacetone-utilization Results and Table
    4.
  summary: Figure 1 explicitly measures material in the medium. The separate parent
    and mutant preparations showed no detectable aminoacetone depletion. Omitting
    CoA from a mutant extract shifted product formation towards aminoacetone.
  support: supports
  snapshot_sha256: 9d22c6d3409d808e83165ea01b3a06749a418df3325f9050c3185054e999adc6
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sbd-p278
  kind: primary_source
  reference: PMID:6413491
  locator: Printed p. 278, Discussion, threonine catabolism in SBD-76.
  summary: The authors interpret the growth and extract results as evidence that aminoacetone
    accumulated as a by-product of threonine catabolism under the tested conditions.
  support: supports
  snapshot_sha256: 21c04478709c33d67c1437fbd3c0993d4424f4d832ca55dcf8a394c05e14d7b0
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sbd-correction
  kind: primary_source
  reference: DOI:10.1128/jb.158.1.396-396.1984
  locator: Authors’ correction, p. 396, complete notice.
  summary: The authors distinguish their mutant and quantitative extract assay from
    the separately derived cells in the earlier study.
  support: supports
  snapshot_sha256: 41a73c7c7a8e28bcc7f27fb9aeb1a5083ba8bc9dcc2197e0c36e6f92061d4f95
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sbd-enz
  kind: database
  reference: EcoCyc:AMACETOXID-ENZRXN
  locator: Enzymatic-Reaction/enzyme and evidence code EV-AS-NAS.
  summary: EcoCyc records the TynA association as a hypothesis. This source assertion
    is retained on the pathway-membership edge.
  support: supports
  snapshot_sha256: 97bbbc8306cb29a7d719b868b2a190ae6bfc6d23363fcfcd1b6ffa3c1d4f7717
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sbd-pw
  kind: database
  reference: EcoCyc:THRDLCTCAT-PWY
  locator: Pathway/comment and AMACETOXID-RXN reaction entry.
  summary: The source includes the terminal reaction in the proposed route and explicitly
    qualifies its E. coli enzyme assignment.
  support: supports
  snapshot_sha256: f42b5687ed3db643d4005f398107a2d1c6736963010bb8d53ead9934d9d65f0d
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tdcc-cell-energetics
  kind: primary_source
  reference: PMID:2115866
  locator: Printed p. 4291, Characterization of transport system, energy-coupling
    paragraph.
  snapshot_sha256: aeb2925f3f3f459c0f6eee56ab50cb649f418a79dc0315edfb953584089e9f2f
  support: supports
  summary: CCCP and KCN reduced threonine uptake in whole cells. The measured process
    was sensitive to changes in cellular energetics.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sstt-transport-energetics
  kind: primary_source
  reference: PMID:12097162
  locator: Pp. 72–73, WAT9 constructs and assays. Pp. 75–76, Figures 6–8 and corresponding
    results.
  snapshot_sha256: 17ffea616538780bbf63beef2e731bc5a2dd04ec5d6b7694446b8d95307eebc4
  support: supports
  summary: The His8 preparation transported serine under an imposed sodium gradient.
    Valinomycin enhanced uptake through a membrane-potential effect, monensin dissipated
    the gradient, and threonine competed for the serine signal.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sstt-growth-expression
  kind: primary_source
  reference: PMID:9852024
  locator: Results, Effect of tryptophan on expression of sstT, including the uptake
    and Northern observations reported as data not shown.
  snapshot_sha256: 183e565ea24389f4244ca53d63f9dbdfbed81989a2e148fa0918101e7716f83c
  support: supports
  summary: Tryptophan in the growth medium lowered serine transport in WAT9/pMST3
    and sstT expression in W3133-2 and WAT9/pMST321. The paper leaves open whether
    tryptophan or a metabolite mediates repression.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tyna-metal-substitution
  kind: primary_source
  reference: PMID:20052994 https://pmc.ncbi.nlm.nih.gov/articles/PMC2817917/
  locator: Experimental Procedures, enzyme purification and activity assays; Results,
    copper removal and reconstitution, text immediately before Tables 1 and 2; Conclusions.
  support: supports
  snapshot_sha256: ff8f3fc06dc9c829a5228a6a87ead08aa19d52254e6e9ac3ebd702febe6beda7
  summary: Purified E. coli amine oxidase expressed in JM109 was assayed with β-phenylethylamine
    and coupled peroxide detection. Zn-substituted enzyme showed no detectable turnover
    (kcat detection limit 1.2 × 10⁻⁵ s⁻¹). Table 1 reports 1.05 ± 0.01 Cu per wild-type
    subunit. The Results report Zn inactivity. Tables 1 and 2 give no Zn stoichiometry
    or Zn rate row.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tyna-peripheral-metal-controls
  kind: primary_source
  reference: PMID:20052994 https://pmc.ncbi.nlm.nih.gov/articles/PMC2817917/
  locator: Results, Roles of Peripheral Metal Sites, Solution Studies, Figure 5; Crystallographic
    Studies, Figure 6; Discussion of 1OAC and the two peripheral metal sites.
  support: supports
  snapshot_sha256: ff8f3fc06dc9c829a5228a6a87ead08aa19d52254e6e9ac3ebd702febe6beda7
  summary: Excess manganese, calcium, magnesium or strontium restored substantial
    activity and abolished the lag in EDTA-treated enzyme. Figure 5 compares 3 mM
    additions with untreated and EDTA-treated enzyme. The authors assign calcium to
    the two peripheral sites in native enzyme. Their supplementation assay does not
    establish the proposed one manganese per untreated subunit. At 3 mM added zinc,
    Figure 5 shows loss of detectable β-phenylethylamine oxidation. The peripheral-metal
    experiment did not localize bound zinc. The authors proposed binding near the
    active-site base as one possible explanation. Reoxidation of chemically reduced
    TPQ in Zn-substituted enzyme was a separate readout without sustained amine turnover.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tdh-linked-activity
  kind: database
  reference: EcoCyc:THREODEHYD-ENZRXN
  locator: 22.5 activity, enzyme and reaction identifiers, regulated-by, kcat and
    km.
  snapshot_sha256: f972339824342f25c117c29cae1c048c0d802ac6cd25f5baca3a22b0bf9db62a
  support: supports
  summary: The activity points to THREODEHYD-RXN. Its turnover number and two substrate
    constants agree with the iron-loaded Tdh row of the cited 2012 paper. The metal
    regulation entries concern different experiments.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdh-composite
  kind: database
  reference: MetaCyc:THREODEHYD-CPLX
  locator: 27.0 protein, nested THREODEHYD-ENZRXN and subunit list.
  snapshot_sha256: 7662af5ee2d62b3fab6f5e2c0c6f46c4779bf78d6eaa4657da907233e3001944
  support: supports
  summary: The nested reaction is RXN-14249. It differs from the individual oxidation
    linked by the 22.5 activity snapshot. Both refer to Tdh.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdh-decomposition
  kind: database
  reference: EcoCyc:RXN-14249
  locator: Reaction list and composite direction.
  snapshot_sha256: d9420fbff570acbf74e83545f7a307a6f06345b79ebfa81a7a9b5039dc5693c0
  support: supports
  summary: The composite includes the oxidation and the spontaneous reaction. It contributes
    no fourth elementary step.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdh-k12d
  kind: primary_source
  reference: PMID:6780553
  locator: Pages 1809–1814, Assays I and II, Tables I, III and IV, Figs. 1 and 2.
  snapshot_sha256: 949137c70be062ae4f8387190beb584bf5445493ed001156a6812706440a2eeb
  support: supports
  summary: K-12D Tdh oxidized L-threonine with NAD⁺. Aminoacetone and NADH were separate
    readouts. The cross-linking and mass results support a tetramer. Added manganese
    stimulated activity while copper and nickel lowered it at the higher concentrations.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdh-dh5
  kind: primary_source
  reference: PMID:41373896
  locator: Sections 2.2 and 3.5–3.8, Table 2 and Figs. 3–4.
  snapshot_sha256: 7f8d3b27d279da189324bc299d4317ea0ae20b1eeab2e6cb7a90ecef74eb6296
  support: supports
  summary: Recombinant Tdh gave distinct dimer and tetramer mass populations. The
    threonine series gave a Hill slope above one. The comparison does not isolate
    dimer turnover or establish the full sequence of the purified material.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdh-k10
  kind: primary_source
  reference: PMID:7548
  locator: Original PMC233149 index for pp. 1245–1249.
  snapshot_sha256: e8c4fc9f0f194c2772ee0e91c57020736091451ce4f7de191357a920007452d8
  support: supports
  summary: The linked K-10 experiments compare the post-acid aminoketone endpoint
    with controls and examine growth-dependent regulation.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdh-k10-images
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC233149/
  locator: Pages 1245–1247, Enzyme assays and Tables 1–3 and 5.
  snapshot_sha256: 782e49f30d2150bbbbbd0edf92804510ce797cc6ed6bf6976efd4edf6c5b278a
  support: supports
  summary: Acid converted the keto intermediate before colorimetry. Growth with leucine
    raised extract activity. Adding leucine to the assay did not reproduce that effect.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdh-lyase
  kind: primary_source
  reference: PMID:8407827
  locator: Original PMC206760 index for pp. 6505–6511.
  snapshot_sha256: 8968cbba8b395432751522253e80bad11101f06ff07870d367a0025d11b57adf
  support: supports
  summary: The article distinguishes turnover of the keto intermediate by CoA lyase
    from the coupled synthesis of threonine.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdh-lyase-images
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC206760/
  locator: Pages 6505–6507 and 6509–6510, in vitro studies, Table 2 and Results.
  snapshot_sha256: 7125732b72a591dda6b3a81a0b36bc258c5d4d5354e60c19bc79ec483d86e5dc
  support: supports
  summary: Tdh-generated keto intermediate remained available to the lyase after removal
    of Tdh. In the reverse assay, shifts in partitioning between threonine and aminoketone
    depended on the relative enzyme amounts.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdh-keto-lifetime
  kind: primary_source
  reference: PMID:8439306
  locator: Indexed abstract, residual-intermediate assay and pH dependence.
  snapshot_sha256: f4b156ecf3580b913cb434737e9fff5bcb59a58d91dcb58465761bf8a209929d
  support: supports
  summary: The measured half-life depended on pH. Its reported range does not determine
    the fraction entering each branch in K-12.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdh-thiol
  kind: primary_source
  reference: PMID:2104757
  locator: Indexed abstract on selective iodoacetate modification and metal binding.
  snapshot_sha256: e8fd3cdef0fbe12c6a7dbd9899892bb317c7483b8a8423f13cfa5fcb5fab101b
  support: supports
  summary: Modification of one thiol per chain tracked inactivation and loss of manganese
    binding. Iodoacetamide caused little activity loss.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdh-sequenced-site
  kind: primary_source
  reference: PMID:2007567
  locator: Indexed abstract, peptide sequencing, zinc depletion and substitution.
  snapshot_sha256: c709ef8c4a58a7387330e807714eb46d525a906768226625339199c3c752a9e5
  support: supports
  summary: The peptide maps the sensitive cysteine to position 38. Zinc removal and
    metal exchange had different consequences. The assay distinguishes activity retained
    after exchange from subsequent manganese stimulation.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdh-variants
  kind: primary_source
  reference: PMID:9784233
  locator: Indexed abstract, wild type and C38S and C38D mutants.
  snapshot_sha256: 80785b2c49a61225e483c2160a38c9dc4b2dbbab05bde71405f654d78c56f703
  support: supports
  summary: The authors observed one zinc per chain and distinguished stimulation of
    wild type by manganese and cadmium from the zinc response of C38D. They left the
    native catalytic ion unresolved.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdh-cadmium
  kind: primary_source
  reference: PMID:3056527
  locator: Indexed abstract, resin treatment and activation comparison.
  snapshot_sha256: 210f566b3968b1c2c1f40fca7e3d16208a846049f2bf5b1735523151effc22d1
  support: supports
  summary: The treated enzyme retained basal activity. Cadmium stimulated it and competed
    with manganese. This experiment differs from reloading chelated enzyme.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdh-reconstitution
  kind: primary_source
  reference: PMID:22411989
  locator: Sections 8–10 and 15 in PMC3346116 and Results on metal loading.
  snapshot_sha256: b47fb35326f0d89dbddd0f3a246cab046adea4bb7aa0ff1f7bc85755abee5d24
  support: supports
  summary: The diluted apoenzyme lost reconstitutability. The authors detected no
    activity in the cadmium preparation. Their assignment of intracellular iron is
    an inference.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdh-rates
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ae64/3346116/5843bd17e565/zbc020120684t001.jpg
  locator: Table 1, Tdh block and footnote.
  snapshot_sha256: dbc641994ecf30d4980b16ce18254b60c9ff59a26d5e28e6a65902eeaf9bf89f
  support: supports
  summary: The four Tdh metal preparations have different kinetic parameters. The
    manganese form had a much higher threonine Km than the iron form. The zinc and
    cobalt rows lack NAD⁺ Km values.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdh-stress
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ae64/3346116/848798eaa57e/zbc0201206840001.jpg
  locator: Figure 1B and C.
  snapshot_sha256: 509ea8a42697a42a192aca4c21a57867c746e714f9bcad74b6b003412b815c99
  support: supports
  summary: Iron-loaded enzyme was especially peroxide-sensitive. Different metals
    supported distinct residual activities. Panel C concerns crude extracts.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: amine-isolate
  kind: primary_source
  reference: PMID:5721463
  locator: PMC1198494 original index linking pp. 267–270.
  snapshot_sha256: e620bed9f36456478f92fcb2de8c5de57b99ad28bf60fa383a7b295f6b1c1277
  support: supports
  summary: A separate environmental isolate supplied the evidence for aminoacetone
    depletion and methylglyoxal. No exact strain or E. coli oxidase was established.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: amine-isolate-images
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC1198494/
  locator: Printed pp. 267–270, species comparison, derivative analyses, Figs. 1–2,
    gas balances and Discussion.
  snapshot_sha256: a2580fd670d619c7b830cc51f49318d58da0b155a445c1f9969de0ba45acd6bf
  support: supports
  summary: The derivative comparison identified methylglyoxal. With iodoacetate it
    accounted for about 70% of consumed aminoacetone. Net oxygen use varied with the
    extent of oxidation. The peroxide and catalase reactions were proposals.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: amine-analogy
  kind: database
  reference: MetaCyc:AMINEOXID-CPLX
  locator: Protein comment on the aminoacetone proposal.
  snapshot_sha256: 2d7c46c16bd821e9a9c17c8d11b354b5da60c8a6118f3a2b5eb38de7b22a9ea4
  support: supports
  summary: The annotation distinguishes turnover of aromatic amines from the proposed
    aminoacetone substrate based on analogy.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: amine-fractions
  kind: primary_source
  reference: PMID:8647101
  locator: Pages 585–590, host and DNA provenance, Tables 2–3 and Figs. 3–5.
  snapshot_sha256: 35710af967508437d6dfe8c4202f6a3129dba3306412e293009a97d6083143f9
  support: supports
  summary: The PPA207-derived enzyme expressed in TG2 yielded distinct fractions with
    the same mature N terminus, different titratable quinone and a Cu(II) signal in
    ECAO-B. The oxygen assay used phenylethylamine.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: amine-precursor
  kind: database
  reference: UniProtKB:P46883
  locator: Entry 207, mature chain, modification, copper sites and location.
  snapshot_sha256: 5e7f98d07b9200a5c23f1070195c06688d917dba58db7c255aceed6de47bd0aa
  support: supports
  summary: The periplasmic protein has mature residues 31–757. Tyr496 corresponds
    to position 466 in the mature chain. The compartments of Tdh and TynA leave the
    proposed transfer unmeasured.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: amine-native-structure
  kind: database
  reference: DOI:10.2210/pdb1oac/pdb
  locator: 1OAC polymer and reference sequences, assembly, TPQ466, CU801, CA802 and
    CA803.
  snapshot_sha256: c8c03a91bf8be39c919bd0e3bb2d4b5082d7d97ad0acf1517b43abbe1c7fe115
  support: supports
  summary: Both chains match the processed protein. Copper lies near three histidines
    and topaquinone O4. Two additional sites per chain model calcium.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: amine-adduct
  kind: database
  reference: DOI:10.2210/pdb1spu/pdb
  locator: 1SPU polymer sequences, PAQ466 atom and bond records, CU800, CA801 and
    CA802.
  snapshot_sha256: 21575f88f0fb2a4b8897b8da921b007d1ee9aab2f92473cd091495eb8be37ed3
  support: supports
  summary: The modified ligand contains the hydrazinopyridine adduct at mature position
    466. The nearest adduct oxygen lies farther from copper than O4 of TPQ in 1OAC.
    These structures do not test aminoacetone.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: amine-boundary
  kind: database
  reference: MetaCyc:PWY-5386
  locator: Reaction layout for GLYOXI-RXN, direction and primary side.
  snapshot_sha256: 00ff04c1d2806dfa130b6f17082ed158a762b771d5955112927dec4730c8a918
  support: supports
  summary: Methylglyoxal is a right-side primary reactant in a right-to-left reaction.
    This interface cannot establish its formation by TynA.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: sstt-controls
  kind: primary_source
  reference: PMID:9852024
  locator: Results and Fig. 1 caption, W3133-2, WAT9 and WAT9/pMST3.
  snapshot_sha256: 183e565ea24389f4244ca53d63f9dbdfbed81989a2e148fa0918101e7716f83c
  support: supports
  summary: Threonine inhibited the restored serine uptake signal. Serine-elicited
    sodium uptake was reported without the underlying measurements.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: sstt-purification
  kind: primary_source
  reference: PMID:12097162
  locator: Printed pp. 71–76, Fig. 4, N terminus and Figs. 6–8.
  snapshot_sha256: 17ffea616538780bbf63beef2e731bc5a2dd04ec5d6b7694446b8d95307eebc4
  support: supports
  summary: Purified C-terminally tagged SstT agreed with the reference over the ten
    residues printed in the Results. Those data do not establish its residue 301.
    The transport readout used serine.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdcc-transport
  kind: primary_source
  reference: PMID:2115866
  locator: Original PMC213253 index for Figs. 1–5 and Table 1.
  snapshot_sha256: 33ba94e2f4527e8394d1da31a4e03f48583feabb7d1bbdece6fa0bae779297a4
  support: supports
  summary: The transport study used induced cells, deletion and truncation controls,
    and separate membrane topology fusions.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdcc-map
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/51a5/213253/ec7faedad8c5/jbacter00122-0169.png
  locator: Printed p. 4289, Fig. 1 and Transport assay.
  snapshot_sha256: 3181807739a56f177e8f773edb66f2fa989c249d2dcb7d212fd68b9169084fd7
  support: supports
  summary: The map distinguishes pEC61 from pSH215. The filtration assay tracked labeled
    threonine.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdcc-controls
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/51a5/213253/9c493ef75fb9/jbacter00122-0170.png
  locator: Printed p. 4290, Figs. 2–4 and the tdcC requirement.
  snapshot_sha256: f7cd08fb77b31e2abc9afd2a510ed5ab9cf05639d14e2c434e9b36d53a244a91
  support: supports
  summary: The time courses show anaerobic induction, complementation and reduced
    uptake with truncated tdcC constructs.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: tdcc-competition
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/51a5/213253/95fe511fd546/jbacter00122-0171.png
  locator: Printed p. 4291, Table 1 and footnote, energy measurements and Fig. 5.
  snapshot_sha256: aeb2925f3f3f459c0f6eee56ab50cb649f418a79dc0315edfb953584089e9f2f
  support: supports
  summary: Leucine left 60% of control transport while the prose reports roughly half
    inhibition. The authors infer proton coupling. The 431-residue topology model
    does not establish the full sequence of the assayed material.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: liv-components
  kind: database
  reference: EcoCyc:ABC-15-CPLX
  locator: Protein comment and five component coefficients.
  snapshot_sha256: 890554941aa215b2fe9a489eed7f216f27bb10dfac42f43d61dddd6352aecbb0
  support: supports
  summary: LivF, LivG, LivH and LivM are shared with the LS system. The LIV-I entry
    contains LivJ. The cited complementation with either binding protein measured
    leucine.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: liv-competition
  kind: primary_source
  reference: PMID:4584809
  locator: Original PMC246482 index, pp. 1263–1265.
  snapshot_sha256: 9ea397e6dad96a267f4a1a91bd5ce03fedfbfcc8117ee63ee71bcfa1fcbbfaff
  support: supports
  summary: The early work assayed effects of threonine on leucine binding and uptake.
    It inferred transport of threonine.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: liv-competition-images
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC246482/
  locator: Page 1263, Tables 3 and 4 and their footnotes.
  snapshot_sha256: 384d3101e3f03f6a63c10da9f6263dd47976cd5440300e9c3ab5f84fd9f287e6
  support: supports
  summary: The EO 0319 fractions differed in threonine inhibition of leucine binding.
    The EO 0303 transport signal depended on leucine in the growth medium. These assays
    did not quantify threonine transport by a single binding protein.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: liv-kinetics
  kind: primary_source
  reference: PMID:37025642
  locator: Tables 1–2, Transport assay, Fig. 3A–B, mutant uptake and Discussion.
  snapshot_sha256: 6d4b710ec4dd430ee509d15c6f03e8c3445cb20e6815dba742d49fc885dc370a
  support: supports
  summary: B2370 retained threonine uptake after removal of the other tested carriers.
    Kinetics used B2394 with a plasmid bearing both binding protein genes. The authors
    corrected Vmax by a ratio reported without its underlying data.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: liv-uptake-figure
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10070963/
  locator: Original fmicb-14-1151716-g003.jpg, panels A–B, read with the XML legend.
  snapshot_sha256: 87c805eced3031b735894607892be00124d2a1df899476975536254137cbd5f6
  support: supports
  summary: At 50 µM threonine B2370 accumulated more label than B2394 but less than
    B2374. The Vmax bar is an estimate for one gene copy.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: liv-residual
  kind: primary_source
  reference: PMID:40248429
  locator: Table 1, Results and Fig. 1A–C.
  snapshot_sha256: 78673724fae580a5d6b9b0e998d4ed8006cc054560d5b711df259bc5ab2c7b83
  support: supports
  summary: Other overexpressed proteins affected threonine uptake in the B2394 background.
    Growth tests of the auxotrophic B1895 strain measured a different phenotype.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: liv-residual-figure
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12003319/
  locator: Original fmicb-16-1579813-g001.jpg, panel C, with legend.
  snapshot_sha256: 94f9020e06969b01ded5b7a1c77f1b29c42201e6b74cc7e877e31e87f8109326
  support: supports
  summary: At 800 µM threonine the control retained measurable uptake. The assay helps
    delimit the genetic attribution at high concentration.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: reduction-scheme
  kind: primary_source
  reference: PMID:4577583
  locator: p. 432, reactions (a) and (b). Compare p. 433, net equation (c).
  snapshot_sha256: 31ab8e190c92eddb83a9aac9e8a68f2015301f0fe2b787dc29d8362e1d21672e
  support: supports
  summary: In the proposed sequence threonine oxidation yields NADH, carbon dioxide
    and aminoacetone. The second equation uses aminoacetone and NADH to form the D
    alcohol and NAD⁺. The first equation combines oxidation with decarboxylation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: reduction-pair
  kind: primary_source
  reference: PMID:4577583
  locator: p. 433, Materials and Methods, opening sentence. Fig. 1 caption on p. 434,
    A and B. / p. 434, Fig. 1B–C caption. p. 436, control result, stereochemical analysis
    and Table I.
  snapshot_sha256: 31ab8e190c92eddb83a9aac9e8a68f2015301f0fe2b787dc29d8362e1d21672e
  support: supports
  summary: The two dehydrogenases were purified separately from E. coli K-12 extracts.
    The authors used the amino alcohol enzyme alone with aminoacetone and the pair
    of enzymes with L-threonine. They did not assign a gene sequence to the preparations.
    The two-enzyme system gave 1-amino-2-propanol from L-threonine. Table I identifies
    the coupled product as component IIB. With boiled threonine dehydrogenase the
    only ninhydrin peak was threonine, and no aminoacetone response was detected.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: reduction-single
  kind: primary_source
  reference: PMID:4577583
  locator: p. 434, Fig. 1A caption and text below the figure. p. 435, identification
    of peak IA.
  snapshot_sha256: 31ab8e190c92eddb83a9aac9e8a68f2015301f0fe2b787dc29d8362e1d21672e
  support: supports
  summary: The single-enzyme experiment followed NADH oxidation at 340 nm. Peak IA
    gave a negative aminoacetone test. The authors identified the separated product
    as 1-amino-2-propanol by paper chromatography and high-voltage electrophoresis.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: reduction-stereochemistry
  kind: primary_source
  reference: PMID:4577583
  locator: p. 436, Table I, hydrochloride rows for IA, IIB and the chemically synthesized
    D standard. p. 437, opening Discussion.
  snapshot_sha256: 31ab8e190c92eddb83a9aac9e8a68f2015301f0fe2b787dc29d8362e1d21672e
  support: supports
  summary: The single-enzyme and coupled products had reported specific rotations
    of −14° and −18°. The synthetic D hydrochloride gave −23°. The matching sign supports
    the authors’ D assignment. The different magnitudes do not demonstrate enantiopurity.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: sbd-redox-screen
  kind: primary_source
  reference: PMID:6413491
  locator: p. 277, below Fig. 1 and first lines of the right column. Compare p. 278,
    Discussion.
  snapshot_sha256: c9a2fe3a45dca94ed0d5b6d1e2575e7b48366124b96e8ae2a113af63f161a537
  support: supports
  summary: The crude-extract screen measured residual aminoacetone and lists NAD⁺
    and NADP⁺ for oxidative deamination. Neither extract gave detectable depletion.
    The account does not describe an NADH-driven assay for formation of the D alcohol.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: sbd-amino-alcohol-growth
  kind: primary_source
  reference: PMID:6413491
  locator: p. 278, Discussion, second full paragraph of the right column.
  snapshot_sha256: c9a2fe3a45dca94ed0d5b6d1e2575e7b48366124b96e8ae2a113af63f161a537
  support: supports
  summary: Neither aminoacetone as sole carbon source nor the racemic amino alcohol
    as sole carbon or nitrogen source sustained SBD-76 growth. The authors interpreted
    the small extracellular aminoacetone pool as a by-product under their conditions.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: sbd-activity-ratio
  kind: primary_source
  reference: PMID:6413491
  locator: p. 273, Bacterial strains. p. 274, first column above Amino acid analyses.
    p. 278, Discussion, right column.
  snapshot_sha256: c9a2fe3a45dca94ed0d5b6d1e2575e7b48366124b96e8ae2a113af63f161a537
  support: supports
  summary: SBD-76 is a K-12 W-1485 derivative. The authors assayed the amino alcohol
    enzyme by aminoacetone formation from the D alcohol. Its specific activity in
    the threonine-grown mutant was 4% of the Tdh value. This ratio compares assay
    activities, not the fraction of threonine entering reduction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: glda-function-limit
  kind: primary_source
  reference: PMID:3920199
  locator: p. 173, Discussion on the two E. coli activities. p. 174, final paragraph
    of left column continuing at upper right.
  snapshot_sha256: 5f9f856ad37ccf81a656acfe64f29a1a0ba2c371473fa2f54511948b82733fd6
  support: supports
  summary: The authors favor a reductive role but leave the physiological function
    unresolved. Their comparison of purified proteins did not trace the fate of threonine
    in cells.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: glda-gene
  kind: authority
  reference: Entrez:948440
  locator: Entrezgene_track-info/Gene-track/Gene-track_geneid, Entrezgene_gene/Gene-ref,
    Entrezgene_source/BioSource/BioSource_org/Org-ref/Org-ref_db / Entrezgene_locus/Gene-commentary
    (NC_000913.3)/Gene-commentary_products/Gene-commentary (NP_418380.4), Gene-commentary_source/Other-source/Other-source_src/Dbtag
  snapshot_sha256: 8c73f0703edcb8f2bd3b4d93ca8986eaa90a9da70efcbd687f2715bb69f62f02
  support: supports
  summary: Gene 948440 is gldA, locus b3945, in MG1655 (taxon 511145). The chromosomal
    record links NP_418380.4 to the Swiss-Prot identifier P0A9S5.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: glda-protein
  kind: authority
  reference: UniProtKB:P0A9S5
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/4, #/uniProtKBCrossReferences/26
    / #/sequence/length, #/comments/13'
  snapshot_sha256: faee284ee8a8c21d95764d891e90e9154d22c2fda5c891c59f0d890ffb577a49
  support: supports
  summary: The reviewed K-12 protein names gldA and b3945. Its RefSeq link associates
    NP_418380.4 with NC_000913.3. GeneID 948440 agrees with the MG1655 record. The
    reference has 367 residues. UniProt flags an erroneous initiation and an extended
    N terminus for AAC43051.1. This warning does not identify the termini of enzyme
    preparations from historical K-12 extracts.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: glda-zinc-annotation
  kind: authority
  reference: UniProtKB:P0A9S5
  locator: '#/comments/4'
  snapshot_sha256: faee284ee8a8c21d95764d891e90e9154d22c2fda5c891c59f0d890ffb577a49
  support: supports
  summary: The reviewed entry assigns one zinc ion per subunit and cites the glycerol
    structure study, PMID 30839292.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: glda-binary-site
  kind: primary_source
  reference: PMID:30839292
  locator: §3.3, paragraph following Fig. 2 and reference to Fig. 3.
  snapshot_sha256: f1b36c21b27fe2f40353361d7afcb91fde1454d7e5cc35fdb3b770edb1623ea6
  support: supports
  summary: The glycerol complex places Zn²⁺ between Asp171, His254 and His271. The
    metal contacts glycerol. NAD⁺ was absent from this 2.8 Å structure and was modeled
    from a different structure.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: glda-ternary-site
  kind: primary_source
  reference: PMID:38483875
  locator: pp. 2–3, Cloning, Purification and Crystallization. p. 5, Results on the
    ternary complex. / Table 1, p. 4, Ions and B-factor rows. Fig. 1A and Results,
    p. 5. Discussion, p. 14.
  snapshot_sha256: 15e90d40be449d94744d3db57b5fc51f766d8ea84ab0ad92bc97d8870849c462
  support: supports
  summary: Full-length MG1655 GldA (residues 1–367) was expressed with an N-terminal
    His tag. The authors supplied zinc and NAD⁺ before crystallization and exposed
    the crystal to glycerol. Two zinc ions were modeled for the two chains in the
    asymmetric unit. Chain A binds glycerol in a nonproductive pose at the active
    site. Chain B lacks glycerol and has less ordered NAD⁺ at an alternative position.
    Neither chain contains aminoacetone.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: glda-two-forms
  kind: primary_source
  reference: PMID:359547
  locator: Europe PMC resultList.result[0].abstractText, gel filtration through the
    concluding sentence. / Europe PMC resultList.result[0].abstractText, opening two
    sentences.
  snapshot_sha256: fdfd02aa7a108a6c96315b5551230a19d3cedf095b90112dec82f6921adf81ec
  support: supports
  summary: The K-12 preparation separated into active forms L and S with similar kinetic
    properties. Neither absolutely required added divalent ions. That observation
    alone does not establish the metal content of the purified protein. The K-12 enzyme
    oxidized several diols. For 1-amino-2-propanol oxidation the authors report D
    specificity and NAD⁺ specificity. This is substrate discrimination in the oxidation
    assay.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: reduction-inputs
  kind: database
  reference: RHEA:16519
  locator: rh:16519/rh:substrates → rh:16517_R/rh:contains1 → rh:Participant_16517_compound_1881/rh:compound
    → rh:Compound_1881/rh:chebi / rh:16519/rh:substrates → rh:16517_R/rh:contains1
    → rh:Participant_16517_compound_1650/rh:compound → rh:Compound_1650/rh:chebi /
    rh:16519/rh:substrates → rh:16517_R/rh:contains1 → rh:Participant_16517_compound_3249/rh:compound
    → rh:Compound_3249/rh:chebi
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The directed equation assigns CHEBI:58320 (ammonioacetone) to the substrate
    side with coefficient one. The directed equation assigns CHEBI:57945 (NADH(2-))
    to the substrate side with coefficient one. The directed equation assigns CHEBI:15378
    (hydron) to the substrate side with coefficient one.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: reduction-outputs
  kind: database
  reference: RHEA:16519
  locator: rh:16519/rh:products → rh:16517_L/rh:contains1 → rh:Participant_16517_compound_4256/rh:compound
    → rh:Compound_4256/rh:chebi / rh:16519/rh:products → rh:16517_L/rh:contains1 →
    rh:Participant_16517_compound_3484/rh:compound → rh:Compound_3484/rh:chebi
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The directed equation assigns CHEBI:42677 ((2R)-2-hydroxypropylammonium)
    to the product side with coefficient one. The directed equation assigns CHEBI:57540
    (NAD(1-)) to the product side with coefficient one.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: glda-reaction
  kind: authority
  reference: UniProtKB:P0A9S5
  locator: '#/comments/3/reaction / #/comments/11'
  snapshot_sha256: faee284ee8a8c21d95764d891e90e9154d22c2fda5c891c59f0d890ffb577a49
  support: supports
  summary: GldA maps to RHEA:16517, EC 1.1.1.75. The equation is written with the
    R alcohol and NAD⁺ on the left and aminoacetone, NADH and a proton on the right.
    It does not specify the prevailing direction in cells. UniProt assigns the historical
    D-1-amino-2-propanol oxidoreductase and glycerol dehydrogenase activities to GldA,
    citing the comparison in PMID 3920199.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: aminoacetone-coenzyme-limit
  kind: primary_source
  reference: PMID:5500026
  locator: p. 49, Micro-organisms and media. Table 6, p. 58. Discussion, p. 60, paragraphs
    on NADPH and K-12.
  snapshot_sha256: 2e92d5760d8309cf5b943643f367a8769d89f49c72f40391bb0cba6b3b29d24d
  support: supports
  summary: The main preparation was distinct from the three K-12 extracts in the comparison
    table. The authors did not resolve the alcohol configuration in the reduction
    study and raised possible contamination for NADPH activity. That result cannot
    assign NADPH-dependent aminoacetone reduction to K-12 GldA.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: amino-alcohol-table
  kind: primary_source
  reference: PMID:3920199
  locator: Table 1, assay 4 on p. 171. Table 5, p. 174, E. coli aminopropanol oxidoreductase
    columns, D and L rows.
  snapshot_sha256: 5f9f856ad37ccf81a656acfe64f29a1a0ba2c371473fa2f54511948b82733fd6
  support: supports
  summary: The purified K-12 enzyme gave measurable oxidation of the D isomer. Both
    L-isomer Vmax entries were zero. The table tests alcohol oxidation and does not
    measure stereochemical purity of the product of reduction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: glda-preparations
  kind: primary_source
  reference: PMID:3920199
  locator: p. 170, Bacterial strains. p. 171, Assays, Tables 1 and 2 and Table 2 footnote
    a.
  snapshot_sha256: 5f9f856ad37ccf81a656acfe64f29a1a0ba2c371473fa2f54511948b82733fd6
  support: supports
  summary: The amino alcohol enzyme came from K-12 W-1485. The comparison glycerol
    enzyme came from strain 424. The purification table followed NADH formation with
    racemic amino alcohol. That readout measures oxidation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: glda-biochemical-identity
  kind: primary_source
  reference: PMID:3920199
  locator: p. 172, left column above Fig. 1. Figs. 1–2 and text below Fig. 2. / p.
    173, Table 3 and text below it. Discussion across pp. 173–174.
  snapshot_sha256: 5f9f856ad37ccf81a656acfe64f29a1a0ba2c371473fa2f54511948b82733fd6
  support: supports
  summary: The final glycerol to aminopropanol activity ratio was 0.48 for both preparations.
    Active major and minor bands had matching mobilities, and denaturing gels gave
    a 38.5 kDa band for each. These are biochemical identity criteria. The two enzymes
    gave similar apparent Km values for the racemic alcohol, 33.7 and 33.3 mM. The
    glycerol values differed. The authors identify the activities with one enzyme
    but note a difference in heat stability.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: amino-alcohol-k12
  kind: primary_source
  reference: PMID:5500026
  locator: Spectrophotometric enzyme assays, pp. 50–51. Table 6 on p. 58, three K-12
    rows and the n.d. footnote.
  snapshot_sha256: 2e92d5760d8309cf5b943643f367a8769d89f49c72f40391bb0cba6b3b29d24d
  support: supports
  summary: With the D amino alcohol, K-12 NCIB 9481, 9482 and 9483 extracts gave NAD⁺
    reduction rates of 11.4, 8.5 and 7.7 nmol per mg protein per minute, respectively.
    The L isomer was untested in those rows. These measurements address the direction
    opposite to aminoacetone reduction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: aminoacetone-production
  kind: database
  reference: RHEA:25654
  locator: http://rdf.rhea-db.org/25654/rh:products -> http://rdf.rhea-db.org/25653_R
    -> http://rdf.rhea-db.org/Participant_25653_compound_1881 -> http://rdf.rhea-db.org/Compound_1881/rh:chebi
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The directed native Rhea reaction has CHEBI:58320 on its products side
    with coefficient 1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: aminoacetone-decarboxylation
  kind: database
  reference: MetaCyc:THREOSPON-RXN
  locator: /ptools-xml/Reaction/spontaneous, left/Compound and right/Compound
  snapshot_sha256: 6a09237a0e14d5bd0231b5b92279afa5755db316e5d9ba008fbaf4697ff17d3c
  support: supports
  summary: The spontaneous flag is true. The AMINO-OXOBUT and PROTON inputs yield
    AMINO-ACETONE and CARBON-DIOXIDE. This entry separates decarboxylation from the
    initiating oxidation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: aminoacetone-keto-fate
  kind: primary_source
  reference: PMID:8407827
  locator: PMC206760, p. 6505, introduction, p. 6506, In vitro studies (ii) and p.
    6507, Table 2
  snapshot_sha256: 8968cbba8b395432751522253e80bad11101f06ff07870d367a0025d11b57adf
  support: supports
  summary: The text assigns CO₂ and aminoacetone to spontaneous decarboxylation. In
    the coupled reverse assay, the acid endpoint also counts residual keto intermediate.
    At fixed lyase in the first two rows, more Tdh increased threonine formation and
    decreased the aminoacetone readout.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: tdh-nadh-balance
  kind: database
  reference: RHEA:13162
  locator: http://rdf.rhea-db.org/13162/rh:products -> http://rdf.rhea-db.org/13161_R
    -> http://rdf.rhea-db.org/Participant_13161_compound_1650 -> http://rdf.rhea-db.org/Compound_1650/rh:chebi
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The directed native Rhea reaction has CHEBI:57945 on its products side
    with coefficient 1.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: glda-size-exclusion
  kind: primary_source
  reference: PMID:30839292
  locator: §2.2, cloning and purification. §3.1, protein purification and Fig. 1 caption.
    §3.3, asymmetric unit.
  snapshot_sha256: f1b36c21b27fe2f40353361d7afcb91fde1454d7e5cc35fdb3b770edb1623ea6
  support: supports
  summary: The gene came from MG1655. The purified protein eluted at about 161 kDa
    in glycerol solution, interpreted as a tetramer. The crystal asymmetric unit had
    four chains. Neither observation specifies the assembly in an aminoacetone assay.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: glda-octamer-comparison
  kind: primary_source
  reference: PMID:38483875
  locator: pp. 6–7, Octameric oligomerization, Fig. 3 and comparison including 5ZXL.
    S1 Fig. caption on p. 15.
  snapshot_sha256: 15e90d40be449d94744d3db57b5fc51f766d8ea84ab0ad92bc97d8870849c462
  support: supports
  summary: The authors reconstruct an octamer by crystal symmetry and report about
    330 kDa by size exclusion. They include the prior structure 5ZXL in their octamer
    comparison. The assembly need not match the number of chains in the asymmetric
    unit.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: reduction-directions
  kind: database
  reference: https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv
  locator: Rhea 142 directions, master 16517, all four columns.
  snapshot_sha256: deae1911da372c70ee8fc97992809c7923e63b288a8702fc4396edcb2633fb04
  support: supports
  summary: The left-to-right identifier is 16518. The reverse identifier 16519 represents
    reduction. Entry 16520 is bidirectional.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: glda-form-l-comparison
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A6365902+AND+SRC%3AMED&format=json&resultType=core
  locator: Kelley and Dekker, 1984, PMID 6365902. Europe PMC resultList.result[0].abstractText,
    Form L mass and substrate comparisons.
  snapshot_sha256: ecf4bc9b4d420be9b10360c1d127620716c6e3c7a0e3788b16e3ce38c77924e6
  support: supports
  summary: The authors estimated 417 ± 20.7 kDa for Form L and 50.5 ± 2.77 kDa for
    a subunit. They inferred an octamer. The subunit estimate differs from the 38.5
    kDa gel band reported in 1985. The D alcohol was oxidized with NAD⁺. The comparison
    of NADH with NADPH used hydroxyacetone.
  accessed_at: '2026-12-20T06:47:42.800012Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Purified K-12 enzymes produced the D amino alcohol from aminoacetone and
    from L-threonine in vitro. The GldA assignment rests on the biochemical comparison
    and a reviewed protein record. The pathway still lacks evidence that K-12 TynA
    converts aminoacetone to methylglyoxal.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  evidence_ids:
  - native
  - reduction-scheme
  - reduction-pair
  - reduction-single
  - reduction-stereochemistry
  - sbd-redox-screen
  - sbd-amino-alcohol-growth
  - sbd-activity-ratio
  - glda-function-limit
  - glda-gene
  - glda-protein
  - glda-zinc-annotation
  - glda-binary-site
  - glda-ternary-site
  - glda-two-forms
  - reduction-inputs
  - reduction-outputs
  - glda-reaction
  - aminoacetone-coenzyme-limit
  - amino-alcohol-table
  - glda-preparations
  - glda-biochemical-identity
  - amino-alcohol-k12
  - aminoacetone-production
  - aminoacetone-decarboxylation
  - aminoacetone-keto-fate
  - tdh-nadh-balance
  - glda-size-exclusion
  - glda-octamer-comparison
  - reduction-directions
  - glda-form-l-comparison
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The graph distinguishes reduction, spontaneous decarboxylation and proposed
    aerobic oxidation. The reaction balances charge and elements. A single-enzyme
    experiment identifies the product, and the coupled experiment connects the substrate
    to threonine. The NADH handoff remains a prediction. The original growth paper
    describes a depletion screen and an oxidative assay of the amino alcohol. The
    reduction paper identifies a different product. The later comparison links the
    amino alcohol and glycerol activities. The structural studies address recombinant
    glycerol complexes. Their oligomer estimates refer to specific preparations.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  evidence_ids:
  - native
  - reduction-scheme
  - reduction-pair
  - reduction-single
  - reduction-stereochemistry
  - sbd-redox-screen
  - sbd-amino-alcohol-growth
  - sbd-activity-ratio
  - glda-function-limit
  - glda-gene
  - glda-protein
  - glda-zinc-annotation
  - glda-binary-site
  - glda-ternary-site
  - glda-two-forms
  - reduction-inputs
  - reduction-outputs
  - glda-reaction
  - aminoacetone-coenzyme-limit
  - amino-alcohol-table
  - glda-preparations
  - glda-biochemical-identity
  - amino-alcohol-k12
  - aminoacetone-production
  - aminoacetone-decarboxylation
  - aminoacetone-keto-fate
  - tdh-nadh-balance
  - glda-size-exclusion
  - glda-octamer-comparison
  - reduction-directions
  - glda-form-l-comparison
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Retain the major terminal-step finding. The reduction branch does not identify
    a K-12 catalyst for oxidative deamination or explain passage of aminoacetone to
    the periplasm. The measured activity ratio leaves the allocation of substrate
    between branches unresolved.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  evidence_ids:
  - native
  - reduction-scheme
  - reduction-pair
  - reduction-single
  - reduction-stereochemistry
  - sbd-redox-screen
  - sbd-amino-alcohol-growth
  - sbd-activity-ratio
  - glda-function-limit
  - glda-gene
  - glda-protein
  - glda-zinc-annotation
  - glda-binary-site
  - glda-ternary-site
  - glda-two-forms
  - reduction-inputs
  - reduction-outputs
  - glda-reaction
  - aminoacetone-coenzyme-limit
  - amino-alcohol-table
  - glda-preparations
  - glda-biochemical-identity
  - amino-alcohol-k12
  - aminoacetone-production
  - aminoacetone-decarboxylation
  - aminoacetone-keto-fate
  - tdh-nadh-balance
  - glda-size-exclusion
  - glda-octamer-comparison
  - reduction-directions
  - glda-form-l-comparison
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  evidence_ids:
  - projection
findings:
- finding_id: terminal-pathway-evidence
  issue_key: threonine-degradation-iii-terminal-evidence-20261213
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The source-defined terminal step remains experimentally unverified in E.
    coli
  description: The K-12 reduction gives an amino alcohol that retains nitrogen. The
    proposed terminal oxidation would yield methylglyoxal. W-1485 and its derivative
    SBD-76 showed no measurable aminoacetone depletion in the reported crude-extract
    screen. Delivery to the periplasm and aminoacetone turnover by TynA remain unverified.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  field_paths:
  - mechanistic_edges[thr-iii-026]
  - mechanistic_edges[thr-iii-028]
  - description
  - mechanistic_edges[id=thr-iii-010]
  - mechanistic_edges[id=thr-iii-013]
  - mechanistic_edges[id=thr-iii-014]
  - mechanistic_edges[id=thr-iii-040]
  - mechanistic_edges[id=thr-iii-043]
  - mechanistic_edges[id=thr-iii-046]
  - mechanistic_edges[id=aminoacetone-to-proposed-oxidation]
  - mechanistic_edges[id=thr-iii-004]
  - mechanistic_edges[id=thr-iii-008]
  - mechanistic_edges[id=aminoacetone-reduction-substrate]
  - mechanistic_edges[id=aminoacetone-reduction-product]
  - mechanistic_edges[id=glda-reduces-aminoacetone]
  - mechanistic_edges[id=aminoacetone-to-glda]
  - mechanistic_edges[id=tdh-reducing-equivalents]
  evidence_ids:
  - native
  - sbd-p273
  - sbd-p276
  - sbd-p277
  - sbd-p278
  - sbd-correction
  - sbd-enz
  - sbd-pw
  - tdcc-cell-energetics
  - sstt-transport-energetics
  - sstt-growth-expression
  - tyna-metal-substitution
  - tyna-peripheral-metal-controls
  - predecessor
  - source-bindings
  - tdh-k10
  - tdh-k10-images
  - tdh-lyase
  - tdh-lyase-images
  - tdh-keto-lifetime
  - amine-isolate
  - amine-isolate-images
  - amine-analogy
  - amine-fractions
  - amine-precursor
  - amine-native-structure
  - amine-adduct
  - amine-boundary
  - tdcc-controls
  - liv-uptake-figure
  - reduction-pair
  - reduction-single
  - reduction-stereochemistry
  - sbd-redox-screen
  - sbd-activity-ratio
  - sbd-amino-alcohol-growth
  - glda-function-limit
  - glda-preparations
  - glda-biochemical-identity
  - aminoacetone-coenzyme-limit
  - reduction-directions
  normalization_reason: The experimental pool and direct edit resolve the inaccurate
    affirmative catalyst representation. Source-defined reaction chemistry remains
    traceable, while native terminal oxidation and substrate delivery still require
    direct evidence.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-threonine-degradation-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T094359Z-threonine-degradation-iii-bacteria-causal-graph
    finding_id: terminal-pathway-evidence
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-threonine-sbd76-aminoacetone
    finding_id: terminal-pathway-evidence
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-threonine-k12-amine-oxidase-metals
    finding_id: terminal-pathway-evidence
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T104733Z-k12-threonine-keto-intermediate-and-uptake
    finding_id: terminal-pathway-evidence
  disposition_reason: The two K-12 enzyme fractions support an alternative reaction
    sequence in vitro. The SBD-76 activity ratio compares different assays and cannot
    establish the fraction entering either branch. The methylglyoxal observation from
    another isolate does not resolve the K-12 catalyst.
actions:
- action_id: resolve-terminal-step
  description: Check strain-specific evidence for oxidative deamination of aminoacetone
    to methylglyoxal by a defined K-12 catalyst and for delivery to the relevant compartment.
    Distinguish those readouts from the purified reduction, the crude-extract screen
    and the whole-cell growth tests.
  finding_ids:
  - terminal-pathway-evidence
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-threonine-degradation-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact organism, enzyme identity, substrate/product measurement and preparation.
  - Distinguish named enzyme activity from washed-cell oxygen consumption in another
    organism.
  - Resolve or explicitly retain the compartment-transfer gap.
  - Repeat native curation, required gates and scientific review after any supported
    change.
limitations:
- The aminoacetone measurements do not resolve protonation state, a transporter or
  the periplasmic pool. The charged chemical term comes from the formal Rhea equations.
- The negative growth and colorimetric extract results are limited to the tested material
  and conditions. They do not measure purified TynA activity.
- The complete E. coli route to methylglyoxal is source-defined and still lacks direct
  terminal enzymology.
- The TdcC assays leave the proton-to-substrate ratio unresolved. The purified SstT
  experiment measured serine uptake and threonine competition. The growth-medium experiment
  does not identify the effector underlying the sstT expression response.
- Figure 5 compares supplemented purified enzyme. Its zinc inhibition does not establish
  a peripheral zinc site, and its manganese rescue does not establish native manganese
  stoichiometry. The assay did not use aminoacetone.
- Acid workup can measure residual keto intermediate as aminoacetone. Neither coupled
  synthesis nor substrate uptake specifies the fraction of cellular threonine entering
  the proposed terminal reaction.
- The lifetime, thiol, metal exchange, cadmium stimulation and Cys38 variant studies
  are used at indexed abstract scope. A preparation that retained basal activity and
  a reconstituted apoenzyme cannot establish the same metal occupancy.
- Both periplasmic binding genes were present in the LIV kinetic test. The direct
  uptake measurements do not specify threonine-dependent ATP turnover, identify a
  unique binding protein or demonstrate delivery to Tdh.
- The 1973 evidence comes from indexed article text, including equations, the figure
  caption and Table I. The original chromatograms were unavailable. Rotation supports
  the D assignment without establishing enantiopurity. The coupled experiment did
  not trace the origin of individual NADH molecules.
- The 1978 and 1984 reports were checked at abstract scope. The Form L subunit estimate
  differs from the band in the 1985 comparison. The preparation used for the original
  reduction lacks a verified sequence or oligomeric assignment. The zinc sites in
  glycerol complexes do not establish occupancy in that preparation.
- The 1984 NADPH comparison used hydroxyacetone. It cannot establish NADPH-dependent
  aminoacetone reduction in K-12. The 1970 comparison measured NAD-dependent oxidation
  of the D alcohol in three K-12 extracts. Its L entries were untested.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261219T104733Z-k12-threonine-keto-intermediate-and-uptake
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The K-12 experiments identify aminoacetone reduction and formation of the D amino
  alcohol. The proposed route to methylglyoxal would require oxidative deamination
  and access to the relevant compartment. Neither was measured in the reduction studies.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
