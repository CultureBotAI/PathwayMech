# Scientific successor review of Ubiquinol-6 biosynthesis from 4-hydroxybenzoate

- Review: 20261215T214147Z-yeast-q6-oxygen-c1-and-metals
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Intact Q6 from W303 yeast fed 4-hydroxybenzoate incorporated three oxygen atoms from molecular oxygen. A C1-hydroxylated intermediate lacking the C5 substituent accumulated in coq6 mutants. The historical separate decarboxylation and hydroxylation remain predictions for the native route. Yeast mitochondrial assays support Coq2-associated magnesium function and Coq7-associated iron. The Coq3 magnesium assignment remains predicted.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP287 | data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml | maintained | Ubiquinol-6 biosynthesis from 4-hydroxybenzoate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | WikiPathways:WP287 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | WikiPathways:WP287 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: WikiPathways:WP287.

Intact Q6 from W303 yeast fed 4-hydroxybenzoate incorporated three oxygen atoms from molecular oxygen. A C1-hydroxylated intermediate lacking the C5 substituent accumulated in coq6 mutants. The historical separate decarboxylation and hydroxylation remain predictions for the native route. Yeast mitochondrial assays support Coq2-associated magnesium function and Coq7-associated iron. The Coq3 magnesium assignment remains predicted.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: WikiPathways:WP287.

The pathway-level oxygen input has direct tracer evidence. HPLC identification of the mutant intermediate and rescue by oxygenated precursors support Coq6 involvement in C5 hydroxylation. The prior Coq4 cellular requirement remains supported. Purified yeast Coq7 had an elevated Mn/Fe ratio and reduced analog-dependent NADH oxidation in the pmr1-deletion preparation. A membrane magnesium comparison and separate genetic complementation support Coq2 function. Ozeir et al. 2015 Figure 2 reports intact-Q6 isotope masses for W303 under two precursors. Ozeir et al. 2011 Figures 2–4 identify a mutant intermediate, bypass and Yah1-depletion controls. Table S1 identifies the strains. The two original GPML conversions share a methoxyphenol drawing node. That compound differs from the C5-unsubstituted phenol in the mutant chromatograms. The 1990 and 1992 JBC originals distinguish magnesium response in yeast membrane preparations from a structural binding model. The 1999 yeast Coq3 assay used zinc, while the magnesium-addition and chelator tests used ancestral tetrapod COQ3. The 2022 Figure 5 and source data link yeast Coq7 metallation to an activity readout. The exact externally added manganese concentration differs between the figure legend and source worksheet.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: WikiPathways:WP287.

The two model reactions now have explicitly predicted membership. Isotope incorporation and mutant accumulation constrain the C1 chemistry. The timing, native substrate, enzyme and donor needed to close the existing C1 finding remain unresolved. The cofactor revisions do not change the open yeast C1 mechanism finding.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP287.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### c1-mechanism: Yeast Coq4 is required for Q6 output while its native hexaprenyl C1 reaction remains open

major / open / confirmed; issue key: ubiquinol-20261213-c1-mechanism.

Three yeast coq4 alleles incorporate [14C]4-hydroxybenzoate into a polar lipid similar to the coq4-null hexaprenyl intermediate, while Q6 remains undetectable. E226K perturbs high-mass assembly, so a direct C1 defect cannot be isolated from these results. The preprint assay converts geranyl hydroxybenzoate to geranylhydroquinone in bacterial crude extract. It leaves open the native order, direct donor and activity on the methoxylated hexaprenyl substrate. Intact-Q6 mass spectrometry in W303 establishes three oxygen atoms derived from dioxygen. A 4-hydroxybenzoate-fed coq6 mutant accumulated a C1-hydroxylated intermediate lacking C5 substitution. Neither result distinguishes direct oxidative decarboxylation from separate C1 steps in the native wild-type route.

## Recommended Actions And Acceptance Checks

### resolve-native-c1

Retain the native C1 action for an isolated or otherwise enzyme-resolved yeast preparation with a defined hexaprenyl substrate, product identity, donor and reaction order.

