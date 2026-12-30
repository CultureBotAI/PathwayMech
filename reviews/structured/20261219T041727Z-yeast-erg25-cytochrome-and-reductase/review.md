# Scientific successor review of zymosterol biosynthesis

- Review: 20261219T041727Z-yeast-erg25-cytochrome-and-reductase
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T04:17:22.861141Z
- Finished UTC: 2026-12-19T04:17:27.053804Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The revised yeast zymosterol graph distinguishes six predicted Cyb5 transfers from the measured C4 system. It reconciles carrier and nucleotide balances and links the cytochrome and reductase to cofactor and localization evidence.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d9ed5c4ba98ad58b13d6cece0005051e456b2347.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-6074-1 | data/pathways/zymosterol-biosynthesis.yaml | maintained | zymosterol biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/kgx | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-6074-1 | 8448 passed, 3 skipped, 22 warnings in 7551.48s (2:05:51) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-6074-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY-6074-1.

The revised yeast zymosterol graph distinguishes six predicted Cyb5 transfers from the measured C4 system. It reconciles carrier and nucleotide balances and links the cytochrome and reductase to cofactor and localization evidence.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY-6074-1.

Independent checks of all six carrier reactions reproduce the net nucleotide equations after formal carrier regeneration. The antibody and inhibitor comparisons address microsomal C4 processing. Native cytochrome preparations, tagged cells and soluble reductase constructs have separate scopes. The thesis figures and table distinguish readouts and doses. Original localization rows and images identify the tagged constructs. Three deposited models confirm the flavin sites, with the extra FMN modeled only in 2BF4. Binding experiments and the structural hypothesis do not establish an extra physiological requirement.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY-6074-1.

Retain the Erg25 donor finding. The measured microsomal response, structural context and balanced stoichiometry narrow the candidate carrier but leave six individual transfers unresolved.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-6074-1.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### erg25-redox-donor: The terminal carrier and individual coenzyme preferences of yeast Erg25 remain unresolved

major / open / confirmed; issue key: zymosterol-yeast-20261212-erg25-donor.

The chemical comparison accounts for six reduced cytochrome b5 equivalents for each methyl group. A yeast microsomal assay implicates b5 in C4 demethylation. The individual Cyb5 transfers are predictions. Neither the tagged-protein locations nor the reductase structures identify the immediate electron donor or the coenzyme preference for any isolated Erg25 step.

## Recommended Actions And Acceptance Checks

### resolve-erg25-redox-donor

Seek substrate-resolved yeast Erg25 studies that distinguish electron carriers and coenzyme preferences. Check which partners were present and whether spectra, nucleotide turnover and sterol products were measured together. Keep the separate C14 and whole-microsome evidence in their own contexts.

