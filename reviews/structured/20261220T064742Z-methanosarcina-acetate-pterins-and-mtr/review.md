# Scientific successor review of methanogenesis from acetate

- Review: 20261220T064742Z-methanosarcina-acetate-pterins-and-mtr
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T06:47:38.145371Z
- Finished UTC: 2026-12-20T06:47:42.800012Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The acetate graph distinguishes formation of methylated tetrahydrosarcinapterin by the M. barkeri acetyl-CoA decarbonylase/synthase complex from its proposed use by Mtr. The Fusaro membrane assay supplied methylated tetrahydromethanopterin. The specific enzyme assignment and reaction location for the glutamate-containing donor remain predictions.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d43be58d4df23bb77e2734c4fa28136b65197f7e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:METH-ACETATE-PWY | data/pathways/methanogenesis-from-acetate.yaml | maintained | methanogenesis from acetate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:METH-ACETATE-PWY | 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55) |
| git diff --check | passed | True | MetaCyc:METH-ACETATE-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:METH-ACETATE-PWY.

The acetate graph distinguishes formation of methylated tetrahydrosarcinapterin by the M. barkeri acetyl-CoA decarbonylase/synthase complex from its proposed use by Mtr. The Fusaro membrane assay supplied methylated tetrahydromethanopterin. The specific enzyme assignment and reaction location for the glutamate-containing donor remain predictions.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:METH-ACETATE-PWY.

The intact complex produced methyl-H₄SPT. The separated cobamide fraction supports reversible transfer between the pterin and the protein. Reversing the published synthesis equations gives the cleavage direction in the record. CO and both corrinoid states cancel. The formal reaction with coenzyme M conserves the atoms and the net charge of −5. In Fusaro the fractionation supports membrane association. The operon deletion and growth rescue support a role in acetate metabolism. Four MetaCyc unification links agree with the ChEBI formulas, charges and full standard InChIs. The short structure strings alone cannot distinguish the two pterins. In strain MS the hydrolysis products and chromatography distinguished sarcinapterin from methanopterin despite their identical UV–visible spectra. The Fusaro study measured free thiol indirectly. Its figure gives a pathway model. The complemented strain recovered growth, but the study did not report a corresponding assay of donor identity.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: MetaCyc:METH-ACETATE-PWY.

Keep the methyl donor and native γδ cofactor findings open. The membrane fraction, genetic comparison and named activity provide complementary evidence for Mtr with different limits. The proteolyzed M. barkeri fraction does not settle occupancy on either M. thermophila chain. The resolved distinction between the two β lineages remains supported.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:METH-ACETATE-PWY.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### sarcinapterin-mtr: Confirm turnover of chemically identified methyl-H4SPT by a matched Methanosarcina Mtr preparation

major / open / confirmed; issue key: methanogenesis-from-acetate-20261212-sarcinapterin-mtr.

The M. barkeri complex produced methyl-H₄SPT upstream. Strain MS contains the glutamate-bearing pterin. The direct Fusaro membrane assay used methyl-H₄MPT prepared from a different organism’s precursor. The operon experiment measured thiol depletion and restored growth on acetate. Its pathway diagram and the named MetaCyc activity specify methyl-H₄SPT, but neither measurement establishes methyl-CoM production from that identified donor. The TM-1 assay used a corrinoid analog upstream of Mtr.

### cdh-cofactor-assignment: Locate the native corrinoid and iron–sulfur centers within the M. thermophila γδ pair

major / open / confirmed; issue key: methanogenesis-from-acetate-20261212-cdh-cofactor-assignment.

The native γδ pair contained factor III and a low-potential Fe–S center. The cysteine motif and the separately reconstituted proteins favor γ for the cluster. Base-off binding also favors γ for factor III. The individual δ entry conflicts with that placement. Both preparations bound substoichiometric hydroxocobalamin and neither structure includes γδ. Individual native occupancy is unresolved.

### beta-construct-equivalence: Distinguish the AF173830 experimental beta from pathway-linked P72021

minor / resolved / confirmed; issue key: methanogenesis-from-acetate-20261212-beta-construct-equivalence.

The experimental construction and the native structural beta trace to the AF173830 lineage. The 469-residue U66032/P72021 source pointer is a different protein. The historical and current AF173830 translations differ at one site in the assayed segment. Surrogate-donor synthesis, partial acetyl transfer, intact-complex exchange and physiological forward cleavage are independently scoped. The deposited metal contacts are on Q9V2Z4. The EPR paper cited by P72021 concerns γδ and cannot verify the isolated β site.

Disposition: The 2003 construction paper identifies the AF173830 parent, and the 2005 preparation and native TM-1 structures independently support that lineage. U66032/P72021 differs across the sequence. The mechanistic edges now restrict functional observations to the assayed preparations and preserve the within-lineage version ambiguity.

## Recommended Actions And Acceptance Checks

### resolve-sarcinapterin-mtr

Look for a Methanosarcina study that identifies the methylated pterin chemically and measures methyl-CoM formation with the same Mtr preparation. Distinguish H₄SPT from H₄MPT, link strain and fraction to the measurement, and keep the genetic and fractionation results separate.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

### resolve-cdh-cofactor-assignment

Seek a native M. thermophila preparation that distinguishes factor III and Fe–S occupancy on γ and δ with chain-specific evidence. Keep the low-occupancy hydroxocobalamin experiments separate from the native measurements.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

### resolve-beta-construct-equivalence