- Retain original source and distinguish yeast protein assays from ancestral or heterologous inferences.
- Document exact substrate, product, electron donor and construct; do not infer step order from pathway layout.
- Apply supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 61 top-level edges, 0 detailed contexts, and 34 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T143113Z-ubiquinol-yeast-coq4-native-and-geranyl/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The two model reactions now have explicitly predicted membership. Isotope incorporation and mutant accumulation constrain the C1 chemistry. The timing, native substrate, enzyme and donor needed to close the existing C1 finding remain unresolved. The cofactor revisions do not change the open yeast C1 mechanism finding. |
| projection | Final generated record page and KGX export for WikiPathways:WP287; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The pathway-level oxygen input has direct tracer evidence. HPLC identification of the mutant intermediate and rescue by oxygenated precursors support Coq6 involvement in C5 hydroxylation. The prior Coq4 cellular requirement remains supported. Purified yeast Coq7 had an elevated Mn/Fe ratio and reduced analog-dependent NADH oxidation in the pmr1-deletion preparation. A membrane magnesium comparison and separate genetic complementation support Coq2 function. |
| yeast-complementation | PMID:11469793; Original published abstract, recovery of Q6 synthesis after single- or multicopy COQ4 complementation in yeast. | supports | Introducing COQ4 restored native Q6 synthesis and respiration. Only the published author abstract was used for this observation. |
| yeast-native-q6 | PMID:19022396; PMC2627766.1 author manuscript, Table 1, Fig. 1 genotype, Fig. 3 and corresponding Results, Figs. 4–6 mitochondrial fractionation. | supports | Point-mutant cell lipids lacked labeled Q6 in the fraction where the standard eluted. Fraction 15 contained a polar product matching prior HHB assignment. Coq3 activity persisted in E226K, with displaced high-mass complexes. |
| yeast-tracer-figure | PMID:19022396; Original NIH Fig. 3, HPLC fractions 14–19, printed curve legend and white W303 bars. | supports | The W303 signal peaks near 950 dpm in fraction 17. All three point-mutant traces have smaller peaks in fraction 15 alongside the deletion. Their fraction-17 bars remain near baseline. The Q6 standard elution is specified in the figure legend. |
| yeast-analog-controls | PMID:22593570; JBC p. 23578, Figure 7A–C and caption, and adjacent Results. | supports | Vanillic acid yielded DMQ6 in the coq3 comparator. HHAB was observed with pABA in coq4 strains. The methoxy-amino analog yielded HMAB in both coq4-1 and wild type, limiting inference of a specific C1 block. |
| sc-geranyl-readout | DOI:10.64898/2026.11.29.768455; Version 1 main JATS Fig. 5G and corresponding Results. | supports | The comparative LC-MS experiment reports geranyl hydroxybenzoate to geranylhydroquinone conversion in a bacterial crude extract expressing the yeast protein. |
| sc-geranyl-prep | DOI:10.64898/2026.11.29.768455; Version 1 DC1 supplementary PDF pp. 16–17, 60, 63, 84: comparative assay methods, Figs. S28 and S31, Table S9. | supports | ScCOQ4 cDNA was cloned in pET28a(+) and expressed in BL21(DE3). The geranyl substrate assay used clarified extract. The published alignment spans the complete yeast protein. The catalytic substitutions in Fig. S31 were tested on plant OpC4L. |
| sc-reference-sequence | UniProtKB:O13525; UniProt O13525 entry 163 sequence 2, compared residue-by-residue with Fig. S31. | supports | All 335 displayed yeast residues match O13525. The expression plasmid’s source strain and nucleotide sequence have not been independently established. |
| ancestral-inactive-comparator | DOI:10.1038/s41467-026-74806-2; Original Results, Inactive COQ proteins preserve metabolon integrity and channeling, Fig. 7A–C and Protein expression methods. | supports | Reconstructed ancestral tetrapod H142A/H146A COQ4 supported metabolon assembly by native PAGE and size-exclusion chromatography. Providing precursor 1 and downstream intermediate 4a separately revealed channeling in the reconstructed short-chain system. |
| human-mutant-comparator | PMID:38295803; Author manuscript, Fig. 2A–B and Supplementary Fig. S2E as cited in Results, zinc binding and yeast complementation. | supports | D164A was introduced into human COQ4. Loss of respiratory complementation in yeast and reduced zinc binding belong to that tested human protein. |
| w303-oxygen-tracer | PMID:26260787; Figure 2B, p. 24144, and isotope-labeling Results, p. 24143. HPLC–MS of Q6 from W303 yeast fed 4-hydroxybenzoate under 18O2. | supports | The ammonium adduct of Q6 was observed at m/z 614.3. The six-unit shift corresponds to three oxygen-18 atoms in the intact product. |
| precursor-controls | PMID:26260787; Figure 2A and 2C, p. 24144, and Results, p. 24143. The plotted water control and panel C use p-aminobenzoate. The 4-hydroxybenzoate water result is reported in the text. | supports | With p-aminobenzoate the ammonium adduct was m/z 608.3 in labeled water and 616.3 under labeled dioxygen. The authors also report unlabeled Q6 in the 4-hydroxybenzoate culture supplied with labeled water. |
| coq6-product | PMID:21944752; Figure 2A–B, HPLC–electrochemical detection of yeast lipid extracts, and Table S1, EUROSCARF coq6 deletion. The 4-hydroxybenzoate treatments are shown separately from p-aminobenzoate. | supports | With 4-hydroxybenzoate, 3-hexaprenyl-4-hydroxyphenol accumulated in the coq6 deletion overexpressing Coq8 and in cells expressing inactive Coq6 G386A/N388D. This intermediate has a C1 hydroxyl and lacks the C5 hydroxyl. |
| oxygenated-precursor-bypass | PMID:21944752; Figure 3A, HPLC of coq6 deletion cells overexpressing Coq8, and Figure 3B, lactate/glycerol growth of the indicated transformants. | supports | Vanillate restored Q6 accumulation in the Coq8-overexpressing deletion. Vanillate and 3,4-dihydroxybenzoate supported respiratory growth in the Coq8-overexpressing and inactive-Coq6 backgrounds. |
| yah1-functional-controls | PMID:21944752; Figure 4A, Gal-YAH1 COQ6-3HA immunoblot with Anc2 control, and Figure 4C–D, respiratory growth and electron acceptor assays. | supports | Yah1 depletion preserved the Coq6-3HA signal. Human Fdx2 restored part of the succinate-dependent DPIP reduction. Substantial restoration of succinate-to-cytochrome-c activity in the Fdx2 preparation depended on vanillate supplementation. |
| gpml-c1-decarboxylation | WikiPathways:WP287; /Pathway/Interaction[@GraphId='id55520bdd']/Graphics/Point and DataNodes ca84f and aff04. | supports | The issued conversion runs from 3-methoxy-4-hydroxy-5-all-trans-hexaprenylbenzoate to 2-hexaprenyl-6-methoxyphenol. |
| gpml-c1-hydroxylation | WikiPathways:WP287; /Pathway/Interaction[@GraphId='id74367dd4']/Graphics/Point and DataNodes aff04 and f8109. | supports | The issued conversion runs from 2-hexaprenyl-6-methoxyphenol to 2-methoxy-6-all trans-hexaprenyl-1,4-benzoquinol. |
| coq2-magnesium-reaction | PMID:2198286; Figure 1A–B and caption, p. 13159. TLC of products formed in sonicated D273-10B/A1 mitochondria supplied with labeled 4-hydroxybenzoate, isopentenyl diphosphate and geranyl diphosphate. | supports | At 3.7 mM MgCl₂ the labeled product was hexaprenyl-4-hydroxybenzoate. At 33 mM the preparation also produced diprenyl-4-hydroxybenzoate from the supplied geranyl donor. The preparation contained both the chain-elongation and aromatic prenylation activities. |
| coq2-genetic-activity | PMID:1740455; Figure 5A–C, p. 4132, and the accompanying Results. Assays used mitochondrial membrane-enriched fractions. The Discussion on p. 4135 distinguishes metal-dependent prenyl-donor specificity from proposed binding sites. | supports | Membrane fractions from D273-10B gave labeled prenylated hydroxybenzoates, C33-U1 lost detectable activity and the COQ2 genomic-fragment transformant C33-U1/ST4 recovered it. These assays contained 33 mM magnesium. |
| coq3-yeast-assay | PMID:10419476; Experimental Procedures, “In Vitro Assays,” p. 21667, and Figure 3A with the Results, p. 21668. Figure 4 uses rat Coq3, and Figure 5 uses purified bacterial UbiG. | supports | Yeast JM45 mitochondrial extracts methylated a farnesylated demethyl-Q₃ analogue with labeled SAM. Activity was absent in the coq3 vector control and restored by yeast COQ3. The reaction mixture contained 1.0 mM ZnSO₄. The investigators varied NADH in Figure 3A. |
| coq7-yeast-metals | PMID:36229432; Figure 5h–j and Methods, “Purification of Coq7 from isolated mitochondria and metal content quantification” and “Coq7 activity measurements”; deposited Figure 5 source data worksheets I and J. | supports | TXRF measured the Mn/Fe molar ratio in affinity-purified yeast Coq7. The ratio increased in the pmr1 deletion relative to wild type. With a soluble quinone analog, the mean normalized NADH oxidation rate fell from 1.00 to 0.55. The metal readout gives neither iron valence nor atoms per protein. |
| coq3-ancestral-preparation | PMID:38425362; Results on ancestral sequence reconstruction and Figure 2d–g. The in vitro Coq3 construct represents a reconstructed tetrapod ancestor. | supports | The tetrapod ancestral COQ3 preparation showed an approximately fourfold rate increase with added magnesium salts and loss of turnover with EDTA. This metal comparison used a different protein from S. cerevisiae Coq3. |

