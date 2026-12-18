# Scientific successor review of protocatechuate catabolic process, ortho-cleavage

- Review: 20261218T112621Z-protocatechuate-pcad-inhibition-recovery
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-18T11:26:14.991885Z
- Finished UTC: 2026-12-18T11:26:21.790853Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The protocatechuate branch supplies enol-lactone through decarboxylation. The independent inhibition study used an isomerase to supply that substrate. The measured hydrolase effects now separate initial inhibition from recovery. The assembly remains unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 20a177d263f1bd5ffc66de9f7e24ea7ffd8b4f0c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0019618 | data/pathways/protocatechuate-ortho-cleavage.yaml | maintained | protocatechuate catabolic process, ortho-cleavage |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | GO:0019618 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | GO:0019618 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/kgx | passed | True | GO:0019618 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | GO:0019618 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | GO:0019618 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | GO:0019618 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | GO:0019618 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | GO:0019618 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | GO:0019618 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | GO:0019618 | 8448 passed, 3 skipped, 22 warnings in 7209.77s (2:00:09) |
| git diff --check | passed | True | GO:0019618 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: GO:0019618.

The protocatechuate branch supplies enol-lactone through decarboxylation. The independent inhibition study used an isomerase to supply that substrate. The measured hydrolase effects now separate initial inhibition from recovery. The assembly remains unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: GO:0019618.

Two thiol reagents inactivated the P. putida preparation. The recovery edge applies to the p-chloromercuribenzoate-treated enzyme. The control compounds and the separate product-inhibition conditions are explicit. The published reaction scheme supports the substrate, water, product and downstream transfer roles. The PubChem identity is independently verified. The remaining chain count cannot be inferred from normalized reagent equivalents.

### Explicit predecessor finding reassessment

completeness: concern. Targets: GO:0019618.

Keep the PcaD assembly finding open. The experimental activity and thiol responses are distinct from chain count. The PcaB and PHK findings retain their earlier resolutions. Their evidence and preparation-specific restrictions are unchanged.

### Native and generated graph agreement

representation: supported. Targets: GO:0019618.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### pcad-assembly: The hydrolase titration assumes a molecular mass and leaves the chain count open

major / open / confirmed; issue key: aromatic-cleavage-20261212-pcad-assembly.

McCorkle et al. name strain 2178 as the parent of PRS2260. The strain tables connect PRS2178 through PRS2015 and PRS2000 to PRS1 (ATCC 12633). NBRC lists that accession as a corresponding deposit of NBRC 14164. BAN52781.1 and the 1980 N terminus agree at 36 of 37 measured positions. A separate peptide matches 21 of 21 residues, but that peptide has no documented source strain. The 1980 native and denatured mass estimates led to a trimer interpretation. The 1984 monomer statement cites unpublished sequencing. The strain pedigree identifies an ancestral line, while the allele and number of chains in the PRS2260 preparation remain unresolved. The p-chloromercuribenzoate titration assumes 33 kDa and cannot resolve the subunit count independently. The inhibition and recovery experiments identify a preparation by species.

### pcab-assembly: The PcaB tetramer annotation identifies its source and the distinct 1RE5 preparation

major / resolved / confirmed; issue key: aromatic-cleavage-20261212-pcab-assembly.

On proto-029, MetaCyc supplies the four-subunit coefficient. The 1RE5 crystal contains four 450-residue chains of a KT2440-attributed protein expressed in E. coli. Its sequence differs from the PRS2000 pPX81 translation in six of the first 183 residues. The PRS2000 extract and recombinant activity assays leave the native oligomeric state of that preparation undetermined.

Disposition: The predecessor expressly allowed retaining a source-attributed, unverified assembly annotation. The native coefficient is attributed to MetaCyc, the structural comparison names its construct, and the review retains the historical PRS2000 oligomeric state as a limitation. This fulfills the annotation action.

### pcagh-phk-taxon: PHK strain attribution corrected across all four PcaGH assignments

major / resolved / confirmed; issue key: protocatechuate-20261215-pcagh-phk-taxon.

The prior graph assigned measurements from PHK to P. putida. The native record now identifies PHK as B. cepacia DBO1 (ATCC 29424), cites strain-specific P. putida measurements and withholds the mixed source frame’s two fixed component counts. The full 1981 title is preserved.

Disposition: The four affected edges and subject qualifiers now distinguish the two organisms. The graph carries no copy-number inference from the PHK measurements. The separate 1982 notice remains explicitly uninspected.

## Recommended Actions And Acceptance Checks

### resolve-pcad-assembly

Seek sequence-resolved native mass or subunit-count evidence for PRS2260 PcaD. Preserve the distinction between the PRS strain pedigree, the NBRC translation and the unassigned donor of the separate peptide. Keep the assumed molecular mass separate from independent measurements of native assembly.

- Inspect original preparation-specific oligomer measurements and exact sequence or strain identity.
- Preserve competing historical evidence and source-access limits. Write supported corrections through native history and save a successor assessment after required checks.

### resolve-pcab-assembly

The source-attribution action is complete. A future solution-state measurement on a sequence-identified PRS2000 PcaB preparation could establish its biological subunit count and justify a new preparation-specific assertion.

- Inspect original preparation-specific oligomer measurements and exact sequence or strain identity.
- Preserve competing historical evidence and source-access limits. Write supported corrections through native history and save a successor assessment after required checks.

### correct-pcagh-phk-taxon

The corrected record identifies both strains and assigns the qualitative P. putida claims to the appropriate biochemical and structural sources. Both unsupported coefficients are removed and the 1982 bibliographic correction remains separately qualified.