- Verify exact yeast catalyst, donor protein or coenzyme, redox states, substrate scope and assay conditions.
- Update through native curation/history, regenerate projections, pass required gates and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/zymosterol-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 140 top-level edges and 56 references. Independent checks of all six carrier reactions reproduce the net nucleotide equations after formal carrier regeneration. The antibody and inhibitor comparisons address microsomal C4 processing. Native cytochrome preparations, tagged cells and soluble reductase constructs have separate scopes. |
| predecessor | reviews/structured/20261215T143113Z-zymosterol-erg11-ncp1-and-microsomal-c4/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the Erg25 donor finding. The measured microsomal response, structural context and balanced stoichiometry narrow the candidate carrier but leave six individual transfers unresolved. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY-6074-1; .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-energy-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Independent checks of all six carrier reactions reproduce the net nucleotide equations after formal carrier regeneration. The antibody and inhibitor comparisons address microsomal C4 processing. Native cytochrome preparations, tagged cells and soluble reductase constructs have separate scopes. |
| aoyama-experiments | hdl:11094/22988; 1983 dissertation chapters II–III, Figures II-3 and II-5, Table III-I and Figure III-2. Chapter V methods, Table V-I and Figures V-2 through V-4. | supports | Purified proteins produced the C14 trienol. Intact microsomes produced a reduced dimethyl sterol. The separate labeled CO2 and chromatographic assays support pathway inhibition and b5 participation. |
| reconstituted-ncp1 | PMID:19336884; Original J-STAGE PDF, pp. 558–561, Figure 1, Table 1, construct preparation, kinetic comparison and dilution experiments. | supports | Separate yeast reductase and modified CYP51 catalyzed lanosterol C14 demethylation with NADPH. F1 and F2 were separately characterized fusion constructs. |
| aoyama-c4 | PMID:6163470; NCBI indexed abstract reporting the cytochrome b5 immunoinhibition and palmitoyl-CoA experiments, also documented in dissertation chapter V. | supports | Antibody and lipid perturbations support an effect on yeast microsomal demethylation. |
| cloned-reductase | PMID:3139648; NCBI indexed abstract, cloned cDNA and genomic sequences, native and fragment sequence comparisons. | supports | The cloned yeast NADPH-P450 reductase sequence agrees with native protein segments. |
| ncp1-identity | UniProtKB:P16603; Reviewed entry 240, /genes, SGD xref, protein-sequence reference and residue 423 sequence conflict. | supports | The reviewed NCP1 identity links the biochemical gene name and S288C reference sequence. Historical reagent equivalence remains qualified. |
| palmitoyl-identity | CHEBI:57379; Issuer-provided chemical_data charge and outgoing is-conjugate-base-of relation to CHEBI:15525. | supports | The charged graph participant is an ontology representation of the experimentally named palmitoyl-CoA reagent. |
| yeast-cyb5 | UniProtKB:P40312; results[0], genes, comments 0–1, features 3–5, cross-references 18 and 21. | supports | CYB5 maps to YNL111C, GeneID 855612 and SGD S000005055. Its function includes C4 demethylation. Heme ligands are predicted. The reviewed S288C sequence has Glu17 where an older translation has Gln. |
| erg25-aggregate | UniProtKB:P53045; comments 0–2, C4 module and reaction links to RHEA:55244 and RHEA:47056. | supports | Each yeast aggregate oxidizes one methyl group through three oxygenations. It accounts for six reduced cytochrome b5 equivalents, three O2 and five protons. The annotation does not identify the reductase for each intermediate. |
| erg25-disruption | PMID:8552601; PMC abstract, ergosterol auxotroph, complementation and gene disruption. | supports | Sterol accumulation in the mutant and a corresponding disruption phenotype support the Erg25 assignment. They do not directly assay carrier transfer. |
| microsomal-intermediates | PMID:12880870; Europe PMC abstract, radiolabeled 4,4-dimethylzymosterol substrate and immediate products. | supports | The yeast system yielded hydroxymethyl derivatives and products after one or both methyl losses. The abstract mentions cofactor studies without giving their comparative values. |
| microsomal-controls | hdl:11094/22988; Ch. V, pp. 48–59, especially Table V-I and Figures V-1 to V-4. Ch. VI, Figure VI-1 on p. 61 and discussion on p. 62. | supports | Anti-b5 reduced labeled CO2 release relative to control globulin. Figure V-2 tests cytochrome-c reduction. Figure V-1 tests KCN. The provisional antibody chromatogram is described without data. Figure V-4 instead compares palmitoyl-CoA with controls. |
| b5-hypothesis | PMID:6163470; PubMed abstract, effect of antibodies and palmitoyl-CoA and final mechanistic proposal. | supports | The perturbations spared formation of the dimethyl intermediate. The authors proposed electron transfer through b5 to a terminal enzyme. The thesis reports this same investigation. |
| carrier-9821 | RHEA:47060; Rhea 142, RHEA:47061 left to right. Equation, citations and participants for compounds 10438 and 10439. | supports | The first methyl oxidation forms the hydroxymethyl derivative of the dimethyl sterol. Two reduced b5 equivalents become oxidized. The comparison is chemical. Its citations do not establish the yeast donor. |
| carrier-9822 | RHEA:47064; Rhea 142, RHEA:47065 left to right. Equation, citations and participants for compounds 10438 and 10439. | supports | The next oxidation forms the aldehyde, with two waters in the products. Two reduced b5 equivalents become oxidized. The comparison is chemical. Its citations do not establish the yeast donor. |
| carrier-9823 | RHEA:47068; Rhea 142, RHEA:47069 left to right. Equation, citations and participants for compounds 10438 and 10439. | supports | Aldehyde oxidation gives the first carboxylate. The carrier equation consumes one proton. Two reduced b5 equivalents become oxidized. The comparison is chemical. Its citations do not establish the yeast donor. |
| carrier-9824 | RHEA:46472; Rhea 142, RHEA:46473 left to right. Equation, citations and participants for compounds 10438 and 10439. | supports | The second cycle starts with hydroxylation of the remaining C4 methyl group. Two reduced b5 equivalents become oxidized. The comparison is chemical. Its citations do not establish the yeast donor. |
| carrier-9825 | RHEA:46476; Rhea 142, RHEA:46477 left to right. Equation, citations and participants for compounds 10438 and 10439. | supports | The hydroxymethyl group becomes a formyl group. The carrier equation releases two waters. Two reduced b5 equivalents become oxidized. The comparison is chemical. Its citations do not establish the yeast donor. |
| carrier-9826 | RHEA:46480; Rhea 142, RHEA:46481 left to right. Equation, citations and participants for compounds 10438 and 10439. | supports | The final oxidation yields 4α-carboxyzymosterol before the second decarboxylation. Two reduced b5 equivalents become oxidized. The comparison is chemical. Its citations do not establish the yeast donor. |
| yeast-location-matrix | PMID:24150937; Original LoQAtE workbook, Sheet1. Read A, B, F, K, P, U, V and AA of rows 30, 405, 477, 732, 946, 965 and 3978. | supports | Erg25, Erg11, Ncp1 and Erg24 score as ER. Erg26 and Erg28 score as cytosol only under three stresses, with controls below detection. The punctate Erg27 pattern cannot identify an organelle on its own. |
| yeast-library-tags | DOI:10.1093/nar/gkt933; Advance access article, p. 1, Introduction, fluorescent protein library. | supports | The atlas used C-terminal GFP fusions expressed from native promoters. |
| yeast-image-scoring | DOI:10.1083/jcb.201301120; Image analysis, p. 847 and Detection of autofluorescence, p. 848. | supports | The authors assigned compartments by inspection and used condition-specific cutoffs. A below-threshold signal cannot establish a change in compartment. |
| ncp1-site-evidence | UniProtKB:P16603; Comments 2, 3 and 6, sequence version 3 and sequence conflict at 423. | supports | The reviewed yeast entry assigns one FAD and one FMN per monomer. Its membrane assignments include the ER and other compartments. The S288C sequence has Thr423. |
| purified-reductase | PMID:415662; Web-extracted ScienceDirect abstract, sentences 1–3 and 7–9. DOI and publication identity cross-checked against Europe PMC. | supports | The yeast preparation contained one of each flavin and could reduce detergent-solubilized yeast b5. It predates sequence verification and does not test a particular Erg25 reaction. |
| soluble-reductase | PMID:9468503; Europe PMC abstract, complementation and soluble derivative. | supports | A mutant lacking residues 1–33 localized to the cytosol. The purified CYP51 partners described in this abstract come from other species. |
| reductase-surface | PMID:20557022; Protein preparation, P16. Results, P8–P12 and Table 1. | supports | The soluble His12 derivative bound added FMN more tightly than FAD on both surfaces. The fraction accessible varied with immobilization. This measures surface binding, leaving the turnover mechanism open. |
| reductase-2bf4 | DOI:10.2210/pdb2bf4/pdb; PDBx/mmCIF, entity_poly, entity_src_gen, struct_ref_seq, nonpolymer scheme and atom_site, author chains A and B. | supports | Each of two chains models FAD 750, FMN 751 and a second FMN at 752 near Asp74 and Asp187. Alignment to P16603 after the tag spans residues 34–691 despite the database alignment end of 690. |
| reductase-2bn4 | DOI:10.2210/pdb2bn4/pdb; PDBx/mmCIF, entity_poly, entity_src_gen, struct_ref_seq, nonpolymer scheme and atom_site, author chains A and B. | supports | Both chains model FAD 750 and FMN 751. No second FMN was modeled in this structure. Alignment to P16603 after the tag spans residues 34–691 despite the database alignment end of 690. |
| reductase-2bpo | DOI:10.2210/pdb2bpo/pdb; PDBx/mmCIF, entity_poly, entity_src_gen, struct_ref_seq, nonpolymer scheme and atom_site, author chains A and B. See struct_ref_seq_dif. | supports | Sequence and atoms confirm D74G, Y75F and K78A. The two chains each have FAD 750 and FMN 751. The deposit has a separate unpublished citation. Alignment to P16603 after the tag spans residues 34–691 despite the database alignment end of 690. |
| yeast-b5-heme | PMID:6337556; Europe PMC abstract, source, spectra and comparison of intact cytochrome with the hydrophilic fragment. | supports | Trypsin released a heme-containing domain that retained the visible spectrum but interacted poorly with NADH-cytochrome b5 reductase. The fragment comparison leaves the specific heme ligands untested. |
| yeast-b5-tag | PMID:37440478; PMC10471228, strain and microscopy methods, Results with Figures 5b and 7 and Discussion of Erg11. | supports | The authors assign the Cyb5-GFP signal to the ER membrane. Deletion separately raises lanosterol and lowers ergosterol. The proposed effect on Erg11 is an interpretation of the profile. Neither experiment measures an Erg25 donor. |
| yeast-b5-sterols | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1df6/10471228/0c40077dd407/iyad129f5.jpg; Figure 5b, early-log SFC-MS profiles, bars one and three in panels 2 and 3. See caption and Results. | supports | The cyb5 deletion strain shows higher lanosterol and lower ergosterol peak areas than wild type. The measurements used six biological replicates normalized to total lipid. No individual C4 conversion was measured. |
| yeast-b5-image | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1df6/10471228/c690e96cb648/iyad129f7.jpg; Figure 7, DIC, Ncr1-mScarlet-I, Cyb5-GFP and merged image. See Results for the authors’ location assignment. | supports | The tagged proteins show distinct signal patterns with partial overlap in the merged field. The partner is a vacuolar membrane protein. The panels lack a separate ER marker. |
| reductase-two-sites | PMID:16407065; Europe PMC abstract, truncated reductase, extra binding site and last sentence. Compare 2BF4 and 2BN4. | supports | The authors report a second FMN site and propose an exchange mechanism involving a single cofactor. Occupancy in vivo and movement during turnover remain open. |