## Limits And Additional Notes

- The preprint is version 1. Its yeast assay used the geranyl C10 analog in bacterial crude extract. The plant isotope, metal, mutagenesis and purified-protein data are distinct. The 2026 ancestral H142A/H146A comparison and the 2024 human D164A complementation concern other proteins.
- The original Marbois Fig. 3 image and legend establish the relative HPLC peaks. The authors assigned the fraction-15 material by comparison with prior work. The 2001 complementation result was read in the authors’ published abstract. Xie Fig. 7 and the 2026 supplementary figures were read as original PDF pages. The geranyl product call comes from the v1 main Results and Fig. 5G legend.
- The displayed yeast protein sequence matches O13525. The individual expression clone was not independently sequenced here.
- The isotope experiment measured intact oxidized Q6. Its mass shift counts oxygen atoms and supplies no individual site occupancy or reductant measurement. The HPLC mutant lipid differs from the methoxyphenol of the issued diagram. Its accumulation establishes a possible order in the tested mutant backgrounds.
- The Coq2 experiments retain other mitochondrial enzymes and do not count bound Mg. For yeast Coq3 the magnesium requirement remains a rule-based prediction. The yeast Coq7 measurements give total Mn/Fe ratios and an analog-dependent NADH oxidation rate; absolute Fe occupancy, valence and native hexaprenyl-product rates were not measured. Figure 5i labels external MnCl₂ at 5 mM while source-data sheet I labels the exposed group 10 mM.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-yeast-q6-oxygen-c1-and-metals
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Ubiquinol-6 biosynthesis from 4-hydroxybenzoate
started_at: '2026-12-15T21:41:42.436852Z'
finished_at: '2026-12-15T21:41:47.405889Z'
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
summary: Intact Q6 from W303 yeast fed 4-hydroxybenzoate incorporated three oxygen
  atoms from molecular oxygen. A C1-hydroxylated intermediate lacking the C5 substituent
  accumulated in coq6 mutants. The historical separate decarboxylation and hydroxylation
  remain predictions for the native route. Yeast mitochondrial assays support Coq2-associated
  magnesium function and Coq7-associated iron. The Coq3 magnesium assignment remains
  predicted.
