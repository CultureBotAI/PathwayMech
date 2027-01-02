# Scientific successor review of methanogenesis from acetate

- Review: 20261216T220259Z-acetate-activation
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-16T22:02:52.966479Z
- Finished UTC: 2026-12-16T22:02:59.258043Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The graph now traces acetate through acetyl phosphate and acetyl-CoA, then follows methyl transfer and carrier regeneration within ACDS. Seven M. thermophila genes map to their products. The terminal methyl-H4SPT link remains predicted and cofactor placement within γδ remains open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 96fbbb15673cd534fa1edeb4640d4e5d3cb3dea3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:METH-ACETATE-PWY | data/pathways/methanogenesis-from-acetate.yaml | maintained | methanogenesis from acetate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/acetate-activation-1216/kgx | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:METH-ACETATE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:METH-ACETATE-PWY | 8422 passed, 3 skipped, 22 warnings in 9198.00s (2:33:18) |
| git diff --check | passed | True | MetaCyc:METH-ACETATE-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:METH-ACETATE-PWY.

The graph now traces acetate through acetyl phosphate and acetyl-CoA, then follows methyl transfer and carrier regeneration within ACDS. Seven M. thermophila genes map to their products. The terminal methyl-H4SPT link remains predicted and cofactor placement within γδ remains open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:METH-ACETATE-PWY.

The observed substrate and product pairs agree with the selected direction of each reversible reaction. The carrier return closes the ACDS methyl-transfer cycle. Acetate activation in Methanothrix remains distinct. The extract, purified recombinant enzyme and complementation studies answer different questions. MetaCyc reciprocal links and gene pages identify the seven products. The N-terminal assignments support the five complex subunits. No assay here measures continuous pathway flux to methane.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: MetaCyc:METH-ACETATE-PWY.

Two major questions remain open. The exact pterin donor for the terminal transfer needs a matched assay, and the γδ proteins need direct evidence of native cofactor placement. The β construct distinction remains resolved.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:METH-ACETATE-PWY.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### sarcinapterin-mtr: Confirm turnover of chemically identified methyl-H4SPT by a matched Methanosarcina Mtr preparation

major / open / confirmed; issue key: methanogenesis-from-acetate-20261212-sarcinapterin-mtr.

The pathway and carbon-flow models propose a methylated pterin between ACDS and Mtr. In M. barkeri Fusaro, the direct assay used methyl-H4MPT and the genetic assay inferred an endogenous donor. The matched methyl-H4SPT reaction and the presumed M. thermophila catalyst remain unconfirmed.

### cdh-cofactor-assignment: Locate the native corrinoid and iron–sulfur centers within the M. thermophila γδ pair

major / open / confirmed; issue key: methanogenesis-from-acetate-20261212-cdh-cofactor-assignment.

The gene records and N termini identify δ and γ. The methyl-transfer scheme assigns a carrier to the pair. The barkeri fraction, the thermophila structures lacking γδ and template-based acetivorans placements do not resolve conflicting subunit annotations for the native thermophila cofactors.

### beta-construct-equivalence: Distinguish the AF173830 experimental beta from pathway-linked P72021

minor / resolved / confirmed; issue key: methanogenesis-from-acetate-20261212-beta-construct-equivalence.

The experimental construction and the native structural beta trace to the AF173830 lineage. The 469-residue U66032/P72021 source pointer is a different protein. The historical and current AF173830 translations differ at one site in the assayed segment. Surrogate-donor synthesis, partial acetyl transfer, intact-complex exchange and physiological forward cleavage are independently scoped.

Disposition: The 2003 construction paper identifies the AF173830 parent, and the 2005 preparation and native TM-1 structures independently support that lineage. U66032/P72021 differs across the sequence. The mechanistic edges now restrict functional observations to the assayed preparations and preserve the within-lineage version ambiguity.

## Recommended Actions And Acceptance Checks

### resolve-sarcinapterin-mtr

Seek evidence for methyl-CoM production from chemically identified methyl-H4SPT with a matched Methanosarcina preparation. Keep species and donor identity explicit.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

### resolve-cdh-cofactor-assignment

