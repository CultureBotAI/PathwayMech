# Scientific successor review of biotin biosynthesis I

- Review: 20261219T073148Z-ecoli-biotin-carriers-and-ring-assembly
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T07:31:45.629634Z
- Finished UTC: 2026-12-19T07:31:48.882215Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The E. coli graph connects all 14 reactions through specific carrier states or ring intermediates. Activity, probe capture and isotope transfer have separate evidence. Both elongating synthases remain alternatives for the first condensation. The early carrier structures are incompletely measured.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 16c4936cc660b8a73ff50c57e94fb97a8208c56c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | data/pathways/biotin-biosynthesis-i.yaml | maintained | biotin biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/archaea-and-biotin-release-1218/kgx | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | 8448 passed, 3 skipped, 22 warnings in 7490.28s (2:04:50) |
| git diff --check | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

The E. coli graph connects all 14 reactions through specific carrier states or ring intermediates. Activity, probe capture and isotope transfer have separate evidence. Both elongating synthases remain alternatives for the first condensation. The early carrier structures are incompletely measured.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

The terminal BioH substrate and the BioF docking probe are chemically distinct. BioA supplies the diamino substrate to BioD. Three structures distinguish phosphate transfer from cyclization. A purified labeled product supplies BioB. Product inhibition is measured in the tagged enzyme. The original indicator plates and synthase proposals constrain the first two cycles. Sequence checks separate the carrier numbering, BioA variants and BioB tag. The BioD deposit resolves the article footnote conflict. The two records for the BioB inhibition study represent the same paper.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

Keep both major findings open. The enzyme alternatives are explicit predictions. The probe and isotope evidence improve the later reactions without resolving the stereochemistry of the upstream hydroxy esters.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### first-condensation-enzyme: The first ACP condensation lacks a uniquely verified catalyst

major / open / confirmed; issue key: biotin-20261212-first-condensation-enzyme.

The named alternatives FabB and FabF are now predictions for the first condensation. MetaCyc lists two EC numbers without an enzyme link. The authors propose that either could suffice but attribute the single-mutant result to unpublished data. Neither the extract bypass nor verified homodimer identity establishes direct conversion of the methylated C3 primer by either enzyme.

### generic-acp-formulas: Unmeasured upstream ACP states and hydroxy stereochemistry remain unresolved

major / open / confirmed; issue key: biotin-20261212-generic-acp-formulas.

The C7 ester is observed in the BioH trap. The supplied methylated C5 ester supports a downstream readout. A second structure tests the BioF interface using an artificial probe. Neither this probe nor the endpoint assays establish the complete acyl structures, hydroxy configurations or whole-carrier formulas throughout both elongation cycles.

## Recommended Actions And Acceptance Checks

### resolve-first-condensation

Look for measurements on independently identified E. coli FabB and FabF with malonyl-ACP methyl ester and the appropriate extender. Preserve shared, alternative and negative outcomes. Evaluate the C5 ester separately.

- Retain inspected primary Methods, construct and substrate identity.
- Write supported changes through native history and save a successor scientific review.

### ground-acp-formulas

Seek direct observations of the proposed early ACP states, including both hydroxy configurations and the identity of the carrier scaffold. Keep the probe, hydrolysis trap and prepared saturated substrates separate.

