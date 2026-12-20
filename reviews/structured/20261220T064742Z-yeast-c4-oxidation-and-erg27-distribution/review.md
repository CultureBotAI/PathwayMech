# Scientific successor review of zymosterol biosynthesis

- Review: 20261220T064742Z-yeast-c4-oxidation-and-erg27-distribution
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T06:47:38.145371Z
- Finished UTC: 2026-12-20T06:47:42.800012Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Eleven sterols connect the twelve activities from lanosterol to zymosterol. Two C4 oxidation cycles match their net equations. Erg28 changes the membrane distribution of tagged Erg27. The yeast data leave the carrier for each Erg25 oxidation unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d43be58d4df23bb77e2734c4fa28136b65197f7e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-6074-1 | data/pathways/zymosterol-biosynthesis.yaml | maintained | zymosterol biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-6074-1 | 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-6074-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY-6074-1.

Eleven sterols connect the twelve activities from lanosterol to zymosterol. Two C4 oxidation cycles match their net equations. Erg28 changes the membrane distribution of tagged Erg27. The yeast data leave the carrier for each Erg25 oxidation unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY-6074-1.

The first carboxysterol assay identifies a 4α-methyl product with NAD⁺. Separate NADP⁺ equations explain the protein annotation. The gradient and affinity data distinguish a change in distribution from recovery with two different HA baits. Seven S288C gene links connect the oxygen and iron studies to their protein products. The three oxidation steps for each methyl group sum to six reduced cytochrome b5 equivalents per cycle. The genetic and microsomal work supports C4 demethylation at pathway scale. The array archive confirms the intermediate-oxygen pattern for ERG25. The time course shows delayed induction of CYB5 in JM43, while the five steady-state CYB5 ranges overlap in CEN.PK113-1A.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_PWY-6074-1.

Keep the six proposed Cyb5 transfers as predictions. Neither the net equations nor expression and fractionation data identify the immediate carrier in the yeast reactions.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-6074-1.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### erg25-redox-donor: The terminal carrier and individual coenzyme preferences of yeast Erg25 remain unresolved

major / open / confirmed; issue key: zymosterol-yeast-20261212-erg25-donor.

The yeast C4 antibody experiment measured aggregate activity. The labeled-substrate abstract reports products from more than one oxidation and does not specify the outcome of the cofactor comparison. The b5 equations balance both series. The gene identities and RNA observations cannot select the yeast electron donor or the coenzyme for each Erg25 reaction. The separate NAD⁺ assay concerns Erg26.

## Recommended Actions And Acceptance Checks

### resolve-erg25-redox-donor

Revisit the carrier assignments when yeast evidence distinguishes the electron donor, redox state and sterol substrate for individual Erg25 oxidations. Keep system-level activity, transcription, protein association and Erg26 coenzyme annotations separate from these assignments.