## Limits And Additional Notes

- Scientific self-review. The 2003 yeast/plant Erg25 paper remains available here at abstract level. The thesis catalogue entry for Darnet describes plant work and does not establish yeast assay conditions.
- The intact C4 assay combines several enzymes. The concentration in the Figure V-4 caption differs from the body text, so the numerical dose and count comparison is restricted to Table V-I.
- The cloned Ncp1 construct was not resequenced in the inspected 2009 report. Its assignment is at protein identity level. The unfused recombinant CYP51 has an altered N terminus.
- The 1978 source is the verified publisher abstract text. The 1983 intact cytochrome study and the 1998 and 2006 reductase studies were assessed at abstract level. The crystallographic models and 2010 binding paper were inspected separately.
- GFP localization is construct-specific. Two stress-only assignments have below-threshold controls. The Cyb5 deletion profile cannot identify either the affected oxygenase or the immediate carrier. The six carrier equations have no added nucleotide inputs.
- The Cyb5 mutations and pathway profiles constrain sterol synthesis. The evidence does not isolate electron transfer to Erg25.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T041727Z-yeast-erg25-cytochrome-and-reductase
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of zymosterol biosynthesis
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
summary: The revised yeast zymosterol graph distinguishes six predicted Cyb5 transfers
  from the measured C4 system. It reconciles carrier and nucleotide balances and links
  the cytochrome and reductase to cofactor and localization evidence.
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
  - path: data/pathways/zymosterol-biosynthesis.yaml
    sha256: 6a55aa1228beda0548f4d478d5055ac05048e6c3899f20f0b28549b324f585c9
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-energy-application.json
    sha256: a511f126d93ae2b6239a5cd969f6e8b97091ff3427e640d2d39e21927e8bd11c
    role: context
  - path: reviews/structured/20261215T143113Z-zymosterol-erg11-ncp1-and-microsomal-c4/review.yaml
    sha256: af8c0b7e3810fd2d917646b07f5e73dcbd2aedc75678953fbc3ed5134472046b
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
- target_id: gomodel:YeastPathways_PWY-6074-1
  path: data/pathways/zymosterol-biosynthesis.yaml
  label: zymosterol biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/zymosterol-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-6074-1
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
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 7551.48s (2:05:51)
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/zymosterol-biosynthesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-19T04:17:27.053804Z'
  support: supports
  snapshot_sha256: 6a55aa1228beda0548f4d478d5055ac05048e6c3899f20f0b28549b324f585c9
  summary: The record has 140 top-level edges and 56 references. Independent checks
    of all six carrier reactions reproduce the net nucleotide equations after formal
    carrier regeneration. The antibody and inhibitor comparisons address microsomal
    C4 processing. Native cytochrome preparations, tagged cells and soluble reductase
    constructs have separate scopes.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-zymosterol-erg11-ncp1-and-microsomal-c4/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T04:17:27.053804Z'
  support: context_only
  snapshot_sha256: af8c0b7e3810fd2d917646b07f5e73dcbd2aedc75678953fbc3ed5134472046b
  summary: Retain the Erg25 donor finding. The measured microsomal response, structural
    context and balanced stoichiometry narrow the candidate carrier but leave six
    individual transfers unresolved.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY-6074-1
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
  summary: Independent checks of all six carrier reactions reproduce the net nucleotide
    equations after formal carrier regeneration. The antibody and inhibitor comparisons
    address microsomal C4 processing. Native cytochrome preparations, tagged cells
    and soluble reductase constructs have separate scopes.