- Exact chemical identity, stereochemistry and carrier-state mapping must be supported.
- Do not invent formulas merely to force balance.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/biotin-biosynthesis-i.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 146 top-level edges and 96 references. The terminal BioH substrate and the BioF docking probe are chemically distinct. BioA supplies the diamino substrate to BioD. Three structures distinguish phosphate transfer from cyclization. A purified labeled product supplies BioB. Product inhibition is measured in the tagged enzyme. |
| predecessor | reviews/structured/20261215T214147Z-biotin-fatty-acid-enzyme-predictions/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep both major findings open. The enzyme alternatives are explicit predictions. The probe and isotope evidence improve the later reactions without resolving the stereochemistry of the upstream hydroxy esters. |
| projection | Final generated record page and KGX export for MetaCyc:BIOTIN-BIOSYNTHESIS-PWY; .temp/causal-graphs-2026-12-10/archaea-and-biotin-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/archaea-and-biotin-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/archaea-and-biotin-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The terminal BioH substrate and the BioF docking probe are chemically distinct. BioA supplies the diamino substrate to BioD. Three structures distinguish phosphate transfer from cyclization. A purified labeled product supplies BioB. Product inhibition is measured in the tagged enzyme. |
| bioh-loaded-carrier | DOI:10.2210/pdb4etw/pdb; 4ETW: entity 2 sequence, nonpolymer ZMK, covale1/2 and deposited organism fields. | supports | Both crystallographic carrier copies link the terminal C7 phosphopantetheine methyl ester to polymer label Ser36. The paper and deposit differ on numbering and source-organism attribution. |
| acpp-mature-sequence | UniProtKB:P0A6A8; Reviewed K-12 entry, complete sequence and feature annotations, precursor Ser37. | supports | The mature carrier residues 2–78 match all 77 residues in 4ETW entity 2. The published Ser35 label remains distinct from precursor Ser37, deposited label Ser36 and author residue 535. |
| bioh-reference-sequence | UniProtKB:P13001; Reviewed K-12 sequence, compared end to end with 4ETW entity 1. | supports | The deposited enzyme matches the K-12 core except for the S82A change and carries a C-terminal purification extension. The second difference listed against the deposited reference is already the K-12 residue. |
| bioh-gel-assays | DOI:10.1073/pnas.1207028109; Main Figures 2 and 5, SI preparation, Figure S6A–B with C5 and C7 rows and time courses. | supports | The inactive construct trapped the substrate and bound prepared C5 and C7 esters with different apparent affinities. A separately assayed wild-type preparation hydrolyzed the C7 substrate to pimeloyl-ACP. |
| bioh-gatekeeping-order | PMID:23045647; Original SI pp. 1–3, Figure S1 and reaction key, plus comparison in main Results p. 17407. | supports | Pep-85-tagged enzyme preparations gave signal in both orders, with greater reporter growth after BioH was added first. The independent preparation and controls qualify the pathway ordering. |
| fas-intermediate-predictions | PMID:20693992; Fig. 1 proposed pathway and caption, Fig. 3b C5 carrier bypass, Fig. 4 FAS inhibitors and heterologous resistant FabV rescue. | supports | Lin et al. Fig. 1 presents a proposed pathway. Methylated glutaryl-ACP supports downstream DTB formation in a ΔbioC extract, whereas the free-acid carrier does not. KAS inhibitors act on more than one enzyme. Triclosan inhibits the extract reaction and resistant FabV restores much of the activity. The experiments do not identify all seven enzyme–intermediate pairs. |
| primer-and-bypass | PMID:20693992; PMC2925990, P7–P14 and legends P26–P29. | supports | The pathway diagram allows methylation on ACP as an alternative to CoA. The extract experiments include omission and bypass controls. They did not measure turnover by each proposed synthase. |
| primer-controls | https://pmc.ncbi.nlm.nih.gov/articles/PMC2925990/; Archive of original images with sources.json, Figures 2–4, indicator plates and inhibitor curves. | supports | The C7 ester bypasses BioC. Methylated C5 substrate with a malonyl source supports a downstream signal. The inhibitors act upstream of the C7 ester. The assays cannot identify the enzyme for each C3 or C5 starter. |
| primer-specificity | DOI:10.1074/jbc.m112.410290; Retained Results lines 225–241 and Discussion lines 277–293, footnote 3. | supports | The methyl transfer and mass comparison used B. cereus BioC and E. coli ACP. The authors propose either FabB or FabF for the first ACP condensation. The single-mutant observation is unpublished and the direct test is described as ongoing. |
| primer-reaction | MetaCyc:RXN-11474; MetaCyc 22.5, citation, ec-number, left and right elements. | supports | The frame lists both EC 2.3.1.179 and 2.3.1.41. It specifies a methylated ACP primer but does not name an E. coli enzyme through an enzymatic-reaction link. |
| primer-scope | MetaCyc:PWY-6519; About This Pathway, comment on methylation and Lin10. | supports | The prose describes CoA. The linked reaction uses ACP. These formulations have different implications for the primer-accepting enzyme. |
| fabb-substrates | UniProtKB:P0A953; Reviewed K-12 entry, FUNCTION and recommended name EC number. | supports | FabB is an ACP-dependent synthase. The reviewed C6 to C14 range cannot establish its activity on the proposed C3 or C5 methyl ester. |
| fabf-protein | UniProtKB:P0AAI5; Reviewed K-12 entry 157, genes, FUNCTION, SUBUNIT and BioCyc references. | supports | The 413-residue b1095 protein is FabF. The reviewed entry identifies a homodimer and describes malonyl-ACP-dependent elongation. The reported C6 to C16 range does not cover the specific methyl esters. |
| fabf-monomer | MetaCyc:3-OXOACYL-ACP-SYNTHII-MONOMER; Protein component-of, dblink, species and gene, MetaCyc 22.5. | supports | The MG1655 monomer links the FabF complex, EG12606 and P0AAI5. |
| fabf-assembly | MetaCyc:3-OXOACYL-ACP-SYNTHII-CPLX; MetaCyc 22.5, Protein species and component with coefficient. | supports | The MG1655 assembly contains two FabF chains. Its component definition does not identify the substrates of either elongation cycle. |
| fabf-label | https://pathway.yeastgenome.org/compound?orgid=META&amp;id=3-OXOACYL-ACP-SYNTHII-CPLX; MetaCyc 22.5 name page, native META identity and title. | supports | The independent complex title supplies the displayed enzyme label. The named complex and its UniProt subunit are distinct participants. |
| carrier-turnover | DOI:10.1128/aem.02084-17; Results lines 127–134 and Methods lines 182–186 of the retained extract. | supports | The indicator and selected-ion assays support AON formation from pimeloyl-ACP. The same enzyme accepted the CoA donor. The chemical probe study addresses docking. |
| biof-carrier-capture | PMID:38176024; PMC12332981 P8–P16, Figures 1–4. | supports | The linked peptides and Y264A control support Tyr264 capture. The paper illustrates a dimer by symmetry. Two carrier residue names in P15 differ from Figure 4A. |
| biof-carrier-images | https://pmc.ncbi.nlm.nih.gov/articles/PMC12332981/; Archive of original images with sources.json, Figures 1–4, in particular 1C, 2B and 4A–B. | supports | The drawing shows carrier-dependent formation of AON. The gel and percentages concern capture. Figure 4A labels Glu41 and Asp51, matching the carrier sequence and deposited model. |
| biof-probe-controls | DOI:10.1021/jacs.3c10181.s001; Pages S7, S9, S13–S14, S17, S19 and S24–S26, Figures S1, S5–S6, S9, S11 and Tables S4–S6. | supports | The authors report C-terminal His6-tagged BioF. Crosslinking fell for three Arg variants and was undetectable for Y264A. The four flagged melting-curve deviations exclude the three Arg variants. These measurements cannot establish turnover with the native thioester. |
| biof-structure | DOI:10.2210/pdb8dle/pdb; Polymer sequences, covale1–2, assembly 1, cell, symmetry and atom coordinates. | supports | One deposited pair contains BioF and a probe-linked carrier. The carrier serine is author 36 and label 37. The short contact of BioF Arg148 with carrier Asp51 requires the symmetry mate. The PLP is noncovalent here. |
| bioa-enriched | PMID:1092681; Indexed abstract, enzyme source, native mass, cofactor and products. | supports | The enriched preparation supports amino transfer from SAM to KAPA and two subunits. The preparation and the structural models give different kinds of evidence for PLP. |
| bioa-sites | DOI:10.2210/pdb1dty/pdb; Polymer mapping, _entity_src_nat, covale1–2 and chain contacts. | supports | The two PLP groups link to Lys274 and lie close to the opposing Thr309. Five deposited positions differ from the K-12 sequence. The strain is unspecified. |
| bioa-ligands | DOI:10.2210/pdb1qj3/pdb; 2.7 Å model, _entity_src_gen, _struct_ref_seq_dif, KAP 1430 and PLP 1429. | supports | Both chains have Leu14 instead of Trp14. The deposit names BL21(DE3) as gene source and host. Bound KAPA and the PLP adduct do not demonstrate amino transfer. |
| bioa-interpretation | PMID:10452893; Indexed abstract, dimer, cofactor and final sentence. | supports | The authors describe the holoenzyme complex with KAPA as nonproductive. The general structure resolution reported in the abstract cannot be applied to every deposit. |
| biod-amino-group | PMID:7669755; Indexed abstract, N7 carbamate formation and commitment with MgATP. | supports | The study distinguishes the N7 carbamate from the alternative regioisomer. |
| biod-subunits | PMID:7669756; Indexed abstract, truncated, complexes 1 and 4–6 and Tyr187. | supports | The substrate spans the two subunits. Mn and Ca comparisons do not establish a fixed Mg count. |
| biod-trapping | PMID:9576910; PMC20405 P4–P15, refinement, Table 1 and deposition note. | supports | Bicarbonate addition led to a phosphorylated intermediate with ADP. A model with separate phosphate and carbamate would overlap. The footnote names ATP for 1DAK, in disagreement with the refined structure and Results. |
| biod-images | https://pmc.ncbi.nlm.nih.gov/articles/PMC20405/; Archive of original images with sources.json, Figures 1–6, especially 3A, 3C–D, 4 and 6. | supports | The labels change from ATP and DAPA to ADP and intermediate. The contact diagrams show one Mg before transfer and two afterward. Figure 5 combines models. Figure 1 draws three proton releases with a different initial DAPA protonation from Rhea. |
| biod-substrate | DOI:10.2210/pdb1a82/pdb; 1A82 polymer, _struct_conn and _atom_site, DNN 801, ATP 802 and MG 901. | supports | The starting complex has one Mg ion contacting ATP and three side chains. Chain A agrees with P13000 positions 2–225. |
| biod-intermediate | DOI:10.2210/pdb1dak/pdb; 1DAK polymer, _struct_conn and _atom_site, ADP 802, DPU 801, PO4 803 and both Mg ions. | supports | The mixed anhydride and ADP contact both Mg ions. The separate phosphate is distant from this site. Chain A agrees with P13000 positions 2–225. |
| biod-products | DOI:10.2210/pdb1dam/pdb; 1DAM polymer, _struct_conn and _atom_site, ADP 801, PO4 802, DTB 803 and both Mg sites. | supports | Phosphate and ADP contact both metals in the product complex. Dethiobiotin is a distinct ligand. Chain A agrees with P13000 positions 2–225. |
| biob-structural-study | PMID:14704425; PMC1456065 P6–P13, with Figures 1–2. | supports | The authors describe two types of iron-sulfur center per chain and a single SAM site. They found neither PLP nor a clear binding site in this preparation. |
| biob-active-site | https://pmc.ncbi.nlm.nih.gov/articles/PMC1456065/; Archive of original images with sources.json, Scheme 1 and Figures 1–2, substrates and iron-sulfur sites. | supports | The figures distinguish the radical SAM cluster and the auxiliary cluster. They address the bound substrate geometry before sulfur insertion. |
| biob-structure | DOI:10.2210/pdb1r30/pdb; Chain alignment and tag, _struct_conn, FES 402, SF4 401, SAM 501 and DTB 502. | supports | The BioB chain after its tag and linker agrees with K-12 residues 2–346. Only A lists a SAM oxygen metal link. DTB CT lies about 4.6 Å from FES S2 in both chains. |
| biob-c9-tracer | PMID:18690713; PMC3380106 P7–P15, P20–P22, Table 1 and Discussion. | supports | A transient peak matched synthetic 9-mercaptodethiobiotin. The isotope shifts favor C9 first. The authors lacked a synthetic 6-isomer and found heterogeneous label distributions. |
| biob-spin | PMID:22607542; PMC3418058 P7–P14, isotope-sensitive correlations and Table 1. | supports | The same spin system interacts with the C9 label and an arginine nitrogen. This supports association of the intermediate with a reduced auxiliary center. |
| biob-spin-images | https://pmc.ncbi.nlm.nih.gov/articles/PMC3418058/; Archive of original images with sources.json, Scheme 1 and Figures 1–3. | supports | The authors draw sequential SAM cleavages and alternative intermediate configurations. The spectra do not assign a unique thiolate geometry. |
| biod-biob-transfer | DOI:10.1021/ja3012963.s001; Pages S3–S7, S12–S13 and S19, Figures S1–S4 and S7–S8 and Table S2. | supports | The preparation used a CoA donor upstream of BioF. The product isolated after BioD showed the expected mass and labeling. It supplied BioB in a separate assay. The structural comparison favors Arg260. |
| biob-inhibition | PMID:20961145; PMC6541390 P6, P9, P11–P18, P29–P42 and P45–P49. | supports | The two SAM cleavage products inhibit the tagged enzyme cooperatively. Added S-adenosylhomocysteine also inhibits. The authors discuss uncertainty in its inhibition constant and limits on translating the measurements to cells. |
| biob-inhibition-images | https://pmc.ncbi.nlm.nih.gov/articles/PMC6541390/; Archive of original images with sources.json, Figures 1–7, especially 2, 3A, 5, 6 and 7B. | supports | The inhibitor series separates the response of the sulfur intermediate from biotin formation. Nucleosidase restored activity more fully with the product pair. Labeled sulfur accumulated in biotin over time. Rebuilding the auxiliary site was not observed directly. |