source:
  git_revision: 7e93a88214a2a1c81f38f44eff803bf5368e6e35
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: c495577457528ccae271d3648fed8d33a6f695d29c10f37876f6f9ab7cb02a39
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 18d280aa3c0d9dc6d5b7c49419e117bc7b524739a0deba7835ab42a7b8ee80c2
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 01dac66c338590c04b9cdb43d6a148ceae7e189c0d6e703bfea5cad34f99b1b9
    role: context
  - path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
    sha256: 4cadbf6ee00265b03af40fe8c200469bb689c1ea293444ef0dbb7cac81b80979
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T143113Z-ubiquinol-yeast-coq4-native-and-geranyl/review.yaml
    sha256: 6e459e092d647077ecdfc83f755f32750d473ea4381e72c81d076b205c2b9ff2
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
- target_id: WikiPathways:WP287
  path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
  label: Ubiquinol-6 biosynthesis from 4-hydroxybenzoate
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP287
checks:
- check_id: gate-1
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - WikiPathways:WP287
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP287
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 4cadbf6ee00265b03af40fe8c200469bb689c1ea293444ef0dbb7cac81b80979
  summary: The current native record has 61 top-level edges, 0 detailed contexts,
    and 34 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-ubiquinol-yeast-coq4-native-and-geranyl/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 6e459e092d647077ecdfc83f755f32750d473ea4381e72c81d076b205c2b9ff2
  summary: The two model reactions now have explicitly predicted membership. Isotope
    incorporation and mutant accumulation constrain the C1 chemistry. The timing,
    native substrate, enzyme and donor needed to close the existing C1 finding remain
    unresolved. The cofactor revisions do not change the open yeast C1 mechanism finding.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for WikiPathways:WP287
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
  summary: The pathway-level oxygen input has direct tracer evidence. HPLC identification
    of the mutant intermediate and rescue by oxygenated precursors support Coq6 involvement
    in C5 hydroxylation. The prior Coq4 cellular requirement remains supported. Purified
    yeast Coq7 had an elevated Mn/Fe ratio and reduced analog-dependent NADH oxidation
    in the pmr1-deletion preparation. A membrane magnesium comparison and separate
    genetic complementation support Coq2 function.