- evidence_id: aoyama-experiments
  kind: primary_source
  reference: hdl:11094/22988
  locator: 1983 dissertation chapters II–III, Figures II-3 and II-5, Table III-I and
    Figure III-2. Chapter V methods, Table V-I and Figures V-2 through V-4.
  support: supports
  snapshot_sha256: f912f92f46401f00f4de6fb6f9e548f84fb26748af4d581ebf58be6a80530a04
  summary: Purified proteins produced the C14 trienol. Intact microsomes produced
    a reduced dimethyl sterol. The separate labeled CO2 and chromatographic assays
    support pathway inhibition and b5 participation.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: reconstituted-ncp1
  kind: primary_source
  reference: PMID:19336884
  locator: Original J-STAGE PDF, pp. 558–561, Figure 1, Table 1, construct preparation,
    kinetic comparison and dilution experiments.
  support: supports
  snapshot_sha256: 021c1cfa7520394bbc7aceb50c71a72dd2111e4d2b5397f88ffc5da96fdb9287
  summary: Separate yeast reductase and modified CYP51 catalyzed lanosterol C14 demethylation
    with NADPH. F1 and F2 were separately characterized fusion constructs.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: aoyama-c4
  kind: primary_source
  reference: PMID:6163470
  locator: NCBI indexed abstract reporting the cytochrome b5 immunoinhibition and
    palmitoyl-CoA experiments, also documented in dissertation chapter V.
  support: supports
  snapshot_sha256: 349175ceef550f6fceeee618fdd488a6324f7752d445de0db0dbf7bc47dcd731
  summary: Antibody and lipid perturbations support an effect on yeast microsomal
    demethylation.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: cloned-reductase
  kind: primary_source
  reference: PMID:3139648
  locator: NCBI indexed abstract, cloned cDNA and genomic sequences, native and fragment
    sequence comparisons.
  support: supports
  snapshot_sha256: f6d8acf6f1abbb151154fc2e53e608a4bb4db3a88490bb3a980e4edf14f383d2
  summary: The cloned yeast NADPH-P450 reductase sequence agrees with native protein
    segments.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: ncp1-identity
  kind: database
  reference: UniProtKB:P16603
  locator: Reviewed entry 240, /genes, SGD xref, protein-sequence reference and residue
    423 sequence conflict.
  support: supports
  snapshot_sha256: fd80ab297ed83c3cd401598adb7d7c4c76956840cfeea99939bf93ab962e3fbc
  summary: The reviewed NCP1 identity links the biochemical gene name and S288C reference
    sequence. Historical reagent equivalence remains qualified.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: palmitoyl-identity
  kind: database
  reference: CHEBI:57379
  locator: Issuer-provided chemical_data charge and outgoing is-conjugate-base-of
    relation to CHEBI:15525.
  support: supports
  snapshot_sha256: b6c42426b7f51bcbab8e7bfaf1f8b741077415352bb1ec6a94b7819c79139801
  summary: The charged graph participant is an ontology representation of the experimentally
    named palmitoyl-CoA reagent.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: yeast-cyb5
  kind: database
  reference: UniProtKB:P40312
  locator: results[0], genes, comments 0–1, features 3–5, cross-references 18 and
    21.
  snapshot_sha256: 8183c80a06e9d58e887731da7399fa3ee7a182a7edc5d1f48b39541829d47be3
  support: supports
  summary: CYB5 maps to YNL111C, GeneID 855612 and SGD S000005055. Its function includes
    C4 demethylation. Heme ligands are predicted. The reviewed S288C sequence has
    Glu17 where an older translation has Gln.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: erg25-aggregate
  kind: database
  reference: UniProtKB:P53045
  locator: comments 0–2, C4 module and reaction links to RHEA:55244 and RHEA:47056.
  snapshot_sha256: 94892beac8e91e9d74a948c2ab9fb5e7e5fbf733e7b41b43d4822c9053914595
  support: supports
  summary: Each yeast aggregate oxidizes one methyl group through three oxygenations.
    It accounts for six reduced cytochrome b5 equivalents, three O2 and five protons.
    The annotation does not identify the reductase for each intermediate.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: erg25-disruption
  kind: primary_source
  reference: PMID:8552601
  locator: PMC abstract, ergosterol auxotroph, complementation and gene disruption.
  snapshot_sha256: 921d3cc11644bf9181ee12a824d407f34d339547182dac1afef8dd5e32846e32
  support: supports
  summary: Sterol accumulation in the mutant and a corresponding disruption phenotype
    support the Erg25 assignment. They do not directly assay carrier transfer.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: microsomal-intermediates
  kind: primary_source
  reference: PMID:12880870
  locator: Europe PMC abstract, radiolabeled 4,4-dimethylzymosterol substrate and
    immediate products.
  snapshot_sha256: 9f6ca777edcc5ce8d1233a88971936b36ff34273a1508c70e7b4ee4c00240df4
  support: supports
  summary: The yeast system yielded hydroxymethyl derivatives and products after one
    or both methyl losses. The abstract mentions cofactor studies without giving their
    comparative values.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: microsomal-controls
  kind: primary_source
  reference: hdl:11094/22988
  locator: Ch. V, pp. 48–59, especially Table V-I and Figures V-1 to V-4. Ch. VI,
    Figure VI-1 on p. 61 and discussion on p. 62.
  snapshot_sha256: f912f92f46401f00f4de6fb6f9e548f84fb26748af4d581ebf58be6a80530a04
  support: supports
  summary: Anti-b5 reduced labeled CO2 release relative to control globulin. Figure
    V-2 tests cytochrome-c reduction. Figure V-1 tests KCN. The provisional antibody
    chromatogram is described without data. Figure V-4 instead compares palmitoyl-CoA
    with controls.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: b5-hypothesis
  kind: primary_source
  reference: PMID:6163470
  locator: PubMed abstract, effect of antibodies and palmitoyl-CoA and final mechanistic
    proposal.
  snapshot_sha256: 349175ceef550f6fceeee618fdd488a6324f7752d445de0db0dbf7bc47dcd731
  support: supports
  summary: The perturbations spared formation of the dimethyl intermediate. The authors
    proposed electron transfer through b5 to a terminal enzyme. The thesis reports
    this same investigation.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: carrier-9821
  kind: database
  reference: RHEA:47060
  locator: Rhea 142, RHEA:47061 left to right. Equation, citations and participants
    for compounds 10438 and 10439.
  snapshot_sha256: 1f30718c11e6fdc6d4ae82e7656058e644ce40507b9348f445d86973a639f9d5
  support: supports
  summary: The first methyl oxidation forms the hydroxymethyl derivative of the dimethyl
    sterol. Two reduced b5 equivalents become oxidized. The comparison is chemical.
    Its citations do not establish the yeast donor.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: carrier-9822
  kind: database
  reference: RHEA:47064
  locator: Rhea 142, RHEA:47065 left to right. Equation, citations and participants
    for compounds 10438 and 10439.
  snapshot_sha256: 1f30718c11e6fdc6d4ae82e7656058e644ce40507b9348f445d86973a639f9d5
  support: supports
  summary: The next oxidation forms the aldehyde, with two waters in the products.
    Two reduced b5 equivalents become oxidized. The comparison is chemical. Its citations
    do not establish the yeast donor.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: carrier-9823
  kind: database
  reference: RHEA:47068
  locator: Rhea 142, RHEA:47069 left to right. Equation, citations and participants
    for compounds 10438 and 10439.
  snapshot_sha256: 1f30718c11e6fdc6d4ae82e7656058e644ce40507b9348f445d86973a639f9d5
  support: supports
  summary: Aldehyde oxidation gives the first carboxylate. The carrier equation consumes
    one proton. Two reduced b5 equivalents become oxidized. The comparison is chemical.
    Its citations do not establish the yeast donor.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: carrier-9824
  kind: database
  reference: RHEA:46472
  locator: Rhea 142, RHEA:46473 left to right. Equation, citations and participants
    for compounds 10438 and 10439.
  snapshot_sha256: 1f30718c11e6fdc6d4ae82e7656058e644ce40507b9348f445d86973a639f9d5
  support: supports
  summary: The second cycle starts with hydroxylation of the remaining C4 methyl group.
    Two reduced b5 equivalents become oxidized. The comparison is chemical. Its citations
    do not establish the yeast donor.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: carrier-9825
  kind: database
  reference: RHEA:46476
  locator: Rhea 142, RHEA:46477 left to right. Equation, citations and participants
    for compounds 10438 and 10439.
  snapshot_sha256: 1f30718c11e6fdc6d4ae82e7656058e644ce40507b9348f445d86973a639f9d5
  support: supports
  summary: The hydroxymethyl group becomes a formyl group. The carrier equation releases
    two waters. Two reduced b5 equivalents become oxidized. The comparison is chemical.
    Its citations do not establish the yeast donor.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: carrier-9826
  kind: database
  reference: RHEA:46480
  locator: Rhea 142, RHEA:46481 left to right. Equation, citations and participants
    for compounds 10438 and 10439.
  snapshot_sha256: 1f30718c11e6fdc6d4ae82e7656058e644ce40507b9348f445d86973a639f9d5
  support: supports
  summary: The final oxidation yields 4α-carboxyzymosterol before the second decarboxylation.
    Two reduced b5 equivalents become oxidized. The comparison is chemical. Its citations
    do not establish the yeast donor.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: yeast-location-matrix
  kind: primary_source
  reference: PMID:24150937
  locator: Original LoQAtE workbook, Sheet1. Read A, B, F, K, P, U, V and AA of rows
    30, 405, 477, 732, 946, 965 and 3978.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: Erg25, Erg11, Ncp1 and Erg24 score as ER. Erg26 and Erg28 score as cytosol
    only under three stresses, with controls below detection. The punctate Erg27 pattern
    cannot identify an organelle on its own.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: yeast-library-tags
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Advance access article, p. 1, Introduction, fluorescent protein library.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas used C-terminal GFP fusions expressed from native promoters.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: yeast-image-scoring
  kind: primary_source
  reference: DOI:10.1083/jcb.201301120
  locator: Image analysis, p. 847 and Detection of autofluorescence, p. 848.
  snapshot_sha256: 8474d94c7a20cbd3a05ebaaa753dd867c61c2d24bf764e9a37e2438155876f3c
  support: supports
  summary: The authors assigned compartments by inspection and used condition-specific
    cutoffs. A below-threshold signal cannot establish a change in compartment.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: ncp1-site-evidence
  kind: database
  reference: UniProtKB:P16603
  locator: Comments 2, 3 and 6, sequence version 3 and sequence conflict at 423.
  snapshot_sha256: fd80ab297ed83c3cd401598adb7d7c4c76956840cfeea99939bf93ab962e3fbc
  support: supports
  summary: The reviewed yeast entry assigns one FAD and one FMN per monomer. Its membrane
    assignments include the ER and other compartments. The S288C sequence has Thr423.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: purified-reductase
  kind: primary_source
  reference: PMID:415662
  locator: Web-extracted ScienceDirect abstract, sentences 1–3 and 7–9. DOI and publication
    identity cross-checked against Europe PMC.
  snapshot_sha256: cd167f16c43160adf38a3069624cf3e0a379556b99c772931d3cd369fe71e137
  support: supports
  summary: The yeast preparation contained one of each flavin and could reduce detergent-solubilized
    yeast b5. It predates sequence verification and does not test a particular Erg25
    reaction.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: soluble-reductase
  kind: primary_source
  reference: PMID:9468503
  locator: Europe PMC abstract, complementation and soluble derivative.
  snapshot_sha256: 22f9ed6109fcbbf41264bf51230b71b469fd90f905bb4f1a78fd99806689b26d
  support: supports
  summary: A mutant lacking residues 1–33 localized to the cytosol. The purified CYP51
    partners described in this abstract come from other species.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: reductase-surface
  kind: primary_source
  reference: PMID:20557022
  locator: Protein preparation, P16. Results, P8–P12 and Table 1.
  snapshot_sha256: 79a2f464068a9501dce8d3aa829d52e8782b70f2ee76de4f47e2423830db5265
  support: supports
  summary: The soluble His12 derivative bound added FMN more tightly than FAD on both
    surfaces. The fraction accessible varied with immobilization. This measures surface
    binding, leaving the turnover mechanism open.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: reductase-2bf4
  kind: database
  reference: DOI:10.2210/pdb2bf4/pdb
  locator: PDBx/mmCIF, entity_poly, entity_src_gen, struct_ref_seq, nonpolymer scheme
    and atom_site, author chains A and B.
  snapshot_sha256: e2e8764b45a52ce108b99fc11acc6af1e4bec1fd1845a2e283c106d7a9ec0c7a
  support: supports
  summary: Each of two chains models FAD 750, FMN 751 and a second FMN at 752 near
    Asp74 and Asp187. Alignment to P16603 after the tag spans residues 34–691 despite
    the database alignment end of 690.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: reductase-2bn4
  kind: database
  reference: DOI:10.2210/pdb2bn4/pdb
  locator: PDBx/mmCIF, entity_poly, entity_src_gen, struct_ref_seq, nonpolymer scheme
    and atom_site, author chains A and B.
  snapshot_sha256: 8f85c2ff2437fe652efa395b349bbecef4d8ca7eb689ceb0769baefda418b9dd
  support: supports
  summary: Both chains model FAD 750 and FMN 751. No second FMN was modeled in this
    structure. Alignment to P16603 after the tag spans residues 34–691 despite the
    database alignment end of 690.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: reductase-2bpo
  kind: database
  reference: DOI:10.2210/pdb2bpo/pdb
  locator: PDBx/mmCIF, entity_poly, entity_src_gen, struct_ref_seq, nonpolymer scheme
    and atom_site, author chains A and B. See struct_ref_seq_dif.
  snapshot_sha256: 8d0232798aa651ff2b68d028d277ebce37e2a768c36d38286603473fa628f14a
  support: supports
  summary: Sequence and atoms confirm D74G, Y75F and K78A. The two chains each have
    FAD 750 and FMN 751. The deposit has a separate unpublished citation. Alignment
    to P16603 after the tag spans residues 34–691 despite the database alignment end
    of 690.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: yeast-b5-heme
  kind: primary_source
  reference: PMID:6337556
  locator: Europe PMC abstract, source, spectra and comparison of intact cytochrome
    with the hydrophilic fragment.
  snapshot_sha256: 0b353aee1308a8e40ec45a286656dba774039327416a0d2737cefacc82e2fdf9
  support: supports
  summary: Trypsin released a heme-containing domain that retained the visible spectrum
    but interacted poorly with NADH-cytochrome b5 reductase. The fragment comparison
    leaves the specific heme ligands untested.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: yeast-b5-tag
  kind: primary_source
  reference: PMID:37440478
  locator: PMC10471228, strain and microscopy methods, Results with Figures 5b and
    7 and Discussion of Erg11.
  snapshot_sha256: 16c3f44550473a286ac81537c078848f808ad1f4dcf4184f0a30d827b4744322
  support: supports
  summary: The authors assign the Cyb5-GFP signal to the ER membrane. Deletion separately
    raises lanosterol and lowers ergosterol. The proposed effect on Erg11 is an interpretation
    of the profile. Neither experiment measures an Erg25 donor.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: yeast-b5-sterols
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1df6/10471228/0c40077dd407/iyad129f5.jpg
  locator: Figure 5b, early-log SFC-MS profiles, bars one and three in panels 2 and
    3. See caption and Results.
  snapshot_sha256: 8ac8321f5fa4d49b6b065c5207f6b67b3f815681823ec5c89cc64f2221a5da4e
  support: supports
  summary: The cyb5 deletion strain shows higher lanosterol and lower ergosterol peak
    areas than wild type. The measurements used six biological replicates normalized
    to total lipid. No individual C4 conversion was measured.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: yeast-b5-image
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1df6/10471228/c690e96cb648/iyad129f7.jpg
  locator: Figure 7, DIC, Ncr1-mScarlet-I, Cyb5-GFP and merged image. See Results
    for the authors’ location assignment.
  snapshot_sha256: 0c548e6e06302ccf0978dc8623d89927d5b804115634657c8860555b7d318e38
  support: supports
  summary: The tagged proteins show distinct signal patterns with partial overlap
    in the merged field. The partner is a vacuolar membrane protein. The panels lack
    a separate ER marker.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: reductase-two-sites
  kind: primary_source
  reference: PMID:16407065
  locator: Europe PMC abstract, truncated reductase, extra binding site and last sentence.
    Compare 2BF4 and 2BN4.
  snapshot_sha256: 0eafd471a5fbe8e941f3652123266d5eea2a4f1da95e6537dfc3a699852e049b
  support: supports
  summary: The authors report a second FMN site and propose an exchange mechanism
    involving a single cofactor. Occupancy in vivo and movement during turnover remain
    open.
  accessed_at: '2026-12-19T04:17:27.053804Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The revised yeast zymosterol graph distinguishes six predicted Cyb5 transfers
    from the measured C4 system. It reconciles carrier and nucleotide balances and
    links the cytochrome and reductase to cofactor and localization evidence.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
  evidence_ids:
  - native
  - yeast-cyb5
  - erg25-aggregate
  - erg25-disruption
  - microsomal-intermediates
  - microsomal-controls
  - b5-hypothesis
  - carrier-9821
  - carrier-9822
  - carrier-9823
  - carrier-9824
  - carrier-9825
  - carrier-9826
  - yeast-location-matrix
  - yeast-library-tags
  - yeast-image-scoring
  - ncp1-site-evidence
  - purified-reductase
  - soluble-reductase
  - reductase-surface
  - reductase-2bf4
  - reductase-2bn4
  - reductase-2bpo
  - yeast-b5-heme
  - yeast-b5-tag
  - yeast-b5-sterols
  - yeast-b5-image
  - reductase-two-sites
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Independent checks of all six carrier reactions reproduce the net nucleotide
    equations after formal carrier regeneration. The antibody and inhibitor comparisons
    address microsomal C4 processing. Native cytochrome preparations, tagged cells
    and soluble reductase constructs have separate scopes. The thesis figures and
    table distinguish readouts and doses. Original localization rows and images identify
    the tagged constructs. Three deposited models confirm the flavin sites, with the
    extra FMN modeled only in 2BF4. Binding experiments and the structural hypothesis
    do not establish an extra physiological requirement.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
  evidence_ids:
  - native
  - yeast-cyb5
  - erg25-aggregate
  - erg25-disruption
  - microsomal-intermediates
  - microsomal-controls
  - b5-hypothesis
  - carrier-9821
  - carrier-9822
  - carrier-9823
  - carrier-9824
  - carrier-9825
  - carrier-9826
  - yeast-location-matrix
  - yeast-library-tags
  - yeast-image-scoring
  - ncp1-site-evidence
  - purified-reductase
  - soluble-reductase
  - reductase-surface
  - reductase-2bf4
  - reductase-2bn4
  - reductase-2bpo
  - yeast-b5-heme
  - yeast-b5-tag
  - yeast-b5-sterols
  - yeast-b5-image
  - reductase-two-sites
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain the Erg25 donor finding. The measured microsomal response, structural
    context and balanced stoichiometry narrow the candidate carrier but leave six
    individual transfers unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
  evidence_ids:
  - native
  - yeast-cyb5
  - erg25-aggregate
  - erg25-disruption
  - microsomal-intermediates
  - microsomal-controls
  - b5-hypothesis
  - carrier-9821
  - carrier-9822
  - carrier-9823
  - carrier-9824
  - carrier-9825
  - carrier-9826
  - yeast-location-matrix
  - yeast-library-tags
  - yeast-image-scoring
  - ncp1-site-evidence
  - purified-reductase
  - soluble-reductase
  - reductase-surface
  - reductase-2bf4
  - reductase-2bn4
  - reductase-2bpo
  - yeast-b5-heme
  - yeast-b5-tag
  - yeast-b5-sterols
  - yeast-b5-image
  - reductase-two-sites
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
  evidence_ids:
  - projection