- Name the historical PHK/DBO1 material and ATCC 29424 in the relevant provenance and preserve the 1981 bibliographic title.
- Check proto-023, proto-027, proto-028 and proto-032, including their subject qualifiers. Distinguish source database statements, PHK observations and independent P. putida preparation evidence.
- Verify the applied record and its page and KGX projections. Keep the scope of the separate 1982 published correction explicit unless its body is independently inspected.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/protocatechuate-ortho-cleavage.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 48 top-level edges and 53 references. The updated graph separates hydrolase activity, inhibition and recovery of the inhibited enzyme. The subunit count remains unresolved. |
| predecessor | reviews/structured/20261216T083432Z-protocatechuate-pcad-strain-lineage/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the PcaD assembly finding open. The experimental activity and thiol responses are distinct from chain count. The PcaB and PHK findings retain their earlier resolutions. Their evidence and preparation-specific restrictions are unchanged. |
| projection | Final generated record page and KGX export for GO:0019618; .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-and-putida-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Two thiol reagents inactivated the P. putida preparation. The recovery edge applies to the p-chloromercuribenzoate-treated enzyme. The control compounds and the separate product-inhibition conditions are explicit. |
| pcad-isolate | PMID:7391022; Retained web extraction, Bacterial Strain and Growth Conditions, lines 2147–2167. | supports | The authors describe the hydrolase source PRS2260 as a phage-resistant isolate from strain 2178. |
| pcad-parents | PMID:6501217; Scanned article p. 624, Table 1, PRS2178 and PRS2015 rows, Parent strain column. | supports | The table lists PRS2015 as the parent of PRS2178 and PRS2000 as the parent of PRS2015. |
| pcad-type-origin | PMID:8083169; Scanned article p. 5773, Table 1, first P. putida row. | supports | The strain list identifies PRS2000 as a wild-type derivative of PRS1 (ATCC 12633). |
| pcad-type-catalogue | https://www.nite.go.jp/nbrc/catalogue/NBRCCatalogueDetailServlet?CAT=00014164&amp;ID=IFO; NBRC 14164, catalogue heading and Other Culture Collection No. row. Digest covers only those two public HTML elements separated by a newline. | supports | The issuing catalogue for Pseudomonas putida NBRC 14164 lists ATCC 12633 as a corresponding deposit. |
| pcad-n-terminus | PMID:6776535; Scanned p. 5368, Figure 6, Pseudomonas Hydrolase rows numbered 1–20 and 21–37; Figure 7, bottom row, checks positions 1–30. P. 5366 and reference 4 on p. 5369 identify the source study. | supports | Mature residues 18–19 are Glu–Asn. Residue 36 is Arg. The full numbered N-terminal sequence was inspected against both comparator translations. |
| pcad-tryptic | PMID:3804974; Scanned p. 708, Figure 5, lower enol-lactone hydrolase row and caption, with accompanying Discussion and acknowledgments. | supports | The 21-residue tryptic peptide from P. putida enol-lactone hydrolase was supplied by Yeh. The printed position 60 pertains to the separate dienelactone hydrolase row. The location in the enol-lactone hydrolase and the source strain were not specified. |
| pcad-type-translation | NCBIProtein:BAN52781.1; DDBJ DAD translation, NBRC 14164, gene pcaD, locus PP4_09280, precursor residues 2–38 and 172–192. | supports | Of the N-terminal residues, 36/37 agree. The historical Arg36 aligns to Trp37 of the 263-residue reference translation. The internal peptide matches all 21 residues at 172–192. |
| pcad-kt2440 | UniProtKB:Q88N36; Retained UniProtKB entry, /sequence/value, precursor residues 2–38 and 172–192. | supports | KT2440 differs at three positions in the N-terminal comparison and at two positions in the independently published tryptic peptide comparison. |
| pcab-prs2000-activity | DOI:10.18419/opus-1709; University of Stuttgart dissertation, Manuscript 1, pp. 47–51, Table 1 and expression cloning, p. 61, PRS2000 results. | supports | Protocatechuate-grown PRS2000 extract and partially purified N-terminally His-tagged PcaB from E. coli BL21(pSHPpCMLE) had 2.0 and 240 U/mg protein, respectively, with 3-carboxy-cis,cis-muconate. |
| pcab-1re5 | DOI:10.2210/pdb1re5/pdb; 1RE5 mmCIF, _pdbx_struct_assembly id 1; entity 1 polymer sequence, gene source, host and chains; _struct_ref_seq_dif at 64. | supports | The KT2440-attributed preparation forms a crystallographic homotetramer. Its Thr64 conflicts with Val64 of the mapped Q88N37 reference. |
| pcab-prs2000-sequence | NCBIProtein:AAA25920.1; NCBI GenPept, Williams et al. pcaB, L17082.1:75..1298, source PRS2000, library pPX81, ORIGIN residues 1–183. | supports | The deposited PRS2000 translation differs from 1RE5 at six positions in the upstream 183 residues. The frameshift caution and incomplete historical reference preclude a whole-protein identity assignment. |
| phk-1981-name | PMID:6273403 https://doi.org/10.1016/S0021-9258(18)42947-X; Original Materials, Bacterial Growth, p. 12673. The historical paper’s original text is visible on its publication profile. SHA-256 identifies the retained nomenclature reading. | supports | Bull and Ballou obtained the strain from D. W. Ribbons. They identify its earlier designation as Pseudomonas fluorescens PHK and use P. putida for that same material in 1981. |
| phk-1983-reidentification | PMID:6643491 https://doi.org/10.1016/S0021-9258(17)43877-4; Original first-page footnote on bacterial nomenclature, printed p. 14413. Its original text is visible on the publication profile. SHA-256 identifies the retained nomenclature reading. | supports | The laboratory identifies its former P. fluorescens PHK and its 1981 P. putida as the same material and explicitly reclassifies it as Pseudomonas cepacia. |
| phk-1998-name | PMID:9851995 https://doi.org/10.1128/JB.180.24.6529-6537.1998; Original ASM article, Materials and Methods, bacterial strains and plasmids, first paragraph; bibliography item 12. SHA-256 identifies the retained nomenclature reading. | supports | Chang and Zylstra identify Burkholderia cepacia DBO1, the Bull and Ballou 1981 material cited in reference 12, and Ribbons PHK as the same strain. They identify ATCC 29424 as the deposited PHK culture. |
| phk-atcc-29424 | ATCC 29424 https://www.atcc.org/products/29424; ATCC collection record, organism title, Strain designation and History / Deposited as. | supports | ATCC lists strain PHK as Burkholderia cepacia and records its historical deposit as Pseudomonas fluorescens. |
| frazee-source-strain | PMID:8407791; Original scanned J. Bacteriol. p. 6194. Abstract and both columns of the Introduction. | supports | The authors identify ATCC 23975 as P. putida under the revised nomenclature. They distinguish the alpha and beta chains and link the strain to its structural series. |
| frazee-iron-and-kinetics | PMID:8407791; Original scanned J. Bacteriol. p. 6199. Figure 5 and caption. Table 2, WT and recombinant rows, column headings, footnotes b–d and physical characterization. | supports | The WT and recombinant preparations show corresponding alpha and beta bands. Table 2 lists 6.0 and 8.4 mol Fe/mol enzyme respectively. The WT row, cited to earlier publications, and the recombinant row both report protocatechuate kinetics. The adjacent text distinguishes the crystallographic sites from the isolated enzyme iron measurements. |
| structure-2pcd | DOI:10.2210/pdb2pcd/pdb; wwPDB 2PCD mmCIF. _entity, _entity_src_gen.pdbx_gene_src_scientific_name, _pdbx_struct_assembly, _pdbx_struct_assembly_gen, _pdbx_struct_oper_list, _chem_comp and _atom_site. | supports | P. putida is the deposited source organism. The 24-chain author assembly and modeled Fe(III) belong to this structure. Six alpha and six beta chains and six modeled iron coordinates occur in the asymmetric unit. The source strain is unspecified in the mmCIF. |
| putida-atcc-23975 | https://www.atcc.org/products/23975; ATCC collection record, official organism and strain designation. | supports | ATCC lists Pseudomonas putida B-10 under accession 23975. The collection entry is independent of the ATCC 29424 PHK entry. |
| chang-publisher-nomenclature | PMID:9851995; Publisher Materials and Methods, Bacterial strains, plasmids, and media. First two sentences, retained text extraction. | supports | Chang and Zylstra explicitly identify the Bull and Ballou material, DBO1 and the historical Ribbons PHK strain, and give ATCC 29424 as the PHK deposit. |
| pcad-scheme | PMID:6591865; Fig. 1 and caption, p. 103, hydrolysis and CoA-transfer arrows. | supports | The original scheme shows water and the enol-lactone as inputs and β-ketoadipate as the product passed to the next module. Formal ionic balance is from the reaction authority. The second enzyme lies outside this module. |
| pcad-coupled | PMID:6591865; Inhibition by β-ketoadipate, p. 103, left column. Results on pp. 103–104 and Discussion on p. 104. | supports | The assay generated substrate with muconolactone isomerase. Additional isomerase did not reverse product inhibition. The two product concentrations, adipate and levulinate controls and lack of protection against the thiol reagent constrain the result. The assay does not test the corresponding transfer from the protocatechuate branch decarboxylase. |
| pcad-mass | PMID:6591865; Chemicals and enzymes and Fig. 2, p. 103. Compare Figs. 3–5 on p. 104. | supports | A mass of 33 kDa was assumed in calculating molar amounts. The unpublished amino acid sequence is cited for the monomer interpretation. The Fig. 2 endpoint is consequently no independent measurement of subunit count. The other three figures concern different enzymes or preparations. |
| pcad-pcmb | PMID:6591865; Fig. 2a–b and Results, p. 103. | supports | The original curves show decreasing residual activity with increasing p-chloromercuribenzoate. The titration included 4 µM dithiothreitol. Its molar equivalents refer to an assumed enzyme mass. The donor strain is unspecified. |
| pcad-recovery | PMID:6591865; Inhibition of enol-lactone hydrolases, first paragraph on p. 103. Discussion on p. 104. | supports | The authors report 95% recovery with dithiothreitol after complete inhibition by p-chloromercuribenzoate. Inactivation by 5,5′-dithiobis(2-nitrobenzoic acid) did not show the same recovery. Only the previously inhibited enzyme is the object of the positive effect. The data do not identify a modified residue by sequence. |
| pcad-reagent | PubChem:21226146; Original PubChem property response, PropertyTable.Properties[0], CID 21226146. | supports | The benzoate anion retains chlorine and has charge −1. Comparison with ChEBI 255 distinguishes the neutral acid and the chlorine-free mercuribenzoate. The solution species and reagent stereochemistry were not measured in the enzyme study. |