- evidence_id: yeast-complementation
  kind: primary_source
  reference: PMID:11469793
  locator: Original published abstract, recovery of Q6 synthesis after single- or
    multicopy COQ4 complementation in yeast.
  summary: Introducing COQ4 restored native Q6 synthesis and respiration. Only the
    published author abstract was used for this observation.
  snapshot_sha256: 090e16c370a0ef9c5f67a3c8fda2ca42d3d8f0616ddec85f5d3568b345ed067a
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-native-q6
  kind: primary_source
  reference: PMID:19022396
  locator: PMC2627766.1 author manuscript, Table 1, Fig. 1 genotype, Fig. 3 and corresponding
    Results, Figs. 4–6 mitochondrial fractionation.
  summary: Point-mutant cell lipids lacked labeled Q6 in the fraction where the standard
    eluted. Fraction 15 contained a polar product matching prior HHB assignment. Coq3
    activity persisted in E226K, with displaced high-mass complexes.
  snapshot_sha256: 5a629e92d1e607fd1bbf524caa93157a8752406fca725db3145c546f66f93d9c
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-tracer-figure
  kind: primary_source
  reference: PMID:19022396
  locator: Original NIH Fig. 3, HPLC fractions 14–19, printed curve legend and white
    W303 bars.
  summary: The W303 signal peaks near 950 dpm in fraction 17. All three point-mutant
    traces have smaller peaks in fraction 15 alongside the deletion. Their fraction-17
    bars remain near baseline. The Q6 standard elution is specified in the figure
    legend.
  snapshot_sha256: ef9e33fdd2883febf58be129238fb0bc6de9c1860a8eb20b1ba184a2d52db305
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yeast-analog-controls
  kind: primary_source
  reference: PMID:22593570
  locator: JBC p. 23578, Figure 7A–C and caption, and adjacent Results.
  summary: Vanillic acid yielded DMQ6 in the coq3 comparator. HHAB was observed with
    pABA in coq4 strains. The methoxy-amino analog yielded HMAB in both coq4-1 and
    wild type, limiting inference of a specific C1 block.
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sc-geranyl-readout
  kind: primary_source
  reference: DOI:10.64898/2026.11.29.768455
  locator: Version 1 main JATS Fig. 5G and corresponding Results.
  summary: The comparative LC-MS experiment reports geranyl hydroxybenzoate to geranylhydroquinone
    conversion in a bacterial crude extract expressing the yeast protein.
  snapshot_sha256: ba0321d13460d3c93f41ded88f76468003e2b86b9817d97af5a5cba24a43abc1
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sc-geranyl-prep
  kind: primary_source
  reference: DOI:10.64898/2026.11.29.768455
  locator: 'Version 1 DC1 supplementary PDF pp. 16–17, 60, 63, 84: comparative assay
    methods, Figs. S28 and S31, Table S9.'
  summary: ScCOQ4 cDNA was cloned in pET28a(+) and expressed in BL21(DE3). The geranyl
    substrate assay used clarified extract. The published alignment spans the complete
    yeast protein. The catalytic substitutions in Fig. S31 were tested on plant OpC4L.
  snapshot_sha256: 669dabdbb0e6eac4209d0c665c9bcd750ab2c9b2ac98889806dcb69d1e599310
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sc-reference-sequence
  kind: primary_source
  reference: UniProtKB:O13525
  locator: UniProt O13525 entry 163 sequence 2, compared residue-by-residue with Fig.
    S31.
  summary: All 335 displayed yeast residues match O13525. The expression plasmid’s
    source strain and nucleotide sequence have not been independently established.
  snapshot_sha256: 28d8cd8f948ce11859b50efec1e69ab32a3fe98e4363502453b07bb242cfa7a2
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ancestral-inactive-comparator
  kind: primary_source
  reference: DOI:10.1038/s41467-026-74806-2
  locator: Original Results, Inactive COQ proteins preserve metabolon integrity and
    channeling, Fig. 7A–C and Protein expression methods.
  summary: Reconstructed ancestral tetrapod H142A/H146A COQ4 supported metabolon assembly
    by native PAGE and size-exclusion chromatography. Providing precursor 1 and downstream
    intermediate 4a separately revealed channeling in the reconstructed short-chain
    system.
  snapshot_sha256: 643dce976bfdf170f4654930f36e07b5b7d2da420849ec0fc8038f451b4744bc
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: human-mutant-comparator
  kind: primary_source
  reference: PMID:38295803
  locator: Author manuscript, Fig. 2A–B and Supplementary Fig. S2E as cited in Results,
    zinc binding and yeast complementation.
  summary: D164A was introduced into human COQ4. Loss of respiratory complementation
    in yeast and reduced zinc binding belong to that tested human protein.
  snapshot_sha256: fb98a3f28ff2106d97a593225199ff5fdf50332e77fe90e21cea98644a98d4fa
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: w303-oxygen-tracer
  kind: primary_source
  reference: PMID:26260787
  locator: Figure 2B, p. 24144, and isotope-labeling Results, p. 24143. HPLC–MS of
    Q6 from W303 yeast fed 4-hydroxybenzoate under 18O2.
  summary: The ammonium adduct of Q6 was observed at m/z 614.3. The six-unit shift
    corresponds to three oxygen-18 atoms in the intact product.
  snapshot_sha256: a56ef1b03c84448b49fe4986c026668618903eca4b328c4b7cdc28ba137e7359
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: precursor-controls
  kind: primary_source
  reference: PMID:26260787
  locator: Figure 2A and 2C, p. 24144, and Results, p. 24143. The plotted water control
    and panel C use p-aminobenzoate. The 4-hydroxybenzoate water result is reported
    in the text.
  summary: With p-aminobenzoate the ammonium adduct was m/z 608.3 in labeled water
    and 616.3 under labeled dioxygen. The authors also report unlabeled Q6 in the
    4-hydroxybenzoate culture supplied with labeled water.
  snapshot_sha256: a56ef1b03c84448b49fe4986c026668618903eca4b328c4b7cdc28ba137e7359
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: coq6-product
  kind: primary_source
  reference: PMID:21944752
  locator: Figure 2A–B, HPLC–electrochemical detection of yeast lipid extracts, and
    Table S1, EUROSCARF coq6 deletion. The 4-hydroxybenzoate treatments are shown
    separately from p-aminobenzoate.
  summary: With 4-hydroxybenzoate, 3-hexaprenyl-4-hydroxyphenol accumulated in the
    coq6 deletion overexpressing Coq8 and in cells expressing inactive Coq6 G386A/N388D.
    This intermediate has a C1 hydroxyl and lacks the C5 hydroxyl.
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: oxygenated-precursor-bypass
  kind: primary_source
  reference: PMID:21944752
  locator: Figure 3A, HPLC of coq6 deletion cells overexpressing Coq8, and Figure
    3B, lactate/glycerol growth of the indicated transformants.
  summary: Vanillate restored Q6 accumulation in the Coq8-overexpressing deletion.
    Vanillate and 3,4-dihydroxybenzoate supported respiratory growth in the Coq8-overexpressing
    and inactive-Coq6 backgrounds.
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yah1-functional-controls
  kind: primary_source
  reference: PMID:21944752
  locator: Figure 4A, Gal-YAH1 COQ6-3HA immunoblot with Anc2 control, and Figure 4C–D,
    respiratory growth and electron acceptor assays.
  summary: Yah1 depletion preserved the Coq6-3HA signal. Human Fdx2 restored part
    of the succinate-dependent DPIP reduction. Substantial restoration of succinate-to-cytochrome-c
    activity in the Fdx2 preparation depended on vanillate supplementation.
  snapshot_sha256: 781082b10ca06d0c9e76fe494aab4c9f55e0e8720337bab27b561975523132dd
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gpml-c1-decarboxylation
  kind: database
  reference: WikiPathways:WP287
  locator: /Pathway/Interaction[@GraphId='id55520bdd']/Graphics/Point and DataNodes
    ca84f and aff04.
  summary: The issued conversion runs from 3-methoxy-4-hydroxy-5-all-trans-hexaprenylbenzoate
    to 2-hexaprenyl-6-methoxyphenol.
  snapshot_sha256: 2fc6aa9557d828f6748300397208f8d3ce4a873d72f2f4937f162152a63230f1
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gpml-c1-hydroxylation
  kind: database
  reference: WikiPathways:WP287
  locator: /Pathway/Interaction[@GraphId='id74367dd4']/Graphics/Point and DataNodes
    aff04 and f8109.
  summary: The issued conversion runs from 2-hexaprenyl-6-methoxyphenol to 2-methoxy-6-all
    trans-hexaprenyl-1,4-benzoquinol.
  snapshot_sha256: 2fc6aa9557d828f6748300397208f8d3ce4a873d72f2f4937f162152a63230f1
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: coq2-magnesium-reaction
  kind: primary_source
  reference: PMID:2198286
  locator: Figure 1A–B and caption, p. 13159. TLC of products formed in sonicated
    D273-10B/A1 mitochondria supplied with labeled 4-hydroxybenzoate, isopentenyl
    diphosphate and geranyl diphosphate.
  summary: At 3.7 mM MgCl₂ the labeled product was hexaprenyl-4-hydroxybenzoate. At
    33 mM the preparation also produced diprenyl-4-hydroxybenzoate from the supplied
    geranyl donor. The preparation contained both the chain-elongation and aromatic
    prenylation activities.
  snapshot_sha256: b848b94a613e1ec816774972443c37032aaeb15112c7c6a2415fb776ff6248c8
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: coq2-genetic-activity
  kind: primary_source
  reference: PMID:1740455
  locator: Figure 5A–C, p. 4132, and the accompanying Results. Assays used mitochondrial
    membrane-enriched fractions. The Discussion on p. 4135 distinguishes metal-dependent
    prenyl-donor specificity from proposed binding sites.
  summary: Membrane fractions from D273-10B gave labeled prenylated hydroxybenzoates,
    C33-U1 lost detectable activity and the COQ2 genomic-fragment transformant C33-U1/ST4
    recovered it. These assays contained 33 mM magnesium.
  snapshot_sha256: a709855410e25cfb230f435c01002e0177815302f1bae6ec972757e2e4bd9d71
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: coq3-yeast-assay
  kind: primary_source
  reference: PMID:10419476
  locator: Experimental Procedures, “In Vitro Assays,” p. 21667, and Figure 3A with
    the Results, p. 21668. Figure 4 uses rat Coq3, and Figure 5 uses purified bacterial
    UbiG.
  summary: Yeast JM45 mitochondrial extracts methylated a farnesylated demethyl-Q₃
    analogue with labeled SAM. Activity was absent in the coq3 vector control and
    restored by yeast COQ3. The reaction mixture contained 1.0 mM ZnSO₄. The investigators
    varied NADH in Figure 3A.
  snapshot_sha256: 99bdc8c7faa853f2f5d2af165fceb58ae3838b523edb4cac1a1b77555ebd0153
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: coq7-yeast-metals
  kind: primary_source
  reference: PMID:36229432
  locator: Figure 5h–j and Methods, “Purification of Coq7 from isolated mitochondria
    and metal content quantification” and “Coq7 activity measurements”; deposited
    Figure 5 source data worksheets I and J.
  summary: TXRF measured the Mn/Fe molar ratio in affinity-purified yeast Coq7. The
    ratio increased in the pmr1 deletion relative to wild type. With a soluble quinone
    analog, the mean normalized NADH oxidation rate fell from 1.00 to 0.55. The metal
    readout gives neither iron valence nor atoms per protein.
  snapshot_sha256: 1258ce5d77b13d23144b02ef9616a7883206f8768ef0a1bfd256cc30e357fa2a
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: coq3-ancestral-preparation
  kind: primary_source
  reference: PMID:38425362
  locator: Results on ancestral sequence reconstruction and Figure 2d–g. The in vitro
    Coq3 construct represents a reconstructed tetrapod ancestor.
  summary: The tetrapod ancestral COQ3 preparation showed an approximately fourfold
    rate increase with added magnesium salts and loss of turnover with EDTA. This
    metal comparison used a different protein from S. cerevisiae Coq3.
  snapshot_sha256: 6c628796b096e104ab679ca39690c78742e20ea73cb77bc71c4f757c66a30a41
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Intact Q6 from W303 yeast fed 4-hydroxybenzoate incorporated three oxygen
    atoms from molecular oxygen. A C1-hydroxylated intermediate lacking the C5 substituent
    accumulated in coq6 mutants. The historical separate decarboxylation and hydroxylation
    remain predictions for the native route. Yeast mitochondrial assays support Coq2-associated
    magnesium function and Coq7-associated iron. The Coq3 magnesium assignment remains
    predicted.
  target_ids:
  - WikiPathways:WP287
  evidence_ids:
  - native
  - yeast-complementation
  - yeast-native-q6
  - yeast-tracer-figure
  - yeast-analog-controls
  - sc-geranyl-readout
  - sc-geranyl-prep
  - sc-reference-sequence
  - ancestral-inactive-comparator
  - human-mutant-comparator
  - w303-oxygen-tracer
  - precursor-controls
  - coq6-product
  - oxygenated-precursor-bypass
  - yah1-functional-controls
  - gpml-c1-decarboxylation
  - gpml-c1-hydroxylation
  - coq2-magnesium-reaction
  - coq2-genetic-activity
  - coq3-yeast-assay
  - coq7-yeast-metals
  - coq3-ancestral-preparation
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The pathway-level oxygen input has direct tracer evidence. HPLC identification
    of the mutant intermediate and rescue by oxygenated precursors support Coq6 involvement
    in C5 hydroxylation. The prior Coq4 cellular requirement remains supported. Purified
    yeast Coq7 had an elevated Mn/Fe ratio and reduced analog-dependent NADH oxidation
    in the pmr1-deletion preparation. A membrane magnesium comparison and separate
    genetic complementation support Coq2 function. Ozeir et al. 2015 Figure 2 reports
    intact-Q6 isotope masses for W303 under two precursors. Ozeir et al. 2011 Figures
    2–4 identify a mutant intermediate, bypass and Yah1-depletion controls. Table
    S1 identifies the strains. The two original GPML conversions share a methoxyphenol
    drawing node. That compound differs from the C5-unsubstituted phenol in the mutant
    chromatograms. The 1990 and 1992 JBC originals distinguish magnesium response
    in yeast membrane preparations from a structural binding model. The 1999 yeast
    Coq3 assay used zinc, while the magnesium-addition and chelator tests used ancestral
    tetrapod COQ3. The 2022 Figure 5 and source data link yeast Coq7 metallation to
    an activity readout. The exact externally added manganese concentration differs
    between the figure legend and source worksheet.
  target_ids:
  - WikiPathways:WP287
  evidence_ids:
  - native
  - yeast-complementation
  - yeast-native-q6
  - yeast-tracer-figure
  - yeast-analog-controls
  - sc-geranyl-readout
  - sc-geranyl-prep
  - sc-reference-sequence
  - ancestral-inactive-comparator
  - human-mutant-comparator
  - w303-oxygen-tracer
  - precursor-controls
  - coq6-product
  - oxygenated-precursor-bypass
  - yah1-functional-controls
  - gpml-c1-decarboxylation
  - gpml-c1-hydroxylation
  - coq2-magnesium-reaction
  - coq2-genetic-activity
  - coq3-yeast-assay
  - coq7-yeast-metals
  - coq3-ancestral-preparation
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The two model reactions now have explicitly predicted membership. Isotope
    incorporation and mutant accumulation constrain the C1 chemistry. The timing,
    native substrate, enzyme and donor needed to close the existing C1 finding remain
    unresolved. The cofactor revisions do not change the open yeast C1 mechanism finding.
  target_ids:
  - WikiPathways:WP287
  evidence_ids:
  - native
  - yeast-complementation
  - yeast-native-q6
  - yeast-tracer-figure
  - yeast-analog-controls
  - sc-geranyl-readout
  - sc-geranyl-prep
  - sc-reference-sequence
  - ancestral-inactive-comparator
  - human-mutant-comparator
  - w303-oxygen-tracer
  - precursor-controls
  - coq6-product
  - oxygenated-precursor-bypass
  - yah1-functional-controls
  - gpml-c1-decarboxylation
  - gpml-c1-hydroxylation
  - coq2-magnesium-reaction
  - coq2-genetic-activity
  - coq3-yeast-assay
  - coq7-yeast-metals
  - coq3-ancestral-preparation
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - WikiPathways:WP287
  evidence_ids:
  - projection