Compare the native M. thermophila γ and δ sequences with direct structural or spectroscopic evidence that distinguishes their cofactors. Keep reconstitution results separate.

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
| native | data/pathways/methanogenesis-from-acetate.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 102 top-level edges and 133 references. The six reversible reactions retain their source orientation. The graph now follows acetate activation, carrier return in ACDS and predicted methyl supply to Mtr. |
| predecessor | reviews/structured/20261215T214147Z-acetate-metal-and-presumed-mtr/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Two major questions remain open. The exact pterin donor for the terminal transfer needs a matched assay, and the γδ proteins need direct evidence of native cofactor placement. The β construct distinction remains resolved. |
| projection | Final generated record page and KGX export for MetaCyc:METH-ACETATE-PWY; .temp/causal-graphs-2026-12-10/acetate-activation-1216/final-projection-reading.json and .temp/causal-graphs-2026-12-10/acetate-activation-1216/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/acetate-activation-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The observed substrate and product pairs agree with the selected direction of each reversible reaction. The carrier return closes the ACDS methyl-transfer cycle. Acetate activation in Methanothrix remains distinct. |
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

## Limits And Additional Notes

- The 1990 and 1993 scans establish protein detection, gene assignment and chemical inhibition at different levels. The historical description of monomeric Pta does not resolve native assembly in the cell. The 2005 and 2006 wild-type recombinant measurements have separate preparation qualifiers.
- The 2026 WWM60 activation study measures joint enzyme dependence. Its complementation assays do not determine inter-enzyme channeling or identify the pterin used by Mtr.
- The deletion removes an operon. Loss of indirect activity and growth rescue do not identify an isolated subunit or structurally characterize the endogenous pterin.
- The purified membrane fraction retains multiple polypeptides. The original radiochemical experiment measured labeled methyl-H4MPT turnover. The pterin from a strain MS HPLC experiment was supplied from Marburg.
- The sodium-coupling values and ether-lipid system belong to M. mazei Gö1 DSM 3647. The Fusaro experiments do not assign sodium stoichiometry, membrane side or transport to the M. thermophila association.
- The 2005 selected snapshot is derived from text of printed page 10666 of the original paper, with available line locations. The preserved original bytes for the 1989, 1992 and 1996 studies are PDFs.
- The exact residue at position 283 in the experimental plasmid remains unverified against the public sequence versions. The restored 2003 methods identify the source lineage. The current cryo-EM polymer sequence supplies an independent comparison.
- Modeled CO and the calculated carbonyl path have structural support. Its transit, nickel redox states, the native thermophila gamma/delta cofactor distribution, and turnover of chemically identified methyl-H4SPt by the terminal Mtr remain separate experimental questions.
- The separate July 2026 M. acetivorans ACDS structural study was assessed as a preprint. Its crosslinks and template-based placements cannot locate native M. thermophila cofactors.
- The acetate activation studies distinguish enzyme activity, protein detection and growth. The pathway stops at methyl-CoM.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T220259Z-acetate-activation
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of methanogenesis from acetate
started_at: '2026-12-16T22:02:52.966479Z'
finished_at: '2026-12-16T22:02:59.258043Z'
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
summary: The graph now traces acetate through acetyl phosphate and acetyl-CoA, then
  follows methyl transfer and carrier regeneration within ACDS. Seven M. thermophila
  genes map to their products. The terminal methyl-H4SPT link remains predicted and
  cofactor placement within γδ remains open.