Retain the resolved distinction between P72021 and the AF173830-derived experimental β protein, including the uncertainty at residue 283.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/methanogenesis-from-acetate.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 110 top-level edges and 149 references. The intact complex produced methyl-H₄SPT. The separated cobamide fraction supports reversible transfer between the pterin and the protein. Reversing the published synthesis equations gives the cleavage direction in the record. CO and both corrinoid states cancel. The formal reaction with coenzyme M conserves the atoms and the net charge of −5. In Fusaro the fractionation supports membrane association. The operon deletion and growth rescue support a role in acetate metabolism. |
| predecessor | reviews/structured/20261219T073148Z-thermophila-acds-metal-and-carrier-evidence/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the methyl donor and native γδ cofactor findings open. The membrane fraction, genetic comparison and named activity provide complementary evidence for Mtr with different limits. The proteolyzed M. barkeri fraction does not settle occupancy on either M. thermophila chain. The resolved distinction between the two β lineages remains supported. |
| projection | Final generated record page and KGX export for MetaCyc:METH-ACETATE-PWY; .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The SSSOM export preserves the previous mappings and adds 4 ChEBI chemical mappings for this pathway. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The intact complex produced methyl-H₄SPT. The separated cobamide fraction supports reversible transfer between the pterin and the protein. Reversing the published synthesis equations gives the cleavage direction in the record. CO and both corrinoid states cancel. The formal reaction with coenzyme M conserves the atoms and the net charge of −5. In Fusaro the fractionation supports membrane association. The operon deletion and growth rescue support a role in acetate metabolism. |
| acetate-carbon | PMID:41568973; Figure 1A–B captions and Results for Figure 2 and Table 1, WWM60 and comparison strains. | supports | The Methanosarcina model uses Ack and Pta sequentially. Joint loss left about 7% of the WWM60 lysate signal and abolished growth on acetate. Restoring the pair rescued both. Acs and pyrophosphatase increased lysate activity without restoring growth. The model allows different pterin carriers. |
| extract-activities | PMID:2824458; Thesis Section IV, printed pp. 50, 57, 59 and 61, extract columns of Table 1. | supports | M. thermophila extracts had higher activities of both enzymes after growth on acetate than after growth on methanol. The assays followed ADP production and acetyl-CoA thioester formation separately. |
| ack-kinetics | PMID:15774882; M. thermophila enzyme preparations and assays, wild-type rows in Tables 2–4. | supports | Wild-type recombinant acetate kinase used acetate and ATP to form acetyl phosphate. The reverse assay measured ATP formation. Propionate was tested separately. Variant behavior is outside the asserted wild-type activities. |
| pta-directions | PMID:16428419; Pta preparation, dynamic light scattering and initial velocities, captions of Figures 1 and 2. | supports | The heterologous Pta preparation formed acetyl-CoA with acetyl phosphate and CoA. The reverse reaction consumed acetyl-CoA. A mass of 71 ± 3 kDa supported a dimer in solution. |
| pta-assembly | PMID:16428418; Results on size exclusion and sedimentation equilibrium, Tables 5 and 6, wild-type rows. | supports | The wild-type solution masses of 70.7 and 69.5 kDa support a dimer. The kinetic and binding measurements are distinct. A MetaCyc polypeptide identifier does not establish activity of a free monomer. |
| activation-identities | PMID:8226623; Printed pp. 6823–6828, Figures 1, 2 and 4, Table 1, hydropathy and chemical inhibition. | supports | The TM-1 study linked pta and ack to purified proteins by comparing their N termini and left peripheral membrane association unresolved. Phenylglyoxal and diethylpyrocarbonate inhibited acetate kinase. These chemical probes do not establish physiological regulation or identify a specific residue. |
| tm1-protein-detection | PMID:2307649; Printed pp. 1272–1274, 2-D electrophoresis results, Figure 1, and proposed pathway in Figure 3. | supports | Protein spots assigned to Ack, Pta and the five complex subunits were detected in acetate-grown TM-1. Figure 3 routes acetyl-CoA from Ack and Pta to the CODH complex. The gel itself measures protein detection. |
| carrier-cycle | PMID:20202935; Scheme 1, β and γδ components, methyl-Co(III) and Co(I) states and tetrahydrosarcinapterin. | supports | The ACDS scheme links acetyl-CoA cleavage to methyl transfer via the methylated γδ carrier and shows regeneration of Co(I). It does not assign the native cofactor to a single chain. |
| cdh-abc-identities | PMID:8955306; Genetic organization, p. 6850 and Figure 2 caption, retained lines 149–154 and 184–190. | supports | N-terminal data identify the α, ε and β gene products of cdhA, cdhB and cdhC. Gene assignment does not establish equivalence to another construct. |
| cdh-de-identities | PMID:8550451; Figure 2 caption and Results, pp. 342–343, retained lines 203–218 and 224. | supports | The U30484 region and subunit N termini link cdhD to δ and cdhE to γ. These measurements identify proteins without determining their native cofactor occupancy. |
| pathway-orientation | MetaCyc:METH-ACETATE-PWY; MetaCyc 27.0 Pathway, reaction layouts 2–6, reaction ordering and About This Pathway. | supports | In the selected direction, Ack produces acetyl phosphate, Pta produces acetyl-CoA and cleavage supplies the methylated carrier. The narrative proposes methyl donation from tetrahydrosarcinapterin to CoM. Six reversible reactions are retained. |
| issuer-g-357 | https://pathway.yeastgenome.org/gene?orgid=META&amp;id=G-357; MetaCyc gene page, native object identifier, title, organism and accession. | supports | The issuer identifies G-357 as pta in M. thermophila. The paired MetaCyc 27.0 XML objects link the gene to MetaCyc:PTAMSARC-MONOMER and back. |
| issuer-g-383 | https://pathway.yeastgenome.org/gene?orgid=META&amp;id=G-383; MetaCyc gene page, native object identifier, title, organism and accession. | supports | The issuer identifies G-383 as ack in M. thermophila. The paired MetaCyc 27.0 XML objects link the gene to MetaCyc:ACKMSARC-MONOMER and back. |
| issuer-g-358 | https://pathway.yeastgenome.org/gene?orgid=META&amp;id=G-358; MetaCyc gene page, native object identifier, title, organism and accession. | supports | The issuer identifies G-358 as cdhC1 in M. thermophila. The paired MetaCyc 27.0 XML objects link the gene to MetaCyc:CDHCMSARC-MONOMER and back. |
| issuer-g-359 | https://pathway.yeastgenome.org/gene?orgid=META&amp;id=G-359; MetaCyc gene page, native object identifier, title, organism and accession. | supports | The issuer identifies G-359 as cdhE1 in M. thermophila. The paired MetaCyc 27.0 XML objects link the gene to MetaCyc:CDHEMSARC-MONOMER and back. |
| issuer-g-360 | https://pathway.yeastgenome.org/gene?orgid=META&amp;id=G-360; MetaCyc gene page, native object identifier, title, organism and accession. | supports | The issuer identifies G-360 as cdhD1 in M. thermophila. The paired MetaCyc 27.0 XML objects link the gene to MetaCyc:CDHDMSARC-MONOMER and back. |
| issuer-g-361 | https://pathway.yeastgenome.org/gene?orgid=META&amp;id=G-361; MetaCyc gene page, native object identifier, title, organism and accession. | supports | The issuer identifies G-361 as cdhB1 in M. thermophila. The paired MetaCyc 27.0 XML objects link the gene to MetaCyc:CDHBMSARC-MONOMER and back. |
| issuer-g-362 | https://pathway.yeastgenome.org/gene?orgid=META&amp;id=G-362; MetaCyc gene page, native object identifier, title, organism and accession. | supports | The issuer identifies G-362 as cdhA1 in M. thermophila. The paired MetaCyc 27.0 XML objects link the gene to MetaCyc:CDHAMSARC-MONOMER and back. |
| fusaro-operon | PMID:16024727 https://www.pnas.org/doi/pdf/10.1073/pnas.0502623102; Original PNAS p. 10666, Preparation of Cell Extracts, Methyltransferase Assays, results and Table 1. Hash identifies derived page text. | supports | Original publisher-PDF page 10666 with retained derived rendering. Fusaro DSM 804 wild-type and mtrECDBAFGH deletion crude extracts harvested from methanol plus acetate. Formaldehyde, H2, CoM and BES were supplied. Loss of free CoM thiol by the DTNB assay gave 27.7 ± 0.1 vs 0.4 ± 0.2 nmol/min/mg extract. Methanol-CoM activity persisted in the mutant. The methyl-pterin was inferred. Table 1 separately reports acetate-grown doubling time 60.1 ± 7.9 h wild type, no growth for the deletion in six months and 67.1 ± 9.8 h in the chromosomally complemented strain. Enzymatic complementation was not measured. |
| fusaro-membrane | PMID:1444718 https://link.springer.com/content/pdf/10.1007/BF00290817.pdf; Original Springer pp. 209–211, growth and reagents, direct assay, Fig. 1 and localization in acetate-grown cells. | supports | Publisher PDF pp. 209–211 and Fig. 1. Fusaro DSM 804. The [14C]methyl-H4MPT donor was made using H4MPT isolated from M. thermoautotrophicum and methanol-grown Fusaro extract. Added CoM accepted the methyl group. Radiochemical product separation by Dowex and the donor decrease report direct transfer. Acetate-grown Fusaro dense membrane fraction, 608 mU/mg versus 43 mU/mg before fractionation. Multiple polypeptides remained, with nearly complete activity recovery. Fig. 1 and localization results were distinguished from methanol-grown fractionation Table 1. The study included other organisms and preparations. |
| strain-ms-pterin | DOI:10.1007/BF00416607 https://link.springer.com/article/10.1007/BF00416607; Original Springer pp. 459–463, introduction distinguishing H4MPT/H4SPT, source of coenzymes and extract strain on p. 460, Figs. 2–4 and opening Discussion. | context_only | M. barkeri strain MS, DSM 800, acetate-grown native extracts freed of small molecules by Sephadex G-25. The supplied H4MPT was isolated from M. thermoautotrophicum Marburg DSM 2133. Acetyl-CoA supported methyl-H4MPT accumulation when CoM was omitted. Fig. 4 HPLC identifies methylation of that added cofactor. The authors explicitly distinguish H4SPT in the introduction. This is an independent system-level pterin-intermediate experiment, not an isolated H4SPT-Mtr assay. |
| mazei-transport-comparator | PMID:8774736 https://doi.org/10.1111/j.1432-1033.1996.0857u.x; Original Wiley pp. 857–859 and 861–862, reagent preparation and Fig. 3A/B. | context_only | Original Wiley PDF, pp. 857–859 and 861–862, Fig. 3. The enzyme was purified from acetate-grown M. mazei Gö1 DSM 3647 and reconstituted in its ether lipids. The cofactor prepared as H4MPT came from barkeri Fusaro DSM 804. The methods use formaldehyde followed by reduction in a mazei extract; the specific glutamyl state of the assay lot was not analytically established. The authors measured 1.70 ± 0.25 Na per methyl transferred at 21 °C and 0.7–0.8 at 37 °C. This is a cross-species comparator; its transport stoichiometry is not a Fusaro or thermophila measurement. |
| barkeri-metacyc-activity | MetaCyc:ENZRXN-362 https://biocyc.org/META/NEW-IMAGE?type=ENZRXN&amp;object=ENZRXN-362; Original PGDB activity enzyme, reaction, direction and comment nodes. | supports | The native association links CPLX-322 to the reversible ENZRXN-362 and MTRMBARK-RXN, with incomplete experimental characterization. |
| barkeri-interconversion | PMID:8626532; Printed pp. 8353–8357, Methods, reaction 3, Figures 4–7. | supports | The proteolyzed M. barkeri fraction with intact gamma and delta fragments exchanged methyl between its cobamide and H4SPt. Pterin HPLC and cobamide spectra provided separate measurements. The acetyltransferase assay and loss of whole-complex synthesis had distinct endpoints. |
| tm1-experimental-lineage | PMID:12464601; pp. 6102–6104, Scheme 2, cloning and purification; Figure 6. | supports | The source operon is AF173830. The authors verified their expression constructs by sequencing. The full-length and shortened proteins contain 472 and 397 residues respectively. Their 2010 study explicitly traces its shortened beta to this paper. |
| ocm12-operon-and-peptides | PMID:16044263; Table 1 and Figures 1–5, pp. 34–38, including the OCM 12 stock comparison. | supports | The studied TM-1 stock yielded one detected ACDS operon. The investigators identified CdhC among the acetate-grown and methanol-grown ACDS peptides and reported 88.8% identity between the two published CdhC proteins. |
| tm1-ordered-codh-acs | PMID:39361653; Primary article Methods and Figures 1–7; SI Figures S14, S17, S20 and Table S1; original deposited compositions. | supports | Native acetate-grown TM-1 material contained high-mass ACDS. The reconstructions contain alpha/epsilon with zero, one or two beta chains. They show metal-center geometry and support a calculated cavity. The preparation’s activity does not identify transit through the cavity or isolated P72021 turnover. |
| current-structural-beta | UniProtKB:Q9V2Z4; UniProtKB ACDB2_METTE entry 94, sequence version 3, EMBL and PDB cross-references. | supports | This 472-residue AF173830-linked beta sequence matches the deposited TM-1 polymer in 9C0S/E and 9C0T/E,F. Current P72021 has 469 residues and a different sequence. |
| published-era-cdhc | NCBIProtein:AAD51814.2; ENA AF173830.3, cdhC CDS, AAD51814.2 translation. | supports | The published-era translation contains Asp283 and Gly412. Comparing the entire historical and current amino-acid sequences identifies a single difference within the first 397 residues. |
| revised-cdhc | NCBIProtein:AAD51814.3; GenPept AAD51814.3, DBSOURCE AF173830.4 and ORIGIN, independently checked against the nucleotide CDS. | supports | The revised sequence contains Val283 and Glu412. Current sequence records and the earlier genomic version agree on the distinct AF173830 lineage; the genomic comparison cannot establish which residue was in the historical experimental plasmid. |
| acetivorans-preprint-template | DOI:10.64898/2026.07.07.736967; 8 July 2026 bioRxiv v1, Figures 2C and 4, model construction on p. 13. Whole complex EMD-58600, CODH coordinates 31OX and template 2YCL. | context_only | CdhC–CdhD crosslinks in M. acetivorans support physical association. The deposited CODH coordinates lack CdhD, CdhE and cobalt. The corrinoid and iron–sulfur sites in the CdhE model were placed by superposition of a bacterial template. Its assay used added methylcobinamide. |
| state-or-assignment-observation | PMID:3023296; Printed p. 1055, Results, metal analysis of the complete acetate-grown complex; relative mass of 297,000 and Bradford protein determination. | supports | Whole-enzyme elemental analysis gave 6.1 Zn atoms per minimum relative mass of 297,000. It did not locate Zn on either α or ε. |
| explicit-source-predictions | MetaCyc:ENZRXN-541; MetaCyc ENZRXN-541 comment, enzyme and reaction fields. | supports | The enzyme assigned to this thermophila activity is explicitly presumed by the issuer. Activity and chemical-reaction projections retain that point. |
| native-ack-controls | PMID:2844814; Aceti and Ferry, pp. 15444–15448, Tables I–III, Figures 1, 4 and 5. | supports | Purified TM-1 Ack used acetate and ATP. Hydroxamate measured acetyl phosphate whereas the linked assay followed ADP. Alternative nucleotide and carboxylate series have separate controls. Protein detection, metal substitution and reverse activity measure different properties. |
| native-pta-activity | PMID:2808380; Indexed abstract, directional activities, solution requirements, mass and localization. | supports | The purified preparation favored acetyl-CoA formation. Potassium and ammonium were alternatives. The preparation was reported as monomeric and nonintegral. This permits peripheral association but does not establish membrane residence. |
| opfikon-extracts | PMID:2571608; Retained text, printed p. 5430 and Table 1 on p. 5432, L55–56 and L195–208. | supports | The Opfikon extract contained acetyl-CoA synthetase. Neither Ack nor Pta was detected in the extract assay. The result limits extension of the Methanosarcina activation sequence to Methanothrix. |
| whole-enzyme-cyanide | PMID:3023296; Printed p. 1053, L19–20 and Results through L349 in the retained publisher text. | supports | The abstract interprets potassium cyanide inhibition in terms of CO binding. The material was the full preparation. The archived Results cut off at the start of the inhibition section. |
| cyanide-comparison | PMID:2123865; Printed p. 7148, L321–328 on the CO oxidation and synthesis comparison, Figure 4A–B. | supports | The two activities of the whole preparation differed about fiftyfold in cyanide sensitivity. This does not measure neutral HCN inhibition on separated α₂ε₂. |
| resolved-fractions | PMID:11607176; PMC51428 printed pp. 3272–3276, Figures 1–4 and Tables 1–2 in the five page scans. | supports | The 89/19 kDa fraction oxidized CO with ferredoxin and reduced the 60/58 kDa corrinoid pair. The pair contained factor III and iron–sulfur. The fractions lacked the 71 kDa chain. Their failure to restore exchange or synthesis has several possible explanations. |
| fraction-zinc | PMID:11607176; Printed p. 3274, Table 1, Zn column and αε versus αβγδε units. | supports | Zinc was present in the separated αε preparation as well as in the parent. Neither the different denominators nor the measurements themselves assign zinc a catalytic role. |
| component-epr | PMID:8380157; Printed pp. 325–329, Figures 1–4 and Discussion. | supports | EPR and spectroelectrochemistry resolve a base-off corrinoid and a low-potential Fe–S center in γδ. The spin count supports one center per pair. The study did not assign a nickel site to purified β. |
| metal-center-kinetics | PMID:8144565; Indexed abstract, rates, distinction between centers B and C, NiFeC adduct. | supports | The authors distinguished the slow CO adduct signal from the CO oxidation site. The Fe–S and nickel results apply to a different component from the γδ EPR experiment. |
| barkeri-net-products | PMID:1939246; Indexed abstract, omission controls, HPLC, spectra, free CoA and carbonyl fate. | supports | With intact M. barkeri enzyme, acetyl-CoA and tetrahydrosarcinapterin, the product coeluted with authentic methylated pterin. The reaction yielded CoA and oxidized the carbonyl to CO₂. The authors did not assay terminal transfer to CoM in this comparison. |
| cdh-sequence-regions | PMID:8550451; Printed pp. 341–343, L155–157, L204–219 and L244–267 of the first extract. | supports | The U30484 region encodes δ and γ. The four-cysteine spacing favors γ as the Fe–S carrier. The authors treated the ligands as a proposal. The second extract below covers the experimental comparison in the same paper. |
| separate-cdh-proteins | DOI:10.1128/jb.178.2.340-346.1996; Further extract from PMID 8550451, pp. 344–345, L300–333 and L344–368, text for Figures 7 and 8. | supports | Only reconstituted γ showed the Fe–S signature. Its cobalamin spectrum favored base-off binding. The amount bound to each chain was low and the added ligand differed from factor III. δ binding could be nonspecific. The authors withheld a firm assignment. |
| cdh-abc-transcript | PMID:8955306; Printed p. 6850, operon article at L149–165, and Figure 2 caption at L184–190 in the archived search response. | supports | Measured N termini identify CdhA, CdhB and CdhC. Four probes gave an 8.7 kb RNA species. The co-occurring search result for a separate synthesis experiment is excluded from this interpretation. |
| tm1-9c0s-contacts | DOI:10.2210/pdb9c0s/pdb; PDBx/mmCIF polymer sequences, _struct_ref, _struct_conn metal contacts, _atom_site elements and _chem_comp. Author chains A–D and E. | supports | The α and ε chains match AF173830.4. β on E matches Q9V2Z4. The models place an XCC nickel contact at α Cys584 and assign SF4 and two nickel ions to each modeled β chain. No Zn atom or γδ polymer is modeled. |
| tm1-9c0t-contacts | DOI:10.2210/pdb9c0t/pdb; PDBx/mmCIF polymer sequences, _struct_ref, _struct_conn metal contacts, _atom_site elements and _chem_comp. Author chains A–D and E and F. | supports | The α and ε chains match AF173830.4. β on E and F matches Q9V2Z4. The models place an XCC nickel contact at α Cys584 and assign SF4 and two nickel ions to each modeled β chain. No Zn atom or γδ polymer is modeled. |
| af173830-cdha | NCBIProtein:AAG53710.2; AF173830.4 operon, translated CDS cdhA, protein_id AAG53710.2. | supports | The α translation and Q08368 share 568/806 identical residues per global alignment columns. The four translation references use one GenBank file. Differences preclude substituting the full sequence. |
| af173830-cdhb | NCBIProtein:AAG53711.1; AF173830.4 operon, translated CDS cdhB, protein_id AAG53711.1. | supports | The ε translation and P72020 share 137/170 identical residues per global alignment columns. The four translation references use one GenBank file. Differences preclude substituting the full sequence. |
| af173830-cdhd | NCBIProtein:AAG53713.1; AF173830.4 operon, translated CDS cdhD, protein_id AAG53713.1. | supports | The δ translation and Q50538 share 399/438 identical residues per global alignment columns. The four translation references use one GenBank file. Differences preclude substituting the full sequence. |
| af173830-cdhe | NCBIProtein:AAG53714.1; AF173830.4 operon, translated CDS cdhE, protein_id AAG53714.1. | supports | The γ translation and Q50539 share 402/468 identical residues per global alignment columns. The four translation references use one GenBank file. Differences preclude substituting the full sequence. |
| pathway-q08368 | UniProtKB:Q08368; Taxon, primary accession, EMBL cross-references, sequence and applicable binding features and cofactor citations. | supports | The inferred α nickel site at Cys587 aligns with the Cys584 contact in Q9C4Z4. |
| pathway-p72020 | UniProtKB:P72020; Taxon, primary accession, EMBL cross-references, sequence and applicable binding features and cofactor citations. | supports | This ε protein and Q9C4Z3 both have 170 residues and differ at 33 positions. |
| pathway-p72021 | UniProtKB:P72021; Taxon, primary accession, EMBL cross-references, sequence and applicable binding features and cofactor citations. | supports | The β cofactor annotation cites the γδ study as experimental support. Four predicted cysteines are conserved in Q9V2Z4. The β sequences still differ at 47 aligned residues and three gap positions. |
| pathway-q50538 | UniProtKB:Q50538; Taxon, primary accession, EMBL cross-references, sequence and applicable binding features and cofactor citations. | supports | The 436-residue U30484 δ sequence differs from the 437-residue AF173830.4 product. |
| pathway-q50539 | UniProtKB:Q50539; Taxon, primary accession, EMBL cross-references, sequence and applicable binding features and cofactor citations. | supports | The four cysteines at 18, 21, 26 and 43 are conserved in the AF173830.4 γ translation. HAMAP assigns both cofactors by rule. |
| delta-annotation | MetaCyc:CDHDMSARC-MONOMER; MetaCyc protein frame CDHDMSARC-MONOMER, comment and component context. | supports | The δ entry assigns factor III to this subunit. |
| gamma-annotation | MetaCyc:CDHEMSARC-MONOMER; MetaCyc protein frame CDHEMSARC-MONOMER, comment and component context. | supports | The γ entry assigns a four-iron cluster to this subunit. |
| pair-annotation | MetaCyc:CPLX-442; MetaCyc protein frame CPLX-442, comment and component context. | supports | The component entry calls CdhE the corrinoid/Fe–S protein. It places acceptance from β and methyl transfer to the pterin at component level. |
| acetyl-net-equation | PMID:8626532; Printed p. 8352, reaction 1 and definition of Fd. Compare reaction 2 on the same page. / Printed p. 8352, reaction 2 with the CO dehydrogenase component. Read from the CO side for the acetate pathway. | supports | The overall equation uses two reduced ferredoxins, two protons, CO₂, methyl-H₄SPT and CoA for synthesis of acetyl-CoA, H₄SPT, water and two oxidized ferredoxins. Cleavage reads right to left. The equation leaves out the internal CO and corrinoid intermediates. The partial reaction relates CO₂, two protons and two electrons to CO and water. It does not name a ferredoxin species. The separate overall reaction specifies the reduced and oxidized ferredoxin terms. |
| hydrogen-equilibrium | PMID:7718564; Europe PMC MED, resultList.result[0].abstractText, synthesis with a carbonyl precursor, hydrogenases and the reconstitution comparison. / Europe PMC MED, resultList.result[0].abstractText, final complete equation and reported equilibrium constant. | supports | With H₂ as reductant, synthesis required ferredoxin. Only the hydrogenase able to reduce ferredoxin restored synthesis in the reconstitution test. The carbonyl precursor was bicarbonate or CO₂. This comparison concerns the synthesis direction. The reported H₂-coupled M. barkeri equilibrium uses H₂, CO₂, N5-methyl-H₄SPT and CoA for acetyl-CoA synthesis, releasing H₄SPT and water. Its equilibrium constant refers to the coupled system with H₂. Coenzyme M is outside the equation. |
| acetate-model-direction | PMID:16024727; PMC1180775, Figure 1B–C and legend, fig1 image zpq0300589480001.jpg. Compare the blue and green arrows at Mtr. / PMC1180775, Introduction, acetoclastic pathway, Figure 1B legend and paragraph following Figure 1. | supports | In panel B, the blue route passes from acetate through acetyl phosphate and acetyl-CoA. One branch runs through bound CO to CO₂. The other goes through methyl-H₄SPT to methyl-CoM. Panel C reverses the arrow at Mtr. Panel B does not draw a return arrow for free H₄SPT. The M. barkeri model transfers the acetyl methyl group to H₄SPT and then from methyl-H₄SPT to CoM by Mtr. The reverse Mtr step is assigned to methylotrophic metabolism. This is a pathway model. |
| proteolysis-and-transfer | PMID:8626532; Printed pp. 8355–8357, reaction 3 results, Figures 6–7 and accompanying text. / Printed pp. 8352, 8355–8357. Abstract, Figure 3 inset and caption, Figure 5A and discussion of component 1. | supports | Methyl-H₄SPT lowered the 394 nm signal and increased the 456 nm signal of the reduced M. barkeri fraction. Excess H₄SPT reversed the change. HPLC measured the pterin ratio. The apparent equilibrium constant of 5.5 ± 0.3 at pH 7.5 refers to methylation of cobamide. Peak 1 from proteolyzed M. barkeri ACDS contained intact γ and fragments of δ. Cobamide was concentrated in that peak. This assayed fraction differs from the native M. thermophila γδ pair. |
| pterin-substituents | PMID:8626532; Printed p. 8353, Figure 1, the N5 substituent and the amide-linked glutamate at the opposite end of the structure. | supports | The two tetrahydrosarcinapterins share the glutamate-containing side chain. Figure 1 identifies the substituent on N5 as H in the unmethylated form and CH₃ in the methyl donor for reaction 3 as printed. |
| reciprocal-transfer | PMID:8626532; Printed p. 8353, reaction 3, and pp. 8356–8357, Figures 6 and 7. Compare the direction of the acetate pathway. / Printed p. 8357, component 1 discussion following Figures 6 and 7. | supports | The printed reaction consumes reduced cobamide protein, N5-methyl-H₄SPT and a proton to yield methylated cobamide protein and H₄SPT. Pterin methylation in the acetate pathway runs in the opposite direction. The equation assigns the proton. The titration did not count protons. The authors used reciprocal equilibrium constants for the two directions. They estimated about 50 H₄SPT per enzyme cobamide from recoveries and predicted about 91% methyl transfer to the pterin under their assumptions. The latter is an estimate for the cellular pool. |
| fraction-assignments | PMID:8626532; Printed p. 8356, Figure 5A–C and caption. Compare the assignments for peaks 1–3 in Figure 3 on p. 8355. | supports | The cobamide peak, CO oxidation peak and acetyltransferase peak separated. The second peak contained α and ε and the third contained truncated β. The assays used methyl viologen and a dephospho-CoA derivative for the last two activities respectively. |
| radiochemical-donor | PMID:1444718; Printed pp. 209–210, Materials and methods, donor preparation and assay of methyl-H₄MPT transfer to coenzyme M. / Printed pp. 210–211, radiochemical assay and Figure 1 with its legend. | supports | The H₄MPT precursor came from M. thermoautotrophicum. The labeled methyl donor was made using M. barkeri extract. HPLC indicated recovery of more than 95% of the added H₄MPT as methyl-H₄MPT. This preparation did not specify methyl-H₄SPT as substrate. The assay separated labeled methyl-CoM from labeled methyl-H₄MPT by selective binding to an anion exchanger. Figure 1 tracks loss of the labeled donor in acetate-grown Fusaro cell extract with CoM. The signal remained near its initial value without CoM. |
| fusaro-thiol-readout | PMID:16024727; PMC1180775, Preparation of Cell Extracts, Methyltransferase Assays and Results on the loss of Mtr activity. | supports | In Fusaro DSM 804 extracts, the indirect formaldehyde assay tracked depletion of free thiol using DTNB absorbance at 415 nm. The authors reported 27.7 ± 0.1 in wild type and 0.4 ± 0.2 nmol/min/mg extract after mtr deletion. The readout does not identify the methylated pterin or directly resolve methyl-CoM. |
| fusaro-complementation | PMID:16024727; PMC1180775, Growth Phenotypes, Table 1, Ac row, column headings and legend, and paragraph following the table. / PMC1180775, Results immediately before Growth Phenotypes, and Table 1, rows Ac and Me + Ac. | supports | Wild type and the chromosomally complemented Fusaro strain grew on acetate alone. The mtrECDBAFGH deletion strain did not. The comparison tests an operon and the restoration of growth. The study did not report a complemented value for the indirect extract assay. The authors report retained methanol-dependent CoM methylation in mutant extracts as an activity control, with data not shown. Acetate plus methanol supported growth of the deletion strain. The phenotype differed on acetate alone. |
| mixed-carbon-tracing | PMID:16024727; PMC1180775, Results, Methane Production by M. barkeri Δmtr Cell Suspensions, first paragraph. Compare the substrate rows of Table 2. / PMC1180775, Table 3, Δmtr rows for methanol plus acetate. Compare the last three wild-type rows and the Results on labeled acetate. | supports | The text reports no methane production by the mutant with acetate alone. Table 2 does not list a separate acetate-only row. This downstream phenotype cannot identify the individual carrier or establish a quantitative acetate-only rate. In mixed-substrate Δmtr suspensions, labeled methanol gave 98% labeled methane. Label on either acetate carbon gave less than 1% labeled methane. Methyl- and carboxyl-labeled acetate gave 36% and 62% labeled CO₂ respectively. These are product labeling percentages, not fractions of added acetate recovered. |
| barkeri-donor-definition | MetaCyc:ENZRXN-362; /ptools-xml/Enzymatic-Reaction[@frameid="ENZRXN-362"]/common-name and synonym. / /ptools-xml/Enzymatic-Reaction[@frameid='ENZRXN-362']/enzyme[1] / /ptools-xml/Enzymatic-Reaction[@frameid='ENZRXN-362']/reaction[1] | supports | Both names specify methyl-H₄SPT as the donor and coenzyme M as the acceptor. The assigned molecular activity is more specific than a general role in methyl transfer. Native activity ENZRXN-362 names CPLX-322 as its enzyme; this is a source association with the stated characterization limits. Native activity ENZRXN-362 points to issued reaction MTRMBARK-RXN; activity identity remains separate from that reaction. |
| strain-ms-structure | PMID:6698019; Printed pp. 359, 361 and 364. Purification of sarcinapterin, L-glutamate determination and structure elucidation. Figures 1–2 and Table 2. / Figure 1, p. 360, and structure discussion, p. 364, bottom left to top right. | supports | Sarcinapterin from M. barkeri strain MS yielded one L-glutamate per molecule on hydrolysis. Methanopterin from M. thermoautotrophicum ΔH lacked that group. The parent compounds had identical UV–visible spectra but different HPLC retention times, 11.5 and 12.2 min respectively. The authors assigned extra NMR signals to glutamate and favored its amide linkage at the α-carboxyl of the hydroxyglutarate group. They characterized the parent pterin. The study did not determine the methyl donor in an Mtr assay. |
| pterin-proton | MetaCyc:RXN-12908; /ptools-xml/Reaction[@frameid='RXN-12908']/right[3] | supports | Native right occurrence 3 is PROTON, coefficient 1; no compartment is supplied. |
| cleavage-proton | MetaCyc:ACETYLSYNCLTH-RXN; /ptools-xml/Reaction[@frameid='ACETYLSYNCLTH-RXN']/left[3] | supports | Native left occurrence 3 is PROTON, coefficient 1; no compartment is supplied. |
| h4spt-authority | CHEBI:59924; $.ascii_name, $.chemical_data.charge, $.chemical_data.formula, $.default_structure.standard_inchi and $.default_structure.standard_inchi_key. | supports | The entry identifies 5,6,7,8-tetrahydrosarcinapterin(4-). Its formula is C35H48N7O19P and its charge is -4. Its full standard InChI and key DOMRFGVDYQUXCH-HXBMNFMZSA-J match CPD-8, including stereochemistry and protonation. |
| h4spt-unification | MetaCyc:CPD-8; /ptools-xml/Compound[@frameid="CPD-8"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="CPD-8"], inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray. | supports | The ChEBI unification link on CPD-8 gives CHEBI:59924. Its position among the children of the compound is 21. CPD-8 has formula C35H48N7O19P, charge -4 and InChIKey DOMRFGVDYQUXCH-HXBMNFMZSA-J. The full atom list lacks the extra N-methyl carbon present in CPD-9. |
| methyl-h4spt-authority | CHEBI:64267; $.ascii_name, $.chemical_data.charge, $.chemical_data.formula, $.default_structure.standard_inchi and $.default_structure.standard_inchi_key. | supports | The entry identifies 5-methyltetrahydrosarcinapterin(4-). Its formula is C36H50N7O19P and its charge is -4. Its full standard InChI and key DVZXLRSUEMKBID-XVKAKHOPSA-J match CPD-9, including stereochemistry and protonation. |
| methyl-h4spt-unification | MetaCyc:CPD-9; /ptools-xml/Compound[@frameid="CPD-9"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="CPD-9"], inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray. | supports | The ChEBI unification link on CPD-9 gives CHEBI:64267. Its position among the children of the compound is 13. CPD-9 has formula C36H50N7O19P, charge -4 and InChIKey DVZXLRSUEMKBID-XVKAKHOPSA-J. CML atom 3 is a terminal carbon bonded to nitrogen 43. This N-methyl group is absent in CPD-8. |
| oxidation-protons | MetaCyc:1.2.7.4-RXN; /ptools-xml/Reaction[@frameid='1.2.7.4-RXN']/right[3] | supports | Native right occurrence 3 is PROTON, coefficient 2; no compartment is supplied. |
| methyl-com-unification | MetaCyc:Me-CoM; /ptools-xml/Compound[@frameid="Me-CoM"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="Me-CoM"], inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray. | supports | The ChEBI unification link on Me-CoM gives CHEBI:58286. Its position among the children of the compound is 20. Me-CoM has formula C3H7O3S2, charge -1 and InChIKey FGMRHOCVEPGURB-UHFFFAOYSA-M. CML atom 1 is a terminal carbon bonded to sulfur 7. The short SMILES omits the sulfonate and sulfur connectivity. |
| methyl-com-authority | CHEBI:58286; entries.CHEBI:58286 in the ChEBI 255 extract, rdfs:label and chemrof charge, generalized_empirical_formula, inchi_string and inchi_key_string. | supports | The methyl-CoM(1-) entry gives formula C3H7O3S2 and charge -1. The full standard InChI and key FGMRHOCVEPGURB-UHFFFAOYSA-M agree with Me-CoM. |
| reverse-assay-scope | PMID:1444718; Printed p. 213, Catalytic properties, paragraph preceding the activation studies. / Printed pp. 212–213, Catalytic properties, Figure 3 and specificity discussion. | supports | The investigators did not detect labeled methyl-H₄MPT formation from labeled methyl-CoM and H₄MPT in their reverse assays. They also reported no isotope exchange between the two methylated compounds. The pterin tested was a methanopterin. The detailed kinetics used the gelatinous membrane fraction from methanol-grown cells. The apparent Km for CoM was 250 µM. The other thiols tested did not substitute for CoM. This comparison tested the acceptor. |
| acetyl-pterin-product | PMID:1939246; Europe PMC MED record, resultList.result[0].abstractText, component omission controls and pterin product analysis. | supports | With the intact M. barkeri complex, the spectral response depended on acetyl-CoA, tetrahydrosarcinapterin and enzyme. The product coeluted with authentic methylated tetrahydrosarcinapterin and had the expected UV–visible spectrum. |
| com-unification | MetaCyc:CoM; /ptools-xml/Compound[@frameid="CoM"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"] / /ptools-xml/Compound[@frameid="CoM"], inchi, inchi-key and cml/molecule, formalCharge, formula, atomArray and bondArray. | supports | The ChEBI unification link on CoM gives CHEBI:58319. Its position among the children of the compound is 25. CoM has formula C2H5O3S2, charge -1 and InChIKey ZNEWHQLOPFWXOF-UHFFFAOYSA-M. The full structure includes the thiol side chain. Its short SMILES is just a placeholder. |
| com-authority | CHEBI:58319; entries.CHEBI:58319 in the ChEBI 255 extract, rdfs:label and chemrof charge, generalized_empirical_formula, inchi_string and inchi_key_string. | supports | The coenzyme M(1-) entry gives formula C2H5O3S2 and charge -1. The full standard InChI and key ZNEWHQLOPFWXOF-UHFFFAOYSA-M agree with CoM. |
| barkeri-membrane-annotation | MetaCyc:CPLX-322; /ptools-xml/Protein[@frameid="CPLX-322"]/comment[1] / /ptools-xml/Protein[@frameid='CPLX-322']/species[1] / /ptools-xml/Protein[@frameid='CPLX-322']/location[1] / /ptools-xml/Protein[@frameid='CPLX-322']/has-go-term[1] | supports | The entry describes incomplete characterization of the M. barkeri enzyme and refers to other organisms for the eight-subunit composition. The own enzyme object assigns CPLX-322 to TAX-2208; exact strain and preparation are not inferred from species alone. Native protein CPLX-322 has membrane location. This does not assign membrane side, material compartments or transport stoichiometry. The source also points to GO:0016020 (membrane); term identity does not itself demonstrate localization or side. |
| fusaro-fractions | PMID:1444718; Printed p. 211, Localization and partial purification, acetate-grown M. barkeri. Contrast Table 1 on p. 212. / Printed p. 212, Methanol-grown M. barkeri and Table 1. Compare acetate-grown cells on p. 211. | supports | The purified dense membrane fraction from acetate-grown Fusaro gave 608 mU/mg compared with 43 mU/mg in the corresponding extract. The assay did not require the soluble fraction. Multiple polypeptides remained. Table 1 concerns methanol-grown cells. In the methanol-grown preparation the final gelatinous pellet had 714 mU/mg for methyl-H₄MPT transfer to CoM. The crude extract in the same table had 51 mU/mg. This is a different comparison from the reported dense fraction of acetate-grown cells. |
| thermophila-source-organism | MetaCyc:CPLX-481; /ptools-xml/Protein[@frameid='CPLX-481']/species[1] | supports | The own enzyme object assigns CPLX-481 to TAX-2210; exact strain and preparation are not inferred from species alone. |
| fusaro-figure | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d63c/1180775/176c6baa67cc/zpq0300589480001.jpg; PMC1180775, Figure 1, original color image, panels A–C, particularly the blue pathway in B. | supports | Panel B places Mtr after methylation of H₄SPT on the acetate branch. The diagram distinguishes this transfer from the reverse direction in C. It does not depict a separate return arrow for H₄SPT or report a direct measurement of the donor. |
| beta-version-crosscheck | https://www.ncbi.nlm.nih.gov/protein/AAD51814.3; GenPept AAD51814.3, CDS from AF173830.4, ORIGIN, residues 1–472. | supports | The 472-residue sequence agrees with Q9V2Z4. The 469-residue P72021 sequence represents a different source. The current translation cannot identify the residue at position 283 in the historical experimental construct. |

## Limits And Additional Notes

- The 1990 and 1993 scans establish protein detection, gene assignment and chemical inhibition at different levels. The historical description of monomeric Pta does not resolve native assembly in the cell. The 2005 and 2006 wild-type recombinant measurements have separate preparation qualifiers.
- The 2026 WWM60 activation study measures joint enzyme dependence. Its complementation assays do not determine inter-enzyme channeling or identify the pterin used by Mtr.
- The deletion removes an operon. Loss of indirect activity and growth rescue do not identify an isolated subunit or structurally characterize the endogenous pterin.
- The purified membrane fraction retains multiple polypeptides. The original radiochemical experiment measured labeled methyl-H4MPT turnover. The pterin from a strain MS HPLC experiment was supplied from Marburg.
- The sodium-coupling values and ether-lipid system belong to M. mazei Gö1 DSM 3647. The Fusaro experiments do not assign sodium stoichiometry, membrane side or transport to the M. thermophila association.
- The exact residue at position 283 in the experimental plasmid remains unverified against the public sequence versions. The restored 2003 methods identify the source lineage. The current cryo-EM polymer sequence supplies an independent comparison.
- Modeled CO and the calculated carbonyl path have structural support. Its transit, nickel redox states, the native thermophila gamma/delta cofactor distribution, and turnover of chemically identified methyl-H4SPt by the terminal Mtr remain separate experimental questions.
- The separate July 2026 M. acetivorans ACDS structural study was assessed as a preprint. Its crosslinks and template-based placements cannot locate native M. thermophila cofactors.
- The intact M. barkeri product analysis, native Pta study and Ni/Fe–S kinetic comparison are supported here at abstract level. Their endpoint measurements and preparation assignments are used within those limits.
- The α, ε and β polymer sequences match the corresponding AF173830.4 translations. The organism appears in the PDB files. The paper supplies the strain. The structures do not establish full-particle copy number, catalytic zinc, or the exact pathway-linked protein sequences.
- Native CO-dependent corrinoid reduction and methyl donation by the reduced carrier involve distinct experiments. Chemical methylation used methyl iodide. No specific electron-transfer path through an individual cluster is assigned.
- The complete PMC article and the original Figure 1 now supplement the previous genetic study extract. They describe one study. The acetate-only methane observation is in the narrative. Table 2 has no separate acetate-only row. The mixed-substrate isotope distributions cannot identify a methyl donor at Mtr.
- The strain MS and Fusaro membrane comparisons and the M. barkeri interconversion paper were read as preserved PDFs. The two earlier CdhD and CdhE extracts belong to one publication. Its second extract includes figure text without the original image pixels.
- The H₂-coupled equilibrium study is available here as a truncated author abstract. Only its stated requirements and overall reaction were used. The estimate for transfer to the pterin in the fractionation paper depends on an assumed pool ratio. The detected cobamide fraction contained intact γ and fragments of δ.
- The structural paper compared strain MS with a methanopterin reference from strain ΔH. It favored the α linkage. These observations do not identify the donor in Fusaro extracts. Formal cancellation of H₄SPT and CoA does not establish physical return between the enzymes.
- The substrate used to assay the membrane fraction differs from the methylated pterin produced by the acetyl-CoA complex. The four exact chemical mappings preserve that distinction. The two β lineages remain separate.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T064742Z-methanosarcina-acetate-pterins-and-mtr
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of methanogenesis from acetate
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
summary: The acetate graph distinguishes formation of methylated tetrahydrosarcinapterin
  by the M. barkeri acetyl-CoA decarbonylase/synthase complex from its proposed use
  by Mtr. The Fusaro membrane assay supplied methylated tetrahydromethanopterin. The
  specific enzyme assignment and reaction location for the glutamate-containing donor
  remain predictions.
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
  - path: data/pathways/methanogenesis-from-acetate.yaml
    sha256: 5688e3fd620592fed11e870582eb6464469e2598bd308e8ac29d2faf847f4350
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
    sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
    role: context
  - path: reviews/structured/20261219T073148Z-thermophila-acds-metal-and-carrier-evidence/review.yaml
    sha256: a33080e638a36abb89fc094aa95f6fb5b872a066d2426ca85bafe4a81b8939ac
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
- target_id: MetaCyc:METH-ACETATE-PWY
  path: data/pathways/methanogenesis-from-acetate.yaml
  label: methanogenesis from acetate
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:METH-ACETATE-PWY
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
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55)
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/methanogenesis-from-acetate.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: 5688e3fd620592fed11e870582eb6464469e2598bd308e8ac29d2faf847f4350
  summary: The record has 110 top-level edges and 149 references. The intact complex
    produced methyl-H₄SPT. The separated cobamide fraction supports reversible transfer
    between the pterin and the protein. Reversing the published synthesis equations
    gives the cleavage direction in the record. CO and both corrinoid states cancel.
    The formal reaction with coenzyme M conserves the atoms and the net charge of
    −5. In Fusaro the fractionation supports membrane association. The operon deletion
    and growth rescue support a role in acetate metabolism.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261219T073148Z-thermophila-acds-metal-and-carrier-evidence/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: context_only
  snapshot_sha256: a33080e638a36abb89fc094aa95f6fb5b872a066d2426ca85bafe4a81b8939ac
  summary: Keep the methyl donor and native γδ cofactor findings open. The membrane
    fraction, genetic comparison and named activity provide complementary evidence
    for Mtr with different limits. The proteolyzed M. barkeri fraction does not settle
    occupancy on either M. thermophila chain. The resolved distinction between the
    two β lineages remains supported.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:METH-ACETATE-PWY
  locator: .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. The SSSOM export preserves the previous mappings and adds 4 ChEBI chemical
    mappings for this pathway. The primary and auxiliary source files are distinguished
    by their checksums.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
  summary: The intact complex produced methyl-H₄SPT. The separated cobamide fraction
    supports reversible transfer between the pterin and the protein. Reversing the
    published synthesis equations gives the cleavage direction in the record. CO and
    both corrinoid states cancel. The formal reaction with coenzyme M conserves the
    atoms and the net charge of −5. In Fusaro the fractionation supports membrane
    association. The operon deletion and growth rescue support a role in acetate metabolism.