## Limits And Additional Notes

- The 1980 strain statement comes from a retained text extraction. Both subsequent strain tables were examined in original page scans.
- PcaD peptide data distinguish the compared protein sequences. Their combination does not establish a complete PRS2260 sequence, exact equality to NBRC 14164, a catalytic cysteine, or the native oligomeric state. The explicit PcaD trimer membership remains withheld.
- The direct primary solution-assembly evidence for the specific PRS2000 PcaB preparation remains unavailable. The 1RE5 crystallographic assembly has a different sequence.
- The 1982 correction is indexed at JBC 257:4010. Its text remains uninspected. The later nomenclature correction rests on independent primary evidence.
- The generic MetaCyc protein and subunit identifiers do not establish a sequence match to each experimental preparation. The crystallographic count describes the deposited structure; observed iron loading varies between preparations.
- The inhibition and recovery experiments identify P. putida at species level. Fig. 2 values are approximate readings. The 33 kDa mass assumption underlies the molar comparison.
- The proposed nucleophilic role of a thiol and a possible thioester intermediate remain hypotheses. Neither isolated catalytic residues nor physiological feedback are assigned.
- The thiol titration assumed a molecular mass of 33 kDa. It cannot independently determine a chain count.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T112621Z-protocatechuate-pcad-inhibition-recovery
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of protocatechuate catabolic process, ortho-cleavage
started_at: '2026-12-18T11:26:14.991885Z'
finished_at: '2026-12-18T11:26:21.790853Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator performed this self-review. It has no independent
    or human sign-off.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: The protocatechuate branch supplies enol-lactone through decarboxylation.
  The independent inhibition study used an isomerase to supply that substrate. The
  measured hydrolase effects now separate initial inhibition from recovery. The assembly
  remains unresolved.