- Verify exact yeast catalyst, donor protein or coenzyme, redox states, substrate scope and assay conditions.
- Update through native curation/history, regenerate projections, pass required gates and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/zymosterol-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 156 top-level edges and 70 references. The first carboxysterol assay identifies a 4α-methyl product with NAD⁺. Separate NADP⁺ equations explain the protein annotation. The gradient and affinity data distinguish a change in distribution from recovery with two different HA baits. Seven S288C gene links connect the oxygen and iron studies to their protein products. |
| predecessor | reviews/structured/20261219T041727Z-yeast-erg25-cytochrome-and-reductase/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the six proposed Cyb5 transfers as predictions. Neither the net equations nor expression and fractionation data identify the immediate carrier in the yeast reactions. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY-6074-1; .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The source mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The first carboxysterol assay identifies a 4α-methyl product with NAD⁺. Separate NADP⁺ equations explain the protein annotation. The gradient and affinity data distinguish a change in distribution from recovery with two different HA baits. Seven S288C gene links connect the oxygen and iron studies to their protein products. |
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
| c4-model-facts | gomodel:YeastPathways_PWY-6074-1; GO-CAM model from 2024-09-12, facts 0–105, individual types and linked evidence individuals. | supports | All 93 retained facts have ECO:0000245 and point to SGD_PWY:PWY-6074-1 via GO_REF:0000123. The twelve inferred cytosol relations and the self-link at fact 68 are excluded. The eleven remaining activity links agree with the product and substrate sequence. |
| sterol-reductase-groups | RHEA:25286; Rhea 142 RDF, 25287 rh:equation, Compound_11964 and Compound_11965, rh:reactivePart, rh:formula, rh:charge and rh:chebi. | supports | The reductase reactive groups are protein-bound FMNH₂ (CHEBI:57618) and FMN (CHEBI:58210) with charges −2 and −3. Regenerating three reduced groups from three NADPH formally consumes six protons. Four return in the oxygenation, leaving a net input of two. |
| c4-first-net | RHEA:55244; Rhea 142 RDF, 55245 rh:equation, 55244_L and 55244_R, rh:contains1, rh:contains3, rh:contains4, rh:contains5 and rh:contains6. | supports | The oxidation of 4,4-dimethylzymosterol to the methylated carboxylate consumes three O₂, five protons and six reduced cytochrome b5 equivalents. It gives four waters and six oxidized equivalents. The three step equations (47061, 47065, 47069) sum to these coefficients after cancellation of the two intermediates. |
| c4-second-net | RHEA:47056; Rhea 142 RDF, 47057 rh:equation, 47056_L and 47056_R, rh:contains1, rh:contains3, rh:contains4, rh:contains5 and rh:contains6. | supports | The oxidation of 4α-methylzymosterol to 4α-carboxyzymosterol consumes three O₂, five protons and six reduced cytochrome b5 equivalents. It gives four waters and six oxidized equivalents. The three step equations (46473, 46477, 46481) sum to these coefficients after cancellation of the two intermediates. |
| carboxysterol-first-nadp | RHEA:33447; Rhea 142 RDF, 33448 rh:equation, 33447_L and 33447_R, rh:contains1 and rh:compound links. | supports | The NADP alternative to 47161 consumes NADP (CHEBI:58349) and produces NADPH (CHEBI:57783). The sterol product is 3-dehydro-4-methylzymosterol with unspecified methyl configuration. Each form also releases one carbon dioxide. The equations alone do not distinguish the coenzyme used in yeast. |
| carboxysterol-second-nadp | RHEA:33455; Rhea 142 RDF, 33456 rh:equation, 33455_L and 33455_R, rh:contains1 and rh:compound links. | supports | The NADP alternative to 47165 consumes NADP (CHEBI:58349) and produces NADPH (CHEBI:57783). The sterol product is zymosterone. Each form also releases one carbon dioxide. The equations alone do not distinguish the coenzyme used in yeast. |
| trienol-reduction | RHEA:18561; Rhea 142 RDF, 18563 rh:equation, rh:substrates and rh:products. See both 18561 participant sets and their rh:contains coefficients. | supports | The right-to-left reaction reduces the trienol to the dimethyl sterol. It consumes one proton and NADPH and produces NADP⁺. |
| dimethyl-to-alcohol | RHEA:47060; Rhea 142 RDF, 47061 rh:equation, rh:substrates and rh:products. See both 47060 participant sets and their rh:contains coefficients. | supports | The first C4 oxygenation gives the methylated hydroxymethyl sterol. It consumes two reduced cytochrome b5 equivalents, one oxygen molecule and two protons and releases one water. |
| dimethyl-to-aldehyde | RHEA:47064; Rhea 142 RDF, 47065 rh:equation, rh:substrates and rh:products. See both 47064 participant sets and their rh:contains coefficients. | supports | The alcohol yields the methylated aldehyde. Two reduced b5 equivalents, one oxygen molecule and two protons enter the reaction and two waters leave it. |
| dimethyl-to-carboxylate | RHEA:47068; Rhea 142 RDF, 47069 rh:equation, rh:substrates and rh:products. See both 47068 participant sets and their rh:contains coefficients. | supports | Oxidation of this aldehyde yields the methylated carboxylate. It consumes two reduced b5 equivalents, one oxygen molecule and one proton and releases one water. |
| carboxysterol-first-nad | RHEA:47160; Rhea 142 RDF, 47161 rh:equation, rh:substrates and rh:products. See both 47160 participant sets and their rh:contains coefficients. | supports | The methylated carboxylate and NAD⁺ give a methyl ketosterol, carbon dioxide and NADH. The methyl configuration is unspecified in this entry. |
| first-ketosterol-reduction | RHEA:36379; Rhea 142 RDF, 36380 rh:equation, rh:substrates and rh:products. See both 36379 participant sets and their rh:contains coefficients. | supports | The 4α-methyl ketosterol, NADPH and a proton give 4α-methylzymosterol and NADP⁺. The substrate specifies the methyl configuration. |
| monomethyl-to-alcohol | RHEA:46472; Rhea 142 RDF, 46473 rh:equation, rh:substrates and rh:products. See both 46472 participant sets and their rh:contains coefficients. | supports | The next methyl oxidation forms the hydroxymethyl sterol. It uses two reduced b5 equivalents, one oxygen molecule and two protons and produces one water. |
| monomethyl-to-aldehyde | RHEA:46476; Rhea 142 RDF, 46477 rh:equation, rh:substrates and rh:products. See both 46476 participant sets and their rh:contains coefficients. | supports | Conversion of the hydroxymethyl sterol to the formyl compound uses two reduced b5 equivalents, one oxygen molecule and two protons and produces two waters. |
| monomethyl-to-carboxylate | RHEA:46480; Rhea 142 RDF, 46481 rh:equation, rh:substrates and rh:products. See both 46480 participant sets and their rh:contains coefficients. | supports | Oxidation to 4α-carboxyzymosterol uses two reduced b5 equivalents, one oxygen molecule and one proton and produces one water. |
| carboxysterol-second-nad | RHEA:47164; Rhea 142 RDF, 47165 rh:equation, rh:substrates and rh:products. See both 47164 participant sets and their rh:contains coefficients. | supports | The second carboxysterol and NAD⁺ give zymosterone, carbon dioxide and NADH. This equation has a separate NADP⁺ counterpart. |
| second-ketosterol-reduction | RHEA:33459; Rhea 142 RDF, 33460 rh:equation, rh:substrates and rh:products. See both 33459 participant sets and their rh:contains coefficients. | supports | The reduction of zymosterone to zymosterol consumes NADPH and a proton and produces NADP⁺. |
| erg24-sequence-and-direction | UniProtKB:P32462; #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/organism/taxonId / #/uniProtKBCrossReferences/5, #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/22 / #/comments/1/reaction, #/comments/1/physiologicalReactions/0 | supports | The reviewed entry assigns ERG24 to YNL280C in S. cerevisiae S288C (taxon 559292). The reviewed yeast protein links RefSeq NP_014119.1 to transcript NM_001183118.1, GeneID 855441 and SGD:S000005224. The physiological reaction is RHEA:18563, right to left in the family equation. It reduces the trienol to 4,4-dimethylzymosterol with NADPH. The direction has ECO:0000305, a curator inference. |
| erg25-sequence-and-metal | UniProtKB:P53045; #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/organism/taxonId / #/uniProtKBCrossReferences/6, #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/22 / #/comments/3/cofactors/0 / #/comments/6/texts/0 | supports | The reviewed entry assigns ERG25 to YGR060W in S. cerevisiae S288C (taxon 559292). The reviewed yeast protein links RefSeq NP_011574.3 to transcript NM_001181189.3, GeneID 852951 and SGD:S000003292. The cofactor field assigns iron cation (CHEBI:24875) and cites PMID:8663358. This annotation does not specify occupancy, oxidation state or a measured metal count. The ERG25 subunit annotation describes a heterotetramer with Erg28 acting as a scaffold. The graph records membership. The published isolations do not measure a fixed subunit ratio. |
| erg26-sequence-and-coenzyme | UniProtKB:P53199; #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/organism/taxonId / #/uniProtKBCrossReferences/4, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21 / #/comments/1/reaction, #/comments/1/physiologicalReactions/0 / #/comments/4/texts/0 | supports | The reviewed entry assigns ERG26 to YGL001C in S. cerevisiae S288C (taxon 559292). The reviewed yeast protein links RefSeq NP_011514.1 to transcript NM_001180866.1, GeneID 852883 and SGD:S000002969. The reviewed yeast entry selects the NADP⁺ reaction RHEA:33448 for the methylated substrate. Its direction is inferred (ECO:0000305) from PMID:9811880. The ketosterol has unspecified methyl configuration. The ERG26 subunit annotation describes a heterotetramer with Erg28 acting as a scaffold. The graph records membership. The published isolations do not measure a fixed subunit ratio. |
| erg27-sequence-and-product | UniProtKB:Q12452; #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/organism/taxonId / #/uniProtKBCrossReferences/4, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21 / #/comments/2/reaction, #/comments/2/physiologicalReactions/0 / #/comments/4/texts/0 | supports | The reviewed entry assigns ERG27 to YLR100W in S. cerevisiae S288C (taxon 559292). The reviewed yeast protein links RefSeq NP_013201.1 to transcript NM_001181987.1, GeneID 850790 and SGD:S000004090. The yeast reaction annotation selects RHEA:36380. The reduction consumes NADPH and the alpha-methyl ketosterol and yields 4α-methylzymosterol and NADP⁺. The annotation describes the first cycle. The ERG27 subunit annotation describes a heterotetramer with Erg28 acting as a scaffold. The graph records membership. The published isolations do not measure a fixed subunit ratio. |
| erg28-sequence-and-association | UniProtKB:P40030; #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/organism/taxonId / #/uniProtKBCrossReferences/4, #/uniProtKBCrossReferences/14, #/uniProtKBCrossReferences/17 / #/comments/1/texts/0 | supports | The reviewed entry assigns ERG28 to YER044C in S. cerevisiae S288C (taxon 559292). The reviewed yeast protein links RefSeq NP_010962.1 to transcript NM_001178935.1, GeneID 856767 and SGD:S000000846. The ERG28 subunit annotation describes a heterotetramer with Erg28 acting as a scaffold. The graph records membership. The published isolations do not measure a fixed subunit ratio. |
| cyb5-coding-link | UniProtKB:P40312; #/results/0/genes/0/geneName/value, #/results/0/genes/0/orderedLocusNames/0/value, #/results/0/organism/taxonId / #/results/0/uniProtKBCrossReferences/6, #/results/0/uniProtKBCrossReferences/18, #/results/0/uniProtKBCrossReferences/21 | supports | The reviewed entry assigns CYB5 to YNL111C in S. cerevisiae S288C (taxon 559292). The reviewed yeast protein links RefSeq NP_014288.3 to transcript NM_001182949.3, GeneID 855612 and SGD:S000005055. |
| ncp1-coding-link | UniProtKB:P16603; #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/organism/taxonId / #/uniProtKBCrossReferences/5, #/uniProtKBCrossReferences/22, #/uniProtKBCrossReferences/25 | supports | The reviewed entry assigns NCP1 to YHR042W in S. cerevisiae S288C (taxon 559292). The reviewed yeast protein links RefSeq NP_011908.1 to transcript NM_001179172.1, GeneID 856438 and SGD:S000001084. |
| erg24-gene-record | Entrez:855441; Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, two nested Gene-commentary_products elements. See accession and version at each level. | supports | The S288C protein-coding locus ERG24 has locus tag YNL280C, GeneID 855441 and cross-reference SGD:S000005224 under taxon 559292. The ERG24 transcript NM_001183118.1 has the protein product NP_014119.1. This relationship describes the reference genome. It does not establish exact sequence identity in the assayed strains. |
| erg25-gene-record | Entrez:852951; Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, two nested Gene-commentary_products elements. See accession and version at each level. | supports | The S288C protein-coding locus ERG25 has locus tag YGR060W, GeneID 852951 and cross-reference SGD:S000003292 under taxon 559292. The ERG25 transcript NM_001181189.3 has the protein product NP_011574.3. This relationship describes the reference genome. It does not establish exact sequence identity in the assayed strains. |
| erg26-gene-record | Entrez:852883; Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, two nested Gene-commentary_products elements. See accession and version at each level. | supports | The S288C protein-coding locus ERG26 has locus tag YGL001C, GeneID 852883 and cross-reference SGD:S000002969 under taxon 559292. The ERG26 transcript NM_001180866.1 has the protein product NP_011514.1. This relationship describes the reference genome. It does not establish exact sequence identity in the assayed strains. |
| erg27-gene-record | Entrez:850790; Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, two nested Gene-commentary_products elements. See accession and version at each level. | supports | The S288C protein-coding locus ERG27 has locus tag YLR100W, GeneID 850790 and cross-reference SGD:S000004090 under taxon 559292. The ERG27 transcript NM_001181987.1 has the protein product NP_013201.1. This relationship describes the reference genome. It does not establish exact sequence identity in the assayed strains. |
| erg28-gene-record | Entrez:856767; Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, two nested Gene-commentary_products elements. See accession and version at each level. | supports | The S288C protein-coding locus ERG28 has locus tag YER044C, GeneID 856767 and cross-reference SGD:S000000846 under taxon 559292. The ERG28 transcript NM_001178935.1 has the protein product NP_010962.1. This relationship describes the reference genome. It does not establish exact sequence identity in the assayed strains. |
| ncp1-gene-record | Entrez:856438; Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, two nested Gene-commentary_products elements. See accession and version at each level. | supports | The S288C protein-coding locus NCP1 has locus tag YHR042W, GeneID 856438 and cross-reference SGD:S000001084 under taxon 559292. The NCP1 transcript NM_001179172.1 has the protein product NP_011908.1. This relationship describes the reference genome. It does not establish exact sequence identity in the assayed strains. |
| cyb5-gene-record | Entrez:855612; Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, two nested Gene-commentary_products elements. See accession and version at each level. | supports | The S288C protein-coding locus CYB5 has locus tag YNL111C, GeneID 855612 and cross-reference SGD:S000005055 under taxon 559292. The CYB5 transcript NM_001182949.3 has the protein product NP_014288.3. This relationship describes the reference genome. It does not establish exact sequence identity in the assayed strains. |
| erg25-first-cycle-model | PMID:8552601; Figure 2, p. 187, structures a through f. See also the Introduction on p. 186. / Bard et al., pp. 186–189. Strains, plasmid construction, sterol analyses, Figures 3–5 and the cloning and disruption section. | supports | The first-cycle scheme assigns Erg25 to three successive oxidations from methyl to alcohol, aldehyde and carboxylic acid. The two further transformations yield a 4α-methyl sterol. This drawing is a reaction model. The CP2 lineage led through CP3 and DC1 to the segregant erg25-25C. Its sterol peak C was assigned to 4,4-dimethylzymosterol. The pIU707 clone complemented the mutant. The authors also analyzed a separate disruption in the WA1/6 background. |
| dimethyl-labeled-products | PMID:12880870; Europe PMC core, resultList.result[0].abstractText, assay, product analysis and cofactor statement. | supports | The separate microsomal experiment used labeled 4,4-dimethylzymosterol. It recovered two hydroxymethyl derivatives and products lacking one or two methyl groups. The abstract mentions a cofactor comparison without reporting its outcome. |
| erg26-sterol-profiles | PMID:9811880; PMC #sec14, first paragraph and Table 2. Compare SDG200 with SDG226. / PMC Figure 2 caption and section #sec8, opening paragraph. / PMC #sec8, first paragraph, homology to the bacterial dehydrogenase. | supports | In the shared hem1 background, carboxylic acid sterols accumulated in the erg26 strain and were absent in the comparison with an integrated ERG26 copy. The experiment identifies a genetic requirement without comparing NAD⁺ and NADP⁺. The authors propose a second oxidation, decarboxylation and reduction cycle beginning with 4α-methylzymosterol and ending in zymosterol. This scheme supplies order without resolving each catalytic step experimentally. The NAD(P) description concerns a Nocardia cholesterol dehydrogenase used to identify the yeast candidate. This comparison does not demonstrate a yeast preference for NADP⁺. |
| erg27-sterone-profiles | PMID:10535978; PMC section #sec10, YLR100w complementation, Figure 2 and the SDG127 comparison. / PMC #sec11, Tables 2 and 3, rows for zymosterone and methylated zymosterone, and Figure 3. / PMC Discussion #sec13 and Figure 4 caption. | supports | The authors traced complementation to YLR100w and cloned the fragment as pDG101. Integration of the wild-type ERG27 allele in SDG127 restored growth in the sterol comparison. The lanosterol and cholesterol comparison revealed ketosterols that were absent or scarce with cholesterol alone. The authors report both 4α-methylzymosterone and zymosterone. Their accumulation supports a reductase role without measuring a coenzyme preference. Zymosterone occurred even in reductase-deficient yeast. The authors propose a route to this compound in the mutant. Its detection alone cannot establish passage through every wild-type intermediate. |
| erg26-yeast-assay | PMID:26456460; Yeast Erg26 assay, Results and Figure 3b on p. 5. Standard yeast assay Methods on pp. 9–10. / Page 6, modeled substrate and cofactor contacts. Compare the measured product on p. 5 and yeast assay Methods on pp. 9–10. | supports | The authors assayed wild-type FL200 yeast microsomes with NAD⁺ and a methylated carboxysterol. GC–MS identified the 4α-methyl ketosterol. This assay did not use the second-cycle substrate. The discussion of NAD⁺ versus NADP⁺ concerns contacts in a structural model. The reported yeast reaction used NAD⁺. These observations do not give a measured ratio between the two coenzymes. |
| erg28-membrane-association | PMID:12119386; PMC124998, Methods #sec9, Results #sec17 and Figure 8 caption. / PMC124998, Results #sec16 and Figure 7, panels A–E. / PMC124998, Discussion #sec18, paragraph beginning with the interpretation of accumulated intermediates. | supports | Lane 1 shows SMO4701 with Erg27-HA and Myc-Erg28 in SD2728. Lane 2 shows SMO5001 with Erg26-HA and Myc-Erg28 in SD2628. The investigators isolated associated material from solubilized membranes with anti-HA beads. The tagged Erg27 distribution shifted from predominantly light ER or vacuolar fractions without Erg28 to lighter and heavier ER fractions with Myc-Erg28. The authors used V-ATPase and Kar2 as markers. They assigned Erg28 to the heavier ER fraction. The authors distinguish retention of an ER pattern in the GFP images from a change in Erg27 distribution on the gradient. Tethering to an assembly is their interpretation of the observations. |
| sterol-oxygen-steady | PMID:19804647; PMC2767370 HTML, section #sec17, paragraph 1 (direct p elements). / PMC2767370 HTML, section #sec18, paragraphs 1, 3 (direct p elements). / PMC2767370 HTML, section #sec9, paragraphs 1, 2, 3 (direct p elements). / PMC2767370 HTML, section #sec9, paragraphs 2, 3 (direct p elements). | supports | The glucose-limited cultures used S. cerevisiae CEN.PK113-1A with ergosterol and Tween 80. The oxygen comparisons concern the feed gas. Microarrays compared steady states at five oxygen levels. Several samples came from the same cultures. The authors used RMA normalization and linear models and identified their series as GSE12442. The authors place ERG25 in cluster 3. RNA levels in that cluster were lower at intermediate oxygen than at either the fully aerobic or the anaerobic endpoint. The authors assign ERG24, ERG26, ERG27, ERG28 and NCP1 to cluster 14. This group had lower RNA levels in all four oxygen-containing conditions than in the anaerobic comparison. |
| sterol-oxygen-shift | PMID:16963631; PMC1563586 HTML, section #sec2, paragraphs 1, 2 (direct p elements). / PMC1563586 HTML, section #sec15, paragraphs 2, 3 (direct p elements). / PMC1563586 HTML, section #sec19, paragraph 3 (direct p elements). | supports | Wild-type S. cerevisiae JM43 was followed from an aerobic baseline through anaerobiosis and aerobic recovery in separate glucose and galactose experiments. The galactose groups Cg17 and Cg18 include CYB5, ERG24, ERG25, ERG26, ERG28 and NCP1. The authors describe delayed induction after oxygen withdrawal and more than one recovery pattern. They do not give a separate response curve for each gene here. The glucose cluster Cd13 includes CYB5, ERG24, ERG25, ERG28 and NCP1. The authors report delayed induction in anaerobiosis and further induction on reoxygenation for this group. |
| erg25-iron-limitation | PMID:36382795; NCBI BioC PMC9804849, offsets 2808 (Figure 1B caption), 7348 and 9323 (Methods). / NCBI BioC PMC9804849, offset 11458, first Results paragraph, comparison of ERG25 and ERG3 with the early-response genes. / NCBI BioC PMC9804849, offsets 10662 (relative abundance), 24893 (Results) and 27859 (Figure 6A caption). | supports | The investigators monitored ERG transcripts in wild-type FY2609 and BY4741 during iron depletion by chelation. They used RT–qPCR with ACT1 normalization. The caption reports three independent biological experiments. The authors report no initial drop in ERG25 mRNA and an increase later in iron limitation. They measured RNA abundance, without measuring iron occupancy of Erg25. In a separate GC–MS comparison, the authors report lower relative zymosterol and higher relative 4,4-dimethylzymosterol under iron limitation in FY2609 and the hap1 deletion strain. The measurements concern sterol pools, without assignment to a particular step. |
| assembly-figure-3 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b5c0/124998/dccdceab3b91/pq1122027003.jpg; PMC124998, Figure 3, supernatant and pellet lanes in A–C. | supports | The membrane fractions contain tagged Erg26, Erg27 and Erg28. In C the approximately 40 kDa pellet signal is distinguishable from the larger soluble band. The blot does not establish the orientation of the proteins. |
| assembly-figure-4 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b5c0/124998/564777bd507a/pq1122027004.jpg; PMC124998, Figure 4, A–C, perinuclear fluorescence and puncta in C. | supports | The fusions show perinuclear signal. Additional punctate signal appears in C. The images support a shared compartment without establishing physical contacts. |
| assembly-figure-5 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b5c0/124998/6f00c648f1b1/pq1122027005.jpg; PMC124998, Figure 5, immunoprecipitation and immunoblot labels in B–D. | supports | Erg27 and Erg28 coprecipitate reciprocally in B. C does not show equivalent recovery for Erg26 and Erg28 under these solubilization conditions. The anti-Erg25 preparation in D includes Erg27 and Erg28. |
| assembly-figure-6 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b5c0/124998/66ce551d8fff/pq1122027006.jpg; PMC124998, Figure 6, fraction series in A and B and markers in C. | supports | The two preparations each show overlap with Erg28 between the 66 and 200 kDa markers. The Erg26 signal is weak and offset. This interval does not give a precise stoichiometry. |
| assembly-figure-7 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b5c0/124998/a8a60887bd86/pq1122027007.jpg; PMC124998, Figure 7, A and B for V-ATPase and Kar2, C and D for Erg27-HA, E for Myc-Erg28. | supports | The Erg27 signal in C is concentrated toward the lighter fractions. In D it extends into the heavier ER fractions in the presence of Myc-Erg28. Panel E shows Erg28 in heavier fractions. |
| assembly-figure-8 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b5c0/124998/f0c067ebf880/pq1122027008.jpg; PMC124998, Figure 8, lanes 1 and 2, band labels at right. | supports | Erg27-HA is the bait in lane 1 and Erg26-HA in lane 2. Erg25 and Myc-Erg28 appear in both. The four protein assignments come from the two preparations together. |
| erg25-scan-186 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9205/40203/76551f6121e3/pnas01505-0197.png; PMC40203, p. 186, Introduction and strain descriptions. | supports | The first cycle is described as a multistep oxidation and subsequent loss of a methyl group. The strain history distinguishes CP2 from its derivative CP3. |
| erg25-scan-187 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9205/40203/1afdc2b40db6/pnas01505-0198.png; PMC40203, p. 187, Figures 2 and 3, structure labels and chromatogram. | supports | The scheme proceeds through hydroxymethyl, aldehyde and acid stages. The chromatogram shows the peak labeled C that the authors assign to 4,4-dimethylzymosterol. The drawing does not establish the carrier of each oxidation. |
| erg25-scan-188 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9205/40203/c49b20c8e688/pnas01505-0199.png; PMC40203, p. 188, Figure 4 mass spectrum and Figure 5 clone map. | supports | The mass spectrum for peak C includes the molecular ion at m/z 412. The clone map distinguishes pIU707 and the disruption construct. |
| erg25-scan-189 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9205/40203/395c22fcc5f1/pnas01505-0200.png; PMC40203, p. 189, genetic analysis and ERG25 assignment. | supports | Complementation in the erg25-25C lineage and disruption in the WA1/6 background are distinct genetic observations. They associate the locus with the sterol phenotype. |
| sterol-array-probes | https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL2nnn/GPL2529/annot/GPL2529.annot.gz; GPL2529 annotation, header line 29 and rows 8634, 10334, 1236, 6912, 9712, 6606, 2170. ID, Gene symbol, Gene ID and Platform_ORF. | supports | Each yeast locus maps to one matching probe across these four columns. The assignments are ERG24 1778104_at, ERG25 1779836_at, ERG26 1770536_at, ERG27 1776335_at, ERG28 1779201_at, NCP1 1776023_at, CYB5 1771499_at. |
| sterol-array-matrix | https://ftp.ncbi.nlm.nih.gov/geo/series/GSE12nnn/GSE12442/matrix/GSE12442_series_matrix.txt.gz; GSE12442 matrix, lines 25–26, 32, 34, 45–46 and 57. Rows 4636, 5561, 688, 3713, 5230, 3551, 1179 for ERG24, ERG25, ERG26, ERG27, ERG28, NCP1, CYB5, respectively. | supports | At 0, 0.5, 1, 2.8 and 20.9 percent oxygen, ERG25 medians were 13.777, 13.326, 13.217, 12.894, 13.658. The anaerobic median exceeded the four oxygenated medians for ERG24, ERG26, ERG27, ERG28 and NCP1. CYB5 sample ranges overlapped. These summaries describe deposited RMA values from 4, 4, 6, 4 and 4 columns, including repeated sampling. |