## Limits And Additional Notes

- Identical mature sequence cannot establish the organism of origin of material in the crystal. The deposited taxon and the authors’ K-12 description differ.
- Upstream 3R intermediates, whole-carrier formulas across the route and the identity of a specific first-condensation catalyst remain unresolved.
- The binding gel, hydrolysis gel and sequential bioassay used distinct material. The structure describes a trapped substrate rather than a turnover event.
- The Lin and Cronan primary text for the methyltransferase uses retained extracts. The original article reports the FabB and FabF single-mutant observation as unpublished. The direct methylation comparison uses a B. cereus homolog.
- The BioF probe assays report crosslink capture. The two BioA structures have different sequence mismatches against P12995. The 1QJ3 substrate complex is nonproductive. The BioA purification and two 1995 BioD studies use indexed abstracts here.
- The linked BioF, BioA and BioD preparation used a CoA ester. Its isolated isotope-labeled product supplied a separate BioB assay. These data do not establish channeling from BioH to BioB.
- The flavodoxin assay, cluster-associated intermediate and generic carrier equation address different questions. The His-tagged enzyme inhibition data do not establish physiological feedback, half-site activity in cells or the full cluster repair mechanism.
- The two first-condensation candidates are predictions. Covalent capture in a substrate probe experiment and turnover of the natural thioester require distinct evidence.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T073148Z-ecoli-biotin-carriers-and-ring-assembly
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of biotin biosynthesis I
started_at: '2026-12-19T07:31:45.629634Z'
finished_at: '2026-12-19T07:31:48.882215Z'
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
summary: The E. coli graph connects all 14 reactions through specific carrier states
  or ring intermediates. Activity, probe capture and isotope transfer have separate
  evidence. Both elongating synthases remain alternatives for the first condensation.
  The early carrier structures are incompletely measured.