- evidence_id: acetate-carbon
  kind: primary_source
  reference: PMID:41568973
  locator: Figure 1A–B captions and Results for Figure 2 and Table 1, WWM60 and comparison
    strains.
  snapshot_sha256: b39ee520acbbc2b3c7cfae2fedf78c7e712acdc8aed5778aa1449f0d903a55b0
  support: supports
  summary: The Methanosarcina model uses Ack and Pta sequentially. Joint loss left
    about 7% of the WWM60 lysate signal and abolished growth on acetate. Restoring
    the pair rescued both. Acs and pyrophosphatase increased lysate activity without
    restoring growth. The model allows different pterin carriers.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: extract-activities
  kind: primary_source
  reference: PMID:2824458
  locator: Thesis Section IV, printed pp. 50, 57, 59 and 61, extract columns of Table
    1.
  snapshot_sha256: 69948ec6a7e949e7d5b87181281104d2e94afdeb633084a9af7876edf0bbb5b8
  support: supports
  summary: M. thermophila extracts had higher activities of both enzymes after growth
    on acetate than after growth on methanol. The assays followed ADP production and
    acetyl-CoA thioester formation separately.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: ack-kinetics
  kind: primary_source
  reference: PMID:15774882
  locator: M. thermophila enzyme preparations and assays, wild-type rows in Tables
    2–4.
  snapshot_sha256: af07db9883ac62a25cef9d9f7e9ba07e1c1eb84c04a51287c466cc413ef3c553
  support: supports
  summary: Wild-type recombinant acetate kinase used acetate and ATP to form acetyl
    phosphate. The reverse assay measured ATP formation. Propionate was tested separately.
    Variant behavior is outside the asserted wild-type activities.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: pta-directions
  kind: primary_source
  reference: PMID:16428419
  locator: Pta preparation, dynamic light scattering and initial velocities, captions
    of Figures 1 and 2.
  snapshot_sha256: d3423b31bde9e216f2f195c451b5baafc2bce0cc4cd11726207ad9b3063be710
  support: supports
  summary: The heterologous Pta preparation formed acetyl-CoA with acetyl phosphate
    and CoA. The reverse reaction consumed acetyl-CoA. A mass of 71 ± 3 kDa supported
    a dimer in solution.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: pta-assembly
  kind: primary_source
  reference: PMID:16428418
  locator: Results on size exclusion and sedimentation equilibrium, Tables 5 and 6,
    wild-type rows.
  snapshot_sha256: c9dc2a17d52da9e93c2faad2b86556ba9eaa851fc2427be414a7450ab3c9d6c9
  support: supports
  summary: The wild-type solution masses of 70.7 and 69.5 kDa support a dimer. The
    kinetic and binding measurements are distinct. A MetaCyc polypeptide identifier
    does not establish activity of a free monomer.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: activation-identities
  kind: primary_source
  reference: PMID:8226623
  locator: Printed pp. 6823–6828, Figures 1, 2 and 4, Table 1, hydropathy and chemical
    inhibition.
  snapshot_sha256: 7b230b8bfd068936c7a09bb99fa15982621df467959b27520847a48f9bd17df6
  support: supports
  summary: The TM-1 study linked pta and ack to purified proteins by comparing their
    N termini and left peripheral membrane association unresolved. Phenylglyoxal and
    diethylpyrocarbonate inhibited acetate kinase. These chemical probes do not establish
    physiological regulation or identify a specific residue.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: tm1-protein-detection
  kind: primary_source
  reference: PMID:2307649
  locator: Printed pp. 1272–1274, 2-D electrophoresis results, Figure 1, and proposed
    pathway in Figure 3.
  snapshot_sha256: 0264e64ac66debc8416f4c748c7258c38d837a7f65e241ce28b0dcea3064e5fd
  support: supports
  summary: Protein spots assigned to Ack, Pta and the five complex subunits were detected
    in acetate-grown TM-1. Figure 3 routes acetyl-CoA from Ack and Pta to the CODH
    complex. The gel itself measures protein detection.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: carrier-cycle
  kind: primary_source
  reference: PMID:20202935
  locator: Scheme 1, β and γδ components, methyl-Co(III) and Co(I) states and tetrahydrosarcinapterin.
  snapshot_sha256: 228f4c7a7684037370ab3146e3001aebbee4fd5d5786e0dec0e503150c81dd09
  support: supports
  summary: The ACDS scheme links acetyl-CoA cleavage to methyl transfer via the methylated
    γδ carrier and shows regeneration of Co(I). It does not assign the native cofactor
    to a single chain.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: cdh-abc-identities
  kind: primary_source
  reference: PMID:8955306
  locator: Genetic organization, p. 6850 and Figure 2 caption, retained lines 149–154
    and 184–190.
  snapshot_sha256: 5fcab74ef61ac5bbd59f3b846df4eb0172f543cc643c7c4b80ae8b5093112a4f
  support: supports
  summary: N-terminal data identify the α, ε and β gene products of cdhA, cdhB and
    cdhC. Gene assignment does not establish equivalence to another construct.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: cdh-de-identities
  kind: primary_source
  reference: PMID:8550451
  locator: Figure 2 caption and Results, pp. 342–343, retained lines 203–218 and 224.
  snapshot_sha256: 273f27d7f740a592d19c25007ce99acbf042cd1af740ae4ba77c1a6a314f0cb0
  support: supports
  summary: The U30484 region and subunit N termini link cdhD to δ and cdhE to γ. These
    measurements identify proteins without determining their native cofactor occupancy.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: pathway-orientation
  kind: database
  reference: MetaCyc:METH-ACETATE-PWY
  locator: MetaCyc 27.0 Pathway, reaction layouts 2–6, reaction ordering and About
    This Pathway.
  snapshot_sha256: c07ebef86298854af9494a5309ee9453fb9a014b4d1dd5c016278648cb90b5ec
  support: supports
  summary: In the selected direction, Ack produces acetyl phosphate, Pta produces
    acetyl-CoA and cleavage supplies the methylated carrier. The narrative proposes
    methyl donation from tetrahydrosarcinapterin to CoM. Six reversible reactions
    are retained.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: issuer-g-357
  kind: database
  reference: https://pathway.yeastgenome.org/gene?orgid=META&id=G-357
  locator: MetaCyc gene page, native object identifier, title, organism and accession.
  snapshot_sha256: 76b9dbf10392b6f19182f77db2dbea9c597542d4045f04a0ca00f63edb7cbc56
  support: supports
  summary: The issuer identifies G-357 as pta in M. thermophila. The paired MetaCyc
    27.0 XML objects link the gene to MetaCyc:PTAMSARC-MONOMER and back.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: issuer-g-383
  kind: database
  reference: https://pathway.yeastgenome.org/gene?orgid=META&id=G-383
  locator: MetaCyc gene page, native object identifier, title, organism and accession.
  snapshot_sha256: 19088df9c7cbd5a186a505daddbdbe265d3d5ad63d1f26f823c06fbe92709422
  support: supports
  summary: The issuer identifies G-383 as ack in M. thermophila. The paired MetaCyc
    27.0 XML objects link the gene to MetaCyc:ACKMSARC-MONOMER and back.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: issuer-g-358
  kind: database
  reference: https://pathway.yeastgenome.org/gene?orgid=META&id=G-358
  locator: MetaCyc gene page, native object identifier, title, organism and accession.
  snapshot_sha256: 757dea8bfa985af96ba5d65a60069db05a58d00e5d7b50d7c7569da341b3843c
  support: supports
  summary: The issuer identifies G-358 as cdhC1 in M. thermophila. The paired MetaCyc
    27.0 XML objects link the gene to MetaCyc:CDHCMSARC-MONOMER and back.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: issuer-g-359
  kind: database
  reference: https://pathway.yeastgenome.org/gene?orgid=META&id=G-359
  locator: MetaCyc gene page, native object identifier, title, organism and accession.
  snapshot_sha256: 044218d432a461e873deef4c290579b9d672d66118e362305b287398c64a2069
  support: supports
  summary: The issuer identifies G-359 as cdhE1 in M. thermophila. The paired MetaCyc
    27.0 XML objects link the gene to MetaCyc:CDHEMSARC-MONOMER and back.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: issuer-g-360
  kind: database
  reference: https://pathway.yeastgenome.org/gene?orgid=META&id=G-360
  locator: MetaCyc gene page, native object identifier, title, organism and accession.
  snapshot_sha256: 7c16a2d9fa66c64db6b9ad671322c9d0ae8a27a865d8864d74c2559b446c9a2f
  support: supports
  summary: The issuer identifies G-360 as cdhD1 in M. thermophila. The paired MetaCyc
    27.0 XML objects link the gene to MetaCyc:CDHDMSARC-MONOMER and back.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: issuer-g-361
  kind: database
  reference: https://pathway.yeastgenome.org/gene?orgid=META&id=G-361
  locator: MetaCyc gene page, native object identifier, title, organism and accession.
  snapshot_sha256: 020b80fbe9473cd0dd4938d6b622686307b03987b586de937063dd179250dcc2
  support: supports
  summary: The issuer identifies G-361 as cdhB1 in M. thermophila. The paired MetaCyc
    27.0 XML objects link the gene to MetaCyc:CDHBMSARC-MONOMER and back.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: issuer-g-362
  kind: database
  reference: https://pathway.yeastgenome.org/gene?orgid=META&id=G-362
  locator: MetaCyc gene page, native object identifier, title, organism and accession.
  snapshot_sha256: ebd7a55e47bb29f2028531e1f29283b6fedbd21f128fc7fede0c3539b062df0d
  support: supports
  summary: The issuer identifies G-362 as cdhA1 in M. thermophila. The paired MetaCyc
    27.0 XML objects link the gene to MetaCyc:CDHAMSARC-MONOMER and back.
  accessed_at: '2026-12-16T22:02:59.258043Z'