source:
  git_revision: 20a177d263f1bd5ffc66de9f7e24ea7ffd8b4f0c
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1b6c475515b490d015093509f9ffa311fc52b427a0bfe7ddab5ac8705c9eaf69
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e30c73a3b7063981134e72a11b67ad852161afb0ab330ccbd9dfedd37416656b
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: bd41ecbd195143d3960e11d95c8009ce35f54eba09aed7656cb0f85dd4764890
    role: context
  - path: data/pathways/protocatechuate-ortho-cleavage.yaml
    sha256: 526044c904440fa9a784f3244a78949f96901078aad181fd9bf71c68e35a0ed8
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-and-putida-application.json
    sha256: df425ceed74ac4509cb6a15bfda7fbc1ffad543f048a7fa94004bafb54257d5f
    role: context
  - path: reviews/structured/20261216T083432Z-protocatechuate-pcad-strain-lineage/review.yaml
    sha256: 2638057eb9776d4e45d3da3293e5585829f4a329852d8eb3c3f8856361eb253a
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
- target_id: GO:0019618
  path: data/pathways/protocatechuate-ortho-cleavage.yaml
  label: protocatechuate catabolic process, ortho-cleavage
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:0019618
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
  - GO:0019618
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - GO:0019618
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - GO:0019618
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - GO:0019618
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - GO:0019618
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - GO:0019618
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - GO:0019618
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - GO:0019618
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - GO:0019618
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 7209.77s (2:00:09)
  target_ids:
  - GO:0019618
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - GO:0019618
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/protocatechuate-ortho-cleavage.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-18T11:26:21.790853Z'
  support: supports
  snapshot_sha256: 526044c904440fa9a784f3244a78949f96901078aad181fd9bf71c68e35a0ed8
  summary: The record has 48 top-level edges and 53 references. The updated graph
    separates hydrolase activity, inhibition and recovery of the inhibited enzyme.
    The subunit count remains unresolved.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261216T083432Z-protocatechuate-pcad-strain-lineage/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-18T11:26:21.790853Z'
  support: context_only
  snapshot_sha256: 2638057eb9776d4e45d3da3293e5585829f4a329852d8eb3c3f8856361eb253a
  summary: Keep the PcaD assembly finding open. The experimental activity and thiol
    responses are distinct from chain count. The PcaB and PHK findings retain their
    earlier resolutions. Their evidence and preparation-specific restrictions are
    unchanged.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for GO:0019618
  locator: .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-and-putida-1218/final-output-checks.json
  accessed_at: '2026-12-18T11:26:21.790853Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-and-putida-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-18T11:26:21.790853Z'
  support: supports
  snapshot_sha256: df425ceed74ac4509cb6a15bfda7fbc1ffad543f048a7fa94004bafb54257d5f
  summary: Two thiol reagents inactivated the P. putida preparation. The recovery
    edge applies to the p-chloromercuribenzoate-treated enzyme. The control compounds
    and the separate product-inhibition conditions are explicit.
- evidence_id: pcad-isolate
  kind: primary_source
  reference: PMID:7391022
  locator: Retained web extraction, Bacterial Strain and Growth Conditions, lines
    2147–2167.
  snapshot_sha256: 86421807d2b899e4bbff1294861b2b459b38042fef2d24712c0f52a8c3690bea
  support: supports
  summary: The authors describe the hydrolase source PRS2260 as a phage-resistant
    isolate from strain 2178.
  accessed_at: '2026-12-16T08:33:43.653892Z'
- evidence_id: pcad-parents
  kind: primary_source
  reference: PMID:6501217
  locator: Scanned article p. 624, Table 1, PRS2178 and PRS2015 rows, Parent strain
    column.
  snapshot_sha256: 97a9a7f3d4330d46686f0695de875383b259936dcf58cb05b4dbe2367ae409b3
  support: supports
  summary: The table lists PRS2015 as the parent of PRS2178 and PRS2000 as the parent
    of PRS2015.
  accessed_at: '2026-12-16T08:33:43.653892Z'
- evidence_id: pcad-type-origin
  kind: primary_source
  reference: PMID:8083169
  locator: Scanned article p. 5773, Table 1, first P. putida row.
  snapshot_sha256: e5f47abbeb8771c15867605846d4baece79616c397a1e975c47c6299d52c45d4
  support: supports
  summary: The strain list identifies PRS2000 as a wild-type derivative of PRS1 (ATCC
    12633).
  accessed_at: '2026-12-16T08:33:43.653892Z'
- evidence_id: pcad-type-catalogue
  kind: database
  reference: https://www.nite.go.jp/nbrc/catalogue/NBRCCatalogueDetailServlet?CAT=00014164&ID=IFO
  locator: NBRC 14164, catalogue heading and Other Culture Collection No. row. Digest
    covers only those two public HTML elements separated by a newline.
  snapshot_sha256: 6814a47dcd58ec88f59305438632af17be0ffccaf3f68dc2a2d0c975e8bb1ae3
  support: supports
  summary: The issuing catalogue for Pseudomonas putida NBRC 14164 lists ATCC 12633
    as a corresponding deposit.
  accessed_at: '2026-12-16T08:33:43.653892Z'