source:
  git_revision: 16c4936cc660b8a73ff50c57e94fb97a8208c56c
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9ebf843421b2cc377f9fcd05a97b387030ed6bcf15021baf810273e52e208638
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 5871be7589f89c6652415e6df8c493109ecbc5c7c60715edcf4685c98d7a9505
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4f235a4b691ae8f1ef33d91042cd0bff257b43add032b9f18ce42fe3e2c5f7e4
    role: context
  - path: data/pathways/biotin-biosynthesis-i.yaml
    sha256: 0dbdcc7f20da25425ca48eec81ee7afe4277d0aa3224ddc844d1a8c222ed8410
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/archaea-and-biotin-application.json
    sha256: 66deb90086f5fa71ac6283dea09985a40f089a50b4304c41403a0af3443bdd4e
    role: context
  - path: reviews/structured/20261215T214147Z-biotin-fatty-acid-enzyme-predictions/review.yaml
    sha256: e169ba715bedfd710533e14fb3eaf6d71e7e125d71c48d7a2631eaf23c238628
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
- target_id: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  path: data/pathways/biotin-biosynthesis-i.yaml
  label: biotin biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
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
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/archaea-and-biotin-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/archaea-and-biotin-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 7490.28s (2:04:50)
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/biotin-biosynthesis-i.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-19T07:31:48.882215Z'
  support: supports
  snapshot_sha256: 0dbdcc7f20da25425ca48eec81ee7afe4277d0aa3224ddc844d1a8c222ed8410
  summary: The record has 146 top-level edges and 96 references. The terminal BioH
    substrate and the BioF docking probe are chemically distinct. BioA supplies the
    diamino substrate to BioD. Three structures distinguish phosphate transfer from
    cyclization. A purified labeled product supplies BioB. Product inhibition is measured
    in the tagged enzyme.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-biotin-fatty-acid-enzyme-predictions/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T07:31:48.882215Z'
  support: context_only
  snapshot_sha256: e169ba715bedfd710533e14fb3eaf6d71e7e125d71c48d7a2631eaf23c238628
  summary: Keep both major findings open. The enzyme alternatives are explicit predictions.
    The probe and isotope evidence improve the later reactions without resolving the
    stereochemistry of the upstream hydroxy esters.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  locator: .temp/causal-graphs-2026-12-10/archaea-and-biotin-release-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/archaea-and-biotin-release-1218/final-output-checks.json
  accessed_at: '2026-12-19T07:31:48.882215Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/archaea-and-biotin-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-19T07:31:48.882215Z'
  support: supports
  snapshot_sha256: 66deb90086f5fa71ac6283dea09985a40f089a50b4304c41403a0af3443bdd4e
  summary: The terminal BioH substrate and the BioF docking probe are chemically distinct.
    BioA supplies the diamino substrate to BioD. Three structures distinguish phosphate
    transfer from cyclization. A purified labeled product supplies BioB. Product inhibition
    is measured in the tagged enzyme.