findings:
- finding_id: erg25-redox-donor
  issue_key: zymosterol-yeast-20261212-erg25-donor
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The terminal carrier and individual coenzyme preferences of yeast Erg25 remain
    unresolved
  description: The chemical comparison accounts for six reduced cytochrome b5 equivalents
    for each methyl group. A yeast microsomal assay implicates b5 in C4 demethylation.
    The individual Cyb5 transfers are predictions. Neither the tagged-protein locations
    nor the reductase structures identify the immediate electron donor or the coenzyme
    preference for any isolated Erg25 step.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - aoyama-experiments
  - reconstituted-ncp1
  - aoyama-c4
  - cloned-reductase
  - ncp1-identity
  - palmitoyl-identity
  - predecessor
  - source-bindings
  - yeast-cyb5
  - erg25-aggregate
  - erg25-disruption
  - microsomal-intermediates
  - microsomal-controls
  - b5-hypothesis
  - carrier-9821
  - carrier-9822
  - carrier-9823
  - carrier-9824
  - carrier-9825
  - carrier-9826
  - yeast-location-matrix
  - yeast-library-tags
  - yeast-image-scoring
  - ncp1-site-evidence
  - purified-reductase
  - soluble-reductase
  - reductase-surface
  - reductase-2bf4
  - reductase-2bn4
  - reductase-2bpo
  - yeast-b5-heme
  - yeast-b5-tag
  - yeast-b5-sterols
  - yeast-b5-image
  - reductase-two-sites
  normalization_reason: Whole-microsome immunoinhibition and a labeled pathway product
    measure system-level function. Resolving the six formal redox assignments requires
    substrate- and partner-specific evidence.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/zymosterol-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101406Z-zymosterol-yeast-causal-graph
    finding_id: erg25-redox-donor
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-zymosterol-erg11-ncp1-and-microsomal-c4
    finding_id: erg25-redox-donor