- evidence_id: pcad-n-terminus
  kind: primary_source
  reference: PMID:6776535
  locator: Scanned p. 5368, Figure 6, Pseudomonas Hydrolase rows numbered 1–20 and
    21–37; Figure 7, bottom row, checks positions 1–30. P. 5366 and reference 4 on
    p. 5369 identify the source study.
  support: supports
  snapshot_sha256: da334714258d021e1f51bf57ad0f5b3f514e976e9c0cd979688cd7ed85da7a0f
  summary: Mature residues 18–19 are Glu–Asn. Residue 36 is Arg. The full numbered
    N-terminal sequence was inspected against both comparator translations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pcad-tryptic
  kind: primary_source
  reference: PMID:3804974
  locator: Scanned p. 708, Figure 5, lower enol-lactone hydrolase row and caption,
    with accompanying Discussion and acknowledgments.
  support: supports
  snapshot_sha256: 8cd69e142b70dd859ea39b76f4273699eb7a951fa70db210a7ee36a1d687afdc
  summary: The 21-residue tryptic peptide from P. putida enol-lactone hydrolase was
    supplied by Yeh. The printed position 60 pertains to the separate dienelactone
    hydrolase row. The location in the enol-lactone hydrolase and the source strain
    were not specified.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pcad-type-translation
  kind: primary_source
  reference: NCBIProtein:BAN52781.1
  locator: DDBJ DAD translation, NBRC 14164, gene pcaD, locus PP4_09280, precursor
    residues 2–38 and 172–192.
  support: supports
  snapshot_sha256: 9b5566928226110f862a9dc4e83f11ebf8a1b9916ba2c46d6f163828ff8fe67b
  summary: Of the N-terminal residues, 36/37 agree. The historical Arg36 aligns to
    Trp37 of the 263-residue reference translation. The internal peptide matches all
    21 residues at 172–192.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pcad-kt2440
  kind: primary_source
  reference: UniProtKB:Q88N36
  locator: Retained UniProtKB entry, /sequence/value, precursor residues 2–38 and
    172–192.
  support: supports
  snapshot_sha256: ddd53c9c676d8848d435db93b0abd422af2b88ad7854893f2770299fe861eef1
  summary: KT2440 differs at three positions in the N-terminal comparison and at two
    positions in the independently published tryptic peptide comparison.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pcab-prs2000-activity
  kind: primary_source
  reference: DOI:10.18419/opus-1709
  locator: University of Stuttgart dissertation, Manuscript 1, pp. 47–51, Table 1
    and expression cloning, p. 61, PRS2000 results.
  support: supports
  snapshot_sha256: 7b4fdf2aaa6da364bb2e8581486b53475695398994e3f3aef893c54aec7dbf95
  summary: Protocatechuate-grown PRS2000 extract and partially purified N-terminally
    His-tagged PcaB from E. coli BL21(pSHPpCMLE) had 2.0 and 240 U/mg protein, respectively,
    with 3-carboxy-cis,cis-muconate.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pcab-1re5
  kind: primary_source
  reference: DOI:10.2210/pdb1re5/pdb
  locator: 1RE5 mmCIF, _pdbx_struct_assembly id 1; entity 1 polymer sequence, gene
    source, host and chains; _struct_ref_seq_dif at 64.
  support: supports
  snapshot_sha256: 974bfa19f6dac4040ab636b89185088a54a495a7889b2f8ee160815ad9d646eb
  summary: The KT2440-attributed preparation forms a crystallographic homotetramer.
    Its Thr64 conflicts with Val64 of the mapped Q88N37 reference.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pcab-prs2000-sequence
  kind: primary_source
  reference: NCBIProtein:AAA25920.1
  locator: NCBI GenPept, Williams et al. pcaB, L17082.1:75..1298, source PRS2000,
    library pPX81, ORIGIN residues 1–183.
  support: supports
  snapshot_sha256: 04320986a764de412a731dfeeb96cd9764010247b5642e4d1eb2b87a498c97dd
  summary: The deposited PRS2000 translation differs from 1RE5 at six positions in
    the upstream 183 residues. The frameshift caution and incomplete historical reference
    preclude a whole-protein identity assignment.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: phk-1981-name
  kind: primary_source
  reference: PMID:6273403 https://doi.org/10.1016/S0021-9258(18)42947-X
  locator: Original Materials, Bacterial Growth, p. 12673. The historical paper’s
    original text is visible on its publication profile. SHA-256 identifies the retained
    nomenclature reading.
  support: supports
  snapshot_sha256: eeb1a793d14ad178d8977e83a5ba89e84625a0b84aa154af48c960309b70fff6
  summary: Bull and Ballou obtained the strain from D. W. Ribbons. They identify its
    earlier designation as Pseudomonas fluorescens PHK and use P. putida for that
    same material in 1981.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: phk-1983-reidentification
  kind: primary_source
  reference: PMID:6643491 https://doi.org/10.1016/S0021-9258(17)43877-4
  locator: Original first-page footnote on bacterial nomenclature, printed p. 14413.
    Its original text is visible on the publication profile. SHA-256 identifies the
    retained nomenclature reading.
  support: supports
  snapshot_sha256: 2f70ee626b7104824b607c7cd1bdd4083fda8dec76eae5569a4b342e1d5e0c26
  summary: The laboratory identifies its former P. fluorescens PHK and its 1981 P.
    putida as the same material and explicitly reclassifies it as Pseudomonas cepacia.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: phk-1998-name
  kind: primary_source
  reference: PMID:9851995 https://doi.org/10.1128/JB.180.24.6529-6537.1998
  locator: Original ASM article, Materials and Methods, bacterial strains and plasmids,
    first paragraph; bibliography item 12. SHA-256 identifies the retained nomenclature
    reading.
  support: supports
  snapshot_sha256: 65fcb4b96711fa807735639a9f00574a39c7958cfad6647fe281b13ee5e4e2b4
  summary: Chang and Zylstra identify Burkholderia cepacia DBO1, the Bull and Ballou
    1981 material cited in reference 12, and Ribbons PHK as the same strain. They
    identify ATCC 29424 as the deposited PHK culture.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: phk-atcc-29424
  kind: database
  reference: ATCC 29424 https://www.atcc.org/products/29424
  locator: ATCC collection record, organism title, Strain designation and History
    / Deposited as.
  support: supports
  snapshot_sha256: d62851758f15cac43b4fa6e64de0388a7bd290f30c7ab050fbfac9cdb862e4d5
  summary: ATCC lists strain PHK as Burkholderia cepacia and records its historical
    deposit as Pseudomonas fluorescens.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: frazee-source-strain
  kind: primary_source
  reference: PMID:8407791
  locator: Original scanned J. Bacteriol. p. 6194. Abstract and both columns of the
    Introduction.
  support: supports
  snapshot_sha256: fd979e9ea5dcac0a937b3fb98ef486152be0e147aa7881f3e15edeb2ea122a3d
  summary: The authors identify ATCC 23975 as P. putida under the revised nomenclature.
    They distinguish the alpha and beta chains and link the strain to its structural
    series.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: frazee-iron-and-kinetics
  kind: primary_source
  reference: PMID:8407791
  locator: Original scanned J. Bacteriol. p. 6199. Figure 5 and caption. Table 2,
    WT and recombinant rows, column headings, footnotes b–d and physical characterization.
  support: supports
  snapshot_sha256: 4c0a8d1ec50b3820ce2d68a93945bed3710efb518c0b16398b4fbc795ff9d572
  summary: The WT and recombinant preparations show corresponding alpha and beta bands.
    Table 2 lists 6.0 and 8.4 mol Fe/mol enzyme respectively. The WT row, cited to
    earlier publications, and the recombinant row both report protocatechuate kinetics.
    The adjacent text distinguishes the crystallographic sites from the isolated enzyme
    iron measurements.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: structure-2pcd
  kind: primary_source
  reference: DOI:10.2210/pdb2pcd/pdb
  locator: wwPDB 2PCD mmCIF. _entity, _entity_src_gen.pdbx_gene_src_scientific_name,
    _pdbx_struct_assembly, _pdbx_struct_assembly_gen, _pdbx_struct_oper_list, _chem_comp
    and _atom_site.
  support: supports
  snapshot_sha256: 76701853939130e3c5e754a6ec2ac71c54ac00d578d5889cb724c9bc2fca7e5a
  summary: P. putida is the deposited source organism. The 24-chain author assembly
    and modeled Fe(III) belong to this structure. Six alpha and six beta chains and
    six modeled iron coordinates occur in the asymmetric unit. The source strain is
    unspecified in the mmCIF.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: putida-atcc-23975
  kind: primary_source
  reference: https://www.atcc.org/products/23975
  locator: ATCC collection record, official organism and strain designation.
  support: supports
  snapshot_sha256: 4592276677d9184747f88511710219b46d7c0774568e2bebda6a649bc4052b7a
  summary: ATCC lists Pseudomonas putida B-10 under accession 23975. The collection
    entry is independent of the ATCC 29424 PHK entry.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: chang-publisher-nomenclature
  kind: primary_source
  reference: PMID:9851995
  locator: Publisher Materials and Methods, Bacterial strains, plasmids, and media.
    First two sentences, retained text extraction.
  support: supports
  snapshot_sha256: 61faaa06e8a7c9e04167c2e8a4670b7d5b2663877215c6526b014aa35cba1f6d
  summary: Chang and Zylstra explicitly identify the Bull and Ballou material, DBO1
    and the historical Ribbons PHK strain, and give ATCC 29424 as the PHK deposit.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pcad-scheme
  kind: primary_source
  reference: PMID:6591865
  locator: Fig. 1 and caption, p. 103, hydrolysis and CoA-transfer arrows.
  snapshot_sha256: 3d31b58834688f30ff88173c8c578dc0823c99f8b3e82d70d8f0d32a43dd7d2a
  support: supports
  summary: The original scheme shows water and the enol-lactone as inputs and β-ketoadipate
    as the product passed to the next module. Formal ionic balance is from the reaction
    authority. The second enzyme lies outside this module.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: pcad-coupled
  kind: primary_source
  reference: PMID:6591865
  locator: Inhibition by β-ketoadipate, p. 103, left column. Results on pp. 103–104
    and Discussion on p. 104.
  snapshot_sha256: 3d31b58834688f30ff88173c8c578dc0823c99f8b3e82d70d8f0d32a43dd7d2a
  support: supports
  summary: The assay generated substrate with muconolactone isomerase. Additional
    isomerase did not reverse product inhibition. The two product concentrations,
    adipate and levulinate controls and lack of protection against the thiol reagent
    constrain the result. The assay does not test the corresponding transfer from
    the protocatechuate branch decarboxylase.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: pcad-mass
  kind: primary_source
  reference: PMID:6591865
  locator: Chemicals and enzymes and Fig. 2, p. 103. Compare Figs. 3–5 on p. 104.
  snapshot_sha256: 3d31b58834688f30ff88173c8c578dc0823c99f8b3e82d70d8f0d32a43dd7d2a
  support: supports
  summary: A mass of 33 kDa was assumed in calculating molar amounts. The unpublished
    amino acid sequence is cited for the monomer interpretation. The Fig. 2 endpoint
    is consequently no independent measurement of subunit count. The other three figures
    concern different enzymes or preparations.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: pcad-pcmb
  kind: primary_source
  reference: PMID:6591865
  locator: Fig. 2a–b and Results, p. 103.
  snapshot_sha256: 3d31b58834688f30ff88173c8c578dc0823c99f8b3e82d70d8f0d32a43dd7d2a
  support: supports
  summary: The original curves show decreasing residual activity with increasing p-chloromercuribenzoate.
    The titration included 4 µM dithiothreitol. Its molar equivalents refer to an
    assumed enzyme mass. The donor strain is unspecified.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: pcad-recovery
  kind: primary_source
  reference: PMID:6591865
  locator: Inhibition of enol-lactone hydrolases, first paragraph on p. 103. Discussion
    on p. 104.
  snapshot_sha256: 3d31b58834688f30ff88173c8c578dc0823c99f8b3e82d70d8f0d32a43dd7d2a
  support: supports
  summary: The authors report 95% recovery with dithiothreitol after complete inhibition
    by p-chloromercuribenzoate. Inactivation by 5,5′-dithiobis(2-nitrobenzoic acid)
    did not show the same recovery. Only the previously inhibited enzyme is the object
    of the positive effect. The data do not identify a modified residue by sequence.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: pcad-reagent
  kind: database
  reference: PubChem:21226146
  locator: Original PubChem property response, PropertyTable.Properties[0], CID 21226146.
  snapshot_sha256: b51a5fe76412c7b84e144b955890d3ca0aee4a0e404f037728285668a669442a
  support: supports
  summary: The benzoate anion retains chlorine and has charge −1. Comparison with
    ChEBI 255 distinguishes the neutral acid and the chlorine-free mercuribenzoate.
    The solution species and reagent stereochemistry were not measured in the enzyme
    study.
  accessed_at: '2026-12-18T11:26:21.790853Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The protocatechuate branch supplies enol-lactone through decarboxylation.
    The independent inhibition study used an isomerase to supply that substrate. The
    measured hydrolase effects now separate initial inhibition from recovery. The
    assembly remains unresolved.
  target_ids:
  - GO:0019618
  evidence_ids:
  - native
  - pcad-scheme
  - pcad-coupled
  - pcad-mass
  - pcad-pcmb
  - pcad-recovery
  - pcad-reagent
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Two thiol reagents inactivated the P. putida preparation. The recovery
    edge applies to the p-chloromercuribenzoate-treated enzyme. The control compounds
    and the separate product-inhibition conditions are explicit. The published reaction
    scheme supports the substrate, water, product and downstream transfer roles. The
    PubChem identity is independently verified. The remaining chain count cannot be
    inferred from normalized reagent equivalents.
  target_ids:
  - GO:0019618
  evidence_ids:
  - native
  - pcad-scheme
  - pcad-coupled
  - pcad-mass
  - pcad-pcmb
  - pcad-recovery
  - pcad-reagent
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Keep the PcaD assembly finding open. The experimental activity and thiol
    responses are distinct from chain count. The PcaB and PHK findings retain their
    earlier resolutions. Their evidence and preparation-specific restrictions are
    unchanged.
  target_ids:
  - GO:0019618
  evidence_ids:
  - native
  - pcad-scheme
  - pcad-coupled
  - pcad-mass
  - pcad-pcmb
  - pcad-recovery
  - pcad-reagent
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - GO:0019618
  evidence_ids:
  - projection