- evidence_id: bioh-loaded-carrier
  kind: database
  reference: DOI:10.2210/pdb4etw/pdb
  locator: '4ETW: entity 2 sequence, nonpolymer ZMK, covale1/2 and deposited organism
    fields.'
  snapshot_sha256: 594b2e65c7029e09cf6897b52cc0fa3f74f0d723fcacfcbe2190883fde5fc83e
  support: supports
  summary: Both crystallographic carrier copies link the terminal C7 phosphopantetheine
    methyl ester to polymer label Ser36. The paper and deposit differ on numbering
    and source-organism attribution.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: acpp-mature-sequence
  kind: database
  reference: UniProtKB:P0A6A8
  locator: Reviewed K-12 entry, complete sequence and feature annotations, precursor
    Ser37.
  snapshot_sha256: 2a42842022663d9621533a2236762f1c40c8fd4dd53767b9c82a7b2cc666f7d3
  support: supports
  summary: The mature carrier residues 2–78 match all 77 residues in 4ETW entity 2.
    The published Ser35 label remains distinct from precursor Ser37, deposited label
    Ser36 and author residue 535.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: bioh-reference-sequence
  kind: database
  reference: UniProtKB:P13001
  locator: Reviewed K-12 sequence, compared end to end with 4ETW entity 1.
  snapshot_sha256: bec55afc7ca968361017b0f640dbc5122e27d0aa8cd34d0243f5aa9cb087f419
  support: supports
  summary: The deposited enzyme matches the K-12 core except for the S82A change and
    carries a C-terminal purification extension. The second difference listed against
    the deposited reference is already the K-12 residue.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: bioh-gel-assays
  kind: primary_source
  reference: DOI:10.1073/pnas.1207028109
  locator: Main Figures 2 and 5, SI preparation, Figure S6A–B with C5 and C7 rows
    and time courses.
  snapshot_sha256: 1ef5ff65e35f5a7629cc6d6e6d9e8d16616a32d3bcd4c8f5938c3449cb8e407c
  support: supports
  summary: The inactive construct trapped the substrate and bound prepared C5 and
    C7 esters with different apparent affinities. A separately assayed wild-type preparation
    hydrolyzed the C7 substrate to pimeloyl-ACP.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: bioh-gatekeeping-order
  kind: primary_source
  reference: PMID:23045647
  locator: Original SI pp. 1–3, Figure S1 and reaction key, plus comparison in main
    Results p. 17407.
  snapshot_sha256: 1ef5ff65e35f5a7629cc6d6e6d9e8d16616a32d3bcd4c8f5938c3449cb8e407c
  support: supports
  summary: Pep-85-tagged enzyme preparations gave signal in both orders, with greater
    reporter growth after BioH was added first. The independent preparation and controls
    qualify the pathway ordering.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fas-intermediate-predictions
  kind: primary_source
  reference: PMID:20693992
  locator: Fig. 1 proposed pathway and caption, Fig. 3b C5 carrier bypass, Fig. 4
    FAS inhibitors and heterologous resistant FabV rescue.
  support: supports
  snapshot_sha256: 447d2a41a5dc3903ec297323e064a5c2247a0a61bcb2739930ba582bb9593c0b
  summary: Lin et al. Fig. 1 presents a proposed pathway. Methylated glutaryl-ACP
    supports downstream DTB formation in a ΔbioC extract, whereas the free-acid carrier
    does not. KAS inhibitors act on more than one enzyme. Triclosan inhibits the extract
    reaction and resistant FabV restores much of the activity. The experiments do
    not identify all seven enzyme–intermediate pairs.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: primer-and-bypass
  kind: primary_source
  reference: PMID:20693992
  locator: PMC2925990, P7–P14 and legends P26–P29.
  snapshot_sha256: 447d2a41a5dc3903ec297323e064a5c2247a0a61bcb2739930ba582bb9593c0b
  support: supports
  summary: The pathway diagram allows methylation on ACP as an alternative to CoA.
    The extract experiments include omission and bypass controls. They did not measure
    turnover by each proposed synthase.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: primer-controls
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC2925990/
  locator: Archive of original images with sources.json, Figures 2–4, indicator plates
    and inhibitor curves.
  snapshot_sha256: b851587f41de21cfb709d0678bd974f90602ad28766ba14e92e66a2191341244
  support: supports
  summary: The C7 ester bypasses BioC. Methylated C5 substrate with a malonyl source
    supports a downstream signal. The inhibitors act upstream of the C7 ester. The
    assays cannot identify the enzyme for each C3 or C5 starter.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: primer-specificity
  kind: primary_source
  reference: DOI:10.1074/jbc.m112.410290
  locator: Retained Results lines 225–241 and Discussion lines 277–293, footnote 3.
  snapshot_sha256: 8f9cd7d6e7478813d9c92cb12cfe252e9a5ff10e5551487516e3251f3f772680
  support: supports
  summary: The methyl transfer and mass comparison used B. cereus BioC and E. coli
    ACP. The authors propose either FabB or FabF for the first ACP condensation. The
    single-mutant observation is unpublished and the direct test is described as ongoing.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: primer-reaction
  kind: database
  reference: MetaCyc:RXN-11474
  locator: MetaCyc 22.5, citation, ec-number, left and right elements.
  snapshot_sha256: 40d8fba7b90960555167184303a1263ffc6634ea3b76aed61c6f486e6549e952
  support: supports
  summary: The frame lists both EC 2.3.1.179 and 2.3.1.41. It specifies a methylated
    ACP primer but does not name an E. coli enzyme through an enzymatic-reaction link.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: primer-scope
  kind: database
  reference: MetaCyc:PWY-6519
  locator: About This Pathway, comment on methylation and Lin10.
  snapshot_sha256: 862fdb9bfdd6810359d4dcf0b8646b69989c0733471fcba815c5c0d3051953de
  support: supports
  summary: The prose describes CoA. The linked reaction uses ACP. These formulations
    have different implications for the primer-accepting enzyme.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: fabb-substrates
  kind: database
  reference: UniProtKB:P0A953
  locator: Reviewed K-12 entry, FUNCTION and recommended name EC number.
  snapshot_sha256: 9947821a5d5d5055b533c8cbd6f4d7db6fd45e9bdad27985c91bf3b1e6a08a8a
  support: supports
  summary: FabB is an ACP-dependent synthase. The reviewed C6 to C14 range cannot
    establish its activity on the proposed C3 or C5 methyl ester.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: fabf-protein
  kind: database
  reference: UniProtKB:P0AAI5
  locator: Reviewed K-12 entry 157, genes, FUNCTION, SUBUNIT and BioCyc references.
  snapshot_sha256: a6ba871de7a8072d1e110ebfdfb9267477aeb6ba72f63053d7795a3f5129a368
  support: supports
  summary: The 413-residue b1095 protein is FabF. The reviewed entry identifies a
    homodimer and describes malonyl-ACP-dependent elongation. The reported C6 to C16
    range does not cover the specific methyl esters.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: fabf-monomer
  kind: database
  reference: MetaCyc:3-OXOACYL-ACP-SYNTHII-MONOMER
  locator: Protein component-of, dblink, species and gene, MetaCyc 22.5.
  snapshot_sha256: 760065d9e68247eadc1e05c9e04394d680ee49eab601309768372036f814f632
  support: supports
  summary: The MG1655 monomer links the FabF complex, EG12606 and P0AAI5.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: fabf-assembly
  kind: database
  reference: MetaCyc:3-OXOACYL-ACP-SYNTHII-CPLX
  locator: MetaCyc 22.5, Protein species and component with coefficient.
  snapshot_sha256: 8925eac81be133dfbf9a203fe4f6033e18bf3c1638f7a3e7c1cd903ad9a26a84
  support: supports
  summary: The MG1655 assembly contains two FabF chains. Its component definition
    does not identify the substrates of either elongation cycle.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: fabf-label
  kind: database
  reference: https://pathway.yeastgenome.org/compound?orgid=META&id=3-OXOACYL-ACP-SYNTHII-CPLX
  locator: MetaCyc 22.5 name page, native META identity and title.
  snapshot_sha256: 9658777ad460a249c74f58490b0622ad55921ea8168e5bd6d29b8706b30cb4fb
  support: supports
  summary: The independent complex title supplies the displayed enzyme label. The
    named complex and its UniProt subunit are distinct participants.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: carrier-turnover
  kind: primary_source
  reference: DOI:10.1128/aem.02084-17
  locator: Results lines 127–134 and Methods lines 182–186 of the retained extract.
  snapshot_sha256: 7b73aafa9da62065e47c9a38de036776ec9ff4ad90f1889d35335729be550156
  support: supports
  summary: The indicator and selected-ion assays support AON formation from pimeloyl-ACP.
    The same enzyme accepted the CoA donor. The chemical probe study addresses docking.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biof-carrier-capture
  kind: primary_source
  reference: PMID:38176024
  locator: PMC12332981 P8–P16, Figures 1–4.
  snapshot_sha256: 698b6f64c5b87fbe0228a8efd052faf0401a075fa34887963e12d1ef7d5512d5
  support: supports
  summary: The linked peptides and Y264A control support Tyr264 capture. The paper
    illustrates a dimer by symmetry. Two carrier residue names in P15 differ from
    Figure 4A.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biof-carrier-images
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12332981/
  locator: Archive of original images with sources.json, Figures 1–4, in particular
    1C, 2B and 4A–B.
  snapshot_sha256: f4777849a359774f63bb6cec104d2704e43907ba85f41acb05e5f2d7d1f89fe3
  support: supports
  summary: The drawing shows carrier-dependent formation of AON. The gel and percentages
    concern capture. Figure 4A labels Glu41 and Asp51, matching the carrier sequence
    and deposited model.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biof-probe-controls
  kind: primary_source
  reference: DOI:10.1021/jacs.3c10181.s001
  locator: Pages S7, S9, S13–S14, S17, S19 and S24–S26, Figures S1, S5–S6, S9, S11
    and Tables S4–S6.
  snapshot_sha256: c200dc625bad5c100b70ff0b25da8f420aa2c61a2316b7b976f07fd5bf1a1993
  support: supports
  summary: The authors report C-terminal His6-tagged BioF. Crosslinking fell for three
    Arg variants and was undetectable for Y264A. The four flagged melting-curve deviations
    exclude the three Arg variants. These measurements cannot establish turnover with
    the native thioester.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biof-structure
  kind: database
  reference: DOI:10.2210/pdb8dle/pdb
  locator: Polymer sequences, covale1–2, assembly 1, cell, symmetry and atom coordinates.
  snapshot_sha256: 49fab724d3e53c43c0bed3dbe9866760d854e296c98d6a1cbe247a3f7b617d04
  support: supports
  summary: One deposited pair contains BioF and a probe-linked carrier. The carrier
    serine is author 36 and label 37. The short contact of BioF Arg148 with carrier
    Asp51 requires the symmetry mate. The PLP is noncovalent here.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: bioa-enriched
  kind: primary_source
  reference: PMID:1092681
  locator: Indexed abstract, enzyme source, native mass, cofactor and products.
  snapshot_sha256: 498c781311f0a2a221367551a39b25ff6ee28fcdf014a17d32fe603c3a357f65
  support: supports
  summary: The enriched preparation supports amino transfer from SAM to KAPA and two
    subunits. The preparation and the structural models give different kinds of evidence
    for PLP.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: bioa-sites
  kind: database
  reference: DOI:10.2210/pdb1dty/pdb
  locator: Polymer mapping, _entity_src_nat, covale1–2 and chain contacts.
  snapshot_sha256: 7f353a0177bf2184f7f47aaed870c9af515180ac17807a63140c97b9b24ac5b4
  support: supports
  summary: The two PLP groups link to Lys274 and lie close to the opposing Thr309.
    Five deposited positions differ from the K-12 sequence. The strain is unspecified.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: bioa-ligands
  kind: database
  reference: DOI:10.2210/pdb1qj3/pdb
  locator: 2.7 Å model, _entity_src_gen, _struct_ref_seq_dif, KAP 1430 and PLP 1429.
  snapshot_sha256: 64be91fd797665a842a8d92daed1e561b23680a6df0c129789d99e265f54daeb
  support: supports
  summary: Both chains have Leu14 instead of Trp14. The deposit names BL21(DE3) as
    gene source and host. Bound KAPA and the PLP adduct do not demonstrate amino transfer.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: bioa-interpretation
  kind: primary_source
  reference: PMID:10452893
  locator: Indexed abstract, dimer, cofactor and final sentence.
  snapshot_sha256: 2cfe1568d10a98098d78f02a33a305a20836a40f31fe603ea2eb81c936b83d39
  support: supports
  summary: The authors describe the holoenzyme complex with KAPA as nonproductive.
    The general structure resolution reported in the abstract cannot be applied to
    every deposit.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biod-amino-group
  kind: primary_source
  reference: PMID:7669755
  locator: Indexed abstract, N7 carbamate formation and commitment with MgATP.
  snapshot_sha256: 9bc291e08d95e01d21bad5c8c06bd0e009dd9e2190f3d7b5ab696b6b2c3ef129
  support: supports
  summary: The study distinguishes the N7 carbamate from the alternative regioisomer.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biod-subunits
  kind: primary_source
  reference: PMID:7669756
  locator: Indexed abstract, truncated, complexes 1 and 4–6 and Tyr187.
  snapshot_sha256: 3c6058a6e1236150a4f3744baf1f06703e63301f79fd2e7f74b8eaaa6a96db0c
  support: supports
  summary: The substrate spans the two subunits. Mn and Ca comparisons do not establish
    a fixed Mg count.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biod-trapping
  kind: primary_source
  reference: PMID:9576910
  locator: PMC20405 P4–P15, refinement, Table 1 and deposition note.
  snapshot_sha256: 8e128ec23b30e68de96c97b11aee0e779d48f38d25a48b34a4dd954e80fcb134
  support: supports
  summary: Bicarbonate addition led to a phosphorylated intermediate with ADP. A model
    with separate phosphate and carbamate would overlap. The footnote names ATP for
    1DAK, in disagreement with the refined structure and Results.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biod-images
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC20405/
  locator: Archive of original images with sources.json, Figures 1–6, especially 3A,
    3C–D, 4 and 6.
  snapshot_sha256: efc52e9e12d2d6c6a36c8481eb7fc42454f7c34fbdb5efd60690bee0a11faeb1
  support: supports
  summary: The labels change from ATP and DAPA to ADP and intermediate. The contact
    diagrams show one Mg before transfer and two afterward. Figure 5 combines models.
    Figure 1 draws three proton releases with a different initial DAPA protonation
    from Rhea.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biod-substrate
  kind: database
  reference: DOI:10.2210/pdb1a82/pdb
  locator: 1A82 polymer, _struct_conn and _atom_site, DNN 801, ATP 802 and MG 901.
  snapshot_sha256: 8ee4ca15a6f48ceb26c925a2f4543a6c8889ea60d582e3a13ca2896a987c184b
  support: supports
  summary: The starting complex has one Mg ion contacting ATP and three side chains.
    Chain A agrees with P13000 positions 2–225.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biod-intermediate
  kind: database
  reference: DOI:10.2210/pdb1dak/pdb
  locator: 1DAK polymer, _struct_conn and _atom_site, ADP 802, DPU 801, PO4 803 and
    both Mg ions.
  snapshot_sha256: 43fc60e0ba128f89f290af0f1ae2368c4d733ce7f7cefa95ee5842340be94a3c
  support: supports
  summary: The mixed anhydride and ADP contact both Mg ions. The separate phosphate
    is distant from this site. Chain A agrees with P13000 positions 2–225.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biod-products
  kind: database
  reference: DOI:10.2210/pdb1dam/pdb
  locator: 1DAM polymer, _struct_conn and _atom_site, ADP 801, PO4 802, DTB 803 and
    both Mg sites.
  snapshot_sha256: 733826e447af9086eb4a48c33b5f7b7fb62bfcbe8f3daa4e6b6b13c33b1d3a18
  support: supports
  summary: Phosphate and ADP contact both metals in the product complex. Dethiobiotin
    is a distinct ligand. Chain A agrees with P13000 positions 2–225.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biob-structural-study
  kind: primary_source
  reference: PMID:14704425
  locator: PMC1456065 P6–P13, with Figures 1–2.
  snapshot_sha256: fff17297d3b124b214d7348cfe508e9587e85edf2a81ce9ba54aea2f3dce8334
  support: supports
  summary: The authors describe two types of iron-sulfur center per chain and a single
    SAM site. They found neither PLP nor a clear binding site in this preparation.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biob-active-site
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC1456065/
  locator: Archive of original images with sources.json, Scheme 1 and Figures 1–2,
    substrates and iron-sulfur sites.
  snapshot_sha256: 07c87208b6ca79564089f6215f9a2a8571dce72d84be9fb1c337f1c2c57e1681
  support: supports
  summary: The figures distinguish the radical SAM cluster and the auxiliary cluster.
    They address the bound substrate geometry before sulfur insertion.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biob-structure
  kind: database
  reference: DOI:10.2210/pdb1r30/pdb
  locator: Chain alignment and tag, _struct_conn, FES 402, SF4 401, SAM 501 and DTB
    502.
  snapshot_sha256: 6d621ae9b9e33892760d21e42f82961227af87468e5eda10847b0960797b7fd7
  support: supports
  summary: The BioB chain after its tag and linker agrees with K-12 residues 2–346.
    Only A lists a SAM oxygen metal link. DTB CT lies about 4.6 Å from FES S2 in both
    chains.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biob-c9-tracer
  kind: primary_source
  reference: PMID:18690713
  locator: PMC3380106 P7–P15, P20–P22, Table 1 and Discussion.
  snapshot_sha256: 4f2fe6b0685fc2b225b8e51c552a8fecd9a63de7b7d2fbeb4c9a1bb62d27d9c5
  support: supports
  summary: A transient peak matched synthetic 9-mercaptodethiobiotin. The isotope
    shifts favor C9 first. The authors lacked a synthetic 6-isomer and found heterogeneous
    label distributions.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biob-spin
  kind: primary_source
  reference: PMID:22607542
  locator: PMC3418058 P7–P14, isotope-sensitive correlations and Table 1.
  snapshot_sha256: d26bfb44d85fe321f83c1a21a75783100f8757c8e6e586e37002ebfab81ebcc4
  support: supports
  summary: The same spin system interacts with the C9 label and an arginine nitrogen.
    This supports association of the intermediate with a reduced auxiliary center.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biob-spin-images
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3418058/
  locator: Archive of original images with sources.json, Scheme 1 and Figures 1–3.
  snapshot_sha256: 09736f6983fa3e327a47ddf07546d91f639f3806d69190ad11301a75c60d242d
  support: supports
  summary: The authors draw sequential SAM cleavages and alternative intermediate
    configurations. The spectra do not assign a unique thiolate geometry.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biod-biob-transfer
  kind: primary_source
  reference: DOI:10.1021/ja3012963.s001
  locator: Pages S3–S7, S12–S13 and S19, Figures S1–S4 and S7–S8 and Table S2.
  snapshot_sha256: 1d79db46af468f3d047fb6a7e1fa21110291082dd85e837d82baef0406467209
  support: supports
  summary: The preparation used a CoA donor upstream of BioF. The product isolated
    after BioD showed the expected mass and labeling. It supplied BioB in a separate
    assay. The structural comparison favors Arg260.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biob-inhibition
  kind: primary_source
  reference: PMID:20961145
  locator: PMC6541390 P6, P9, P11–P18, P29–P42 and P45–P49.
  snapshot_sha256: 18674f212fc85320607b5c58db35a85ab68f6b9959f6f4120ba8a80d51fb020d
  support: supports
  summary: The two SAM cleavage products inhibit the tagged enzyme cooperatively.
    Added S-adenosylhomocysteine also inhibits. The authors discuss uncertainty in
    its inhibition constant and limits on translating the measurements to cells.
  accessed_at: '2026-12-19T07:31:48.882215Z'