## Limits And Additional Notes

- Scientific self-review. The 2003 yeast/plant Erg25 paper remains available here at abstract level. The thesis catalogue entry for Darnet describes plant work and does not establish yeast assay conditions.
- The intact C4 assay combines several enzymes. The concentration in the Figure V-4 caption differs from the body text, so the numerical dose and count comparison is restricted to Table V-I.
- The cloned Ncp1 construct was not resequenced in the inspected 2009 report. Its assignment is at protein identity level. The unfused recombinant CYP51 has an altered N terminus.
- The 1978 source is the verified publisher abstract text. The 1983 intact cytochrome study and the 1998 and 2006 reductase studies were assessed at abstract level. The crystallographic models and 2010 binding paper were inspected separately.
- GFP localization is construct-specific. Two stress-only assignments have below-threshold controls. The Cyb5 deletion profile cannot identify either the affected oxygenase or the immediate carrier. The six carrier equations have no added nucleotide inputs.
- The nucleotide equations and the carrier equations are alternative accounts of reducing equivalents. The activity order and chemical balance do not establish a separate physiological assay for every intermediate.
- The FL200 microsomal assay used the methylated carboxysterol and NAD⁺. It does not establish preference over NADP⁺ or demonstrate the second substrate. The second NAD⁺ assignment follows the model. The protein annotation uses a less specific ketosterol.
- The assembly studies compare tagged proteins in distinct preparations. A shift between membrane fractions does not demonstrate tethering. The two affinity lanes cannot determine pairwise contacts or subunit numbers.
- The array medians describe deposited columns with repeated sampling and reported outlier exclusion. The time-course assignments use the main text and retain the carbon source and group scope. The supplemental archive could not be verified. S288C supplies the identifiers, while the expression studies used other backgrounds.
- Iron chelation changed RNA and sterol pools. Those endpoints cannot establish direct promoter sensing, metal occupancy or flux through a single reaction.
- The time courses and steady states describe RNA in different yeast backgrounds. Tagged Erg27 extends into heavier membrane fractions in the Erg28 comparison. Neither result establishes a specific electron transfer to Erg25.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T064742Z-yeast-c4-oxidation-and-erg27-distribution
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of zymosterol biosynthesis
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
summary: Eleven sterols connect the twelve activities from lanosterol to zymosterol.
  Two C4 oxidation cycles match their net equations. Erg28 changes the membrane distribution
  of tagged Erg27. The yeast data leave the carrier for each Erg25 oxidation unresolved.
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
  - path: data/pathways/zymosterol-biosynthesis.yaml
    sha256: 993d36ffa72a824cc76988aa9ee5e373272ede1a93e08dc18621cbc2936275d9
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
    sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
    role: context
  - path: reviews/structured/20261219T041727Z-yeast-erg25-cytochrome-and-reductase/review.yaml
    sha256: 28a8addfef614ef0618ecaa6ed5ecb8bded227e7df4796b492ef678933b56156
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
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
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
  summary: 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55)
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
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: 993d36ffa72a824cc76988aa9ee5e373272ede1a93e08dc18621cbc2936275d9
  summary: The record has 156 top-level edges and 70 references. The first carboxysterol
    assay identifies a 4α-methyl product with NAD⁺. Separate NADP⁺ equations explain
    the protein annotation. The gradient and affinity data distinguish a change in
    distribution from recovery with two different HA baits. Seven S288C gene links
    connect the oxygen and iron studies to their protein products.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261219T041727Z-yeast-erg25-cytochrome-and-reductase/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: context_only
  snapshot_sha256: 28a8addfef614ef0618ecaa6ed5ecb8bded227e7df4796b492ef678933b56156
  summary: Keep the six proposed Cyb5 transfers as predictions. Neither the net equations
    nor expression and fractionation data identify the immediate carrier in the yeast
    reactions.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY-6074-1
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
  summary: The first carboxysterol assay identifies a 4α-methyl product with NAD⁺.
    Separate NADP⁺ equations explain the protein annotation. The gradient and affinity
    data distinguish a change in distribution from recovery with two different HA
    baits. Seven S288C gene links connect the oxygen and iron studies to their protein
    products.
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
- evidence_id: c4-model-facts
  kind: database
  reference: gomodel:YeastPathways_PWY-6074-1
  locator: GO-CAM model from 2024-09-12, facts 0–105, individual types and linked
    evidence individuals.
  snapshot_sha256: d09f351b1ba3a27970ccbcb7af74b7c39f334cef817f41cd36c35536e1df730d
  support: supports
  summary: All 93 retained facts have ECO:0000245 and point to SGD_PWY:PWY-6074-1
    via GO_REF:0000123. The twelve inferred cytosol relations and the self-link at
    fact 68 are excluded. The eleven remaining activity links agree with the product
    and substrate sequence.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: sterol-reductase-groups
  kind: database
  reference: RHEA:25286
  locator: Rhea 142 RDF, 25287 rh:equation, Compound_11964 and Compound_11965, rh:reactivePart,
    rh:formula, rh:charge and rh:chebi.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The reductase reactive groups are protein-bound FMNH₂ (CHEBI:57618) and
    FMN (CHEBI:58210) with charges −2 and −3. Regenerating three reduced groups from
    three NADPH formally consumes six protons. Four return in the oxygenation, leaving
    a net input of two.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: c4-first-net
  kind: database
  reference: RHEA:55244
  locator: Rhea 142 RDF, 55245 rh:equation, 55244_L and 55244_R, rh:contains1, rh:contains3,
    rh:contains4, rh:contains5 and rh:contains6.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The oxidation of 4,4-dimethylzymosterol to the methylated carboxylate consumes
    three O₂, five protons and six reduced cytochrome b5 equivalents. It gives four
    waters and six oxidized equivalents. The three step equations (47061, 47065, 47069)
    sum to these coefficients after cancellation of the two intermediates.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: c4-second-net
  kind: database
  reference: RHEA:47056
  locator: Rhea 142 RDF, 47057 rh:equation, 47056_L and 47056_R, rh:contains1, rh:contains3,
    rh:contains4, rh:contains5 and rh:contains6.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The oxidation of 4α-methylzymosterol to 4α-carboxyzymosterol consumes three
    O₂, five protons and six reduced cytochrome b5 equivalents. It gives four waters
    and six oxidized equivalents. The three step equations (46473, 46477, 46481) sum
    to these coefficients after cancellation of the two intermediates.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: carboxysterol-first-nadp
  kind: database
  reference: RHEA:33447
  locator: Rhea 142 RDF, 33448 rh:equation, 33447_L and 33447_R, rh:contains1 and
    rh:compound links.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The NADP alternative to 47161 consumes NADP (CHEBI:58349) and produces
    NADPH (CHEBI:57783). The sterol product is 3-dehydro-4-methylzymosterol with unspecified
    methyl configuration. Each form also releases one carbon dioxide. The equations
    alone do not distinguish the coenzyme used in yeast.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: carboxysterol-second-nadp
  kind: database
  reference: RHEA:33455
  locator: Rhea 142 RDF, 33456 rh:equation, 33455_L and 33455_R, rh:contains1 and
    rh:compound links.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The NADP alternative to 47165 consumes NADP (CHEBI:58349) and produces
    NADPH (CHEBI:57783). The sterol product is zymosterone. Each form also releases
    one carbon dioxide. The equations alone do not distinguish the coenzyme used in
    yeast.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: trienol-reduction
  kind: database
  reference: RHEA:18561
  locator: Rhea 142 RDF, 18563 rh:equation, rh:substrates and rh:products. See both
    18561 participant sets and their rh:contains coefficients.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The right-to-left reaction reduces the trienol to the dimethyl sterol.
    It consumes one proton and NADPH and produces NADP⁺.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: dimethyl-to-alcohol
  kind: database
  reference: RHEA:47060
  locator: Rhea 142 RDF, 47061 rh:equation, rh:substrates and rh:products. See both
    47060 participant sets and their rh:contains coefficients.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The first C4 oxygenation gives the methylated hydroxymethyl sterol. It
    consumes two reduced cytochrome b5 equivalents, one oxygen molecule and two protons
    and releases one water.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: dimethyl-to-aldehyde
  kind: database
  reference: RHEA:47064
  locator: Rhea 142 RDF, 47065 rh:equation, rh:substrates and rh:products. See both
    47064 participant sets and their rh:contains coefficients.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The alcohol yields the methylated aldehyde. Two reduced b5 equivalents,
    one oxygen molecule and two protons enter the reaction and two waters leave it.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: dimethyl-to-carboxylate
  kind: database
  reference: RHEA:47068
  locator: Rhea 142 RDF, 47069 rh:equation, rh:substrates and rh:products. See both
    47068 participant sets and their rh:contains coefficients.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Oxidation of this aldehyde yields the methylated carboxylate. It consumes
    two reduced b5 equivalents, one oxygen molecule and one proton and releases one
    water.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: carboxysterol-first-nad
  kind: database
  reference: RHEA:47160
  locator: Rhea 142 RDF, 47161 rh:equation, rh:substrates and rh:products. See both
    47160 participant sets and their rh:contains coefficients.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The methylated carboxylate and NAD⁺ give a methyl ketosterol, carbon dioxide
    and NADH. The methyl configuration is unspecified in this entry.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: first-ketosterol-reduction
  kind: database
  reference: RHEA:36379
  locator: Rhea 142 RDF, 36380 rh:equation, rh:substrates and rh:products. See both
    36379 participant sets and their rh:contains coefficients.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The 4α-methyl ketosterol, NADPH and a proton give 4α-methylzymosterol and
    NADP⁺. The substrate specifies the methyl configuration.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: monomethyl-to-alcohol
  kind: database
  reference: RHEA:46472
  locator: Rhea 142 RDF, 46473 rh:equation, rh:substrates and rh:products. See both
    46472 participant sets and their rh:contains coefficients.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The next methyl oxidation forms the hydroxymethyl sterol. It uses two reduced
    b5 equivalents, one oxygen molecule and two protons and produces one water.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: monomethyl-to-aldehyde
  kind: database
  reference: RHEA:46476
  locator: Rhea 142 RDF, 46477 rh:equation, rh:substrates and rh:products. See both
    46476 participant sets and their rh:contains coefficients.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Conversion of the hydroxymethyl sterol to the formyl compound uses two
    reduced b5 equivalents, one oxygen molecule and two protons and produces two waters.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: monomethyl-to-carboxylate
  kind: database
  reference: RHEA:46480
  locator: Rhea 142 RDF, 46481 rh:equation, rh:substrates and rh:products. See both
    46480 participant sets and their rh:contains coefficients.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Oxidation to 4α-carboxyzymosterol uses two reduced b5 equivalents, one
    oxygen molecule and one proton and produces one water.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: carboxysterol-second-nad
  kind: database
  reference: RHEA:47164
  locator: Rhea 142 RDF, 47165 rh:equation, rh:substrates and rh:products. See both
    47164 participant sets and their rh:contains coefficients.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The second carboxysterol and NAD⁺ give zymosterone, carbon dioxide and
    NADH. This equation has a separate NADP⁺ counterpart.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: second-ketosterol-reduction
  kind: database
  reference: RHEA:33459
  locator: Rhea 142 RDF, 33460 rh:equation, rh:substrates and rh:products. See both
    33459 participant sets and their rh:contains coefficients.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The reduction of zymosterone to zymosterol consumes NADPH and a proton
    and produces NADP⁺.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg24-sequence-and-direction
  kind: authority
  reference: UniProtKB:P32462
  locator: '#/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/organism/taxonId
    / #/uniProtKBCrossReferences/5, #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/22
    / #/comments/1/reaction, #/comments/1/physiologicalReactions/0'
  snapshot_sha256: f85f9a88ff9cbc824de38e009c03355d61f08ee637da5abbd9d155b8829d9878
  support: supports
  summary: The reviewed entry assigns ERG24 to YNL280C in S. cerevisiae S288C (taxon
    559292). The reviewed yeast protein links RefSeq NP_014119.1 to transcript NM_001183118.1,
    GeneID 855441 and SGD:S000005224. The physiological reaction is RHEA:18563, right
    to left in the family equation. It reduces the trienol to 4,4-dimethylzymosterol
    with NADPH. The direction has ECO:0000305, a curator inference.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg25-sequence-and-metal
  kind: authority
  reference: UniProtKB:P53045
  locator: '#/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/organism/taxonId
    / #/uniProtKBCrossReferences/6, #/uniProtKBCrossReferences/19, #/uniProtKBCrossReferences/22
    / #/comments/3/cofactors/0 / #/comments/6/texts/0'
  snapshot_sha256: 94892beac8e91e9d74a948c2ab9fb5e7e5fbf733e7b41b43d4822c9053914595
  support: supports
  summary: The reviewed entry assigns ERG25 to YGR060W in S. cerevisiae S288C (taxon
    559292). The reviewed yeast protein links RefSeq NP_011574.3 to transcript NM_001181189.3,
    GeneID 852951 and SGD:S000003292. The cofactor field assigns iron cation (CHEBI:24875)
    and cites PMID:8663358. This annotation does not specify occupancy, oxidation
    state or a measured metal count. The ERG25 subunit annotation describes a heterotetramer
    with Erg28 acting as a scaffold. The graph records membership. The published isolations
    do not measure a fixed subunit ratio.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg26-sequence-and-coenzyme
  kind: authority
  reference: UniProtKB:P53199
  locator: '#/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/organism/taxonId
    / #/uniProtKBCrossReferences/4, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21
    / #/comments/1/reaction, #/comments/1/physiologicalReactions/0 / #/comments/4/texts/0'
  snapshot_sha256: e2ae14c1d40d3f9ebcf4e2e71f52eabb54c0f6daf69b421d3202f15ad0c05c90
  support: supports
  summary: The reviewed entry assigns ERG26 to YGL001C in S. cerevisiae S288C (taxon
    559292). The reviewed yeast protein links RefSeq NP_011514.1 to transcript NM_001180866.1,
    GeneID 852883 and SGD:S000002969. The reviewed yeast entry selects the NADP⁺ reaction
    RHEA:33448 for the methylated substrate. Its direction is inferred (ECO:0000305)
    from PMID:9811880. The ketosterol has unspecified methyl configuration. The ERG26
    subunit annotation describes a heterotetramer with Erg28 acting as a scaffold.
    The graph records membership. The published isolations do not measure a fixed
    subunit ratio.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg27-sequence-and-product
  kind: authority
  reference: UniProtKB:Q12452
  locator: '#/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/organism/taxonId
    / #/uniProtKBCrossReferences/4, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21
    / #/comments/2/reaction, #/comments/2/physiologicalReactions/0 / #/comments/4/texts/0'
  snapshot_sha256: 01ef8465e238db715778a20a716931c3201e311be2fda1a0f5bd5b6121b54628
  support: supports
  summary: The reviewed entry assigns ERG27 to YLR100W in S. cerevisiae S288C (taxon
    559292). The reviewed yeast protein links RefSeq NP_013201.1 to transcript NM_001181987.1,
    GeneID 850790 and SGD:S000004090. The yeast reaction annotation selects RHEA:36380.
    The reduction consumes NADPH and the alpha-methyl ketosterol and yields 4α-methylzymosterol
    and NADP⁺. The annotation describes the first cycle. The ERG27 subunit annotation
    describes a heterotetramer with Erg28 acting as a scaffold. The graph records
    membership. The published isolations do not measure a fixed subunit ratio.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg28-sequence-and-association
  kind: authority
  reference: UniProtKB:P40030
  locator: '#/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/organism/taxonId
    / #/uniProtKBCrossReferences/4, #/uniProtKBCrossReferences/14, #/uniProtKBCrossReferences/17
    / #/comments/1/texts/0'
  snapshot_sha256: 8817641fdcfab2686ff4b49c72d95ba07b7945fafedbb56681a040d2a227a222
  support: supports
  summary: The reviewed entry assigns ERG28 to YER044C in S. cerevisiae S288C (taxon
    559292). The reviewed yeast protein links RefSeq NP_010962.1 to transcript NM_001178935.1,
    GeneID 856767 and SGD:S000000846. The ERG28 subunit annotation describes a heterotetramer
    with Erg28 acting as a scaffold. The graph records membership. The published isolations
    do not measure a fixed subunit ratio.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: cyb5-coding-link
  kind: authority
  reference: UniProtKB:P40312
  locator: '#/results/0/genes/0/geneName/value, #/results/0/genes/0/orderedLocusNames/0/value,
    #/results/0/organism/taxonId / #/results/0/uniProtKBCrossReferences/6, #/results/0/uniProtKBCrossReferences/18,
    #/results/0/uniProtKBCrossReferences/21'
  snapshot_sha256: 8183c80a06e9d58e887731da7399fa3ee7a182a7edc5d1f48b39541829d47be3
  support: supports
  summary: The reviewed entry assigns CYB5 to YNL111C in S. cerevisiae S288C (taxon
    559292). The reviewed yeast protein links RefSeq NP_014288.3 to transcript NM_001182949.3,
    GeneID 855612 and SGD:S000005055.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ncp1-coding-link
  kind: authority
  reference: UniProtKB:P16603
  locator: '#/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/organism/taxonId
    / #/uniProtKBCrossReferences/5, #/uniProtKBCrossReferences/22, #/uniProtKBCrossReferences/25'
  snapshot_sha256: fd80ab297ed83c3cd401598adb7d7c4c76956840cfeea99939bf93ab962e3fbc
  support: supports
  summary: The reviewed entry assigns NCP1 to YHR042W in S. cerevisiae S288C (taxon
    559292). The reviewed yeast protein links RefSeq NP_011908.1 to transcript NM_001179172.1,
    GeneID 856438 and SGD:S000001084.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg24-gene-record
  kind: authority
  reference: Entrez:855441
  locator: Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org
    and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, two nested Gene-commentary_products
    elements. See accession and version at each level.
  snapshot_sha256: 564dfe6aba4b4e89602da89f994960233bfb9f742e848bb5c98d5315de61c920
  support: supports
  summary: The S288C protein-coding locus ERG24 has locus tag YNL280C, GeneID 855441
    and cross-reference SGD:S000005224 under taxon 559292. The ERG24 transcript NM_001183118.1
    has the protein product NP_014119.1. This relationship describes the reference
    genome. It does not establish exact sequence identity in the assayed strains.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg25-gene-record
  kind: authority
  reference: Entrez:852951
  locator: Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org
    and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, two nested Gene-commentary_products
    elements. See accession and version at each level.
  snapshot_sha256: c371e327ab10bca41c063431c17de0a35567dacca3d9ef8150390a13653831e7
  support: supports
  summary: The S288C protein-coding locus ERG25 has locus tag YGR060W, GeneID 852951
    and cross-reference SGD:S000003292 under taxon 559292. The ERG25 transcript NM_001181189.3
    has the protein product NP_011574.3. This relationship describes the reference
    genome. It does not establish exact sequence identity in the assayed strains.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg26-gene-record
  kind: authority
  reference: Entrez:852883
  locator: Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org
    and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, two nested Gene-commentary_products
    elements. See accession and version at each level.
  snapshot_sha256: 930c324255a417797b8733018bd485f10e138114cc22ed98c6da884b66e61998
  support: supports
  summary: The S288C protein-coding locus ERG26 has locus tag YGL001C, GeneID 852883
    and cross-reference SGD:S000002969 under taxon 559292. The ERG26 transcript NM_001180866.1
    has the protein product NP_011514.1. This relationship describes the reference
    genome. It does not establish exact sequence identity in the assayed strains.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg27-gene-record
  kind: authority
  reference: Entrez:850790
  locator: Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org
    and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, two nested Gene-commentary_products
    elements. See accession and version at each level.
  snapshot_sha256: 1cea0a89b66bb5acad4495d75f211905710fd274ab1d6623179370b527377593
  support: supports
  summary: The S288C protein-coding locus ERG27 has locus tag YLR100W, GeneID 850790
    and cross-reference SGD:S000004090 under taxon 559292. The ERG27 transcript NM_001181987.1
    has the protein product NP_013201.1. This relationship describes the reference
    genome. It does not establish exact sequence identity in the assayed strains.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg28-gene-record
  kind: authority
  reference: Entrez:856767
  locator: Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org
    and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, two nested Gene-commentary_products
    elements. See accession and version at each level.
  snapshot_sha256: 3da6fd471a351874c7608e4f02c07e70efc01674014c25bb0b6b58478557d717
  support: supports
  summary: The S288C protein-coding locus ERG28 has locus tag YER044C, GeneID 856767
    and cross-reference SGD:S000000846 under taxon 559292. The ERG28 transcript NM_001178935.1
    has the protein product NP_010962.1. This relationship describes the reference
    genome. It does not establish exact sequence identity in the assayed strains.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: ncp1-gene-record
  kind: authority
  reference: Entrez:856438
  locator: Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org
    and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, two nested Gene-commentary_products
    elements. See accession and version at each level.
  snapshot_sha256: 48bd3b1b04828bf9e1eec257381f40d15f928a34de1362f9c62f578decf35e3e
  support: supports
  summary: The S288C protein-coding locus NCP1 has locus tag YHR042W, GeneID 856438
    and cross-reference SGD:S000001084 under taxon 559292. The NCP1 transcript NM_001179172.1
    has the protein product NP_011908.1. This relationship describes the reference
    genome. It does not establish exact sequence identity in the assayed strains.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: cyb5-gene-record
  kind: authority
  reference: Entrez:855612
  locator: Entrezgene_track-info/Gene-track, Entrezgene_type, Entrezgene_source/BioSource/BioSource_org
    and Entrezgene_gene/Gene-ref. / Entrezgene_locus/Gene-commentary, two nested Gene-commentary_products
    elements. See accession and version at each level.
  snapshot_sha256: c9732c5daea5293fc9bb2ccc03ec9e0cea8df286f75c294246273a4556afb370
  support: supports
  summary: The S288C protein-coding locus CYB5 has locus tag YNL111C, GeneID 855612
    and cross-reference SGD:S000005055 under taxon 559292. The CYB5 transcript NM_001182949.3
    has the protein product NP_014288.3. This relationship describes the reference
    genome. It does not establish exact sequence identity in the assayed strains.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg25-first-cycle-model
  kind: primary_source
  reference: PMID:8552601
  locator: Figure 2, p. 187, structures a through f. See also the Introduction on
    p. 186. / Bard et al., pp. 186–189. Strains, plasmid construction, sterol analyses,
    Figures 3–5 and the cloning and disruption section.
  snapshot_sha256: 921d3cc11644bf9181ee12a824d407f34d339547182dac1afef8dd5e32846e32
  support: supports
  summary: The first-cycle scheme assigns Erg25 to three successive oxidations from
    methyl to alcohol, aldehyde and carboxylic acid. The two further transformations
    yield a 4α-methyl sterol. This drawing is a reaction model. The CP2 lineage led
    through CP3 and DC1 to the segregant erg25-25C. Its sterol peak C was assigned
    to 4,4-dimethylzymosterol. The pIU707 clone complemented the mutant. The authors
    also analyzed a separate disruption in the WA1/6 background.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: dimethyl-labeled-products
  kind: primary_source
  reference: PMID:12880870
  locator: Europe PMC core, resultList.result[0].abstractText, assay, product analysis
    and cofactor statement.
  snapshot_sha256: 9f6ca777edcc5ce8d1233a88971936b36ff34273a1508c70e7b4ee4c00240df4
  support: supports
  summary: The separate microsomal experiment used labeled 4,4-dimethylzymosterol.
    It recovered two hydroxymethyl derivatives and products lacking one or two methyl
    groups. The abstract mentions a cofactor comparison without reporting its outcome.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg26-sterol-profiles
  kind: primary_source
  reference: PMID:9811880
  locator: 'PMC #sec14, first paragraph and Table 2. Compare SDG200 with SDG226. /
    PMC Figure 2 caption and section #sec8, opening paragraph. / PMC #sec8, first
    paragraph, homology to the bacterial dehydrogenase.'
  snapshot_sha256: 3a04fa76163037a5cadd1ee128f1699078cd8ca4bce3102788386ad8aaaa89f8
  support: supports
  summary: In the shared hem1 background, carboxylic acid sterols accumulated in the
    erg26 strain and were absent in the comparison with an integrated ERG26 copy.
    The experiment identifies a genetic requirement without comparing NAD⁺ and NADP⁺.
    The authors propose a second oxidation, decarboxylation and reduction cycle beginning
    with 4α-methylzymosterol and ending in zymosterol. This scheme supplies order
    without resolving each catalytic step experimentally. The NAD(P) description concerns
    a Nocardia cholesterol dehydrogenase used to identify the yeast candidate. This
    comparison does not demonstrate a yeast preference for NADP⁺.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg27-sterone-profiles
  kind: primary_source
  reference: PMID:10535978
  locator: 'PMC section #sec10, YLR100w complementation, Figure 2 and the SDG127 comparison.
    / PMC #sec11, Tables 2 and 3, rows for zymosterone and methylated zymosterone,
    and Figure 3. / PMC Discussion #sec13 and Figure 4 caption.'
  snapshot_sha256: 97aa133d59a13120acb318f8f93b28d1326700feb3fc06d78bf49d04f7f1ba37
  support: supports
  summary: The authors traced complementation to YLR100w and cloned the fragment as
    pDG101. Integration of the wild-type ERG27 allele in SDG127 restored growth in
    the sterol comparison. The lanosterol and cholesterol comparison revealed ketosterols
    that were absent or scarce with cholesterol alone. The authors report both 4α-methylzymosterone
    and zymosterone. Their accumulation supports a reductase role without measuring
    a coenzyme preference. Zymosterone occurred even in reductase-deficient yeast.
    The authors propose a route to this compound in the mutant. Its detection alone
    cannot establish passage through every wild-type intermediate.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg26-yeast-assay
  kind: primary_source
  reference: PMID:26456460
  locator: Yeast Erg26 assay, Results and Figure 3b on p. 5. Standard yeast assay
    Methods on pp. 9–10. / Page 6, modeled substrate and cofactor contacts. Compare
    the measured product on p. 5 and yeast assay Methods on pp. 9–10.
  snapshot_sha256: 4ebc1fdbe90482357cf6acf3518a02b7bc93fab763857a4e0fb1f451952448aa
  support: supports
  summary: The authors assayed wild-type FL200 yeast microsomes with NAD⁺ and a methylated
    carboxysterol. GC–MS identified the 4α-methyl ketosterol. This assay did not use
    the second-cycle substrate. The discussion of NAD⁺ versus NADP⁺ concerns contacts
    in a structural model. The reported yeast reaction used NAD⁺. These observations
    do not give a measured ratio between the two coenzymes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg28-membrane-association
  kind: primary_source
  reference: PMID:12119386
  locator: 'PMC124998, Methods #sec9, Results #sec17 and Figure 8 caption. / PMC124998,
    Results #sec16 and Figure 7, panels A–E. / PMC124998, Discussion #sec18, paragraph
    beginning with the interpretation of accumulated intermediates.'
  snapshot_sha256: 43e63bef33ed71b1036fee663e11d0cce6a679df492cf1635fd04012f01cc52d
  support: supports
  summary: Lane 1 shows SMO4701 with Erg27-HA and Myc-Erg28 in SD2728. Lane 2 shows
    SMO5001 with Erg26-HA and Myc-Erg28 in SD2628. The investigators isolated associated
    material from solubilized membranes with anti-HA beads. The tagged Erg27 distribution
    shifted from predominantly light ER or vacuolar fractions without Erg28 to lighter
    and heavier ER fractions with Myc-Erg28. The authors used V-ATPase and Kar2 as
    markers. They assigned Erg28 to the heavier ER fraction. The authors distinguish
    retention of an ER pattern in the GFP images from a change in Erg27 distribution
    on the gradient. Tethering to an assembly is their interpretation of the observations.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: sterol-oxygen-steady
  kind: primary_source
  reference: PMID:19804647
  locator: 'PMC2767370 HTML, section #sec17, paragraph 1 (direct p elements). / PMC2767370
    HTML, section #sec18, paragraphs 1, 3 (direct p elements). / PMC2767370 HTML,
    section #sec9, paragraphs 1, 2, 3 (direct p elements). / PMC2767370 HTML, section
    #sec9, paragraphs 2, 3 (direct p elements).'
  snapshot_sha256: 9c86acf98b8f22fb5802ffabcf6209f579e89f63604e5be2cfc039e38596be81
  support: supports
  summary: The glucose-limited cultures used S. cerevisiae CEN.PK113-1A with ergosterol
    and Tween 80. The oxygen comparisons concern the feed gas. Microarrays compared
    steady states at five oxygen levels. Several samples came from the same cultures.
    The authors used RMA normalization and linear models and identified their series
    as GSE12442. The authors place ERG25 in cluster 3. RNA levels in that cluster
    were lower at intermediate oxygen than at either the fully aerobic or the anaerobic
    endpoint. The authors assign ERG24, ERG26, ERG27, ERG28 and NCP1 to cluster 14.
    This group had lower RNA levels in all four oxygen-containing conditions than
    in the anaerobic comparison.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: sterol-oxygen-shift
  kind: primary_source
  reference: PMID:16963631
  locator: 'PMC1563586 HTML, section #sec2, paragraphs 1, 2 (direct p elements). /
    PMC1563586 HTML, section #sec15, paragraphs 2, 3 (direct p elements). / PMC1563586
    HTML, section #sec19, paragraph 3 (direct p elements).'
  snapshot_sha256: f847eb87040cd6e7bab148e3ef9289acfaac6ac835783af64902333b808f3a00
  support: supports
  summary: Wild-type S. cerevisiae JM43 was followed from an aerobic baseline through
    anaerobiosis and aerobic recovery in separate glucose and galactose experiments.
    The galactose groups Cg17 and Cg18 include CYB5, ERG24, ERG25, ERG26, ERG28 and
    NCP1. The authors describe delayed induction after oxygen withdrawal and more
    than one recovery pattern. They do not give a separate response curve for each
    gene here. The glucose cluster Cd13 includes CYB5, ERG24, ERG25, ERG28 and NCP1.
    The authors report delayed induction in anaerobiosis and further induction on
    reoxygenation for this group.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg25-iron-limitation
  kind: primary_source
  reference: PMID:36382795
  locator: NCBI BioC PMC9804849, offsets 2808 (Figure 1B caption), 7348 and 9323 (Methods).
    / NCBI BioC PMC9804849, offset 11458, first Results paragraph, comparison of ERG25
    and ERG3 with the early-response genes. / NCBI BioC PMC9804849, offsets 10662
    (relative abundance), 24893 (Results) and 27859 (Figure 6A caption).
  snapshot_sha256: 53c6288218d627d6d13f28cee395127b28376cfee0096ffcf3c79033abc454a0
  support: supports
  summary: The investigators monitored ERG transcripts in wild-type FY2609 and BY4741
    during iron depletion by chelation. They used RT–qPCR with ACT1 normalization.
    The caption reports three independent biological experiments. The authors report
    no initial drop in ERG25 mRNA and an increase later in iron limitation. They measured
    RNA abundance, without measuring iron occupancy of Erg25. In a separate GC–MS
    comparison, the authors report lower relative zymosterol and higher relative 4,4-dimethylzymosterol
    under iron limitation in FY2609 and the hap1 deletion strain. The measurements
    concern sterol pools, without assignment to a particular step.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: assembly-figure-3
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b5c0/124998/dccdceab3b91/pq1122027003.jpg
  locator: PMC124998, Figure 3, supernatant and pellet lanes in A–C.
  snapshot_sha256: 8b32e0e270e7b32ab0b70a9ea9da38739e83eede9d2c857fa81ea2cabb5a7af9
  support: supports
  summary: The membrane fractions contain tagged Erg26, Erg27 and Erg28. In C the
    approximately 40 kDa pellet signal is distinguishable from the larger soluble
    band. The blot does not establish the orientation of the proteins.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: assembly-figure-4
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b5c0/124998/564777bd507a/pq1122027004.jpg
  locator: PMC124998, Figure 4, A–C, perinuclear fluorescence and puncta in C.
  snapshot_sha256: 30a87b2e1998ad5a6a32bcf42af745a1b670c38706424db932903c551cfdf73f
  support: supports
  summary: The fusions show perinuclear signal. Additional punctate signal appears
    in C. The images support a shared compartment without establishing physical contacts.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: assembly-figure-5
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b5c0/124998/6f00c648f1b1/pq1122027005.jpg
  locator: PMC124998, Figure 5, immunoprecipitation and immunoblot labels in B–D.
  snapshot_sha256: 0bae47417f47784b18e6dc4efebf2c1769cdee9c679d4886ff64f092314b5487
  support: supports
  summary: Erg27 and Erg28 coprecipitate reciprocally in B. C does not show equivalent
    recovery for Erg26 and Erg28 under these solubilization conditions. The anti-Erg25
    preparation in D includes Erg27 and Erg28.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: assembly-figure-6
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b5c0/124998/66ce551d8fff/pq1122027006.jpg
  locator: PMC124998, Figure 6, fraction series in A and B and markers in C.
  snapshot_sha256: ba055aa9dd601f5916d7277ca572d6341db1d536dc37ad5f4ae9ef64848461d9
  support: supports
  summary: The two preparations each show overlap with Erg28 between the 66 and 200
    kDa markers. The Erg26 signal is weak and offset. This interval does not give
    a precise stoichiometry.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: assembly-figure-7
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b5c0/124998/a8a60887bd86/pq1122027007.jpg
  locator: PMC124998, Figure 7, A and B for V-ATPase and Kar2, C and D for Erg27-HA,
    E for Myc-Erg28.
  snapshot_sha256: 116b9b01d2107fa44f60fa249bdf7ddee95c0d9c412a9b66df520dc94ce98f8f
  support: supports
  summary: The Erg27 signal in C is concentrated toward the lighter fractions. In
    D it extends into the heavier ER fractions in the presence of Myc-Erg28. Panel
    E shows Erg28 in heavier fractions.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: assembly-figure-8
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b5c0/124998/f0c067ebf880/pq1122027008.jpg
  locator: PMC124998, Figure 8, lanes 1 and 2, band labels at right.
  snapshot_sha256: 264371bd04d57d686a82210c6ed3389606d6299fe4b89c3d55117bacf68b58b9
  support: supports
  summary: Erg27-HA is the bait in lane 1 and Erg26-HA in lane 2. Erg25 and Myc-Erg28
    appear in both. The four protein assignments come from the two preparations together.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg25-scan-186
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9205/40203/76551f6121e3/pnas01505-0197.png
  locator: PMC40203, p. 186, Introduction and strain descriptions.
  snapshot_sha256: b941a82f64a92ed7be627d5f8806b403e2057bd1bfcd95f9a043e2962612b399
  support: supports
  summary: The first cycle is described as a multistep oxidation and subsequent loss
    of a methyl group. The strain history distinguishes CP2 from its derivative CP3.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg25-scan-187
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9205/40203/1afdc2b40db6/pnas01505-0198.png
  locator: PMC40203, p. 187, Figures 2 and 3, structure labels and chromatogram.
  snapshot_sha256: 0c391ef628c1820498a2bfe2157cb3bb681c1d43467c1660e4f3b19c6c42b4d5
  support: supports
  summary: The scheme proceeds through hydroxymethyl, aldehyde and acid stages. The
    chromatogram shows the peak labeled C that the authors assign to 4,4-dimethylzymosterol.
    The drawing does not establish the carrier of each oxidation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg25-scan-188
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9205/40203/c49b20c8e688/pnas01505-0199.png
  locator: PMC40203, p. 188, Figure 4 mass spectrum and Figure 5 clone map.
  snapshot_sha256: 59477806a64ef326e5545d0871cce5a98c201874372d95a0242978e3c6104c84
  support: supports
  summary: The mass spectrum for peak C includes the molecular ion at m/z 412. The
    clone map distinguishes pIU707 and the disruption construct.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: erg25-scan-189
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9205/40203/395c22fcc5f1/pnas01505-0200.png
  locator: PMC40203, p. 189, genetic analysis and ERG25 assignment.
  snapshot_sha256: 79ffd7eec5487a21b3ac11fbfa4f656e6fd7ab7c406a87e4acd435ca063bc34e
  support: supports
  summary: Complementation in the erg25-25C lineage and disruption in the WA1/6 background
    are distinct genetic observations. They associate the locus with the sterol phenotype.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: sterol-array-probes
  kind: database
  reference: https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL2nnn/GPL2529/annot/GPL2529.annot.gz
  locator: GPL2529 annotation, header line 29 and rows 8634, 10334, 1236, 6912, 9712,
    6606, 2170. ID, Gene symbol, Gene ID and Platform_ORF.
  snapshot_sha256: 2a7fc8d5afd093b094bd0051743a5a390d244463639fa17c6529da7d82f6079e
  support: supports
  summary: Each yeast locus maps to one matching probe across these four columns.
    The assignments are ERG24 1778104_at, ERG25 1779836_at, ERG26 1770536_at, ERG27
    1776335_at, ERG28 1779201_at, NCP1 1776023_at, CYB5 1771499_at.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: sterol-array-matrix
  kind: database
  reference: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE12nnn/GSE12442/matrix/GSE12442_series_matrix.txt.gz
  locator: GSE12442 matrix, lines 25–26, 32, 34, 45–46 and 57. Rows 4636, 5561, 688,
    3713, 5230, 3551, 1179 for ERG24, ERG25, ERG26, ERG27, ERG28, NCP1, CYB5, respectively.
  snapshot_sha256: c2e535489c914af102eba18391e8413c0cf6f86dcbc1493ec27343a516f206a0
  support: supports
  summary: At 0, 0.5, 1, 2.8 and 20.9 percent oxygen, ERG25 medians were 13.777, 13.326,
    13.217, 12.894, 13.658. The anaerobic median exceeded the four oxygenated medians
    for ERG24, ERG26, ERG27, ERG28 and NCP1. CYB5 sample ranges overlapped. These
    summaries describe deposited RMA values from 4, 4, 6, 4 and 4 columns, including
    repeated sampling.
  accessed_at: '2026-12-20T06:47:42.800012Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Eleven sterols connect the twelve activities from lanosterol to zymosterol.
    Two C4 oxidation cycles match their net equations. Erg28 changes the membrane
    distribution of tagged Erg27. The yeast data leave the carrier for each Erg25
    oxidation unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
  evidence_ids:
  - native
  - c4-model-facts
  - sterol-reductase-groups
  - c4-first-net
  - c4-second-net
  - carboxysterol-first-nadp
  - carboxysterol-second-nadp
  - trienol-reduction
  - dimethyl-to-alcohol
  - dimethyl-to-aldehyde
  - dimethyl-to-carboxylate
  - carboxysterol-first-nad
  - first-ketosterol-reduction
  - monomethyl-to-alcohol
  - monomethyl-to-aldehyde
  - monomethyl-to-carboxylate
  - carboxysterol-second-nad
  - second-ketosterol-reduction
  - erg24-sequence-and-direction
  - erg25-sequence-and-metal
  - erg26-sequence-and-coenzyme
  - erg27-sequence-and-product
  - erg28-sequence-and-association
  - cyb5-coding-link
  - ncp1-coding-link
  - erg24-gene-record
  - erg25-gene-record
  - erg26-gene-record
  - erg27-gene-record
  - erg28-gene-record
  - ncp1-gene-record
  - cyb5-gene-record
  - erg25-first-cycle-model
  - dimethyl-labeled-products
  - erg26-sterol-profiles
  - erg27-sterone-profiles
  - erg26-yeast-assay
  - erg28-membrane-association
  - sterol-oxygen-steady
  - sterol-oxygen-shift
  - erg25-iron-limitation
  - assembly-figure-3
  - assembly-figure-4
  - assembly-figure-5
  - assembly-figure-6
  - assembly-figure-7
  - assembly-figure-8
  - erg25-scan-186
  - erg25-scan-187
  - erg25-scan-188
  - erg25-scan-189
  - sterol-array-probes
  - sterol-array-matrix
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The first carboxysterol assay identifies a 4α-methyl product with NAD⁺.
    Separate NADP⁺ equations explain the protein annotation. The gradient and affinity
    data distinguish a change in distribution from recovery with two different HA
    baits. Seven S288C gene links connect the oxygen and iron studies to their protein
    products. The three oxidation steps for each methyl group sum to six reduced cytochrome
    b5 equivalents per cycle. The genetic and microsomal work supports C4 demethylation
    at pathway scale. The array archive confirms the intermediate-oxygen pattern for
    ERG25. The time course shows delayed induction of CYB5 in JM43, while the five
    steady-state CYB5 ranges overlap in CEN.PK113-1A.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
  evidence_ids:
  - native
  - c4-model-facts
  - sterol-reductase-groups
  - c4-first-net
  - c4-second-net
  - carboxysterol-first-nadp
  - carboxysterol-second-nadp
  - trienol-reduction
  - dimethyl-to-alcohol
  - dimethyl-to-aldehyde
  - dimethyl-to-carboxylate
  - carboxysterol-first-nad
  - first-ketosterol-reduction
  - monomethyl-to-alcohol
  - monomethyl-to-aldehyde
  - monomethyl-to-carboxylate
  - carboxysterol-second-nad
  - second-ketosterol-reduction
  - erg24-sequence-and-direction
  - erg25-sequence-and-metal
  - erg26-sequence-and-coenzyme
  - erg27-sequence-and-product
  - erg28-sequence-and-association
  - cyb5-coding-link
  - ncp1-coding-link
  - erg24-gene-record
  - erg25-gene-record
  - erg26-gene-record
  - erg27-gene-record
  - erg28-gene-record
  - ncp1-gene-record
  - cyb5-gene-record
  - erg25-first-cycle-model
  - dimethyl-labeled-products
  - erg26-sterol-profiles
  - erg27-sterone-profiles
  - erg26-yeast-assay
  - erg28-membrane-association
  - sterol-oxygen-steady
  - sterol-oxygen-shift
  - erg25-iron-limitation
  - assembly-figure-3
  - assembly-figure-4
  - assembly-figure-5
  - assembly-figure-6
  - assembly-figure-7
  - assembly-figure-8
  - erg25-scan-186
  - erg25-scan-187
  - erg25-scan-188
  - erg25-scan-189
  - sterol-array-probes
  - sterol-array-matrix
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep the six proposed Cyb5 transfers as predictions. Neither the net equations
    nor expression and fractionation data identify the immediate carrier in the yeast
    reactions.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
  evidence_ids:
  - native
  - c4-model-facts
  - sterol-reductase-groups
  - c4-first-net
  - c4-second-net
  - carboxysterol-first-nadp
  - carboxysterol-second-nadp
  - trienol-reduction
  - dimethyl-to-alcohol
  - dimethyl-to-aldehyde
  - dimethyl-to-carboxylate
  - carboxysterol-first-nad
  - first-ketosterol-reduction
  - monomethyl-to-alcohol
  - monomethyl-to-aldehyde
  - monomethyl-to-carboxylate
  - carboxysterol-second-nad
  - second-ketosterol-reduction
  - erg24-sequence-and-direction
  - erg25-sequence-and-metal
  - erg26-sequence-and-coenzyme
  - erg27-sequence-and-product
  - erg28-sequence-and-association
  - cyb5-coding-link
  - ncp1-coding-link
  - erg24-gene-record
  - erg25-gene-record
  - erg26-gene-record
  - erg27-gene-record
  - erg28-gene-record
  - ncp1-gene-record
  - cyb5-gene-record
  - erg25-first-cycle-model
  - dimethyl-labeled-products
  - erg26-sterol-profiles
  - erg27-sterone-profiles
  - erg26-yeast-assay
  - erg28-membrane-association
  - sterol-oxygen-steady
  - sterol-oxygen-shift
  - erg25-iron-limitation
  - assembly-figure-3
  - assembly-figure-4
  - assembly-figure-5
  - assembly-figure-6
  - assembly-figure-7
  - assembly-figure-8
  - erg25-scan-186
  - erg25-scan-187
  - erg25-scan-188
  - erg25-scan-189
  - sterol-array-probes
  - sterol-array-matrix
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
  description: The yeast C4 antibody experiment measured aggregate activity. The labeled-substrate
    abstract reports products from more than one oxidation and does not specify the
    outcome of the cofactor comparison. The b5 equations balance both series. The
    gene identities and RNA observations cannot select the yeast electron donor or
    the coenzyme for each Erg25 reaction. The separate NAD⁺ assay concerns Erg26.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
  field_paths:
  - mechanistic_edges
  - mechanistic_edges[id=cyb5-proposed-9821]
  - mechanistic_edges[id=cyb5-proposed-9822]
  - mechanistic_edges[id=cyb5-proposed-9823]
  - mechanistic_edges[id=cyb5-proposed-9824]
  - mechanistic_edges[id=cyb5-proposed-9825]
  - mechanistic_edges[id=cyb5-proposed-9826]
  - mechanistic_edges[id=erg25-oxygen-expression]
  - mechanistic_edges[id=cyb5-oxygen-expression]
  - mechanistic_edges[id=ncp1-oxygen-expression]
  - mechanistic_edges[id=erg25-iron-response]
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
  - c4-model-facts
  - c4-first-net
  - c4-second-net
  - erg25-sequence-and-metal
  - erg25-gene-record
  - erg25-first-cycle-model
  - dimethyl-labeled-products
  - cyb5-coding-link
  - ncp1-coding-link
  - sterol-oxygen-steady
  - sterol-oxygen-shift
  - sterol-array-probes
  - sterol-array-matrix
  - erg25-iron-limitation
  - erg26-yeast-assay
  - erg28-membrane-association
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T041727Z-yeast-erg25-cytochrome-and-reductase
    finding_id: erg25-redox-donor