findings:
- finding_id: c1-mechanism
  issue_key: ubiquinol-20261213-c1-mechanism
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Yeast Coq4 is required for Q6 output while its native hexaprenyl C1 reaction
    remains open
  description: Three yeast coq4 alleles incorporate [14C]4-hydroxybenzoate into a
    polar lipid similar to the coq4-null hexaprenyl intermediate, while Q6 remains
    undetectable. E226K perturbs high-mass assembly, so a direct C1 defect cannot
    be isolated from these results. The preprint assay converts geranyl hydroxybenzoate
    to geranylhydroquinone in bacterial crude extract. It leaves open the native order,
    direct donor and activity on the methoxylated hexaprenyl substrate. Intact-Q6
    mass spectrometry in W303 establishes three oxygen atoms derived from dioxygen.
    A 4-hydroxybenzoate-fed coq6 mutant accumulated a C1-hydroxylated intermediate
    lacking C5 substitution. Neither result distinguishes direct oxidative decarboxylation
    from separate C1 steps in the native wild-type route.
  target_ids:
  - WikiPathways:WP287
  field_paths:
  - mechanistic_edges
  - description
  - references
  evidence_ids:
  - native
  - predecessor
  - yeast-complementation
  - yeast-native-q6
  - yeast-tracer-figure
  - yeast-analog-controls
  - sc-geranyl-readout
  - sc-geranyl-prep
  - sc-reference-sequence
  - ancestral-inactive-comparator
  - human-mutant-comparator
  - w303-oxygen-tracer
  - precursor-controls
  - coq6-product
  - oxygenated-precursor-bypass
  - yah1-functional-controls
  - gpml-c1-decarboxylation
  - gpml-c1-hydroxylation
  normalization_reason: The measured yeast phenotype and short-chain substrate narrow
    causality. Resolving the historical C1 pair requires the native substrate-product
    and direct donor experiment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T210706Z-ubiquinol-yeast-causal-graph
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-ubiquinol-yeast-coq4-native-and-geranyl
    finding_id: c1-mechanism