- evidence_id: biob-inhibition-images
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC6541390/
  locator: Archive of original images with sources.json, Figures 1–7, especially 2,
    3A, 5, 6 and 7B.
  snapshot_sha256: 60f5adc3b5dd1e70f88b386bd5fd09c6839c2f6fecd7fb05b096cc097273b7a8
  support: supports
  summary: The inhibitor series separates the response of the sulfur intermediate
    from biotin formation. Nucleosidase restored activity more fully with the product
    pair. Labeled sulfur accumulated in biotin over time. Rebuilding the auxiliary
    site was not observed directly.
  accessed_at: '2026-12-19T07:31:48.882215Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The E. coli graph connects all 14 reactions through specific carrier states
    or ring intermediates. Activity, probe capture and isotope transfer have separate
    evidence. Both elongating synthases remain alternatives for the first condensation.
    The early carrier structures are incompletely measured.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  evidence_ids:
  - native
  - primer-and-bypass
  - primer-controls
  - primer-specificity
  - primer-reaction
  - primer-scope
  - fabb-substrates
  - fabf-protein
  - fabf-monomer
  - fabf-assembly
  - fabf-label
  - carrier-turnover
  - biof-carrier-capture
  - biof-carrier-images
  - biof-probe-controls
  - biof-structure
  - bioa-enriched
  - bioa-sites
  - bioa-ligands
  - bioa-interpretation
  - biod-amino-group
  - biod-subunits
  - biod-trapping
  - biod-images
  - biod-substrate
  - biod-intermediate
  - biod-products
  - biob-structural-study
  - biob-active-site
  - biob-structure
  - biob-c9-tracer
  - biob-spin
  - biob-spin-images
  - biod-biob-transfer
  - biob-inhibition
  - biob-inhibition-images
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The terminal BioH substrate and the BioF docking probe are chemically distinct.
    BioA supplies the diamino substrate to BioD. Three structures distinguish phosphate
    transfer from cyclization. A purified labeled product supplies BioB. Product inhibition
    is measured in the tagged enzyme. The original indicator plates and synthase proposals
    constrain the first two cycles. Sequence checks separate the carrier numbering,
    BioA variants and BioB tag. The BioD deposit resolves the article footnote conflict.
    The two records for the BioB inhibition study represent the same paper.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  evidence_ids:
  - native
  - primer-and-bypass
  - primer-controls
  - primer-specificity
  - primer-reaction
  - primer-scope
  - fabb-substrates
  - fabf-protein
  - fabf-monomer
  - fabf-assembly
  - fabf-label
  - carrier-turnover
  - biof-carrier-capture
  - biof-carrier-images
  - biof-probe-controls
  - biof-structure
  - bioa-enriched
  - bioa-sites
  - bioa-ligands
  - bioa-interpretation
  - biod-amino-group
  - biod-subunits
  - biod-trapping
  - biod-images
  - biod-substrate
  - biod-intermediate
  - biod-products
  - biob-structural-study
  - biob-active-site
  - biob-structure
  - biob-c9-tracer
  - biob-spin
  - biob-spin-images
  - biod-biob-transfer
  - biob-inhibition
  - biob-inhibition-images
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Keep both major findings open. The enzyme alternatives are explicit predictions.
    The probe and isotope evidence improve the later reactions without resolving the
    stereochemistry of the upstream hydroxy esters.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  evidence_ids:
  - native
  - primer-and-bypass
  - primer-controls
  - primer-specificity
  - primer-reaction
  - primer-scope
  - fabb-substrates
  - fabf-protein
  - fabf-monomer
  - fabf-assembly
  - fabf-label
  - carrier-turnover
  - biof-carrier-capture
  - biof-carrier-images
  - biof-probe-controls
  - biof-structure
  - bioa-enriched
  - bioa-sites
  - bioa-ligands
  - bioa-interpretation
  - biod-amino-group
  - biod-subunits
  - biod-trapping
  - biod-images
  - biod-substrate
  - biod-intermediate
  - biod-products
  - biob-structural-study
  - biob-active-site
  - biob-structure
  - biob-c9-tracer
  - biob-spin
  - biob-spin-images
  - biod-biob-transfer
  - biob-inhibition
  - biob-inhibition-images
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  evidence_ids:
  - projection