findings:
- finding_id: pcad-assembly
  issue_key: aromatic-cleavage-20261212-pcad-assembly
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The hydrolase titration assumes a molecular mass and leaves the chain count
    open
  description: McCorkle et al. name strain 2178 as the parent of PRS2260. The strain
    tables connect PRS2178 through PRS2015 and PRS2000 to PRS1 (ATCC 12633). NBRC
    lists that accession as a corresponding deposit of NBRC 14164. BAN52781.1 and
    the 1980 N terminus agree at 36 of 37 measured positions. A separate peptide matches
    21 of 21 residues, but that peptide has no documented source strain. The 1980
    native and denatured mass estimates led to a trimer interpretation. The 1984 monomer
    statement cites unpublished sequencing. The strain pedigree identifies an ancestral
    line, while the allele and number of chains in the PRS2260 preparation remain
    unresolved. The p-chloromercuribenzoate titration assumes 33 kDa and cannot resolve
    the subunit count independently. The inhibition and recovery experiments identify
    a preparation by species.
  target_ids:
  - GO:0019618
  field_paths:
  - participants[id=MetaCyc:CPLX-2761]
  - mechanistic_edges[id=proto-026]
  - references[id=PMID:7391022]
  - references[id=PMID:6501217]
  - references[id=PMID:8083169]
  - references[id=NCBIProtein:BAN52781.1]
  - references[id=PMID:6591865]
  - mechanistic_edges[id=proto-pcmb-hydrolase]
  - mechanistic_edges[id=proto-dtnb-hydrolase]
  - mechanistic_edges[id=proto-dtt-hydrolase-recovery]
  evidence_ids:
  - native
  - pcad-isolate
  - pcad-parents
  - pcad-type-origin
  - pcad-type-catalogue
  - pcad-n-terminus
  - pcad-tryptic
  - pcad-type-translation
  - pcad-kt2440
  - predecessor
  - pcad-scheme
  - pcad-coupled
  - pcad-mass
  - pcad-pcmb
  - pcad-recovery
  - pcad-reagent
  normalization_reason: The PRS2260 ancestry and the comparator choice are documented.
    The available data do not establish the oligomeric state of that preparation.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T054726Z-protocatechuate-ortho-causal-graph
    finding_id: pcad-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T161317Z-protocatechuate-ortho-putida-causal-graph
    finding_id: pcad-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-pcad-protocatechuate-ortho-evidence-followup
    finding_id: pcad-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-protocatechuate-pcab-pcad-peptide-evidence
    finding_id: pcad-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-protocatechuate-putida-strain-correction
    finding_id: pcad-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261216T083432Z-protocatechuate-pcad-strain-lineage
    finding_id: pcad-assembly