source:
  git_revision: 96fbbb15673cd534fa1edeb4640d4e5d3cb3dea3
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 3a96651751b5a91e17efdc683c503bc1ad53333cfe2a80316a18f1793b01ce07
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: f0d47ab5ae043f0b73ed3e546ba6254938dd8c01ca84830c44f3dc8eedcd39df
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 15f7e5acedd2276d9fdccdc1b22b0734592c5284570bf02cb79da6fbab0e5306
    role: context
  - path: data/pathways/methanogenesis-from-acetate.yaml
    sha256: d1b240736215ec51912a1e9ea76bcdb9738150edd475c617e7971198956d32a3
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/acetate-activation-application.json
    sha256: 3b547b8b9dad91ae039a5ca3467ec3f05c9778c7e701c2c73bb76d9af99e5143
    role: context
  - path: reviews/structured/20261215T214147Z-acetate-metal-and-presumed-mtr/review.yaml
    sha256: aff67bce51232231071610df8a151f48b25032140e314d2de47247b0acddd6ce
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
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/acetate-activation-1216/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/acetate-activation-1216/kgx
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
  summary: 8422 passed, 3 skipped, 22 warnings in 9198.00s (2:33:18)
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
  accessed_at: '2026-12-16T22:02:59.258043Z'
  support: supports
  snapshot_sha256: d1b240736215ec51912a1e9ea76bcdb9738150edd475c617e7971198956d32a3
  summary: The record has 102 top-level edges and 133 references. The six reversible
    reactions retain their source orientation. The graph now follows acetate activation,
    carrier return in ACDS and predicted methyl supply to Mtr.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-acetate-metal-and-presumed-mtr/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-16T22:02:59.258043Z'
  support: context_only
  snapshot_sha256: aff67bce51232231071610df8a151f48b25032140e314d2de47247b0acddd6ce
  summary: Two major questions remain open. The exact pterin donor for the terminal
    transfer needs a matched assay, and the γδ proteins need direct evidence of native
    cofactor placement. The β construct distinction remains resolved.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:METH-ACETATE-PWY
  locator: .temp/causal-graphs-2026-12-10/acetate-activation-1216/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/acetate-activation-1216/final-output-checks.json
  accessed_at: '2026-12-16T22:02:59.258043Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/acetate-activation-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-16T22:02:59.258043Z'
  support: supports
  snapshot_sha256: 3b547b8b9dad91ae039a5ca3467ec3f05c9778c7e701c2c73bb76d9af99e5143
  summary: The observed substrate and product pairs agree with the selected direction
    of each reversible reaction. The carrier return closes the ACDS methyl-transfer
    cycle. Acetate activation in Methanothrix remains distinct.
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
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The graph now traces acetate through acetyl phosphate and acetyl-CoA, then
    follows methyl transfer and carrier regeneration within ACDS. Seven M. thermophila
    genes map to their products. The terminal methyl-H4SPT link remains predicted
    and cofactor placement within γδ remains open.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  evidence_ids:
  - native
  - acetate-carbon
  - extract-activities
  - ack-kinetics
  - pta-directions
  - pta-assembly
  - activation-identities
  - tm1-protein-detection
  - carrier-cycle
  - cdh-abc-identities
  - cdh-de-identities
  - pathway-orientation
  - issuer-g-357
  - issuer-g-383
  - issuer-g-358
  - issuer-g-359
  - issuer-g-360
  - issuer-g-361
  - issuer-g-362
  - fusaro-operon
  - fusaro-membrane
  - strain-ms-pterin
  - mazei-transport-comparator
  - barkeri-metacyc-activity
  - barkeri-interconversion
  - tm1-experimental-lineage
  - ocm12-operon-and-peptides
  - tm1-ordered-codh-acs
  - current-structural-beta
  - published-era-cdhc
  - revised-cdhc
  - acetivorans-preprint-template
  - state-or-assignment-observation
  - explicit-source-predictions
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The observed substrate and product pairs agree with the selected direction
    of each reversible reaction. The carrier return closes the ACDS methyl-transfer
    cycle. Acetate activation in Methanothrix remains distinct. The extract, purified
    recombinant enzyme and complementation studies answer different questions. MetaCyc
    reciprocal links and gene pages identify the seven products. The N-terminal assignments
    support the five complex subunits. No assay here measures continuous pathway flux
    to methane.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  evidence_ids:
  - native
  - acetate-carbon
  - extract-activities
  - ack-kinetics
  - pta-directions
  - pta-assembly
  - activation-identities
  - tm1-protein-detection
  - carrier-cycle
  - cdh-abc-identities
  - cdh-de-identities
  - pathway-orientation
  - issuer-g-357
  - issuer-g-383
  - issuer-g-358
  - issuer-g-359
  - issuer-g-360
  - issuer-g-361
  - issuer-g-362
  - fusaro-operon
  - fusaro-membrane
  - strain-ms-pterin
  - mazei-transport-comparator
  - barkeri-metacyc-activity
  - barkeri-interconversion
  - tm1-experimental-lineage
  - ocm12-operon-and-peptides
  - tm1-ordered-codh-acs
  - current-structural-beta
  - published-era-cdhc
  - revised-cdhc
  - acetivorans-preprint-template
  - state-or-assignment-observation
  - explicit-source-predictions
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: Two major questions remain open. The exact pterin donor for the terminal
    transfer needs a matched assay, and the γδ proteins need direct evidence of native
    cofactor placement. The β construct distinction remains resolved.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  evidence_ids:
  - native
  - acetate-carbon
  - extract-activities
  - ack-kinetics
  - pta-directions
  - pta-assembly
  - activation-identities
  - tm1-protein-detection
  - carrier-cycle
  - cdh-abc-identities
  - cdh-de-identities
  - pathway-orientation
  - issuer-g-357
  - issuer-g-383
  - issuer-g-358
  - issuer-g-359
  - issuer-g-360
  - issuer-g-361
  - issuer-g-362
  - fusaro-operon
  - fusaro-membrane
  - strain-ms-pterin
  - mazei-transport-comparator
  - barkeri-metacyc-activity
  - barkeri-interconversion
  - tm1-experimental-lineage
  - ocm12-operon-and-peptides
  - tm1-ordered-codh-acs
  - current-structural-beta
  - published-era-cdhc
  - revised-cdhc
  - acetivorans-preprint-template
  - state-or-assignment-observation
  - explicit-source-predictions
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
  description: The pathway and carbon-flow models propose a methylated pterin between
    ACDS and Mtr. In M. barkeri Fusaro, the direct assay used methyl-H4MPT and the
    genetic assay inferred an endogenous donor. The matched methyl-H4SPT reaction
    and the presumed M. thermophila catalyst remain unconfirmed.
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
- finding_id: cdh-cofactor-assignment
  issue_key: methanogenesis-from-acetate-20261212-cdh-cofactor-assignment
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Locate the native corrinoid and iron–sulfur centers within the M. thermophila
    γδ pair
  description: The gene records and N termini identify δ and γ. The methyl-transfer
    scheme assigns a carrier to the pair. The barkeri fraction, the thermophila structures
    lacking γδ and template-based acetivorans placements do not resolve conflicting
    subunit annotations for the native thermophila cofactors.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  field_paths:
  - mechanistic_edges[id=native-067]
  - mechanistic_edges[id=native-068]
  - mechanistic_edges[id=thermophila-cdhd1]
  - mechanistic_edges[id=thermophila-cdhe1]
  - mechanistic_edges[id=acds-methyl-carrier]
  - mechanistic_edges[id=acds-carrier-return]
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
    exchange and physiological forward cleavage are independently scoped.
  target_ids:
  - MetaCyc:METH-ACETATE-PWY
  field_paths:
  - mechanistic_edges[id=native-050]
  - mechanistic_edges[id=native-051]
  - mechanistic_edges[id=native-073]
  - mechanistic_edges[id=thermophila-cdhc1]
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
  disposition_reason: The 2003 construction paper identifies the AF173830 parent,
    and the 2005 preparation and native TM-1 structures independently support that
    lineage. U66032/P72021 differs across the sequence. The mechanistic edges now
    restrict functional observations to the assayed preparations and preserve the
    within-lineage version ambiguity.
actions:
- action_id: resolve-sarcinapterin-mtr
  description: Seek evidence for methyl-CoM production from chemically identified
    methyl-H4SPT with a matched Methanosarcina preparation. Keep species and donor
    identity explicit.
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
  description: Compare the native M. thermophila γ and δ sequences with direct structural
    or spectroscopic evidence that distinguishes their cofactors. Keep reconstitution
    results separate.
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
- The 2005 selected snapshot is derived from text of printed page 10666 of the original
  paper, with available line locations. The preserved original bytes for the 1989,
  1992 and 1996 studies are PDFs.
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
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-acetate-metal-and-presumed-mtr
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The acetate activation studies distinguish enzyme activity, protein detection and
  growth. The pathway stops at methyl-CoM.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