findings:
- finding_id: first-condensation-enzyme
  issue_key: biotin-20261212-first-condensation-enzyme
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The first ACP condensation lacks a uniquely verified catalyst
  description: The named alternatives FabB and FabF are now predictions for the first
    condensation. MetaCyc lists two EC numbers without an enzyme link. The authors
    propose that either could suffice but attribute the single-mutant result to unpublished
    data. Neither the extract bypass nor verified homodimer identity establishes direct
    conversion of the methylated C3 primer by either enzyme.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  field_paths:
  - mechanistic_edges
  - mechanistic_edges[id=biotin-edge-005]
  - mechanistic_edges[id=biotin-edge-075]
  - mechanistic_edges[id=biotin-edge-088]
  - mechanistic_edges[id=biotin-edge-108]
  - mechanistic_edges[id=biotin-edge-113]
  - mechanistic_edges[id=biotin-edge-127]
  - mechanistic_edges[id=biotin-edge-143]
  - mechanistic_edges[id=biotin-edge-144]
  - mechanistic_edges[id=biotin-edge-145]
  - mechanistic_edges[id=biotin-edge-146]
  evidence_ids:
  - native
  - bioh-loaded-carrier
  - acpp-mature-sequence
  - bioh-reference-sequence
  - bioh-gel-assays
  - bioh-gatekeeping-order
  - fas-intermediate-predictions
  - predecessor
  - source-bindings
  - primer-and-bypass
  - primer-controls
  - primer-specificity
  - primer-reaction
  - primer-scope
  - fabb-substrates
  - fabf-protein
  - fabf-monomer
  - fabf-assembly
  - fabf-label
  normalization_reason: A represented reaction and pathway-level genetic support do
    not establish an exact enzyme assignment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T094849Z-biotin-bacteria-causal-graph
    finding_id: first-condensation-enzyme
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-biotin-primary-followup
    finding_id: first-condensation-enzyme
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-biotin-acpp-structure-and-bioh
    finding_id: first-condensation-enzyme
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-biotin-fatty-acid-enzyme-predictions
    finding_id: first-condensation-enzyme