- evidence_id: fusaro-operon
  kind: primary_source
  reference: PMID:16024727 https://www.pnas.org/doi/pdf/10.1073/pnas.0502623102
  locator: Original PNAS p. 10666, Preparation of Cell Extracts, Methyltransferase
    Assays, results and Table 1. Hash identifies derived page text.
  support: supports
  snapshot_sha256: f57582177d0b037c9f8880dd4fb1fd390987ab0d595994231598ce8ab992f13e
  summary: Original publisher-PDF page 10666 with retained derived rendering. Fusaro
    DSM 804 wild-type and mtrECDBAFGH deletion crude extracts harvested from methanol
    plus acetate. Formaldehyde, H2, CoM and BES were supplied. Loss of free CoM thiol
    by the DTNB assay gave 27.7 ± 0.1 vs 0.4 ± 0.2 nmol/min/mg extract. Methanol-CoM
    activity persisted in the mutant. The methyl-pterin was inferred. Table 1 separately
    reports acetate-grown doubling time 60.1 ± 7.9 h wild type, no growth for the
    deletion in six months and 67.1 ± 9.8 h in the chromosomally complemented strain.
    Enzymatic complementation was not measured.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fusaro-membrane
  kind: primary_source
  reference: PMID:1444718 https://link.springer.com/content/pdf/10.1007/BF00290817.pdf
  locator: Original Springer pp. 209–211, growth and reagents, direct assay, Fig.
    1 and localization in acetate-grown cells.
  support: supports
  snapshot_sha256: d7525620350c501428c7dc0beaae6109042cb3358eec4ea49c7105ab428db422
  summary: Publisher PDF pp. 209–211 and Fig. 1. Fusaro DSM 804. The [14C]methyl-H4MPT
    donor was made using H4MPT isolated from M. thermoautotrophicum and methanol-grown
    Fusaro extract. Added CoM accepted the methyl group. Radiochemical product separation
    by Dowex and the donor decrease report direct transfer. Acetate-grown Fusaro dense
    membrane fraction, 608 mU/mg versus 43 mU/mg before fractionation. Multiple polypeptides
    remained, with nearly complete activity recovery. Fig. 1 and localization results
    were distinguished from methanol-grown fractionation Table 1. The study included
    other organisms and preparations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: strain-ms-pterin
  kind: primary_source
  reference: DOI:10.1007/BF00416607 https://link.springer.com/article/10.1007/BF00416607
  locator: Original Springer pp. 459–463, introduction distinguishing H4MPT/H4SPT,
    source of coenzymes and extract strain on p. 460, Figs. 2–4 and opening Discussion.
  support: context_only
  snapshot_sha256: ac3627d1a99a2090c45bab617f5799b357862ff3a92208f9c93b7f0ba86c1c78
  summary: M. barkeri strain MS, DSM 800, acetate-grown native extracts freed of small
    molecules by Sephadex G-25. The supplied H4MPT was isolated from M. thermoautotrophicum
    Marburg DSM 2133. Acetyl-CoA supported methyl-H4MPT accumulation when CoM was
    omitted. Fig. 4 HPLC identifies methylation of that added cofactor. The authors
    explicitly distinguish H4SPT in the introduction. This is an independent system-level
    pterin-intermediate experiment, not an isolated H4SPT-Mtr assay.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: mazei-transport-comparator
  kind: primary_source
  reference: PMID:8774736 https://doi.org/10.1111/j.1432-1033.1996.0857u.x
  locator: Original Wiley pp. 857–859 and 861–862, reagent preparation and Fig. 3A/B.
  support: context_only
  snapshot_sha256: 9aa1ab49c7868bc4e7302ee08352a0ba37d103e007d74c39c513f269ba973b62
  summary: Original Wiley PDF, pp. 857–859 and 861–862, Fig. 3. The enzyme was purified
    from acetate-grown M. mazei Gö1 DSM 3647 and reconstituted in its ether lipids.
    The cofactor prepared as H4MPT came from barkeri Fusaro DSM 804. The methods use
    formaldehyde followed by reduction in a mazei extract; the specific glutamyl state
    of the assay lot was not analytically established. The authors measured 1.70 ±
    0.25 Na per methyl transferred at 21 °C and 0.7–0.8 at 37 °C. This is a cross-species
    comparator; its transport stoichiometry is not a Fusaro or thermophila measurement.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: barkeri-metacyc-activity
  kind: database
  reference: MetaCyc:ENZRXN-362 https://biocyc.org/META/NEW-IMAGE?type=ENZRXN&object=ENZRXN-362
  locator: Original PGDB activity enzyme, reaction, direction and comment nodes.
  support: supports
  snapshot_sha256: 5aa0761465972304b9472a5940e471c409806ea697720e908d75ae1eaa952b2d
  summary: The native association links CPLX-322 to the reversible ENZRXN-362 and
    MTRMBARK-RXN, with incomplete experimental characterization.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: barkeri-interconversion
  kind: primary_source
  reference: PMID:8626532
  locator: Printed pp. 8353–8357, Methods, reaction 3, Figures 4–7.
  support: supports
  snapshot_sha256: 7e25e35c66ff682fd460ffec0755bb1a771ed6faa22afd3862e626b86d1bf58a
  summary: The proteolyzed M. barkeri fraction with intact gamma and delta fragments
    exchanged methyl between its cobamide and H4SPt. Pterin HPLC and cobamide spectra
    provided separate measurements. The acetyltransferase assay and loss of whole-complex
    synthesis had distinct endpoints.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tm1-experimental-lineage
  kind: primary_source
  reference: PMID:12464601
  locator: pp. 6102–6104, Scheme 2, cloning and purification; Figure 6.
  support: supports
  snapshot_sha256: d59b0b6dbb7e413415a8c4c22dd7599923d6a3afeb6c236e60966ad722a78df5
  summary: The source operon is AF173830. The authors verified their expression constructs
    by sequencing. The full-length and shortened proteins contain 472 and 397 residues
    respectively. Their 2010 study explicitly traces its shortened beta to this paper.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ocm12-operon-and-peptides
  kind: primary_source
  reference: PMID:16044263
  locator: Table 1 and Figures 1–5, pp. 34–38, including the OCM 12 stock comparison.
  support: supports
  snapshot_sha256: 265fdf72853ab0eb5aa9afc479cfbb4102e68a6aac4131efeedfbd3d9fb42a8b
  summary: The studied TM-1 stock yielded one detected ACDS operon. The investigators
    identified CdhC among the acetate-grown and methanol-grown ACDS peptides and reported
    88.8% identity between the two published CdhC proteins.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tm1-ordered-codh-acs
  kind: primary_source
  reference: PMID:39361653
  locator: Primary article Methods and Figures 1–7; SI Figures S14, S17, S20 and Table
    S1; original deposited compositions.
  support: supports
  snapshot_sha256: 8547e63fa7fb71fe5d196b6cc6e1e2b4a82b5f998e2c7b19bf33d1db2d5220ef
  summary: Native acetate-grown TM-1 material contained high-mass ACDS. The reconstructions
    contain alpha/epsilon with zero, one or two beta chains. They show metal-center
    geometry and support a calculated cavity. The preparation’s activity does not
    identify transit through the cavity or isolated P72021 turnover.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: current-structural-beta
  kind: database
  reference: UniProtKB:Q9V2Z4
  locator: UniProtKB ACDB2_METTE entry 94, sequence version 3, EMBL and PDB cross-references.
  support: supports
  snapshot_sha256: c6d7dc78be8a46c7f758fda15e5f294ab2d1ce2e978d576519fe0032dabb836c
  summary: This 472-residue AF173830-linked beta sequence matches the deposited TM-1
    polymer in 9C0S/E and 9C0T/E,F. Current P72021 has 469 residues and a different
    sequence.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: published-era-cdhc
  kind: database
  reference: NCBIProtein:AAD51814.2
  locator: ENA AF173830.3, cdhC CDS, AAD51814.2 translation.
  support: supports
  snapshot_sha256: da14b229b5d9e9c6328b04e001bafb9952be4774169ae5f8d79098e511d46724
  summary: The published-era translation contains Asp283 and Gly412. Comparing the
    entire historical and current amino-acid sequences identifies a single difference
    within the first 397 residues.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: revised-cdhc
  kind: database
  reference: NCBIProtein:AAD51814.3
  locator: GenPept AAD51814.3, DBSOURCE AF173830.4 and ORIGIN, independently checked
    against the nucleotide CDS.
  support: supports
  snapshot_sha256: 4c774500ce46cdff4b429585f22ac52b19975b99d1a9fd39f27804888a169c6b
  summary: The revised sequence contains Val283 and Glu412. Current sequence records
    and the earlier genomic version agree on the distinct AF173830 lineage; the genomic
    comparison cannot establish which residue was in the historical experimental plasmid.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: acetivorans-preprint-template
  kind: primary_source
  reference: DOI:10.64898/2026.07.07.736967
  locator: 8 July 2026 bioRxiv v1, Figures 2C and 4, model construction on p. 13.
    Whole complex EMD-58600, CODH coordinates 31OX and template 2YCL.
  support: context_only
  snapshot_sha256: 7524389426ce0e2b801c78fe201644b4d9ca99a3d6428fffc8a53de57eac2548
  summary: CdhC–CdhD crosslinks in M. acetivorans support physical association. The
    deposited CODH coordinates lack CdhD, CdhE and cobalt. The corrinoid and iron–sulfur
    sites in the CdhE model were placed by superposition of a bacterial template.
    Its assay used added methylcobinamide.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: state-or-assignment-observation
  kind: primary_source
  reference: PMID:3023296
  locator: Printed p. 1055, Results, metal analysis of the complete acetate-grown
    complex; relative mass of 297,000 and Bradford protein determination.
  summary: Whole-enzyme elemental analysis gave 6.1 Zn atoms per minimum relative
    mass of 297,000. It did not locate Zn on either α or ε.
  snapshot_sha256: 416429a8f4ad1856e6e54e4d32c31de63470da71e50f58fb72805d39bfe821ae
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: explicit-source-predictions
  kind: database
  reference: MetaCyc:ENZRXN-541
  locator: MetaCyc ENZRXN-541 comment, enzyme and reaction fields.
  summary: The enzyme assigned to this thermophila activity is explicitly presumed
    by the issuer. Activity and chemical-reaction projections retain that point.
  snapshot_sha256: 46f494f56caacf13ce0e35a46031b4dd6fa64e297eace8e6021442e023946093
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: native-ack-controls
  kind: primary_source
  reference: PMID:2844814
  locator: Aceti and Ferry, pp. 15444–15448, Tables I–III, Figures 1, 4 and 5.
  snapshot_sha256: 2a3ba126bacad520fd62cb8b124cc088368a6d8757bca08f320dcae77e58e40d
  support: supports
  summary: Purified TM-1 Ack used acetate and ATP. Hydroxamate measured acetyl phosphate
    whereas the linked assay followed ADP. Alternative nucleotide and carboxylate
    series have separate controls. Protein detection, metal substitution and reverse
    activity measure different properties.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: native-pta-activity
  kind: primary_source
  reference: PMID:2808380
  locator: Indexed abstract, directional activities, solution requirements, mass and
    localization.
  snapshot_sha256: e6f9dce68343075948130714d07e295385626e3fc929b2487c158cb4904e879e
  support: supports
  summary: The purified preparation favored acetyl-CoA formation. Potassium and ammonium
    were alternatives. The preparation was reported as monomeric and nonintegral.
    This permits peripheral association but does not establish membrane residence.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: opfikon-extracts
  kind: primary_source
  reference: PMID:2571608
  locator: Retained text, printed p. 5430 and Table 1 on p. 5432, L55–56 and L195–208.
  snapshot_sha256: 2193d79f5e7c25865acd8185b3fa98ceff9ac0f8f57d93b42f3b15cea97c58e5
  support: supports
  summary: The Opfikon extract contained acetyl-CoA synthetase. Neither Ack nor Pta
    was detected in the extract assay. The result limits extension of the Methanosarcina
    activation sequence to Methanothrix.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: whole-enzyme-cyanide
  kind: primary_source
  reference: PMID:3023296
  locator: Printed p. 1053, L19–20 and Results through L349 in the retained publisher
    text.
  snapshot_sha256: 416429a8f4ad1856e6e54e4d32c31de63470da71e50f58fb72805d39bfe821ae
  support: supports
  summary: The abstract interprets potassium cyanide inhibition in terms of CO binding.
    The material was the full preparation. The archived Results cut off at the start
    of the inhibition section.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: cyanide-comparison
  kind: primary_source
  reference: PMID:2123865
  locator: Printed p. 7148, L321–328 on the CO oxidation and synthesis comparison,
    Figure 4A–B.
  snapshot_sha256: a05ceffd5d94534ef46d1a7d80740ef8bba96e89620a183898e1352ef89142bc
  support: supports
  summary: The two activities of the whole preparation differed about fiftyfold in
    cyanide sensitivity. This does not measure neutral HCN inhibition on separated
    α₂ε₂.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: resolved-fractions
  kind: primary_source
  reference: PMID:11607176
  locator: PMC51428 printed pp. 3272–3276, Figures 1–4 and Tables 1–2 in the five
    page scans.
  snapshot_sha256: a18ac281f2a8a433d45d289ae65a49b8d4fb2564013e5e84fc6391e63b274650
  support: supports
  summary: The 89/19 kDa fraction oxidized CO with ferredoxin and reduced the 60/58
    kDa corrinoid pair. The pair contained factor III and iron–sulfur. The fractions
    lacked the 71 kDa chain. Their failure to restore exchange or synthesis has several
    possible explanations.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: fraction-zinc
  kind: primary_source
  reference: PMID:11607176
  locator: Printed p. 3274, Table 1, Zn column and αε versus αβγδε units.
  snapshot_sha256: a18ac281f2a8a433d45d289ae65a49b8d4fb2564013e5e84fc6391e63b274650
  support: supports
  summary: Zinc was present in the separated αε preparation as well as in the parent.
    Neither the different denominators nor the measurements themselves assign zinc
    a catalytic role.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: component-epr
  kind: primary_source
  reference: PMID:8380157
  locator: Printed pp. 325–329, Figures 1–4 and Discussion.
  snapshot_sha256: 6eda54f289d76ac0c1a657d71d76ed2452260ca18e47dae27ff2715151f16a27
  support: supports
  summary: EPR and spectroelectrochemistry resolve a base-off corrinoid and a low-potential
    Fe–S center in γδ. The spin count supports one center per pair. The study did
    not assign a nickel site to purified β.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: metal-center-kinetics
  kind: primary_source
  reference: PMID:8144565
  locator: Indexed abstract, rates, distinction between centers B and C, NiFeC adduct.
  snapshot_sha256: 1973a4220ee1bdbfc71b292bf7af6b85075624ab9545f7dd52e68896db896eeb
  support: supports
  summary: The authors distinguished the slow CO adduct signal from the CO oxidation
    site. The Fe–S and nickel results apply to a different component from the γδ EPR
    experiment.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: barkeri-net-products
  kind: primary_source
  reference: PMID:1939246
  locator: Indexed abstract, omission controls, HPLC, spectra, free CoA and carbonyl
    fate.
  snapshot_sha256: ed0e31d0d8da204f04e3a33b182f74906455dadf4f97b9131e9e77abc28385c7
  support: supports
  summary: With intact M. barkeri enzyme, acetyl-CoA and tetrahydrosarcinapterin,
    the product coeluted with authentic methylated pterin. The reaction yielded CoA
    and oxidized the carbonyl to CO₂. The authors did not assay terminal transfer
    to CoM in this comparison.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: cdh-sequence-regions
  kind: primary_source
  reference: PMID:8550451
  locator: Printed pp. 341–343, L155–157, L204–219 and L244–267 of the first extract.
  snapshot_sha256: 273f27d7f740a592d19c25007ce99acbf042cd1af740ae4ba77c1a6a314f0cb0
  support: supports
  summary: The U30484 region encodes δ and γ. The four-cysteine spacing favors γ as
    the Fe–S carrier. The authors treated the ligands as a proposal. The second extract
    below covers the experimental comparison in the same paper.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: separate-cdh-proteins
  kind: primary_source
  reference: DOI:10.1128/jb.178.2.340-346.1996
  locator: Further extract from PMID 8550451, pp. 344–345, L300–333 and L344–368,
    text for Figures 7 and 8.
  snapshot_sha256: 4f049e230c26e1278763c2121d00322b760c480b1c55cba37863e0a9502561be
  support: supports
  summary: Only reconstituted γ showed the Fe–S signature. Its cobalamin spectrum
    favored base-off binding. The amount bound to each chain was low and the added
    ligand differed from factor III. δ binding could be nonspecific. The authors withheld
    a firm assignment.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: cdh-abc-transcript
  kind: primary_source
  reference: PMID:8955306
  locator: Printed p. 6850, operon article at L149–165, and Figure 2 caption at L184–190
    in the archived search response.
  snapshot_sha256: 5fcab74ef61ac5bbd59f3b846df4eb0172f543cc643c7c4b80ae8b5093112a4f
  support: supports
  summary: Measured N termini identify CdhA, CdhB and CdhC. Four probes gave an 8.7
    kb RNA species. The co-occurring search result for a separate synthesis experiment
    is excluded from this interpretation.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: tm1-9c0s-contacts
  kind: database
  reference: DOI:10.2210/pdb9c0s/pdb
  locator: PDBx/mmCIF polymer sequences, _struct_ref, _struct_conn metal contacts,
    _atom_site elements and _chem_comp. Author chains A–D and E.
  snapshot_sha256: a27a2fc50b60e4719be060564851ee0e3c4663263ae6d34c040bea51687ee486
  support: supports
  summary: The α and ε chains match AF173830.4. β on E matches Q9V2Z4. The models
    place an XCC nickel contact at α Cys584 and assign SF4 and two nickel ions to
    each modeled β chain. No Zn atom or γδ polymer is modeled.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: tm1-9c0t-contacts
  kind: database
  reference: DOI:10.2210/pdb9c0t/pdb
  locator: PDBx/mmCIF polymer sequences, _struct_ref, _struct_conn metal contacts,
    _atom_site elements and _chem_comp. Author chains A–D and E and F.
  snapshot_sha256: f75b74d35b9732dbb22c750a2951052f1cf86486bb5b66c929b4a8822040b43f
  support: supports
  summary: The α and ε chains match AF173830.4. β on E and F matches Q9V2Z4. The models
    place an XCC nickel contact at α Cys584 and assign SF4 and two nickel ions to
    each modeled β chain. No Zn atom or γδ polymer is modeled.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: af173830-cdha
  kind: database
  reference: NCBIProtein:AAG53710.2
  locator: AF173830.4 operon, translated CDS cdhA, protein_id AAG53710.2.
  snapshot_sha256: 22eeb5aa973f82481227e2c4a832f54de1d127aadb4e18d152123a6314c11e68
  support: supports
  summary: The α translation and Q08368 share 568/806 identical residues per global
    alignment columns. The four translation references use one GenBank file. Differences
    preclude substituting the full sequence.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: af173830-cdhb
  kind: database
  reference: NCBIProtein:AAG53711.1
  locator: AF173830.4 operon, translated CDS cdhB, protein_id AAG53711.1.
  snapshot_sha256: 22eeb5aa973f82481227e2c4a832f54de1d127aadb4e18d152123a6314c11e68
  support: supports
  summary: The ε translation and P72020 share 137/170 identical residues per global
    alignment columns. The four translation references use one GenBank file. Differences
    preclude substituting the full sequence.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: af173830-cdhd
  kind: database
  reference: NCBIProtein:AAG53713.1
  locator: AF173830.4 operon, translated CDS cdhD, protein_id AAG53713.1.
  snapshot_sha256: 22eeb5aa973f82481227e2c4a832f54de1d127aadb4e18d152123a6314c11e68
  support: supports
  summary: The δ translation and Q50538 share 399/438 identical residues per global
    alignment columns. The four translation references use one GenBank file. Differences
    preclude substituting the full sequence.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: af173830-cdhe
  kind: database
  reference: NCBIProtein:AAG53714.1
  locator: AF173830.4 operon, translated CDS cdhE, protein_id AAG53714.1.
  snapshot_sha256: 22eeb5aa973f82481227e2c4a832f54de1d127aadb4e18d152123a6314c11e68
  support: supports
  summary: The γ translation and Q50539 share 402/468 identical residues per global
    alignment columns. The four translation references use one GenBank file. Differences
    preclude substituting the full sequence.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: pathway-q08368
  kind: database
  reference: UniProtKB:Q08368
  locator: Taxon, primary accession, EMBL cross-references, sequence and applicable
    binding features and cofactor citations.
  snapshot_sha256: 1f5df4e6ce22d9a693f154232431c2e08d1b011f5ccfbe1dc4bedfe64f682d59
  support: supports
  summary: The inferred α nickel site at Cys587 aligns with the Cys584 contact in
    Q9C4Z4.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: pathway-p72020
  kind: database
  reference: UniProtKB:P72020
  locator: Taxon, primary accession, EMBL cross-references, sequence and applicable
    binding features and cofactor citations.
  snapshot_sha256: 0a42f5fdb06887c2ec3c242eb248bdd78de6af12c67f3d9631028d58191c8577
  support: supports
  summary: This ε protein and Q9C4Z3 both have 170 residues and differ at 33 positions.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: pathway-p72021
  kind: database
  reference: UniProtKB:P72021
  locator: Taxon, primary accession, EMBL cross-references, sequence and applicable
    binding features and cofactor citations.
  snapshot_sha256: a7992a8e0246f00153846f5646723ccccda357dc6b9becfeba4b368d2f3e7de7
  support: supports
  summary: The β cofactor annotation cites the γδ study as experimental support. Four
    predicted cysteines are conserved in Q9V2Z4. The β sequences still differ at 47
    aligned residues and three gap positions.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: pathway-q50538
  kind: database
  reference: UniProtKB:Q50538
  locator: Taxon, primary accession, EMBL cross-references, sequence and applicable
    binding features and cofactor citations.
  snapshot_sha256: f2aa8b2ada0e874331e67c93db113f37b094546ea3980232f43d396e44dda282
  support: supports
  summary: The 436-residue U30484 δ sequence differs from the 437-residue AF173830.4
    product.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: pathway-q50539
  kind: database
  reference: UniProtKB:Q50539
  locator: Taxon, primary accession, EMBL cross-references, sequence and applicable
    binding features and cofactor citations.
  snapshot_sha256: 334fcb844f38686ae8f392e2ea227180e4d8b323820b7e2282be363a38b35ad3
  support: supports
  summary: The four cysteines at 18, 21, 26 and 43 are conserved in the AF173830.4
    γ translation. HAMAP assigns both cofactors by rule.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: delta-annotation
  kind: database
  reference: MetaCyc:CDHDMSARC-MONOMER
  locator: MetaCyc protein frame CDHDMSARC-MONOMER, comment and component context.
  snapshot_sha256: fc1acef4ebd070cc097d58ca17edf59642df8d1ac082dfb36a72f0570f95c0a8
  support: supports
  summary: The δ entry assigns factor III to this subunit.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: gamma-annotation
  kind: database
  reference: MetaCyc:CDHEMSARC-MONOMER
  locator: MetaCyc protein frame CDHEMSARC-MONOMER, comment and component context.
  snapshot_sha256: a0961c67dd7640a947acb94f2abe7b56d6c924f39dcde00c222787cd8f82f021
  support: supports
  summary: The γ entry assigns a four-iron cluster to this subunit.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: pair-annotation
  kind: database
  reference: MetaCyc:CPLX-442
  locator: MetaCyc protein frame CPLX-442, comment and component context.
  snapshot_sha256: 99a33c54885c4411756120a152f636be4a5a6088ef6f543904bf2703d6f08b0d
  support: supports
  summary: The component entry calls CdhE the corrinoid/Fe–S protein. It places acceptance
    from β and methyl transfer to the pterin at component level.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: acetyl-net-equation
  kind: primary_source
  reference: PMID:8626532
  locator: Printed p. 8352, reaction 1 and definition of Fd. Compare reaction 2 on
    the same page. / Printed p. 8352, reaction 2 with the CO dehydrogenase component.
    Read from the CO side for the acetate pathway.
  snapshot_sha256: 7e25e35c66ff682fd460ffec0755bb1a771ed6faa22afd3862e626b86d1bf58a
  support: supports
  summary: The overall equation uses two reduced ferredoxins, two protons, CO₂, methyl-H₄SPT
    and CoA for synthesis of acetyl-CoA, H₄SPT, water and two oxidized ferredoxins.
    Cleavage reads right to left. The equation leaves out the internal CO and corrinoid
    intermediates. The partial reaction relates CO₂, two protons and two electrons
    to CO and water. It does not name a ferredoxin species. The separate overall reaction
    specifies the reduced and oxidized ferredoxin terms.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: hydrogen-equilibrium
  kind: primary_source
  reference: PMID:7718564
  locator: Europe PMC MED, resultList.result[0].abstractText, synthesis with a carbonyl
    precursor, hydrogenases and the reconstitution comparison. / Europe PMC MED, resultList.result[0].abstractText,
    final complete equation and reported equilibrium constant.
  snapshot_sha256: dfa1a20b827dab7098c711f9fb228632d8145acd36b6b49aeaa860bd70bbe5a0
  support: supports
  summary: With H₂ as reductant, synthesis required ferredoxin. Only the hydrogenase
    able to reduce ferredoxin restored synthesis in the reconstitution test. The carbonyl
    precursor was bicarbonate or CO₂. This comparison concerns the synthesis direction.
    The reported H₂-coupled M. barkeri equilibrium uses H₂, CO₂, N5-methyl-H₄SPT and
    CoA for acetyl-CoA synthesis, releasing H₄SPT and water. Its equilibrium constant
    refers to the coupled system with H₂. Coenzyme M is outside the equation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: acetate-model-direction
  kind: primary_source
  reference: PMID:16024727
  locator: PMC1180775, Figure 1B–C and legend, fig1 image zpq0300589480001.jpg. Compare
    the blue and green arrows at Mtr. / PMC1180775, Introduction, acetoclastic pathway,
    Figure 1B legend and paragraph following Figure 1.
  snapshot_sha256: 5c80f2352425b63ed51a528174157fba80533f1335b9577f5321db557cac39c1
  support: supports
  summary: In panel B, the blue route passes from acetate through acetyl phosphate
    and acetyl-CoA. One branch runs through bound CO to CO₂. The other goes through
    methyl-H₄SPT to methyl-CoM. Panel C reverses the arrow at Mtr. Panel B does not
    draw a return arrow for free H₄SPT. The M. barkeri model transfers the acetyl
    methyl group to H₄SPT and then from methyl-H₄SPT to CoM by Mtr. The reverse Mtr
    step is assigned to methylotrophic metabolism. This is a pathway model.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: proteolysis-and-transfer
  kind: primary_source
  reference: PMID:8626532
  locator: Printed pp. 8355–8357, reaction 3 results, Figures 6–7 and accompanying
    text. / Printed pp. 8352, 8355–8357. Abstract, Figure 3 inset and caption, Figure
    5A and discussion of component 1.
  snapshot_sha256: 7e25e35c66ff682fd460ffec0755bb1a771ed6faa22afd3862e626b86d1bf58a
  support: supports
  summary: Methyl-H₄SPT lowered the 394 nm signal and increased the 456 nm signal
    of the reduced M. barkeri fraction. Excess H₄SPT reversed the change. HPLC measured
    the pterin ratio. The apparent equilibrium constant of 5.5 ± 0.3 at pH 7.5 refers
    to methylation of cobamide. Peak 1 from proteolyzed M. barkeri ACDS contained
    intact γ and fragments of δ. Cobamide was concentrated in that peak. This assayed
    fraction differs from the native M. thermophila γδ pair.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pterin-substituents
  kind: primary_source
  reference: PMID:8626532
  locator: Printed p. 8353, Figure 1, the N5 substituent and the amide-linked glutamate
    at the opposite end of the structure.
  snapshot_sha256: 7e25e35c66ff682fd460ffec0755bb1a771ed6faa22afd3862e626b86d1bf58a
  support: supports
  summary: The two tetrahydrosarcinapterins share the glutamate-containing side chain.
    Figure 1 identifies the substituent on N5 as H in the unmethylated form and CH₃
    in the methyl donor for reaction 3 as printed.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: reciprocal-transfer
  kind: primary_source
  reference: PMID:8626532
  locator: Printed p. 8353, reaction 3, and pp. 8356–8357, Figures 6 and 7. Compare
    the direction of the acetate pathway. / Printed p. 8357, component 1 discussion
    following Figures 6 and 7.
  snapshot_sha256: 7e25e35c66ff682fd460ffec0755bb1a771ed6faa22afd3862e626b86d1bf58a
  support: supports
  summary: The printed reaction consumes reduced cobamide protein, N5-methyl-H₄SPT
    and a proton to yield methylated cobamide protein and H₄SPT. Pterin methylation
    in the acetate pathway runs in the opposite direction. The equation assigns the
    proton. The titration did not count protons. The authors used reciprocal equilibrium
    constants for the two directions. They estimated about 50 H₄SPT per enzyme cobamide
    from recoveries and predicted about 91% methyl transfer to the pterin under their
    assumptions. The latter is an estimate for the cellular pool.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fraction-assignments
  kind: primary_source
  reference: PMID:8626532
  locator: Printed p. 8356, Figure 5A–C and caption. Compare the assignments for peaks
    1–3 in Figure 3 on p. 8355.
  snapshot_sha256: 7e25e35c66ff682fd460ffec0755bb1a771ed6faa22afd3862e626b86d1bf58a
  support: supports
  summary: The cobamide peak, CO oxidation peak and acetyltransferase peak separated.
    The second peak contained α and ε and the third contained truncated β. The assays
    used methyl viologen and a dephospho-CoA derivative for the last two activities
    respectively.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: radiochemical-donor
  kind: primary_source
  reference: PMID:1444718
  locator: Printed pp. 209–210, Materials and methods, donor preparation and assay
    of methyl-H₄MPT transfer to coenzyme M. / Printed pp. 210–211, radiochemical assay
    and Figure 1 with its legend.
  snapshot_sha256: d7525620350c501428c7dc0beaae6109042cb3358eec4ea49c7105ab428db422
  support: supports
  summary: The H₄MPT precursor came from M. thermoautotrophicum. The labeled methyl
    donor was made using M. barkeri extract. HPLC indicated recovery of more than
    95% of the added H₄MPT as methyl-H₄MPT. This preparation did not specify methyl-H₄SPT
    as substrate. The assay separated labeled methyl-CoM from labeled methyl-H₄MPT
    by selective binding to an anion exchanger. Figure 1 tracks loss of the labeled
    donor in acetate-grown Fusaro cell extract with CoM. The signal remained near
    its initial value without CoM.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fusaro-thiol-readout
  kind: primary_source
  reference: PMID:16024727
  locator: PMC1180775, Preparation of Cell Extracts, Methyltransferase Assays and
    Results on the loss of Mtr activity.
  snapshot_sha256: 5c80f2352425b63ed51a528174157fba80533f1335b9577f5321db557cac39c1
  support: supports
  summary: In Fusaro DSM 804 extracts, the indirect formaldehyde assay tracked depletion
    of free thiol using DTNB absorbance at 415 nm. The authors reported 27.7 ± 0.1
    in wild type and 0.4 ± 0.2 nmol/min/mg extract after mtr deletion. The readout
    does not identify the methylated pterin or directly resolve methyl-CoM.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fusaro-complementation
  kind: primary_source
  reference: PMID:16024727
  locator: PMC1180775, Growth Phenotypes, Table 1, Ac row, column headings and legend,
    and paragraph following the table. / PMC1180775, Results immediately before Growth
    Phenotypes, and Table 1, rows Ac and Me + Ac.
  snapshot_sha256: 5c80f2352425b63ed51a528174157fba80533f1335b9577f5321db557cac39c1
  support: supports
  summary: Wild type and the chromosomally complemented Fusaro strain grew on acetate
    alone. The mtrECDBAFGH deletion strain did not. The comparison tests an operon
    and the restoration of growth. The study did not report a complemented value for
    the indirect extract assay. The authors report retained methanol-dependent CoM
    methylation in mutant extracts as an activity control, with data not shown. Acetate
    plus methanol supported growth of the deletion strain. The phenotype differed
    on acetate alone.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: mixed-carbon-tracing
  kind: primary_source
  reference: PMID:16024727
  locator: PMC1180775, Results, Methane Production by M. barkeri Δmtr Cell Suspensions,
    first paragraph. Compare the substrate rows of Table 2. / PMC1180775, Table 3,
    Δmtr rows for methanol plus acetate. Compare the last three wild-type rows and
    the Results on labeled acetate.
  snapshot_sha256: 5c80f2352425b63ed51a528174157fba80533f1335b9577f5321db557cac39c1
  support: supports
  summary: The text reports no methane production by the mutant with acetate alone.
    Table 2 does not list a separate acetate-only row. This downstream phenotype cannot
    identify the individual carrier or establish a quantitative acetate-only rate.
    In mixed-substrate Δmtr suspensions, labeled methanol gave 98% labeled methane.
    Label on either acetate carbon gave less than 1% labeled methane. Methyl- and
    carboxyl-labeled acetate gave 36% and 62% labeled CO₂ respectively. These are
    product labeling percentages, not fractions of added acetate recovered.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: barkeri-donor-definition
  kind: database
  reference: MetaCyc:ENZRXN-362
  locator: /ptools-xml/Enzymatic-Reaction[@frameid="ENZRXN-362"]/common-name and synonym.
    / /ptools-xml/Enzymatic-Reaction[@frameid='ENZRXN-362']/enzyme[1] / /ptools-xml/Enzymatic-Reaction[@frameid='ENZRXN-362']/reaction[1]
  snapshot_sha256: 5aa0761465972304b9472a5940e471c409806ea697720e908d75ae1eaa952b2d
  support: supports
  summary: Both names specify methyl-H₄SPT as the donor and coenzyme M as the acceptor.
    The assigned molecular activity is more specific than a general role in methyl
    transfer. Native activity ENZRXN-362 names CPLX-322 as its enzyme; this is a source
    association with the stated characterization limits. Native activity ENZRXN-362
    points to issued reaction MTRMBARK-RXN; activity identity remains separate from
    that reaction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: strain-ms-structure
  kind: primary_source
  reference: PMID:6698019
  locator: Printed pp. 359, 361 and 364. Purification of sarcinapterin, L-glutamate
    determination and structure elucidation. Figures 1–2 and Table 2. / Figure 1,
    p. 360, and structure discussion, p. 364, bottom left to top right.
  snapshot_sha256: 41098e0206ba0db1b6d439fd287afab83a51b1ece2d6f8f66d1bd60429feb76e
  support: supports
  summary: Sarcinapterin from M. barkeri strain MS yielded one L-glutamate per molecule
    on hydrolysis. Methanopterin from M. thermoautotrophicum ΔH lacked that group.
    The parent compounds had identical UV–visible spectra but different HPLC retention
    times, 11.5 and 12.2 min respectively. The authors assigned extra NMR signals
    to glutamate and favored its amide linkage at the α-carboxyl of the hydroxyglutarate
    group. They characterized the parent pterin. The study did not determine the methyl
    donor in an Mtr assay.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: pterin-proton
  kind: database
  reference: MetaCyc:RXN-12908
  locator: /ptools-xml/Reaction[@frameid='RXN-12908']/right[3]
  snapshot_sha256: 6642ec01d83bea15afbe0679b04f6191e2ff0a57abe8f18d4b1fa6f49f04813b
  support: supports
  summary: Native right occurrence 3 is PROTON, coefficient 1; no compartment is supplied.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: cleavage-proton
  kind: database
  reference: MetaCyc:ACETYLSYNCLTH-RXN
  locator: /ptools-xml/Reaction[@frameid='ACETYLSYNCLTH-RXN']/left[3]
  snapshot_sha256: 2d498c7e3ef5d195d0debd506a8923df7816b2ce9d61e43daf3c9e06dd2e3237
  support: supports
  summary: Native left occurrence 3 is PROTON, coefficient 1; no compartment is supplied.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: h4spt-authority
  kind: authority
  reference: CHEBI:59924
  locator: $.ascii_name, $.chemical_data.charge, $.chemical_data.formula, $.default_structure.standard_inchi
    and $.default_structure.standard_inchi_key.
  snapshot_sha256: fe0b872924381d841931803d670f71b1d6e7a7213984096d39c8a5fee5671599
  support: supports
  summary: The entry identifies 5,6,7,8-tetrahydrosarcinapterin(4-). Its formula is
    C35H48N7O19P and its charge is -4. Its full standard InChI and key DOMRFGVDYQUXCH-HXBMNFMZSA-J
    match CPD-8, including stereochemistry and protonation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: h4spt-unification
  kind: database
  reference: MetaCyc:CPD-8
  locator: /ptools-xml/Compound[@frameid="CPD-8"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"]
    / /ptools-xml/Compound[@frameid="CPD-8"], inchi, inchi-key and cml/molecule, formalCharge,
    formula, atomArray and bondArray.
  snapshot_sha256: c317c68c1fa66c88ca5d7e3d74eeec6e2971ee9a79b422b1d122b8743ed5f2ef
  support: supports
  summary: The ChEBI unification link on CPD-8 gives CHEBI:59924. Its position among
    the children of the compound is 21. CPD-8 has formula C35H48N7O19P, charge -4
    and InChIKey DOMRFGVDYQUXCH-HXBMNFMZSA-J. The full atom list lacks the extra N-methyl
    carbon present in CPD-9.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: methyl-h4spt-authority
  kind: authority
  reference: CHEBI:64267
  locator: $.ascii_name, $.chemical_data.charge, $.chemical_data.formula, $.default_structure.standard_inchi
    and $.default_structure.standard_inchi_key.
  snapshot_sha256: 56ed533ff63a80621ff5a953d0647d5bb341f4e9c488f5ccb13f4903d71ccd61
  support: supports
  summary: The entry identifies 5-methyltetrahydrosarcinapterin(4-). Its formula is
    C36H50N7O19P and its charge is -4. Its full standard InChI and key DVZXLRSUEMKBID-XVKAKHOPSA-J
    match CPD-9, including stereochemistry and protonation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: methyl-h4spt-unification
  kind: database
  reference: MetaCyc:CPD-9
  locator: /ptools-xml/Compound[@frameid="CPD-9"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"]
    / /ptools-xml/Compound[@frameid="CPD-9"], inchi, inchi-key and cml/molecule, formalCharge,
    formula, atomArray and bondArray.
  snapshot_sha256: 29fee56dc8f8c3d15d476afefa82c8d7b32b24a0824c824f6978bcfd7504b7f5
  support: supports
  summary: The ChEBI unification link on CPD-9 gives CHEBI:64267. Its position among
    the children of the compound is 13. CPD-9 has formula C36H50N7O19P, charge -4
    and InChIKey DVZXLRSUEMKBID-XVKAKHOPSA-J. CML atom 3 is a terminal carbon bonded
    to nitrogen 43. This N-methyl group is absent in CPD-8.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: oxidation-protons
  kind: database
  reference: MetaCyc:1.2.7.4-RXN
  locator: /ptools-xml/Reaction[@frameid='1.2.7.4-RXN']/right[3]
  snapshot_sha256: b0d58d585c368325e1501dc8053af930553e39bad20bd0f24194e8fd3b067f57
  support: supports
  summary: Native right occurrence 3 is PROTON, coefficient 2; no compartment is supplied.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: methyl-com-unification
  kind: database
  reference: MetaCyc:Me-CoM
  locator: /ptools-xml/Compound[@frameid="Me-CoM"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"]
    / /ptools-xml/Compound[@frameid="Me-CoM"], inchi, inchi-key and cml/molecule,
    formalCharge, formula, atomArray and bondArray.
  snapshot_sha256: ea699fb7a269ab90c74d234739fffcea5398f26d6b30efde89d9b11bebbe538c
  support: supports
  summary: The ChEBI unification link on Me-CoM gives CHEBI:58286. Its position among
    the children of the compound is 20. Me-CoM has formula C3H7O3S2, charge -1 and
    InChIKey FGMRHOCVEPGURB-UHFFFAOYSA-M. CML atom 1 is a terminal carbon bonded to
    sulfur 7. The short SMILES omits the sulfonate and sulfur connectivity.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: methyl-com-authority
  kind: authority
  reference: CHEBI:58286
  locator: entries.CHEBI:58286 in the ChEBI 255 extract, rdfs:label and chemrof charge,
    generalized_empirical_formula, inchi_string and inchi_key_string.
  snapshot_sha256: c2b008f5b21770430ad90b3e7a32ecd644f152e4256198ae1ccfccde9a2997ea
  support: supports
  summary: The methyl-CoM(1-) entry gives formula C3H7O3S2 and charge -1. The full
    standard InChI and key FGMRHOCVEPGURB-UHFFFAOYSA-M agree with Me-CoM.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: reverse-assay-scope
  kind: primary_source
  reference: PMID:1444718
  locator: Printed p. 213, Catalytic properties, paragraph preceding the activation
    studies. / Printed pp. 212–213, Catalytic properties, Figure 3 and specificity
    discussion.
  snapshot_sha256: d7525620350c501428c7dc0beaae6109042cb3358eec4ea49c7105ab428db422
  support: supports
  summary: The investigators did not detect labeled methyl-H₄MPT formation from labeled
    methyl-CoM and H₄MPT in their reverse assays. They also reported no isotope exchange
    between the two methylated compounds. The pterin tested was a methanopterin. The
    detailed kinetics used the gelatinous membrane fraction from methanol-grown cells.
    The apparent Km for CoM was 250 µM. The other thiols tested did not substitute
    for CoM. This comparison tested the acceptor.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: acetyl-pterin-product
  kind: primary_source
  reference: PMID:1939246
  locator: Europe PMC MED record, resultList.result[0].abstractText, component omission
    controls and pterin product analysis.
  snapshot_sha256: ed0e31d0d8da204f04e3a33b182f74906455dadf4f97b9131e9e77abc28385c7
  support: supports
  summary: With the intact M. barkeri complex, the spectral response depended on acetyl-CoA,
    tetrahydrosarcinapterin and enzyme. The product coeluted with authentic methylated
    tetrahydrosarcinapterin and had the expected UV–visible spectrum.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: com-unification
  kind: database
  reference: MetaCyc:CoM
  locator: /ptools-xml/Compound[@frameid="CoM"]/dblink[dblink-db="CHEBI" and dblink-relationship="unification"]
    / /ptools-xml/Compound[@frameid="CoM"], inchi, inchi-key and cml/molecule, formalCharge,
    formula, atomArray and bondArray.
  snapshot_sha256: 13ec2365981e3461517e98be66dd38f84df7b33ef92df55cf722535cb75428e8
  support: supports
  summary: The ChEBI unification link on CoM gives CHEBI:58319. Its position among
    the children of the compound is 25. CoM has formula C2H5O3S2, charge -1 and InChIKey
    ZNEWHQLOPFWXOF-UHFFFAOYSA-M. The full structure includes the thiol side chain.
    Its short SMILES is just a placeholder.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: com-authority
  kind: authority
  reference: CHEBI:58319
  locator: entries.CHEBI:58319 in the ChEBI 255 extract, rdfs:label and chemrof charge,
    generalized_empirical_formula, inchi_string and inchi_key_string.
  snapshot_sha256: c2b008f5b21770430ad90b3e7a32ecd644f152e4256198ae1ccfccde9a2997ea
  support: supports
  summary: The coenzyme M(1-) entry gives formula C2H5O3S2 and charge -1. The full
    standard InChI and key ZNEWHQLOPFWXOF-UHFFFAOYSA-M agree with CoM.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: barkeri-membrane-annotation
  kind: database
  reference: MetaCyc:CPLX-322
  locator: /ptools-xml/Protein[@frameid="CPLX-322"]/comment[1] / /ptools-xml/Protein[@frameid='CPLX-322']/species[1]
    / /ptools-xml/Protein[@frameid='CPLX-322']/location[1] / /ptools-xml/Protein[@frameid='CPLX-322']/has-go-term[1]
  snapshot_sha256: 8c4b0081364c2a3ffa271f32b844a21bcedbd31b4e59ef1974d073cff23e68e1
  support: supports
  summary: The entry describes incomplete characterization of the M. barkeri enzyme
    and refers to other organisms for the eight-subunit composition. The own enzyme
    object assigns CPLX-322 to TAX-2208; exact strain and preparation are not inferred
    from species alone. Native protein CPLX-322 has membrane location. This does not
    assign membrane side, material compartments or transport stoichiometry. The source
    also points to GO:0016020 (membrane); term identity does not itself demonstrate
    localization or side.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fusaro-fractions
  kind: primary_source
  reference: PMID:1444718
  locator: Printed p. 211, Localization and partial purification, acetate-grown M.
    barkeri. Contrast Table 1 on p. 212. / Printed p. 212, Methanol-grown M. barkeri
    and Table 1. Compare acetate-grown cells on p. 211.
  snapshot_sha256: d7525620350c501428c7dc0beaae6109042cb3358eec4ea49c7105ab428db422
  support: supports
  summary: The purified dense membrane fraction from acetate-grown Fusaro gave 608
    mU/mg compared with 43 mU/mg in the corresponding extract. The assay did not require
    the soluble fraction. Multiple polypeptides remained. Table 1 concerns methanol-grown
    cells. In the methanol-grown preparation the final gelatinous pellet had 714 mU/mg
    for methyl-H₄MPT transfer to CoM. The crude extract in the same table had 51 mU/mg.
    This is a different comparison from the reported dense fraction of acetate-grown
    cells.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: thermophila-source-organism
  kind: database
  reference: MetaCyc:CPLX-481
  locator: /ptools-xml/Protein[@frameid='CPLX-481']/species[1]
  snapshot_sha256: 89f196e02bfd2861aea8d410c392f31b98a87721894a3fdb98442a249043d8ac
  support: supports
  summary: The own enzyme object assigns CPLX-481 to TAX-2210; exact strain and preparation
    are not inferred from species alone.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: fusaro-figure
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d63c/1180775/176c6baa67cc/zpq0300589480001.jpg
  locator: PMC1180775, Figure 1, original color image, panels A–C, particularly the
    blue pathway in B.
  snapshot_sha256: f37defcfc14054198c08965b70ca7f61a92638125bdef66c7bba64b0d4ffccfe
  support: supports
  summary: Panel B places Mtr after methylation of H₄SPT on the acetate branch. The
    diagram distinguishes this transfer from the reverse direction in C. It does not
    depict a separate return arrow for H₄SPT or report a direct measurement of the
    donor.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: beta-version-crosscheck
  kind: authority
  reference: https://www.ncbi.nlm.nih.gov/protein/AAD51814.3
  locator: GenPept AAD51814.3, CDS from AF173830.4, ORIGIN, residues 1–472.
  snapshot_sha256: 4c774500ce46cdff4b429585f22ac52b19975b99d1a9fd39f27804888a169c6b
  support: supports
  summary: The 472-residue sequence agrees with Q9V2Z4. The 469-residue P72021 sequence
    represents a different source. The current translation cannot identify the residue
    at position 283 in the historical experimental construct.
  accessed_at: '2026-12-20T06:47:42.800012Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The acetate graph distinguishes formation of methylated tetrahydrosarcinapterin
    by the M. barkeri acetyl-CoA decarbonylase/synthase complex from its proposed
    use by Mtr. The Fusaro membrane assay supplied methylated tetrahydromethanopterin.
    The specific enzyme assignment and reaction location for the glutamate-containing
    donor remain predictions.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  evidence_ids:
  - native
  - acetyl-net-equation
  - hydrogen-equilibrium
  - acetate-model-direction
  - proteolysis-and-transfer
  - pterin-substituents
  - reciprocal-transfer
  - fraction-assignments
  - radiochemical-donor
  - fusaro-thiol-readout
  - fusaro-complementation
  - mixed-carbon-tracing
  - barkeri-donor-definition
  - strain-ms-structure
  - pterin-proton
  - cleavage-proton
  - h4spt-authority
  - h4spt-unification
  - methyl-h4spt-authority
  - methyl-h4spt-unification
  - oxidation-protons
  - methyl-com-unification
  - methyl-com-authority
  - reverse-assay-scope
  - acetyl-pterin-product
  - com-unification
  - com-authority
  - barkeri-membrane-annotation
  - fusaro-fractions
  - thermophila-source-organism
  - fusaro-figure
  - beta-version-crosscheck
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The intact complex produced methyl-H₄SPT. The separated cobamide fraction
    supports reversible transfer between the pterin and the protein. Reversing the
    published synthesis equations gives the cleavage direction in the record. CO and
    both corrinoid states cancel. The formal reaction with coenzyme M conserves the
    atoms and the net charge of −5. In Fusaro the fractionation supports membrane
    association. The operon deletion and growth rescue support a role in acetate metabolism.
    Four MetaCyc unification links agree with the ChEBI formulas, charges and full
    standard InChIs. The short structure strings alone cannot distinguish the two
    pterins. In strain MS the hydrolysis products and chromatography distinguished
    sarcinapterin from methanopterin despite their identical UV–visible spectra. The
    Fusaro study measured free thiol indirectly. Its figure gives a pathway model.
    The complemented strain recovered growth, but the study did not report a corresponding
    assay of donor identity.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  evidence_ids:
  - native
  - acetyl-net-equation
  - hydrogen-equilibrium
  - acetate-model-direction
  - proteolysis-and-transfer
  - pterin-substituents
  - reciprocal-transfer
  - fraction-assignments
  - radiochemical-donor
  - fusaro-thiol-readout
  - fusaro-complementation
  - mixed-carbon-tracing
  - barkeri-donor-definition
  - strain-ms-structure
  - pterin-proton
  - cleavage-proton
  - h4spt-authority
  - h4spt-unification
  - methyl-h4spt-authority
  - methyl-h4spt-unification
  - oxidation-protons
  - methyl-com-unification
  - methyl-com-authority
  - reverse-assay-scope
  - acetyl-pterin-product
  - com-unification
  - com-authority
  - barkeri-membrane-annotation
  - fusaro-fractions
  - thermophila-source-organism
  - fusaro-figure
  - beta-version-crosscheck
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep the methyl donor and native γδ cofactor findings open. The membrane
    fraction, genetic comparison and named activity provide complementary evidence
    for Mtr with different limits. The proteolyzed M. barkeri fraction does not settle
    occupancy on either M. thermophila chain. The resolved distinction between the
    two β lineages remains supported.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  evidence_ids:
  - native
  - acetyl-net-equation
  - hydrogen-equilibrium
  - acetate-model-direction
  - proteolysis-and-transfer
  - pterin-substituents
  - reciprocal-transfer
  - fraction-assignments
  - radiochemical-donor
  - fusaro-thiol-readout
  - fusaro-complementation
  - mixed-carbon-tracing
  - barkeri-donor-definition
  - strain-ms-structure
  - pterin-proton
  - cleavage-proton
  - h4spt-authority
  - h4spt-unification
  - methyl-h4spt-authority
  - methyl-h4spt-unification
  - oxidation-protons
  - methyl-com-unification
  - methyl-com-authority
  - reverse-assay-scope
  - acetyl-pterin-product
  - com-unification
  - com-authority
  - barkeri-membrane-annotation
  - fusaro-fractions
  - thermophila-source-organism
  - fusaro-figure
  - beta-version-crosscheck
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  evidence_ids:
  - projection
findings:
- finding_id: sarcinapterin-mtr
  issue_key: methanogenesis-from-acetate-20261212-sarcinapterin-mtr
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Confirm turnover of chemically identified methyl-H4SPT by a matched Methanosarcina
    Mtr preparation
  description: The M. barkeri complex produced methyl-H₄SPT upstream. Strain MS contains
    the glutamate-bearing pterin. The direct Fusaro membrane assay used methyl-H₄MPT
    prepared from a different organism’s precursor. The operon experiment measured
    thiol depletion and restored growth on acetate. Its pathway diagram and the named
    MetaCyc activity specify methyl-H₄SPT, but neither measurement establishes methyl-CoM
    production from that identified donor. The TM-1 assay used a corrinoid analog
    upstream of Mtr.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  field_paths:
  - mechanistic_edges[id=native-021]
  - mechanistic_edges[id=native-031]
  - mechanistic_edges[id=native-052]
  - mechanistic_edges[id=native-053]
  - mechanistic_edges[id=native-054]
  - mechanistic_edges[id=native-055]
  - mechanistic_edges[id=native-074]
  - mechanistic_edges[id=methyl-h4spt-to-mtr]
  - mechanistic_edges[id=native-075]
  - mechanistic_edges[id=native-029]
  - mechanistic_edges[id=native-030]
  - mechanistic_edges[id=native-032]
  - mechanistic_edges[id=fusaro-mtr-reaction-location]
  evidence_ids:
  - native
  - acetate-carbon
  - pathway-orientation
  - carrier-cycle
  - barkeri-interconversion
  - fusaro-operon
  - fusaro-membrane
  - strain-ms-pterin
  - mazei-transport-comparator
  - barkeri-metacyc-activity
  - explicit-source-predictions
  - predecessor
  - source-bindings
  - barkeri-net-products
  - tm1-ordered-codh-acs
  - acetyl-net-equation
  - hydrogen-equilibrium
  - acetate-model-direction
  - proteolysis-and-transfer
  - pterin-substituents
  - reciprocal-transfer
  - fraction-assignments
  - radiochemical-donor
  - fusaro-thiol-readout
  - fusaro-complementation
  - mixed-carbon-tracing
  - barkeri-donor-definition
  - strain-ms-structure
  - pterin-proton
  - cleavage-proton
  - h4spt-authority
  - h4spt-unification
  - methyl-h4spt-authority
  - methyl-h4spt-unification
  - oxidation-protons
  - methyl-com-unification
  - methyl-com-authority
  - reverse-assay-scope
  - acetyl-pterin-product
  - com-unification
  - com-authority
  - barkeri-membrane-annotation
  - fusaro-fractions
  - thermophila-source-organism
  - fusaro-figure
  normalization_reason: The predicted transfer records the proposed substrate explicitly
    while preserving the distinction between a measured reaction with methyl-H4MPT
    and the proposed methyl-H4SPT reaction.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001121Z-methanogenesis-acetate-causal-graph
    finding_id: sarcinapterin-mtr
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-acetate-methanogenesis-mtr-preparations
    finding_id: sarcinapterin-mtr
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-acetate-metal-and-presumed-mtr
    finding_id: sarcinapterin-mtr
  - repository: CultureBotAI/PathwayMech
    review_id: 20261216T220259Z-acetate-activation
    finding_id: sarcinapterin-mtr
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T073148Z-thermophila-acds-metal-and-carrier-evidence
    finding_id: sarcinapterin-mtr
- finding_id: cdh-cofactor-assignment
  issue_key: methanogenesis-from-acetate-20261212-cdh-cofactor-assignment
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Locate the native corrinoid and iron–sulfur centers within the M. thermophila
    γδ pair
  description: The native γδ pair contained factor III and a low-potential Fe–S center.
    The cysteine motif and the separately reconstituted proteins favor γ for the cluster.
    Base-off binding also favors γ for factor III. The individual δ entry conflicts
    with that placement. Both preparations bound substoichiometric hydroxocobalamin
    and neither structure includes γδ. Individual native occupancy is unresolved.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  field_paths:
  - mechanistic_edges[id=native-067]
  - mechanistic_edges[id=native-068]
  - mechanistic_edges[id=thermophila-cdhd1]
  - mechanistic_edges[id=thermophila-cdhe1]
  - mechanistic_edges[id=acds-methyl-carrier]
  - mechanistic_edges[id=acds-carrier-return]
  - mechanistic_edges[id=native-048]
  - mechanistic_edges[id=native-049]
  - mechanistic_edges[id=codh-corrinoid-acceptor]
  - mechanistic_edges[id=codh-corrinoid-reduction]
  - mechanistic_edges[id=cdhe-iron-sulfur]
  - mechanistic_edges[id=cdhe-corrinoid]
  - mechanistic_edges[id=cdhd-corrinoid]
  evidence_ids:
  - native
  - carrier-cycle
  - cdh-de-identities
  - issuer-g-359
  - issuer-g-360
  - barkeri-interconversion
  - tm1-ordered-codh-acs
  - acetivorans-preprint-template
  - predecessor
  - source-bindings
  - resolved-fractions
  - component-epr
  - cdh-sequence-regions
  - separate-cdh-proteins
  - pair-annotation
  - gamma-annotation
  - delta-annotation
  - pathway-q50538
  - pathway-q50539
  - af173830-cdhd
  - af173830-cdhe
  - tm1-9c0s-contacts
  - tm1-9c0t-contacts
  - proteolysis-and-transfer
  - fraction-assignments
  - reciprocal-transfer
  normalization_reason: Knowing the subunit identities and the two carrier states
    does not establish cofactor occupancy on either individual chain.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001121Z-methanogenesis-acetate-causal-graph
    finding_id: cdh-cofactor-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-acetate-methanogenesis-mtr-preparations
    finding_id: cdh-cofactor-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-acetate-metal-and-presumed-mtr
    finding_id: cdh-cofactor-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261216T220259Z-acetate-activation
    finding_id: cdh-cofactor-assignment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T073148Z-thermophila-acds-metal-and-carrier-evidence
    finding_id: cdh-cofactor-assignment
- finding_id: beta-construct-equivalence
  issue_key: methanogenesis-from-acetate-20261212-beta-construct-equivalence
  category: evidence
  severity: minor
  status: resolved
  certainty: confirmed
  title: Distinguish the AF173830 experimental beta from pathway-linked P72021
  description: The experimental construction and the native structural beta trace
    to the AF173830 lineage. The 469-residue U66032/P72021 source pointer is a different
    protein. The historical and current AF173830 translations differ at one site in
    the assayed segment. Surrogate-donor synthesis, partial acetyl transfer, intact-complex
    exchange and physiological forward cleavage are independently scoped. The deposited
    metal contacts are on Q9V2Z4. The EPR paper cited by P72021 concerns γδ and cannot
    verify the isolated β site.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  field_paths:
  - mechanistic_edges[id=native-050]
  - mechanistic_edges[id=native-051]
  - mechanistic_edges[id=native-073]
  - mechanistic_edges[id=thermophila-cdhc1]
  - mechanistic_edges[id=cdh-beta-iron-sulfur]
  evidence_ids:
  - native
  - issuer-g-358
  - cdh-abc-identities
  - tm1-experimental-lineage
  - ocm12-operon-and-peptides
  - tm1-ordered-codh-acs
  - current-structural-beta
  - published-era-cdhc
  - revised-cdhc
  - predecessor
  - source-bindings
  - component-epr
  - pathway-p72021
  - tm1-9c0s-contacts
  - tm1-9c0t-contacts
  - beta-version-crosscheck
  normalization_reason: The source gene page confirms the P72021 pointer. It remains
    distinct from the AF173830-derived β preparation used for the assay.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001121Z-methanogenesis-acetate-causal-graph
    finding_id: beta-construct-equivalence
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-acetate-methanogenesis-mtr-preparations
    finding_id: beta-construct-equivalence
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-acetate-metal-and-presumed-mtr
    finding_id: beta-construct-equivalence
  - repository: CultureBotAI/PathwayMech
    review_id: 20261216T220259Z-acetate-activation
    finding_id: beta-construct-equivalence
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T073148Z-thermophila-acds-metal-and-carrier-evidence
    finding_id: beta-construct-equivalence
  disposition_reason: The 2003 construction paper identifies the AF173830 parent,
    and the 2005 preparation and native TM-1 structures independently support that
    lineage. U66032/P72021 differs across the sequence. The mechanistic edges now
    restrict functional observations to the assayed preparations and preserve the
    within-lineage version ambiguity.
actions:
- action_id: resolve-sarcinapterin-mtr
  description: Look for a Methanosarcina study that identifies the methylated pterin
    chemically and measures methyl-CoM formation with the same Mtr preparation. Distinguish
    H₄SPT from H₄MPT, link strain and fraction to the measurement, and keep the genetic
    and fractionation results separate.
  finding_ids:
  - sarcinapterin-mtr
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
  acceptance_checks:
  - Use inspected primary methods/results with exact organism and construct context.
  - Retain contradictory evidence and source history until the conflict is resolved.
  - Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from
    source association alone.
- action_id: resolve-cdh-cofactor-assignment
  description: Seek a native M. thermophila preparation that distinguishes factor
    III and Fe–S occupancy on γ and δ with chain-specific evidence. Keep the low-occupancy
    hydroxocobalamin experiments separate from the native measurements.
  finding_ids:
  - cdh-cofactor-assignment
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
  acceptance_checks:
  - Use inspected primary methods/results with exact organism and construct context.
  - Retain contradictory evidence and source history until the conflict is resolved.
  - Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from
    source association alone.
- action_id: resolve-beta-construct-equivalence
  description: Retain the resolved distinction between P72021 and the AF173830-derived
    experimental β protein, including the uncertainty at residue 283.
  finding_ids:
  - beta-construct-equivalence
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained pathway record
  acceptance_checks:
  - Use inspected primary methods/results with exact organism and construct context.
  - Retain contradictory evidence and source history until the conflict is resolved.
  - Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from
    source association alone.
limitations:
- The 1990 and 1993 scans establish protein detection, gene assignment and chemical
  inhibition at different levels. The historical description of monomeric Pta does
  not resolve native assembly in the cell. The 2005 and 2006 wild-type recombinant
  measurements have separate preparation qualifiers.
- The 2026 WWM60 activation study measures joint enzyme dependence. Its complementation
  assays do not determine inter-enzyme channeling or identify the pterin used by Mtr.
- The deletion removes an operon. Loss of indirect activity and growth rescue do not
  identify an isolated subunit or structurally characterize the endogenous pterin.
- The purified membrane fraction retains multiple polypeptides. The original radiochemical
  experiment measured labeled methyl-H4MPT turnover. The pterin from a strain MS HPLC
  experiment was supplied from Marburg.
- The sodium-coupling values and ether-lipid system belong to M. mazei Gö1 DSM 3647.
  The Fusaro experiments do not assign sodium stoichiometry, membrane side or transport
  to the M. thermophila association.
- The exact residue at position 283 in the experimental plasmid remains unverified
  against the public sequence versions. The restored 2003 methods identify the source
  lineage. The current cryo-EM polymer sequence supplies an independent comparison.
- Modeled CO and the calculated carbonyl path have structural support. Its transit,
  nickel redox states, the native thermophila gamma/delta cofactor distribution, and
  turnover of chemically identified methyl-H4SPt by the terminal Mtr remain separate
  experimental questions.
- The separate July 2026 M. acetivorans ACDS structural study was assessed as a preprint.
  Its crosslinks and template-based placements cannot locate native M. thermophila
  cofactors.
- The intact M. barkeri product analysis, native Pta study and Ni/Fe–S kinetic comparison
  are supported here at abstract level. Their endpoint measurements and preparation
  assignments are used within those limits.
- The α, ε and β polymer sequences match the corresponding AF173830.4 translations.
  The organism appears in the PDB files. The paper supplies the strain. The structures
  do not establish full-particle copy number, catalytic zinc, or the exact pathway-linked
  protein sequences.
- Native CO-dependent corrinoid reduction and methyl donation by the reduced carrier
  involve distinct experiments. Chemical methylation used methyl iodide. No specific
  electron-transfer path through an individual cluster is assigned.
- The complete PMC article and the original Figure 1 now supplement the previous genetic
  study extract. They describe one study. The acetate-only methane observation is
  in the narrative. Table 2 has no separate acetate-only row. The mixed-substrate
  isotope distributions cannot identify a methyl donor at Mtr.
- The strain MS and Fusaro membrane comparisons and the M. barkeri interconversion
  paper were read as preserved PDFs. The two earlier CdhD and CdhE extracts belong
  to one publication. Its second extract includes figure text without the original
  image pixels.
- The H₂-coupled equilibrium study is available here as a truncated author abstract.
  Only its stated requirements and overall reaction were used. The estimate for transfer
  to the pterin in the fractionation paper depends on an assumed pool ratio. The detected
  cobamide fraction contained intact γ and fragments of δ.
- The structural paper compared strain MS with a methanopterin reference from strain
  ΔH. It favored the α linkage. These observations do not identify the donor in Fusaro
  extracts. Formal cancellation of H₄SPT and CoA does not establish physical return
  between the enzymes.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261219T073148Z-thermophila-acds-metal-and-carrier-evidence
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The substrate used to assay the membrane fraction differs from the methylated pterin
  produced by the acetyl-CoA complex. The four exact chemical mappings preserve that
  distinction. The two β lineages remain separate.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