- finding_id: pcab-assembly
  issue_key: aromatic-cleavage-20261212-pcab-assembly
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: The PcaB tetramer annotation identifies its source and the distinct 1RE5
    preparation
  description: On proto-029, MetaCyc supplies the four-subunit coefficient. The 1RE5
    crystal contains four 450-residue chains of a KT2440-attributed protein expressed
    in E. coli. Its sequence differs from the PRS2000 pPX81 translation in six of
    the first 183 residues. The PRS2000 extract and recombinant activity assays leave
    the native oligomeric state of that preparation undetermined.
  target_ids:
  - GO:0019618
  field_paths:
  - mechanistic_edges[id=proto-029]
  - references[id=DOI:10.2210/pdb1re5/pdb]
  - references[id=NCBIProtein:AAA25920.1]
  evidence_ids:
  - native
  - pcab-prs2000-activity
  - pcab-1re5
  - pcab-prs2000-sequence
  - predecessor
  normalization_reason: An independent crystal structure and a strain-specific sequence
    comparison establish which preparation has a measured four-chain assembly and
    which preparation has only activity evidence. The qualified edge preserves that
    separation.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T054726Z-protocatechuate-ortho-causal-graph
    finding_id: pcab-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T161317Z-protocatechuate-ortho-putida-causal-graph
    finding_id: pcab-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-pcad-protocatechuate-ortho-evidence-followup
    finding_id: pcab-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-protocatechuate-pcab-pcad-peptide-evidence
    finding_id: pcab-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-protocatechuate-putida-strain-correction
    finding_id: pcab-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261216T083432Z-protocatechuate-pcad-strain-lineage
    finding_id: pcab-assembly
  disposition_reason: The predecessor expressly allowed retaining a source-attributed,
    unverified assembly annotation. The native coefficient is attributed to MetaCyc,
    the structural comparison names its construct, and the review retains the historical
    PRS2000 oligomeric state as a limitation. This fulfills the annotation action.