- finding_id: generic-acp-formulas
  issue_key: biotin-20261212-generic-acp-formulas
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Unmeasured upstream ACP states and hydroxy stereochemistry remain unresolved
  description: The C7 ester is observed in the BioH trap. The supplied methylated
    C5 ester supports a downstream readout. A second structure tests the BioF interface
    using an artificial probe. Neither this probe nor the endpoint assays establish
    the complete acyl structures, hydroxy configurations or whole-carrier formulas
    throughout both elongation cycles.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  field_paths:
  - participants
  - mechanistic_edges
  - mechanistic_edges[id=biotin-edge-011]
  - mechanistic_edges[id=biotin-edge-030]
  - mechanistic_edges[id=biotin-edge-043]
  - mechanistic_edges[id=biotin-edge-048]
  - mechanistic_edges[id=biotin-edge-118]
  - mechanistic_edges[id=biotin-edge-129]
  - mechanistic_edges[id=biotin-edge-133]
  - mechanistic_edges[id=biotin-edge-135]
  - mechanistic_edges[id=biotin-edge-136]
  evidence_ids:
  - native
  - bioh-loaded-carrier
  - acpp-mature-sequence
  - bioh-reference-sequence
  - bioh-gel-assays
  - bioh-gatekeeping-order
  - fas-intermediate-predictions
  - predecessor
  - source-bindings
  - primer-and-bypass
  - primer-controls
  - primer-specificity
  - biof-carrier-capture
  - biof-carrier-images
  - biof-probe-controls
  - biof-structure
  - carrier-turnover
  normalization_reason: The C7 terminal carrier is directly observed in the trap and
    the prepared C5 carrier is assayed. The earlier conditional reactive-part balances
    are retained. Other carrier-state and stereochemical assignments still require
    their own measurements.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T094849Z-biotin-bacteria-causal-graph
    finding_id: generic-acp-formulas
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-biotin-primary-followup
    finding_id: generic-acp-formulas
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-biotin-acpp-structure-and-bioh
    finding_id: generic-acp-formulas
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-biotin-fatty-acid-enzyme-predictions
    finding_id: generic-acp-formulas
actions:
- action_id: resolve-first-condensation
  description: Look for measurements on independently identified E. coli FabB and
    FabF with malonyl-ACP methyl ester and the appropriate extender. Preserve shared,
    alternative and negative outcomes. Evaluate the C5 ester separately.
  finding_ids:
  - first-condensation-enzyme
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain inspected primary Methods, construct and substrate identity.
  - Write supported changes through native history and save a successor scientific
    review.
- action_id: ground-acp-formulas
  description: Seek direct observations of the proposed early ACP states, including
    both hydroxy configurations and the identity of the carrier scaffold. Keep the
    probe, hydrolysis trap and prepared saturated substrates separate.
  finding_ids:
  - generic-acp-formulas
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Exact chemical identity, stereochemistry and carrier-state mapping must be supported.
  - Do not invent formulas merely to force balance.
limitations:
- Identical mature sequence cannot establish the organism of origin of material in
  the crystal. The deposited taxon and the authors’ K-12 description differ.
- Upstream 3R intermediates, whole-carrier formulas across the route and the identity
  of a specific first-condensation catalyst remain unresolved.
- The binding gel, hydrolysis gel and sequential bioassay used distinct material.
  The structure describes a trapped substrate rather than a turnover event.
- The Lin and Cronan primary text for the methyltransferase uses retained extracts.
  The original article reports the FabB and FabF single-mutant observation as unpublished.
  The direct methylation comparison uses a B. cereus homolog.
- The BioF probe assays report crosslink capture. The two BioA structures have different
  sequence mismatches against P12995. The 1QJ3 substrate complex is nonproductive.
  The BioA purification and two 1995 BioD studies use indexed abstracts here.
- The linked BioF, BioA and BioD preparation used a CoA ester. Its isolated isotope-labeled
  product supplied a separate BioB assay. These data do not establish channeling from
  BioH to BioB.
- The flavodoxin assay, cluster-associated intermediate and generic carrier equation
  address different questions. The His-tagged enzyme inhibition data do not establish
  physiological feedback, half-site activity in cells or the full cluster repair mechanism.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-biotin-fatty-acid-enzyme-predictions
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The two first-condensation candidates are predictions. Covalent capture in a substrate
  probe experiment and turnover of the natural thioester require distinct evidence.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