actions:
- action_id: resolve-erg25-redox-donor
  description: Seek substrate-resolved yeast Erg25 studies that distinguish electron
    carriers and coenzyme preferences. Check which partners were present and whether
    spectra, nucleotide turnover and sterol products were measured together. Keep
    the separate C14 and whole-microsome evidence in their own contexts.
  finding_ids:
  - erg25-redox-donor
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/zymosterol-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast catalyst, donor protein or coenzyme, redox states, substrate
    scope and assay conditions.
  - Update through native curation/history, regenerate projections, pass required
    gates and save a successor scientific assessment.
limitations:
- Scientific self-review. The 2003 yeast/plant Erg25 paper remains available here
  at abstract level. The thesis catalogue entry for Darnet describes plant work and
  does not establish yeast assay conditions.
- The intact C4 assay combines several enzymes. The concentration in the Figure V-4
  caption differs from the body text, so the numerical dose and count comparison is
  restricted to Table V-I.
- The cloned Ncp1 construct was not resequenced in the inspected 2009 report. Its
  assignment is at protein identity level. The unfused recombinant CYP51 has an altered
  N terminus.
- The 1978 source is the verified publisher abstract text. The 1983 intact cytochrome
  study and the 1998 and 2006 reductase studies were assessed at abstract level. The
  crystallographic models and 2010 binding paper were inspected separately.
- GFP localization is construct-specific. Two stress-only assignments have below-threshold
  controls. The Cyb5 deletion profile cannot identify either the affected oxygenase
  or the immediate carrier. The six carrier equations have no added nucleotide inputs.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-zymosterol-erg11-ncp1-and-microsomal-c4
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The Cyb5 mutations and pathway profiles constrain sterol synthesis. The evidence
  does not isolate electron transfer to Erg25.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