- finding_id: pcagh-phk-taxon
  issue_key: protocatechuate-20261215-pcagh-phk-taxon
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: PHK strain attribution corrected across all four PcaGH assignments
  description: The prior graph assigned measurements from PHK to P. putida. The native
    record now identifies PHK as B. cepacia DBO1 (ATCC 29424), cites strain-specific
    P. putida measurements and withholds the mixed source frame’s two fixed component
    counts. The full 1981 title is preserved.
  target_ids:
  - GO:0019618
  field_paths:
  - description
  - mechanistic_edges[id=proto-023]
  - mechanistic_edges[id=proto-027]
  - mechanistic_edges[id=proto-028]
  - mechanistic_edges[id=proto-032]
  evidence_ids:
  - native
  - predecessor
  - phk-1981-name
  - phk-1983-reidentification
  - chang-publisher-nomenclature
  - phk-atcc-29424
  - putida-atcc-23975
  - frazee-source-strain
  - frazee-iron-and-kinetics
  - structure-2pcd
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-protocatechuate-pcab-pcad-peptide-evidence
    finding_id: pcagh-phk-taxon
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-protocatechuate-putida-strain-correction
    finding_id: pcagh-phk-taxon
  - repository: CultureBotAI/PathwayMech
    review_id: 20261216T083432Z-protocatechuate-pcad-strain-lineage
    finding_id: pcagh-phk-taxon
  normalization_reason: The historical nomenclature is directly reconciled through
    the primary publications and culture collection. Independent primary P. putida
    data support each retained qualitative relationship.
  disposition_reason: The four affected edges and subject qualifiers now distinguish
    the two organisms. The graph carries no copy-number inference from the PHK measurements.
    The separate 1982 notice remains explicitly uninspected.
actions:
- action_id: resolve-pcad-assembly
  description: Seek sequence-resolved native mass or subunit-count evidence for PRS2260
    PcaD. Preserve the distinction between the PRS strain pedigree, the NBRC translation
    and the unassigned donor of the separate peptide. Keep the assumed molecular mass
    separate from independent measurements of native assembly.
  finding_ids:
  - pcad-assembly
  target_ids:
  - GO:0019618
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect original preparation-specific oligomer measurements and exact sequence
    or strain identity.
  - Preserve competing historical evidence and source-access limits. Write supported
    corrections through native history and save a successor assessment after required
    checks.
- action_id: resolve-pcab-assembly
  description: The source-attribution action is complete. A future solution-state
    measurement on a sequence-identified PRS2000 PcaB preparation could establish
    its biological subunit count and justify a new preparation-specific assertion.
  finding_ids:
  - pcab-assembly
  target_ids:
  - GO:0019618
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect original preparation-specific oligomer measurements and exact sequence
    or strain identity.
  - Preserve competing historical evidence and source-access limits. Write supported
    corrections through native history and save a successor assessment after required
    checks.
- action_id: correct-pcagh-phk-taxon
  description: The corrected record identifies both strains and assigns the qualitative
    P. putida claims to the appropriate biochemical and structural sources. Both unsupported
    coefficients are removed and the 1982 bibliographic correction remains separately
    qualified.
  finding_ids:
  - pcagh-phk-taxon
  target_ids:
  - GO:0019618
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
  acceptance_checks:
  - Name the historical PHK/DBO1 material and ATCC 29424 in the relevant provenance
    and preserve the 1981 bibliographic title.
  - Check proto-023, proto-027, proto-028 and proto-032, including their subject qualifiers.
    Distinguish source database statements, PHK observations and independent P. putida
    preparation evidence.
  - Verify the applied record and its page and KGX projections. Keep the scope of
    the separate 1982 published correction explicit unless its body is independently
    inspected.
limitations:
- The 1980 strain statement comes from a retained text extraction. Both subsequent
  strain tables were examined in original page scans.
- PcaD peptide data distinguish the compared protein sequences. Their combination
  does not establish a complete PRS2260 sequence, exact equality to NBRC 14164, a
  catalytic cysteine, or the native oligomeric state. The explicit PcaD trimer membership
  remains withheld.
- The direct primary solution-assembly evidence for the specific PRS2000 PcaB preparation
  remains unavailable. The 1RE5 crystallographic assembly has a different sequence.
- The 1982 correction is indexed at JBC 257:4010. Its text remains uninspected. The
  later nomenclature correction rests on independent primary evidence.
- The generic MetaCyc protein and subunit identifiers do not establish a sequence
  match to each experimental preparation. The crystallographic count describes the
  deposited structure; observed iron loading varies between preparations.
- The inhibition and recovery experiments identify P. putida at species level. Fig.
  2 values are approximate readings. The 33 kDa mass assumption underlies the molar
  comparison.
- The proposed nucleophilic role of a thiol and a possible thioester intermediate
  remain hypotheses. Neither isolated catalytic residues nor physiological feedback
  are assigned.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261216T083432Z-protocatechuate-pcad-strain-lineage
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The thiol titration assumed a molecular mass of 33 kDa. It cannot independently
  determine a chain count.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