actions:
- action_id: resolve-erg25-redox-donor
  description: Revisit the carrier assignments when yeast evidence distinguishes the
    electron donor, redox state and sterol substrate for individual Erg25 oxidations.
    Keep system-level activity, transcription, protein association and Erg26 coenzyme
    annotations separate from these assignments.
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
- The nucleotide equations and the carrier equations are alternative accounts of reducing
  equivalents. The activity order and chemical balance do not establish a separate
  physiological assay for every intermediate.
- The FL200 microsomal assay used the methylated carboxysterol and NAD⁺. It does not
  establish preference over NADP⁺ or demonstrate the second substrate. The second
  NAD⁺ assignment follows the model. The protein annotation uses a less specific ketosterol.
- The assembly studies compare tagged proteins in distinct preparations. A shift between
  membrane fractions does not demonstrate tethering. The two affinity lanes cannot
  determine pairwise contacts or subunit numbers.
- The array medians describe deposited columns with repeated sampling and reported
  outlier exclusion. The time-course assignments use the main text and retain the
  carbon source and group scope. The supplemental archive could not be verified. S288C
  supplies the identifiers, while the expression studies used other backgrounds.
- Iron chelation changed RNA and sterol pools. Those endpoints cannot establish direct
  promoter sensing, metal occupancy or flux through a single reaction.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261219T041727Z-yeast-erg25-cytochrome-and-reductase
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The time courses and steady states describe RNA in different yeast backgrounds.
  Tagged Erg27 extends into heavier membrane fractions in the Erg28 comparison. Neither
  result establishes a specific electron transfer to Erg25.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