actions:
- action_id: resolve-native-c1
  description: Retain the native C1 action for an isolated or otherwise enzyme-resolved
    yeast preparation with a defined hexaprenyl substrate, product identity, donor
    and reaction order.
  finding_ids:
  - c1-mechanism
  target_ids:
  - WikiPathways:WP287
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain original source and distinguish yeast protein assays from ancestral or
    heterologous inferences.
  - Document exact substrate, product, electron donor and construct; do not infer
    step order from pathway layout.
  - Apply supported changes through native history and save a successor scientific
    review.
limitations:
- The preprint is version 1. Its yeast assay used the geranyl C10 analog in bacterial
  crude extract. The plant isotope, metal, mutagenesis and purified-protein data are
  distinct. The 2026 ancestral H142A/H146A comparison and the 2024 human D164A complementation
  concern other proteins.
- The original Marbois Fig. 3 image and legend establish the relative HPLC peaks.
  The authors assigned the fraction-15 material by comparison with prior work. The
  2001 complementation result was read in the authors’ published abstract. Xie Fig.
  7 and the 2026 supplementary figures were read as original PDF pages. The geranyl
  product call comes from the v1 main Results and Fig. 5G legend.
- The displayed yeast protein sequence matches O13525. The individual expression clone
  was not independently sequenced here.
- The isotope experiment measured intact oxidized Q6. Its mass shift counts oxygen
  atoms and supplies no individual site occupancy or reductant measurement. The HPLC
  mutant lipid differs from the methoxyphenol of the issued diagram. Its accumulation
  establishes a possible order in the tested mutant backgrounds.
- The Coq2 experiments retain other mitochondrial enzymes and do not count bound Mg.
  For yeast Coq3 the magnesium requirement remains a rule-based prediction. The yeast
  Coq7 measurements give total Mn/Fe ratios and an analog-dependent NADH oxidation
  rate; absolute Fe occupancy, valence and native hexaprenyl-product rates were not
  measured. Figure 5i labels external MnCl₂ at 5 mM while source-data sheet I labels
  the exposed group 10 mM.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-ubiquinol-yeast-coq4-native-and-geranyl
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
