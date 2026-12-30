# Scientific successor review of nicotine degradation II (pyrrolidine pathway)

- Review: 20261219T005553Z-s16-hspb-structure-and-spm-chemistry
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T00:55:49.772744Z
- Finished UTC: 2026-12-19T00:55:53.546063Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The native S16 HspB preparation contained roughly one FAD per subunit. The recombinant dimer structure and its sequence resolve a residue-label conflict. Two proposals for carbon–carbon cleavage remain distinct. The chemical records disagree about the Spm cofactor, and S16 Sapd specificity remains open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 3a744721606d16b79545505906bbc02028cd5c2a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6993 | data/pathways/nicotine-degradation-ii.yaml | maintained | nicotine degradation II (pyrrolidine pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/kgx | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-6993 | 8448 passed, 3 skipped, 22 warnings in 7441.92s (2:04:01) |
| git diff --check | passed | True | MetaCyc:PWY-6993 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-6993.

The native S16 HspB preparation contained roughly one FAD per subunit. The recombinant dimer structure and its sequence resolve a residue-label conflict. Two proposals for carbon–carbon cleavage remain distinct. The chemical records disagree about the Spm cofactor, and S16 Sapd specificity remains open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-6993.

The HspB dimer assignments now distinguish native measurements from the crystal model. The reaction detail preserves the direct succinate result and both proposed cleavage mechanisms. Protein-specific Iso activity is separate from the annotated assembly. Three periplasmic assignments are predictions. Six original figures, three HspB studies and the 7DA9 coordinates distinguish measured products, ligand occupancy and computational proposals. Chemical structures expose the discrepancy in the cofactor cross-reference. Separate sources support the two imine hydrolyses and the electron acceptors of the upstream enzymes.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:PWY-6993.

Retain both findings. The bound species and electron acceptor of S16 SpmABC remain unknown. No identified S16 Sapd preparation in the inspected studies establishes nicotinamide cofactor specificity.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-6993.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### spmabc-physiological-support: The S16 moaE phenotype supports cofactor dependence while SpmABC cofactor identity and electron acceptor remain unresolved

major / open / confirmed; issue key: nicotine-bacteria-20261213-spmabc-physiological-support.

The S16 moaE phenotype implicates molybdopterin synthesis. The MetaCyc structure agrees with the linked PubChem record in formula, charge and Standard InChI. The ChEBI structure includes an additional Mo-bound oxygen and differs in charge. These comparisons identify the database representations. They do not determine the bound species or physiological electron acceptor of S16 SpmABC.

### s16-oxidation-catalysts: Native S16 Sapd activity and nicotinamide cofactor specificity remain unverified

major / open / confirmed; issue key: nicotine-bacteria-20261213-s16-oxidation-catalysts.

The S16 locus and proteomic evidence identify AEJ14618.1. The HZN6 extract and a purified preparation of unspecified origin cannot establish S16 Sapd cofactor specificity. The direct succinate product of the later HspB assay removes any requirement for Sapd in that measured conversion. The formal NADP-linked branch remains a historical assignment.

## Recommended Actions And Acceptance Checks

### resolve-spmabc-physiological-support

Seek direct identification of the bound cofactor and physiological electron acceptor of S16 SpmABC. Preserve the source-specific structures and resolve the oxygen and charge discrepancy before asserting chemical equivalence.

- Retain exact inspected sources, claim-specific locators and preparation or chemical identity.
- Write supported changes through native history and save a successor scientific review.

### resolve-s16-oxidation-catalysts

Seek a direct substrate and nicotinamide-cofactor comparison on an identified S16 Sapd preparation. Preserve the verified native protein identity, the separate HZN6 and unspecified recombinant results, and the HspB direct-succinate correction.

- Retain exact inspected sources, claim-specific locators and preparation or chemical identity.
- Write supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/nicotine-degradation-ii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 102 top-level edges and 68 references. The HspB dimer assignments now distinguish native measurements from the crystal model. The reaction detail preserves the direct succinate result and both proposed cleavage mechanisms. Protein-specific Iso activity is separate from the annotated assembly. Three periplasmic assignments are predictions. |
| predecessor | reviews/structured/20261216T051149Z-s16-spm-molybdopterin-evidence/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain both findings. The bound species and electron acceptor of S16 SpmABC remain unknown. No identified S16 Sapd preparation in the inspected studies establishes nicotinamide cofactor specificity. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-6993; .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-and-s16-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The HspB dimer assignments now distinguish native measurements from the crystal model. The reaction detail preserves the direct succinate result and both proposed cleavage mechanisms. Protein-specific Iso activity is separate from the annotated assembly. Three periplasmic assignments are predictions. |
| spm-complement | PMID:24204321; Results, disruption and complementation of spmABC. Figure 5B and 5D and accompanying text. Discussion, inactive recombinant Spm. | supports | The spmABC disruption prevented SP consumption. Complementation restored the SP-to-HSP conversion. The authors proposed a cofactor explanation for inactive recombinant Spm. |
| moae-phenotype | PMID:26304596; Results, pp. 2–3, PPS_4397. Figure 2C, lane 4. Figure 4A, C and D, S16, S16dmoaE and the moaE complement. | supports | The moaE mutant still consumed nicotine but accumulated SP. The wild type and the moaE complement showed transient SP and a peak assigned to HSP. |
| moae-limit | PMID:26304596; Discussion, p. 4, Spm purification and the intact spmABC genes of S16dmoaE. | supports | The authors could not test Mo-MCD content directly. Intact spmABC genes did not preserve SP conversion in the moaE mutant. |
| sapd-old | PMID:24204321; Tang et al. 2013, Results, proteomics comparison preceding Figure 3 and disruption phenotype with Figure S4. | supports | S16 proteomics ties Sapd to the PPS_4079 locus. Disrupting the locus delayed growth during nicotine utilization. |
| sapd-s1 | DOI:10.1371/journal.pgen.1003923.s006; Supplementary Table S1, row 6, six sample columns and Hits/UniquePep. | supports | PPS_4079 has 15 distinct peptides in the study and reported counts above zero in all three nicotine samples. |
| sapd-s2 | DOI:10.1371/journal.pgen.1003923.s007; Supplementary Table S2, row 6, annotation and counts. | supports | The authors annotate the locus as aldehyde dehydrogenase (adh) and reproduce the six count values in Table S1. |
| sapd-s4 | DOI:10.1371/journal.pgen.1003923.s004; Supplementary Figure S4 A–C. | supports | The parent and disrupted mutant grew on nicotine. The mutant lag narrowed by the last measured time. |
| sapd-gb | NCBIProtein:AEJ14618.1; GenPept accession-version, source organism, product and CDS locus_tag, coded_by. | supports | GenPept identifies the conceptual translation of the S16 locus as the 474-residue AEJ14618.1. |
| sapd-hzn6 | PMID:22267672; Results, purification and gel filtration of SAPD, coupled activity assay and Figure 4 caption. | supports | The HZN6 study tested NADP and NAD under separate conditions in a coupled cell-extract assay. The gel-filtration inference used purified tagged Sap. |
| sapd-new | PMID:42126763; Construction of recombinant plasmids, Figure 2B and caption, Figure 3. | supports | A purified recombinant preparation converted the aldehyde to succinoylpyridine. The source accession of its Sapd sequence is unspecified. |
| sapd-si | DOI:10.1186/s40643-026-01066-9; Publisher Supplementary Material 1, Table S1, Sapd row and substrate definitions. | supports | The free recombinant enzyme was separately assayed with the aldehyde substrate. The supplement leaves its strain and sequence accession unspecified. |
| s16-hspb-preparation | PMID:21949128; PMC3234743, HspB purification and identification, Table 2, Fig. 2 and spectral analysis. See buffer and control descriptions. | supports | The S16 protein gave apparent masses near 40 kDa under denaturing conditions and 80 kDa by gel filtration. The preparation contained 36 µM FAD for 33 µM protein. FAD was present in purification buffers and the authors included a protein-free control. The estimate applies to this preparation. |
| s16-hspb-gels | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5ee/3234743/d5595f559788/zbc0501186760002.jpg; PMC3234743, Fig. 2A–C, gel markers and absorption peaks. | supports | The final SDS lane lies near the 45 kDa marker. Native lane 1 lies between 66 and 140 kDa. The spectrum labels 265, 375 and 450 nm. The text reports the mass and flavin estimates. |
| s16-hspb-sequence | UniProtKB:F8G0M4; Gene and organism fields, sequence, GQ857548 translation, subunit and catalytic activity comments. | supports | S16 PPS_4061 maps to ADN26547.1. Residues 2–11 match the reported N-terminal peptide. The reviewed entry describes a homodimer. Its catalytic equation retains two NADH. |
| s16-hspb-perturbation | PMID:21949128; Mutant Gene Deletion methods, growth and resting-cell Results, Fig. 7. HSP Oxidation Stoichiometry, Figs. 3D and 6. | supports | The hspB disruption impaired HSP utilization. Separate measurements compare NADH with HSP and NADH with oxygen. The two comparisons cannot fix exact coupling for the later His6 preparation. |
| s16-hspb-resting | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5ee/3234743/672549424784/zbc0501186760007.jpg; PMC3234743, Fig. 7A–C, growth and substrate measurements. | supports | In resting cells, nicotine falls in all three traces. HSP remains near its starting level in the hspB disruption trace while the other two traces approach zero. The growth measurement is separate. |
| s16-dhp-oxygen | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5ee/3234743/a4b21e037250/zbc0501186760004.jpg; PMC3234743, Fig. 4A–B, LC-MS of the aromatic product. | supports | The comparison with labeled dioxygen shows a shift from m/z 112 to 114 for dihydroxypyridine. It does not identify the four-carbon product. |
| s16-historical-aldehyde | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5ee/3234743/3593f3bdf4e4/zbc0501186760005.jpg; PMC3234743, Fig. 5, derivatized product spectrum and structure inset. | supports | A peak at m/z 174.1 was assigned to a silylated aldehyde. This documents the earlier interpretation of the four-carbon product. |
| s16-succinate | PMID:25172510; PMC4200269, product identification, Fig. 4, oxygen labeling and the proposed scheme in Fig. 12. | supports | The His6 preparation gave succinate and no detected succinate semialdehyde. The mass spectra, standards and labeling support that correction. The proposed sequence of intermediates remains a mechanistic interpretation. |
| s16-hspb-model | PMID:38415602; PMC10952382, protein preparation, Refined structure of HspB, Tables 1–2, C-C cleavage and Fig. 6. | supports | The authors used a recombinant preparation after tag cleavage. They propose rearrangement before hydrolysis from calculations. The three Cys218 substitutions gave activities below the reported assay limit. This result alone cannot assign a proton-transfer step. |
| s16-hspb-crystal | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1339/10952382/8245b4b77107/aem.02255-23.f002.jpg; PMC10952382, Fig. 2A and D, assembly and pockets. | supports | The first panel depicts the dimer interface. The predicted pockets in panel D do not establish occupancy by substrate or cofactor. |
| s16-hspb-figure-six | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1339/10952382/d9688761f307/aem.02255-23.f006.jpg; PMC10952382, Fig. 6A–D, reaction scheme, horizontal axis and computed energy profiles. | supports | The proposed scheme labels C218, while the horizontal axis in B and its caption use C214. The modeled rearrangement precedes hydrolysis. The figure does not show direct detection of the proposed ester. |
| s16-hspb-deposition | DOI:10.2210/pdb7DA9/pdb; 7DA9 revision 1.1, entity and source, polymer and sequence alignment, assembly 1, assembly evidence and atom_site rows. | supports | The 393-residue S16 polymer matches F8G0M4. Both chains model residues 5–392 with Gly214 and Cys218. Assembly 1 is dimeric. The coordinates contain protein and 483 waters, with no modeled FAD or substrate. |
| s16-spm-inference | PMID:24204321; Figs. 5B and 5D with complementation results and Discussion of recombinant Spm inactivity. | supports | S16 disruption and complementation implicate spmABC in conversion of 3-succinoylpyridine. The proposed cofactor draws on related enzymes. The study does not identify a bound chemical species. |
| spm-metacyc-structure | MetaCyc:CPD0-1882; Pathway Tools 22.5, CML molecule charge, atoms, bonds 23–26, InChI, InChIKey and cross-references. | supports | The dioxo structure has formula C19H22MoN8O15P2S2 and charge −2. The entry links to CID 46173482 and ChEBI 71308. |
| spm-pubchem-link | PubChem:46173482; Compound id, charge, bonds, formula, Absolute SMILES, Standard InChI and InChIKey. | supports | The linked CID agrees in formula, charge and normalized Standard InChI with CPD0-1882. The PubChem Mo–S bonds use code 6. The serializations differ. |
| spm-pubchem-comparison | PubChem:135915294; Compound id, charge, bonds and structure properties compared with CID 46173482. | supports | The second CID shares KGCKMLSJAXDKBP-RRNIHQQDSA-J and the same Standard InChI. Its SMILES places a double bond differently in the pterin ring. The comparison does not add a native cross-reference. |
| spm-chebi-structure | CHEBI:71308; Chemical data, default structure 3473212 and manual cross-reference to MetaCyc. | supports | ChEBI links back to CPD0-1882, but depicts three Mo-bound oxygens, formula C19H22MoN8O16P2S2 and charge −4. The different InChIKey also distinguishes these representations. |
| s16-first-imine | PMID:33432238; P5, P9–P18, Methods P27–P31 and P43, Extended Data Figs. 1–2. | supports | The authors describe spontaneous hydrolysis of N-methylmyosmine and distinguish the two CycN molecules that accept electrons from reduced NicA2. The localization analysis uses predicted targeting signals. |
| s16-imine-source | MetaCyc:RXN-13077; Reaction frame, spontaneous flag, direction, left and right sides. | supports | The spontaneous flag is true. Water participates in the forward conversion of CPD-14091 to CPD-14092. |
| s16-imine-id | CHEBI:190393; ChEBI 255, selected properties of CHEBI:190393 and alternative_id_assertion in the archived projection. | supports | The active N-methylmyosmine entry lists CHEBI:193521 as an alternative identifier. This is the relationship recorded in the selected projection. |
| s16-second-imine | PMID:35835223; p0015, p0030–p0050 and p0115–p0120, Figs. 1, 3, 5 and 6. | supports | The second imine also hydrolyzes spontaneously. Pnao transfers electrons to two CycN molecules. The predicted signal sequences and the expressed polypeptide boundaries provide distinct information. |
| s16-cycn-chain | DOI:10.2210/pdb7TLX/pdb; S16 gene source, entity 1 polymer sequence and SIFTS alignment. | supports | The S16 structure covers residues 28–132 of A0A0E3ELC2. The mature construct does not directly establish the cellular location or the native signal-peptide boundary. |
| s16-late-enzymes | PMID:22530095; Enzyme activity methods, metal comparison and Fig. 3D–F with Results and captions. | supports | Ferrous iron increased activity of recombinant Hpo. The separate purified Iso preparation converted maleate to fumarate by HPLC. The spectroscopic assay followed maleate loss with a thiol present. Neither measurement defines native assembly. |

## Limits And Additional Notes

- Resting-cell HPLC reports metabolite conversion. Neither S16 complementation result identifies the nucleotide form or occupancy of the cofactor in purified SpmABC.
- A native S16 growth phenotype and protein enrichment do not determine the cofactor preference or quantify flux through this reaction.
- The HZN6 and 2026 measurements use distinct preparations. The 2026 manuscript and supplement leave the Sapd sequence origin unspecified.
- The flavin estimate pertains to the native preparation. The recombinant crystal has no modeled ligand. Both cleavage mechanisms remain proposals. Signal peptides and construct boundaries do not establish the native cellular distribution of the three proteins.
- The native flavin determination and the recombinant crystal answer different questions. The S16 Sapd identity and its unresolved nicotinamide selectivity remain distinct.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T005553Z-s16-hspb-structure-and-spm-chemistry
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of nicotine degradation II (pyrrolidine pathway)
started_at: '2026-12-19T00:55:49.772744Z'
finished_at: '2026-12-19T00:55:53.546063Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated the pathway and reviewed its evidence
    and exports.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: The native S16 HspB preparation contained roughly one FAD per subunit. The
  recombinant dimer structure and its sequence resolve a residue-label conflict. Two
  proposals for carbon–carbon cleavage remain distinct. The chemical records disagree
  about the Spm cofactor, and S16 Sapd specificity remains open.
source:
  git_revision: 3a744721606d16b79545505906bbc02028cd5c2a
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 037cc8027aab360a457d81f08e9d62d1f87c1d72b3bc7081e4332b640e74377f
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e30c73a3b7063981134e72a11b67ad852161afb0ab330ccbd9dfedd37416656b
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 44e9dbeb386ac7417e5e1bf998814f7beae8b4a759d1bf0d0e2ba8cd9adf08bd
    role: context
  - path: data/pathways/nicotine-degradation-ii.yaml
    sha256: 899a49666acccc76fed7476f123ba466914166af179f635acb7ab37fb68f4577
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-and-s16-application.json
    sha256: c744459cdd41f039d3f8d89d80066e6fda3091cd62f400bf33eae33f1bb0e82a
    role: context
  - path: reviews/structured/20261216T051149Z-s16-spm-molybdopterin-evidence/review.yaml
    sha256: bdaf73a9ffa1dad85bad36787c54a467156b005fa401b0cfcd5924fdeaf298e2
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
- target_id: MetaCyc:PWY-6993
  path: data/pathways/nicotine-degradation-ii.yaml
  label: nicotine degradation II (pyrrolidine pathway)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6993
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
  - MetaCyc:PWY-6993
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 7441.92s (2:04:01)
  target_ids:
  - MetaCyc:PWY-6993
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6993
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/nicotine-degradation-ii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: supports
  snapshot_sha256: 899a49666acccc76fed7476f123ba466914166af179f635acb7ab37fb68f4577
  summary: The record has 102 top-level edges and 68 references. The HspB dimer assignments
    now distinguish native measurements from the crystal model. The reaction detail
    preserves the direct succinate result and both proposed cleavage mechanisms. Protein-specific
    Iso activity is separate from the annotated assembly. Three periplasmic assignments
    are predictions.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261216T051149Z-s16-spm-molybdopterin-evidence/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: context_only
  snapshot_sha256: bdaf73a9ffa1dad85bad36787c54a467156b005fa401b0cfcd5924fdeaf298e2
  summary: Retain both findings. The bound species and electron acceptor of S16 SpmABC
    remain unknown. No identified S16 Sapd preparation in the inspected studies establishes
    nicotinamide cofactor specificity.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-6993
  locator: .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-output-checks.json
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-and-s16-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: supports
  snapshot_sha256: c744459cdd41f039d3f8d89d80066e6fda3091cd62f400bf33eae33f1bb0e82a
  summary: The HspB dimer assignments now distinguish native measurements from the
    crystal model. The reaction detail preserves the direct succinate result and both
    proposed cleavage mechanisms. Protein-specific Iso activity is separate from the
    annotated assembly. Three periplasmic assignments are predictions.
- evidence_id: spm-complement
  kind: primary_source
  reference: PMID:24204321
  locator: Results, disruption and complementation of spmABC. Figure 5B and 5D and
    accompanying text. Discussion, inactive recombinant Spm.
  snapshot_sha256: d38ed433e0db6c96c626758afe18bf6407eaddb68bb278e66db979132d1afe7a
  summary: The spmABC disruption prevented SP consumption. Complementation restored
    the SP-to-HSP conversion. The authors proposed a cofactor explanation for inactive
    recombinant Spm.
  support: supports
  accessed_at: '2026-12-16T05:11:16.813537Z'
- evidence_id: moae-phenotype
  kind: primary_source
  reference: PMID:26304596
  locator: Results, pp. 2–3, PPS_4397. Figure 2C, lane 4. Figure 4A, C and D, S16,
    S16dmoaE and the moaE complement.
  snapshot_sha256: aadaaa321a7c62935fab8d3e92aeb2312653276e7efc8bbbfe5a151ee55a4aae
  summary: The moaE mutant still consumed nicotine but accumulated SP. The wild type
    and the moaE complement showed transient SP and a peak assigned to HSP.
  support: supports
  accessed_at: '2026-12-16T05:11:16.813537Z'
- evidence_id: moae-limit
  kind: primary_source
  reference: PMID:26304596
  locator: Discussion, p. 4, Spm purification and the intact spmABC genes of S16dmoaE.
  snapshot_sha256: aadaaa321a7c62935fab8d3e92aeb2312653276e7efc8bbbfe5a151ee55a4aae
  summary: The authors could not test Mo-MCD content directly. Intact spmABC genes
    did not preserve SP conversion in the moaE mutant.
  support: supports
  accessed_at: '2026-12-16T05:11:16.813537Z'
- evidence_id: sapd-old
  kind: primary_source
  reference: PMID:24204321
  locator: Tang et al. 2013, Results, proteomics comparison preceding Figure 3 and
    disruption phenotype with Figure S4.
  summary: S16 proteomics ties Sapd to the PPS_4079 locus. Disrupting the locus delayed
    growth during nicotine utilization.
  support: supports
  snapshot_sha256: d38ed433e0db6c96c626758afe18bf6407eaddb68bb278e66db979132d1afe7a
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sapd-s1
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1003923.s006
  locator: Supplementary Table S1, row 6, six sample columns and Hits/UniquePep.
  summary: PPS_4079 has 15 distinct peptides in the study and reported counts above
    zero in all three nicotine samples.
  support: supports
  snapshot_sha256: 86e59c77d34e7434169e9f89bf3b8f3e259ffb53f59716efeeef1a249cea423e
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sapd-s2
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1003923.s007
  locator: Supplementary Table S2, row 6, annotation and counts.
  summary: The authors annotate the locus as aldehyde dehydrogenase (adh) and reproduce
    the six count values in Table S1.
  support: supports
  snapshot_sha256: 450649acce1e2b8ea1c6ac1a8cdc0035efddef163142c16cd039d3973e8fc912
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sapd-s4
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1003923.s004
  locator: Supplementary Figure S4 A–C.
  summary: The parent and disrupted mutant grew on nicotine. The mutant lag narrowed
    by the last measured time.
  support: supports
  snapshot_sha256: be4acd61bd13ff2a812d8c4a51b728573d3d494ee809ec921f9d53e74b2669e6
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sapd-gb
  kind: database
  reference: NCBIProtein:AEJ14618.1
  locator: GenPept accession-version, source organism, product and CDS locus_tag,
    coded_by.
  summary: GenPept identifies the conceptual translation of the S16 locus as the 474-residue
    AEJ14618.1.
  support: supports
  snapshot_sha256: ddfda45cb806e138767d423f553b853cb4cf2ee69febbfe2d637f1eaeb6429cc
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sapd-hzn6
  kind: primary_source
  reference: PMID:22267672
  locator: Results, purification and gel filtration of SAPD, coupled activity assay
    and Figure 4 caption.
  summary: The HZN6 study tested NADP and NAD under separate conditions in a coupled
    cell-extract assay. The gel-filtration inference used purified tagged Sap.
  support: supports
  snapshot_sha256: 0a89658687443f7a9bf2bf6ed5fdec19c68c39aa654ffe235f2591f26072e61b
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sapd-new
  kind: primary_source
  reference: PMID:42126763
  locator: Construction of recombinant plasmids, Figure 2B and caption, Figure 3.
  summary: A purified recombinant preparation converted the aldehyde to succinoylpyridine.
    The source accession of its Sapd sequence is unspecified.
  support: supports
  snapshot_sha256: cd04813705d818da62e5bb33108a2f57a1af5516fe1f4cbea35a491897cd1700
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sapd-si
  kind: primary_source
  reference: DOI:10.1186/s40643-026-01066-9
  locator: Publisher Supplementary Material 1, Table S1, Sapd row and substrate definitions.
  summary: The free recombinant enzyme was separately assayed with the aldehyde substrate.
    The supplement leaves its strain and sequence accession unspecified.
  support: supports
  snapshot_sha256: 89afd4b1cc3978e4ebf3424531c16a5efebf28ea7815b770e219480d4b65ff73
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: s16-hspb-preparation
  kind: primary_source
  reference: PMID:21949128
  locator: PMC3234743, HspB purification and identification, Table 2, Fig. 2 and spectral
    analysis. See buffer and control descriptions.
  snapshot_sha256: 23427c4739eccde28ccfe9ba6bee5e6c7ab7086552cd2033a89c506cb1dd420e
  support: supports
  summary: The S16 protein gave apparent masses near 40 kDa under denaturing conditions
    and 80 kDa by gel filtration. The preparation contained 36 µM FAD for 33 µM protein.
    FAD was present in purification buffers and the authors included a protein-free
    control. The estimate applies to this preparation.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-hspb-gels
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5ee/3234743/d5595f559788/zbc0501186760002.jpg
  locator: PMC3234743, Fig. 2A–C, gel markers and absorption peaks.
  snapshot_sha256: d9f637dc321bf6afadd9c17e60881ad81b02d5c2241c352d097dd3f4a6a1ea44
  support: supports
  summary: The final SDS lane lies near the 45 kDa marker. Native lane 1 lies between
    66 and 140 kDa. The spectrum labels 265, 375 and 450 nm. The text reports the
    mass and flavin estimates.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-hspb-sequence
  kind: database
  reference: UniProtKB:F8G0M4
  locator: Gene and organism fields, sequence, GQ857548 translation, subunit and catalytic
    activity comments.
  snapshot_sha256: 44e2e77ae626638d688463e8e01c5b0ff17c63bab05a8bed417324bd938ef6f1
  support: supports
  summary: S16 PPS_4061 maps to ADN26547.1. Residues 2–11 match the reported N-terminal
    peptide. The reviewed entry describes a homodimer. Its catalytic equation retains
    two NADH.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-hspb-perturbation
  kind: primary_source
  reference: PMID:21949128
  locator: Mutant Gene Deletion methods, growth and resting-cell Results, Fig. 7.
    HSP Oxidation Stoichiometry, Figs. 3D and 6.
  snapshot_sha256: 23427c4739eccde28ccfe9ba6bee5e6c7ab7086552cd2033a89c506cb1dd420e
  support: supports
  summary: The hspB disruption impaired HSP utilization. Separate measurements compare
    NADH with HSP and NADH with oxygen. The two comparisons cannot fix exact coupling
    for the later His6 preparation.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-hspb-resting
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5ee/3234743/672549424784/zbc0501186760007.jpg
  locator: PMC3234743, Fig. 7A–C, growth and substrate measurements.
  snapshot_sha256: 30b351b396f378a2cd74875db0c3b7812cfd95b90f162a3e3508f2a8f15bd3fe
  support: supports
  summary: In resting cells, nicotine falls in all three traces. HSP remains near
    its starting level in the hspB disruption trace while the other two traces approach
    zero. The growth measurement is separate.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-dhp-oxygen
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5ee/3234743/a4b21e037250/zbc0501186760004.jpg
  locator: PMC3234743, Fig. 4A–B, LC-MS of the aromatic product.
  snapshot_sha256: db8d03b79d3f39284c7a399e63efb08b02309f0b51f127c9443654388275f8ce
  support: supports
  summary: The comparison with labeled dioxygen shows a shift from m/z 112 to 114
    for dihydroxypyridine. It does not identify the four-carbon product.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-historical-aldehyde
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c5ee/3234743/3593f3bdf4e4/zbc0501186760005.jpg
  locator: PMC3234743, Fig. 5, derivatized product spectrum and structure inset.
  snapshot_sha256: 29d5f28fa9ec8748b51dcb4967adf5537e10104eba5682af5dcbffd1463e9043
  support: supports
  summary: A peak at m/z 174.1 was assigned to a silylated aldehyde. This documents
    the earlier interpretation of the four-carbon product.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-succinate
  kind: primary_source
  reference: PMID:25172510
  locator: PMC4200269, product identification, Fig. 4, oxygen labeling and the proposed
    scheme in Fig. 12.
  snapshot_sha256: 46685a4daa4263ddf1134ffce19b83c805b1458b81fd01554a44c9e5c85780c0
  support: supports
  summary: The His6 preparation gave succinate and no detected succinate semialdehyde.
    The mass spectra, standards and labeling support that correction. The proposed
    sequence of intermediates remains a mechanistic interpretation.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-hspb-model
  kind: primary_source
  reference: PMID:38415602
  locator: PMC10952382, protein preparation, Refined structure of HspB, Tables 1–2,
    C-C cleavage and Fig. 6.
  snapshot_sha256: 0e06757e185a7b202a5c6bae6594ff79780115e8d1e68820ad27f032492cd620
  support: supports
  summary: The authors used a recombinant preparation after tag cleavage. They propose
    rearrangement before hydrolysis from calculations. The three Cys218 substitutions
    gave activities below the reported assay limit. This result alone cannot assign
    a proton-transfer step.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-hspb-crystal
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1339/10952382/8245b4b77107/aem.02255-23.f002.jpg
  locator: PMC10952382, Fig. 2A and D, assembly and pockets.
  snapshot_sha256: 0208b00f001a2ba303259f8ceeadbc1532b4c85b795877c2ad8d26384dc0e714
  support: supports
  summary: The first panel depicts the dimer interface. The predicted pockets in panel
    D do not establish occupancy by substrate or cofactor.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-hspb-figure-six
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1339/10952382/d9688761f307/aem.02255-23.f006.jpg
  locator: PMC10952382, Fig. 6A–D, reaction scheme, horizontal axis and computed energy
    profiles.
  snapshot_sha256: 1327a5caf21f36ba543a648fd875d403bf00450bda9a69335d30157e65a0c703
  support: supports
  summary: The proposed scheme labels C218, while the horizontal axis in B and its
    caption use C214. The modeled rearrangement precedes hydrolysis. The figure does
    not show direct detection of the proposed ester.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-hspb-deposition
  kind: database
  reference: DOI:10.2210/pdb7DA9/pdb
  locator: 7DA9 revision 1.1, entity and source, polymer and sequence alignment, assembly
    1, assembly evidence and atom_site rows.
  snapshot_sha256: 455bad7697942a092cf5856e8c47424dd56f65444231629ed51006c9a494d83b
  support: supports
  summary: The 393-residue S16 polymer matches F8G0M4. Both chains model residues
    5–392 with Gly214 and Cys218. Assembly 1 is dimeric. The coordinates contain protein
    and 483 waters, with no modeled FAD or substrate.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-spm-inference
  kind: primary_source
  reference: PMID:24204321
  locator: Figs. 5B and 5D with complementation results and Discussion of recombinant
    Spm inactivity.
  snapshot_sha256: d38ed433e0db6c96c626758afe18bf6407eaddb68bb278e66db979132d1afe7a
  support: supports
  summary: S16 disruption and complementation implicate spmABC in conversion of 3-succinoylpyridine.
    The proposed cofactor draws on related enzymes. The study does not identify a
    bound chemical species.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: spm-metacyc-structure
  kind: database
  reference: MetaCyc:CPD0-1882
  locator: Pathway Tools 22.5, CML molecule charge, atoms, bonds 23–26, InChI, InChIKey
    and cross-references.
  snapshot_sha256: 20e3ba828c9c3d9b0c578a3cfe285597f3a1283de5e728364cc7e385d4b8a295
  support: supports
  summary: The dioxo structure has formula C19H22MoN8O15P2S2 and charge −2. The entry
    links to CID 46173482 and ChEBI 71308.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: spm-pubchem-link
  kind: database
  reference: PubChem:46173482
  locator: Compound id, charge, bonds, formula, Absolute SMILES, Standard InChI and
    InChIKey.
  snapshot_sha256: 351fff01e84fda4cdfc07716b2b1dca9ad659105212883a3a55dae84f6679c92
  support: supports
  summary: The linked CID agrees in formula, charge and normalized Standard InChI
    with CPD0-1882. The PubChem Mo–S bonds use code 6. The serializations differ.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: spm-pubchem-comparison
  kind: database
  reference: PubChem:135915294
  locator: Compound id, charge, bonds and structure properties compared with CID 46173482.
  snapshot_sha256: 72488a29a55ab3a43b20d63c90f25768f9b1b4fd7fbaef909b74b77011d996d2
  support: supports
  summary: The second CID shares KGCKMLSJAXDKBP-RRNIHQQDSA-J and the same Standard
    InChI. Its SMILES places a double bond differently in the pterin ring. The comparison
    does not add a native cross-reference.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: spm-chebi-structure
  kind: database
  reference: CHEBI:71308
  locator: Chemical data, default structure 3473212 and manual cross-reference to
    MetaCyc.
  snapshot_sha256: e9225962b147b1c1a1dd47b974059e5b4b64e46b9e6f8baad20cfba92349d071
  support: supports
  summary: ChEBI links back to CPD0-1882, but depicts three Mo-bound oxygens, formula
    C19H22MoN8O16P2S2 and charge −4. The different InChIKey also distinguishes these
    representations.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-first-imine
  kind: primary_source
  reference: PMID:33432238
  locator: P5, P9–P18, Methods P27–P31 and P43, Extended Data Figs. 1–2.
  snapshot_sha256: a2aed7a7d4d5202ecad0908dd77a87f73adc9edfce80547504cdc61e87d4ee2b
  support: supports
  summary: The authors describe spontaneous hydrolysis of N-methylmyosmine and distinguish
    the two CycN molecules that accept electrons from reduced NicA2. The localization
    analysis uses predicted targeting signals.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-imine-source
  kind: database
  reference: MetaCyc:RXN-13077
  locator: Reaction frame, spontaneous flag, direction, left and right sides.
  snapshot_sha256: 54fd7be2a66427c5273ca75e3961ee1d93d6c0cf35ec951609f37ab1b4d9aee3
  support: supports
  summary: The spontaneous flag is true. Water participates in the forward conversion
    of CPD-14091 to CPD-14092.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-imine-id
  kind: database
  reference: CHEBI:190393
  locator: ChEBI 255, selected properties of CHEBI:190393 and alternative_id_assertion
    in the archived projection.
  snapshot_sha256: 63392689c37bf53f91c5bb9f0fbc0f9e268d562bf13ed58bf02c72cb01f5c31c
  support: supports
  summary: The active N-methylmyosmine entry lists CHEBI:193521 as an alternative
    identifier. This is the relationship recorded in the selected projection.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-second-imine
  kind: primary_source
  reference: PMID:35835223
  locator: p0015, p0030–p0050 and p0115–p0120, Figs. 1, 3, 5 and 6.
  snapshot_sha256: 5a083e59323008ea0b3c5593aae6383a1a1bcb4f10b355863daa2ce1cc7eab38
  support: supports
  summary: The second imine also hydrolyzes spontaneously. Pnao transfers electrons
    to two CycN molecules. The predicted signal sequences and the expressed polypeptide
    boundaries provide distinct information.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-cycn-chain
  kind: database
  reference: DOI:10.2210/pdb7TLX/pdb
  locator: S16 gene source, entity 1 polymer sequence and SIFTS alignment.
  snapshot_sha256: a06db04fa0685e63596f053931e7a97ecd990019d2fec9818801fb89afb54a4d
  support: supports
  summary: The S16 structure covers residues 28–132 of A0A0E3ELC2. The mature construct
    does not directly establish the cellular location or the native signal-peptide
    boundary.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: s16-late-enzymes
  kind: primary_source
  reference: PMID:22530095
  locator: Enzyme activity methods, metal comparison and Fig. 3D–F with Results and
    captions.
  snapshot_sha256: 3992e04ad2ee4a89a774dde2b148343b4de0fd8cf7fd82fa96541c71dcdb88ff
  support: supports
  summary: Ferrous iron increased activity of recombinant Hpo. The separate purified
    Iso preparation converted maleate to fumarate by HPLC. The spectroscopic assay
    followed maleate loss with a thiol present. Neither measurement defines native
    assembly.
  accessed_at: '2026-12-19T00:55:53.546063Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The native S16 HspB preparation contained roughly one FAD per subunit.
    The recombinant dimer structure and its sequence resolve a residue-label conflict.
    Two proposals for carbon–carbon cleavage remain distinct. The chemical records
    disagree about the Spm cofactor, and S16 Sapd specificity remains open.
  target_ids:
  - MetaCyc:PWY-6993
  evidence_ids:
  - native
  - s16-hspb-preparation
  - s16-hspb-gels
  - s16-hspb-sequence
  - s16-hspb-perturbation
  - s16-hspb-resting
  - s16-dhp-oxygen
  - s16-historical-aldehyde
  - s16-succinate
  - s16-hspb-model
  - s16-hspb-crystal
  - s16-hspb-figure-six
  - s16-hspb-deposition
  - s16-spm-inference
  - spm-metacyc-structure
  - spm-pubchem-link
  - spm-pubchem-comparison
  - spm-chebi-structure
  - s16-first-imine
  - s16-imine-source
  - s16-imine-id
  - s16-second-imine
  - s16-cycn-chain
  - s16-late-enzymes
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The HspB dimer assignments now distinguish native measurements from the
    crystal model. The reaction detail preserves the direct succinate result and both
    proposed cleavage mechanisms. Protein-specific Iso activity is separate from the
    annotated assembly. Three periplasmic assignments are predictions. Six original
    figures, three HspB studies and the 7DA9 coordinates distinguish measured products,
    ligand occupancy and computational proposals. Chemical structures expose the discrepancy
    in the cofactor cross-reference. Separate sources support the two imine hydrolyses
    and the electron acceptors of the upstream enzymes.
  target_ids:
  - MetaCyc:PWY-6993
  evidence_ids:
  - native
  - s16-hspb-preparation
  - s16-hspb-gels
  - s16-hspb-sequence
  - s16-hspb-perturbation
  - s16-hspb-resting
  - s16-dhp-oxygen
  - s16-historical-aldehyde
  - s16-succinate
  - s16-hspb-model
  - s16-hspb-crystal
  - s16-hspb-figure-six
  - s16-hspb-deposition
  - s16-spm-inference
  - spm-metacyc-structure
  - spm-pubchem-link
  - spm-pubchem-comparison
  - spm-chebi-structure
  - s16-first-imine
  - s16-imine-source
  - s16-imine-id
  - s16-second-imine
  - s16-cycn-chain
  - s16-late-enzymes
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain both findings. The bound species and electron acceptor of S16 SpmABC
    remain unknown. No identified S16 Sapd preparation in the inspected studies establishes
    nicotinamide cofactor specificity.
  target_ids:
  - MetaCyc:PWY-6993
  evidence_ids:
  - native
  - s16-hspb-preparation
  - s16-hspb-gels
  - s16-hspb-sequence
  - s16-hspb-perturbation
  - s16-hspb-resting
  - s16-dhp-oxygen
  - s16-historical-aldehyde
  - s16-succinate
  - s16-hspb-model
  - s16-hspb-crystal
  - s16-hspb-figure-six
  - s16-hspb-deposition
  - s16-spm-inference
  - spm-metacyc-structure
  - spm-pubchem-link
  - spm-pubchem-comparison
  - spm-chebi-structure
  - s16-first-imine
  - s16-imine-source
  - s16-imine-id
  - s16-second-imine
  - s16-cycn-chain
  - s16-late-enzymes
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - MetaCyc:PWY-6993
  evidence_ids:
  - projection
findings:
- finding_id: spmabc-physiological-support
  issue_key: nicotine-bacteria-20261213-spmabc-physiological-support
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The S16 moaE phenotype supports cofactor dependence while SpmABC cofactor
    identity and electron acceptor remain unresolved
  description: The S16 moaE phenotype implicates molybdopterin synthesis. The MetaCyc
    structure agrees with the linked PubChem record in formula, charge and Standard
    InChI. The ChEBI structure includes an additional Mo-bound oxygen and differs
    in charge. These comparisons identify the database representations. They do not
    determine the bound species or physiological electron acceptor of S16 SpmABC.
  target_ids:
  - MetaCyc:PWY-6993
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - spm-complement
  - moae-phenotype
  - moae-limit
  - predecessor
  - source-bindings
  - s16-spm-inference
  - spm-metacyc-structure
  - spm-pubchem-link
  - spm-pubchem-comparison
  - spm-chebi-structure
  normalization_reason: The genetic evidence narrows the biochemical question to the
    bound species and physiological partner.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000329Z-nicotine-bacteria-causal-graph
    finding_id: spmabc-physiological-support
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T044629Z-nicotine-hspb-product-correction
    finding_id: spmabc-physiological-support
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-s16-sapd-native-proteomics
    finding_id: spmabc-physiological-support
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-nicotine-degradation-ii-knowledge-level
    finding_id: spmabc-physiological-support
  - repository: CultureBotAI/PathwayMech
    review_id: 20261216T051149Z-s16-spm-molybdopterin-evidence
    finding_id: spmabc-physiological-support
- finding_id: s16-oxidation-catalysts
  issue_key: nicotine-bacteria-20261213-s16-oxidation-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Native S16 Sapd activity and nicotinamide cofactor specificity remain unverified
  description: The S16 locus and proteomic evidence identify AEJ14618.1. The HZN6
    extract and a purified preparation of unspecified origin cannot establish S16
    Sapd cofactor specificity. The direct succinate product of the later HspB assay
    removes any requirement for Sapd in that measured conversion. The formal NADP-linked
    branch remains a historical assignment.
  target_ids:
  - MetaCyc:PWY-6993
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - sapd-old
  - sapd-s1
  - sapd-s2
  - sapd-s4
  - sapd-gb
  - sapd-hzn6
  - sapd-new
  - sapd-si
  - predecessor
  - source-bindings
  - s16-hspb-perturbation
  - s16-historical-aldehyde
  - s16-succinate
  - s16-hspb-model
  normalization_reason: The locus-to-protein identity and S16 proteomic observation
    are resolved. Direct S16 biochemistry remains unresolved after checking the measured
    preparations and their strain provenance.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000329Z-nicotine-bacteria-causal-graph
    finding_id: s16-oxidation-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T044629Z-nicotine-hspb-product-correction
    finding_id: s16-oxidation-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-s16-sapd-native-proteomics
    finding_id: s16-oxidation-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-nicotine-degradation-ii-knowledge-level
    finding_id: s16-oxidation-catalysts
  - repository: CultureBotAI/PathwayMech
    review_id: 20261216T051149Z-s16-spm-molybdopterin-evidence
    finding_id: s16-oxidation-catalysts
actions:
- action_id: resolve-spmabc-physiological-support
  description: Seek direct identification of the bound cofactor and physiological
    electron acceptor of S16 SpmABC. Preserve the source-specific structures and resolve
    the oxygen and charge discrepancy before asserting chemical equivalence.
  finding_ids:
  - spmabc-physiological-support
  target_ids:
  - MetaCyc:PWY-6993
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected sources, claim-specific locators and preparation or chemical
    identity.
  - Write supported changes through native history and save a successor scientific
    review.
- action_id: resolve-s16-oxidation-catalysts
  description: Seek a direct substrate and nicotinamide-cofactor comparison on an
    identified S16 Sapd preparation. Preserve the verified native protein identity,
    the separate HZN6 and unspecified recombinant results, and the HspB direct-succinate
    correction.
  finding_ids:
  - s16-oxidation-catalysts
  target_ids:
  - MetaCyc:PWY-6993
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected sources, claim-specific locators and preparation or chemical
    identity.
  - Write supported changes through native history and save a successor scientific
    review.
limitations:
- Resting-cell HPLC reports metabolite conversion. Neither S16 complementation result
  identifies the nucleotide form or occupancy of the cofactor in purified SpmABC.
- A native S16 growth phenotype and protein enrichment do not determine the cofactor
  preference or quantify flux through this reaction.
- The HZN6 and 2026 measurements use distinct preparations. The 2026 manuscript and
  supplement leave the Sapd sequence origin unspecified.
- The flavin estimate pertains to the native preparation. The recombinant crystal
  has no modeled ligand. Both cleavage mechanisms remain proposals. Signal peptides
  and construct boundaries do not establish the native cellular distribution of the
  three proteins.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261216T051149Z-s16-spm-molybdopterin-evidence
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native flavin determination and the recombinant crystal answer different questions.
  The S16 Sapd identity and its unresolved nicotinamide selectivity remain distinct.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
