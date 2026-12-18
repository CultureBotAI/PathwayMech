# Scientific successor review of Ubiquinol-6 biosynthesis from 4-hydroxybenzoate

- Review: 20261218T135732Z-yeast-coq8-and-c1-transfers
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-18T13:57:24.779601Z
- Finished UTC: 2026-12-18T13:57:32.423908Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Yeast Coq8 supports production of Q6 from 4-hydroxybenzoate and the association of Coq3 with the high-mass complex. The three diagram transfers around C1 remain predictions. The native order of ring reactions and the donor remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7aa2793b170b36c16efd2c32bdf30417f7826e3f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP287 | data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml | maintained | Ubiquinol-6 biosynthesis from 4-hydroxybenzoate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-coq8-release-1218/kgx | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | WikiPathways:WP287 | 8448 passed, 3 skipped, 22 warnings in 5458.06s (1:30:58) |
| git diff --check | passed | True | WikiPathways:WP287 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: WikiPathways:WP287.

Yeast Coq8 supports production of Q6 from 4-hydroxybenzoate and the association of Coq3 with the high-mass complex. The three diagram transfers around C1 remain predictions. The native order of ring reactions and the donor remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: WikiPathways:WP287.

Tracer and deletion studies connect Coq8 to processing beyond hexaprenylhydroxybenzoate. The oxidized Q6 endpoint is distinct from the final reduced compound in the diagram. Every pair of successive diagram reactions now has a material link with an explicit evidence status. The diagram and Rhea establish identities and balanced coefficients. The two hydroxylation equations differ in proton count and carrier. The yeast tracer, bacterial expression studies and ancestral enzyme reconstruction have different scopes.

### Explicit predecessor finding reassessment

completeness: concern. Targets: WikiPathways:WP287.

Retain the C1 finding. Neither free phenol formation from the isolated yeast acid nor passage from that phenol to the hexaprenyl diol follows from the tracer endpoint.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP287.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### c1-mechanism: The route between the methoxylated acid and the hexaprenyl diol remains unresolved in yeast

major / open / confirmed; issue key: ubiquinol-20261213-c1-mechanism.

A labeled pool in NCYC 74 mitochondria yielded a methoxyphenol fraction. The immediate precursor, onward flux and share of native Q6 formation remain unknown. The yeast study traced the ring of 4-hydroxybenzoate into Q6. When the authors inhibited Coq8, labeled PPHB6 accumulated and production of labeled Q6 fell. This tracer result does not distinguish a free phenol intermediate from oxidative decarboxylation. The competing studies differ in hosts, chain lengths and ring substitutions. The native catalyst sequence and physiological donor remain open.

Disposition: Retain the three proposed transfers as predictions. The labeled endpoints, formal balances and comparison systems do not establish the two intervening reactions in intact yeast.

## Recommended Actions And Acceptance Checks

### resolve-native-c1

Look for source-resolved yeast evidence of the immediate C1 substrate, product, enzyme and electron donor. Retain the separate-step transfers as predictions until the native sequence is distinguished from a coupled conversion.

- Retain original source and distinguish yeast protein assays from ancestral or heterologous inferences.
- Document exact substrate, product, electron donor and construct; do not infer step order from pathway layout.
- Apply supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 70 top-level edges and 45 references. The Q6 endpoint is supported by yeast tracer experiments. The three transfers between O-methylation and C-methylation are predictions based on the diagram. |
| predecessor | reviews/structured/20261216T011652Z-yeast-ncyc74-mitochondrial-methoxyphenol/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the C1 finding. Neither free phenol formation from the isolated yeast acid nor passage from that phenol to the hexaprenyl diol follows from the tracer endpoint. |
| projection | Final generated record page and KGX export for WikiPathways:WP287; .temp/causal-graphs-2026-12-10/yeast-coq8-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-coq8-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-coq8-q6-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Tracer and deletion studies connect Coq8 to processing beyond hexaprenylhydroxybenzoate. The oxidized Q6 endpoint is distinct from the final reduced compound in the diagram. Every pair of successive diagram reactions now has a material link with an explicit evidence status. |
| methoxy-mitochondrial-conversion | PMID:7028108; Authors’ abstract, sentences 1–4. Compound isolated from S. cerevisiae mutant 26H; the separate mitochondrial conversion experiment reports yeast and rat preparations. | supports | The authors isolated carboxylated methoxyhexaprenylbenzoic acid from 26H and reported its conversion to ubiquinone-6 in a separate yeast mitochondrial preparation. |
| d273-dihydroxy-product | PMID:6296069; Sippel et al., p. 1057, Yeast Strains and Media, and p. 1058, Results, right column. D273-10B cells received uniformly radiolabeled 4-hydroxybenzoate. The purified metabolite had UV maxima at 217 and 253 nm and a molecular ion at m/z 562. | supports | The purified D273-10B compound derived from labeled 4-hydroxybenzoate had UV maxima at 217 and 253 nm and a molecular ion at m/z 562. The m/z 518 signal was a fragment of that compound. |
| ncyc74-mitochondrial-phenol | PMID:620805; Methods §§2.2–2.4, pp. 249–250. Table 1 and Results §3.3, p. 251. Figure 1, p. 252. | supports | A labeled lipid matched 6-methoxy-2-hexaprenylphenol by repeated TLC. The HHB-preloading experiment demonstrated its appearance along with labeled quinones. |
| ncyc74-strain-authority | https://www.ncyc.co.uk/catalogue/saccharomyces-cerevisiae-74; NCYC 74 heading, species, equivalent strain designations and Details. | supports | The named NCYC 74 deposit is S. cerevisiae with equivalent deposits ATCC 9080 and CBS 2354. |
| wp287-ring-series | WikiPathways:WP287; Interactions id646fb25b, id55520bdd, id74367dd4 and id1105b8d9. Shared graph nodes ca84f, aff04 and f8109. | supports | The arrows share the methoxy acid, phenol and diol in that order. This establishes diagram continuity. All three transfers remain predictions in yeast. |
| methoxy-acid-product | RHEA:14121; Rhea 142, directional 14122, products of 14121_R. | supports | The O-methylation produces CHEBI:57916. The physiological fate of that compound is a separate question. |
| c1-formal-loss | RHEA:44769; Rhea 142, directional 44769, 44768_L and 44768_R. | supports | The formal loss of carbon dioxide consumes one proton and yields CHEBI:1109. The Rhea equation does not establish the yeast enzyme. |
| c1-nucleotide-model | RHEA:44773; Rhea 142, directional 44773, 44772_L and 44772_R. | supports | The diagram uses the equation with NADPH, oxygen and one proton. The ring product is CHEBI:61472. |
| c1-ferredoxin-model | RHEA:81280; Rhea 142, directional 81280, 81279_L and 81279_R. | supports | Two reduced ferredoxins and two protons enter this alternative equation. Both formal hydroxylations connect the same phenol and diol. |
| diol-acceptor | RHEA:44752; Rhea 142, directional 44753, 44752_L and 44752_R. | supports | The C-methylation uses CHEBI:61472 with S-adenosyl-L-methionine and forms CHEBI:61473. |
| yeast-coq4-in-hosts | PMID:38295803; Figs. 3A–F and 4B–E, plasmid construction, Discussion and limitations. | supports | Yeast COQ4 partly restored Q8 in two bacterial backgrounds. In another host, the synthetic yeast sequence supported longer-chain quinones without the ring methoxy group. The authors report unsuccessful purified protein assays. |
| ancestral-c1-comparison | PMID:38425362; Figs. 1b, 3b–d and 4a–d. Follow 3, 4a and 4b. | supports | The reconstitution supports separate phenol and diol formation with reconstructed tetrapod enzymes and a monoprenyl substrate. Yeast hexaprenyl flux cannot be read from this comparison. |
| coq6-mbp-flavin | PMID:26808124; Fig. 1A–B and Results on purification, flavin spectroscopy and the soluble analog tests. | supports | FAD was present in the tetrameric MBP fusion. The reduced pyridine nucleotides failed to reduce that flavin. The assays leave the C1 catalyst and carrier open. |
| coq8-reference | UniProtKB:P27697; UniProtKB 2026_04, results[0], genes, organism, sequence, SGD cross-reference, comments[3]. | supports | The reviewed reference protein from S288C is Coq8, also called Abc1. The matrix-side annotation allows a peripheral association. It cannot determine the distribution of every tagged form. |
| coq8-organization | PMID:18801050; Table 1, Figs. 1, 3c and 4, pp. 1267–1273. | supports | In two yeast mutant backgrounds Coq3-cMyc shifted to lower apparent mass. Supplemental Q6 restored respiration without restoring high-mass Coq3. Coq9 remained detectable at high mass in BS12-1B. The tagged location and phosphatase experiments have distinct readouts. |
| coq8-complex-rescue | PMID:27499294; PMC5012427, Results and legends for Figs. 3K and 4A–B, D–E. | supports | The wild-type yeast protein rescued complex Q abundance where K134H failed. The truncated enzyme gave no detectable phosphorylation of COQ mixtures in trans. The binding study used bacterial lipids carrying eight prenyl units. |
| coq8-ring-tracer | PMID:29198567; PMC5819996, strain description, Results and Fig. 6A–G legend, yeast lipid LC-MS methods. | supports | BY4742 cells expressing Coq8 V202C,M303C showed a decrease in newly synthesized Q6 and a rise in labeled PPHB6 upon inhibition. The figure legend assigns lipid measurements to F and G despite a panel D reference in Methods. |
| coq8-abc1-mutants | PMID:11279158; Table I, Figs. 1, 2, 6 and 7 and accompanying Results, pp. 18162–18166. | supports | Both CH130-A1 and FYΔABC1 showed a labeled peak in the HHB region and lacked the Q6 peak. Genetic complementation used CH130-E1. Abc1-HA cofractionated with mitochondria in W303ΔABC1, but insolubility limited interpretation within the organelle. |

## Limits And Additional Notes

- The NCYC 74 phenol assignment rests on radio-TLC and rechromatography. Fig. 1 follows label from preaccumulated HHB. It does not follow isolated phenol into Q6, quantify flux in intact cells or identify the immediate C1 enzyme or donor.
- The methoxy experiment is available here through the authors’ original abstract. It identifies the source of the precursor and states the oxidized endpoint, but leaves the strain used to prepare those mitochondria unspecified. The D273-10B product was identified in a separate experiment. The reported m/z 518 fragment cannot establish an intermediate isolated from cells.
- The preprint is version 1. Its yeast assay used the geranyl C10 analog in bacterial crude extract. The plant isotope, metal, mutagenesis and purified-protein data are distinct. The 2026 ancestral H142A/H146A comparison and the 2024 human D164A complementation concern other proteins.
- The original Marbois Fig. 3 image and legend establish the relative HPLC peaks. The authors assigned the fraction-15 material by comparison with prior work. The 2001 COQ4 complementation result comes from the abstract of Belogrudov et al. (PMID:11469793). The separate COQ8 evidence comes from the archived full text and figures of Do et al. (PMID:11279158). Xie Fig. 7 and the 2026 supplementary figures were read as original PDF pages. The geranyl product call comes from the v1 main Results and Fig. 5G legend.
- The displayed yeast protein sequence matches O13525. The individual expression clone was not independently sequenced here.
- The isotope experiment measured intact oxidized Q6. Its mass shift counts oxygen atoms and supplies no individual site occupancy or reductant measurement. The HPLC mutant lipid differs from the methoxyphenol of the issued diagram. Its accumulation establishes a possible order in the tested mutant backgrounds.
- The Coq2 experiments retain other mitochondrial enzymes and do not count bound Mg. For yeast Coq3 the magnesium requirement remains a rule-based prediction. The yeast Coq7 measurements give total Mn/Fe ratios and an analog-dependent NADH oxidation rate; absolute Fe occupancy, valence and native hexaprenyl-product rates were not measured. Figure 5i labels external MnCl₂ at 5 mM while source-data sheet I labels the exposed group 10 mM.
- For Stefely and Reidenbach the evidence comes from NCBI archival article text and legends. The XML versions exclude figure images. The Reidenbach strain list identifies BY4742 for the analog-sensitive experiments and W303 for separate rescue assays.
- Do et al. use D273-10B in panel A and D273-10B/A1 in Table I and the Fig. 1 legend. The HHB call rests on coelution. The carboxyl-specific tracer result was reported without data.
- The Coq3 native gel comparisons span different yeast backgrounds. The proteins carry tags, which also affected Coq8 fractionation. Neither complex recovery nor a phosphatase-sensitive spot identifies a direct kinase substrate.
- The curator performed this self-review without independent or human sign-off.
- Coq8 affects Q6 synthesis and the organization of Coq3. The studies leave the order of native C1 chemistry and its electron donor open.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T135732Z-yeast-coq8-and-c1-transfers
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Ubiquinol-6 biosynthesis from 4-hydroxybenzoate
started_at: '2026-12-18T13:57:24.779601Z'
finished_at: '2026-12-18T13:57:32.423908Z'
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
summary: Yeast Coq8 supports production of Q6 from 4-hydroxybenzoate and the association
  of Coq3 with the high-mass complex. The three diagram transfers around C1 remain
  predictions. The native order of ring reactions and the donor remain open.
source:
  git_revision: 7aa2793b170b36c16efd2c32bdf30417f7826e3f
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: fb51698e4297d9e3d4fdc6896773257e1efac637e0bb7435bed5bbef111a939e
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e30c73a3b7063981134e72a11b67ad852161afb0ab330ccbd9dfedd37416656b
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: f3493748902dc640dec64bc26bce4a23c00d01a6c48f02276c9f7b54d8564f6f
    role: context
  - path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
    sha256: 5e8d1ed2801769ec30e408818985e32f515fa9e37fce584ad1f10c0eec1b2eba
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-coq8-q6-application.json
    sha256: 5ab7aa9c6b9b717b327b27f1f79824dbe7ae3ce9f96c9e3b663690b60629eda7
    role: context
  - path: reviews/structured/20261216T011652Z-yeast-ncyc74-mitochondrial-methoxyphenol/review.yaml
    sha256: ad026d6ce1511389056baa8d793e6b975acdd53caeeec1cd25765bf16e8d83c0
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
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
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
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-coq8-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-coq8-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP287
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 5458.06s (1:30:58)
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
  accessed_at: '2026-12-18T13:57:32.423908Z'
  support: supports
  snapshot_sha256: 5e8d1ed2801769ec30e408818985e32f515fa9e37fce584ad1f10c0eec1b2eba
  summary: The record has 70 top-level edges and 45 references. The Q6 endpoint is
    supported by yeast tracer experiments. The three transfers between O-methylation
    and C-methylation are predictions based on the diagram.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261216T011652Z-yeast-ncyc74-mitochondrial-methoxyphenol/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-18T13:57:32.423908Z'
  support: context_only
  snapshot_sha256: ad026d6ce1511389056baa8d793e6b975acdd53caeeec1cd25765bf16e8d83c0
  summary: Retain the C1 finding. Neither free phenol formation from the isolated
    yeast acid nor passage from that phenol to the hexaprenyl diol follows from the
    tracer endpoint.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for WikiPathways:WP287
  locator: .temp/causal-graphs-2026-12-10/yeast-coq8-release-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-coq8-release-1218/final-output-checks.json
  accessed_at: '2026-12-18T13:57:32.423908Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-coq8-q6-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-18T13:57:32.423908Z'
  support: supports
  snapshot_sha256: 5ab7aa9c6b9b717b327b27f1f79824dbe7ae3ce9f96c9e3b663690b60629eda7
  summary: Tracer and deletion studies connect Coq8 to processing beyond hexaprenylhydroxybenzoate.
    The oxidized Q6 endpoint is distinct from the final reduced compound in the diagram.
    Every pair of successive diagram reactions now has a material link with an explicit
    evidence status.
- evidence_id: methoxy-mitochondrial-conversion
  kind: primary_source
  reference: PMID:7028108
  locator: Authors’ abstract, sentences 1–4. Compound isolated from S. cerevisiae
    mutant 26H; the separate mitochondrial conversion experiment reports yeast and
    rat preparations.
  snapshot_sha256: aeb6c8b07a56228a7e2c31dd9f4559b33f4ef206da023f1a3f03377d578a17f3
  support: supports
  summary: The authors isolated carboxylated methoxyhexaprenylbenzoic acid from 26H
    and reported its conversion to ubiquinone-6 in a separate yeast mitochondrial
    preparation.
  accessed_at: '2026-12-16T01:16:52.572787Z'
- evidence_id: d273-dihydroxy-product
  kind: primary_source
  reference: PMID:6296069
  locator: Sippel et al., p. 1057, Yeast Strains and Media, and p. 1058, Results,
    right column. D273-10B cells received uniformly radiolabeled 4-hydroxybenzoate.
    The purified metabolite had UV maxima at 217 and 253 nm and a molecular ion at
    m/z 562.
  snapshot_sha256: b80543ef9a2c4bf58eadadd47f31baae0105bd3c8fbef78ea7b88fc883c38b1e
  support: supports
  summary: The purified D273-10B compound derived from labeled 4-hydroxybenzoate had
    UV maxima at 217 and 253 nm and a molecular ion at m/z 562. The m/z 518 signal
    was a fragment of that compound.
  accessed_at: '2026-12-16T01:16:52.572787Z'
- evidence_id: ncyc74-mitochondrial-phenol
  kind: primary_source
  reference: PMID:620805
  locator: Methods §§2.2–2.4, pp. 249–250. Table 1 and Results §3.3, p. 251. Figure
    1, p. 252.
  snapshot_sha256: f3569fdecf25e3f6c9a08f416055dbc251b1c42ee2b896b7fda8ed146cc10a4d
  support: supports
  summary: A labeled lipid matched 6-methoxy-2-hexaprenylphenol by repeated TLC. The
    HHB-preloading experiment demonstrated its appearance along with labeled quinones.
  accessed_at: '2026-12-16T01:16:52.572787Z'
- evidence_id: ncyc74-strain-authority
  kind: database
  reference: https://www.ncyc.co.uk/catalogue/saccharomyces-cerevisiae-74
  locator: NCYC 74 heading, species, equivalent strain designations and Details.
  snapshot_sha256: 2857d50ecc0a025ceb5c57e782a70ab1c9a966746a19810a50f32d8bff0d8428
  support: supports
  summary: The named NCYC 74 deposit is S. cerevisiae with equivalent deposits ATCC
    9080 and CBS 2354.
  accessed_at: '2026-12-16T01:16:52.572787Z'
- evidence_id: wp287-ring-series
  kind: database
  reference: WikiPathways:WP287
  locator: Interactions id646fb25b, id55520bdd, id74367dd4 and id1105b8d9. Shared
    graph nodes ca84f, aff04 and f8109.
  snapshot_sha256: 2fc6aa9557d828f6748300397208f8d3ce4a873d72f2f4937f162152a63230f1
  support: supports
  summary: The arrows share the methoxy acid, phenol and diol in that order. This
    establishes diagram continuity. All three transfers remain predictions in yeast.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: methoxy-acid-product
  kind: database
  reference: RHEA:14121
  locator: Rhea 142, directional 14122, products of 14121_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The O-methylation produces CHEBI:57916. The physiological fate of that
    compound is a separate question.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: c1-formal-loss
  kind: database
  reference: RHEA:44769
  locator: Rhea 142, directional 44769, 44768_L and 44768_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The formal loss of carbon dioxide consumes one proton and yields CHEBI:1109.
    The Rhea equation does not establish the yeast enzyme.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: c1-nucleotide-model
  kind: database
  reference: RHEA:44773
  locator: Rhea 142, directional 44773, 44772_L and 44772_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The diagram uses the equation with NADPH, oxygen and one proton. The ring
    product is CHEBI:61472.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: c1-ferredoxin-model
  kind: database
  reference: RHEA:81280
  locator: Rhea 142, directional 81280, 81279_L and 81279_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Two reduced ferredoxins and two protons enter this alternative equation.
    Both formal hydroxylations connect the same phenol and diol.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: diol-acceptor
  kind: database
  reference: RHEA:44752
  locator: Rhea 142, directional 44753, 44752_L and 44752_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The C-methylation uses CHEBI:61472 with S-adenosyl-L-methionine and forms
    CHEBI:61473.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: yeast-coq4-in-hosts
  kind: primary_source
  reference: PMID:38295803
  locator: Figs. 3A–F and 4B–E, plasmid construction, Discussion and limitations.
  snapshot_sha256: fb98a3f28ff2106d97a593225199ff5fdf50332e77fe90e21cea98644a98d4fa
  support: supports
  summary: Yeast COQ4 partly restored Q8 in two bacterial backgrounds. In another
    host, the synthetic yeast sequence supported longer-chain quinones without the
    ring methoxy group. The authors report unsuccessful purified protein assays.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: ancestral-c1-comparison
  kind: primary_source
  reference: PMID:38425362
  locator: Figs. 1b, 3b–d and 4a–d. Follow 3, 4a and 4b.
  snapshot_sha256: 9023aa31b1a902c4f382f625f94b4b45cc5d67077b705a24d0b1fb0c9bf6f6a2
  support: supports
  summary: The reconstitution supports separate phenol and diol formation with reconstructed
    tetrapod enzymes and a monoprenyl substrate. Yeast hexaprenyl flux cannot be read
    from this comparison.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: coq6-mbp-flavin
  kind: primary_source
  reference: PMID:26808124
  locator: Fig. 1A–B and Results on purification, flavin spectroscopy and the soluble
    analog tests.
  snapshot_sha256: f533f50fb233a47a6103ce2045061bdde74717d826f6c051e516dc2bad75ad56
  support: supports
  summary: FAD was present in the tetrameric MBP fusion. The reduced pyridine nucleotides
    failed to reduce that flavin. The assays leave the C1 catalyst and carrier open.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: coq8-reference
  kind: database
  reference: UniProtKB:P27697
  locator: UniProtKB 2026_04, results[0], genes, organism, sequence, SGD cross-reference,
    comments[3].
  snapshot_sha256: 6db1f42338737c45a1565a0646c0fcbee119b7e663244be61048ae4ec7aaf2fa
  support: supports
  summary: The reviewed reference protein from S288C is Coq8, also called Abc1. The
    matrix-side annotation allows a peripheral association. It cannot determine the
    distribution of every tagged form.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: coq8-organization
  kind: primary_source
  reference: PMID:18801050
  locator: Table 1, Figs. 1, 3c and 4, pp. 1267–1273.
  snapshot_sha256: 8ca5740a8c34395ff6b42fa79491ed58a4c515ad84573247dd1b7785a5d99962
  support: supports
  summary: In two yeast mutant backgrounds Coq3-cMyc shifted to lower apparent mass.
    Supplemental Q6 restored respiration without restoring high-mass Coq3. Coq9 remained
    detectable at high mass in BS12-1B. The tagged location and phosphatase experiments
    have distinct readouts.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: coq8-complex-rescue
  kind: primary_source
  reference: PMID:27499294
  locator: PMC5012427, Results and legends for Figs. 3K and 4A–B, D–E.
  snapshot_sha256: e424a1983c9fbc767502cccf2825ffcfbb93720f7b51eb46cb572f18f0704360
  support: supports
  summary: The wild-type yeast protein rescued complex Q abundance where K134H failed.
    The truncated enzyme gave no detectable phosphorylation of COQ mixtures in trans.
    The binding study used bacterial lipids carrying eight prenyl units.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: coq8-ring-tracer
  kind: primary_source
  reference: PMID:29198567
  locator: PMC5819996, strain description, Results and Fig. 6A–G legend, yeast lipid
    LC-MS methods.
  snapshot_sha256: 51119ec022c75286891552c45f988b47e50a06feb0bacd20ca81c237801671d8
  support: supports
  summary: BY4742 cells expressing Coq8 V202C,M303C showed a decrease in newly synthesized
    Q6 and a rise in labeled PPHB6 upon inhibition. The figure legend assigns lipid
    measurements to F and G despite a panel D reference in Methods.
  accessed_at: '2026-12-18T13:57:32.423908Z'
- evidence_id: coq8-abc1-mutants
  kind: primary_source
  reference: PMID:11279158
  locator: Table I, Figs. 1, 2, 6 and 7 and accompanying Results, pp. 18162–18166.
  snapshot_sha256: f5b2aa9f8d55031d5cf52c616e49544a256a76c48aa2b7a0b4af1def2bf16140
  support: supports
  summary: Both CH130-A1 and FYΔABC1 showed a labeled peak in the HHB region and lacked
    the Q6 peak. Genetic complementation used CH130-E1. Abc1-HA cofractionated with
    mitochondria in W303ΔABC1, but insolubility limited interpretation within the
    organelle.
  accessed_at: '2026-12-18T13:57:32.423908Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Yeast Coq8 supports production of Q6 from 4-hydroxybenzoate and the association
    of Coq3 with the high-mass complex. The three diagram transfers around C1 remain
    predictions. The native order of ring reactions and the donor remain open.
  target_ids:
  - WikiPathways:WP287
  evidence_ids:
  - native
  - wp287-ring-series
  - methoxy-acid-product
  - c1-formal-loss
  - c1-nucleotide-model
  - c1-ferredoxin-model
  - diol-acceptor
  - yeast-coq4-in-hosts
  - ancestral-c1-comparison
  - coq6-mbp-flavin
  - coq8-reference
  - coq8-organization
  - coq8-complex-rescue
  - coq8-ring-tracer
  - coq8-abc1-mutants
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Tracer and deletion studies connect Coq8 to processing beyond hexaprenylhydroxybenzoate.
    The oxidized Q6 endpoint is distinct from the final reduced compound in the diagram.
    Every pair of successive diagram reactions now has a material link with an explicit
    evidence status. The diagram and Rhea establish identities and balanced coefficients.
    The two hydroxylation equations differ in proton count and carrier. The yeast
    tracer, bacterial expression studies and ancestral enzyme reconstruction have
    different scopes.
  target_ids:
  - WikiPathways:WP287
  evidence_ids:
  - native
  - wp287-ring-series
  - methoxy-acid-product
  - c1-formal-loss
  - c1-nucleotide-model
  - c1-ferredoxin-model
  - diol-acceptor
  - yeast-coq4-in-hosts
  - ancestral-c1-comparison
  - coq6-mbp-flavin
  - coq8-reference
  - coq8-organization
  - coq8-complex-rescue
  - coq8-ring-tracer
  - coq8-abc1-mutants
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain the C1 finding. Neither free phenol formation from the isolated
    yeast acid nor passage from that phenol to the hexaprenyl diol follows from the
    tracer endpoint.
  target_ids:
  - WikiPathways:WP287
  evidence_ids:
  - native
  - wp287-ring-series
  - methoxy-acid-product
  - c1-formal-loss
  - c1-nucleotide-model
  - c1-ferredoxin-model
  - diol-acceptor
  - yeast-coq4-in-hosts
  - ancestral-c1-comparison
  - coq6-mbp-flavin
  - coq8-reference
  - coq8-organization
  - coq8-complex-rescue
  - coq8-ring-tracer
  - coq8-abc1-mutants
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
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
  title: The route between the methoxylated acid and the hexaprenyl diol remains unresolved
    in yeast
  description: A labeled pool in NCYC 74 mitochondria yielded a methoxyphenol fraction.
    The immediate precursor, onward flux and share of native Q6 formation remain unknown.
    The yeast study traced the ring of 4-hydroxybenzoate into Q6. When the authors
    inhibited Coq8, labeled PPHB6 accumulated and production of labeled Q6 fell. This
    tracer result does not distinguish a free phenol intermediate from oxidative decarboxylation.
    The competing studies differ in hosts, chain lengths and ring substitutions. The
    native catalyst sequence and physiological donor remain open.
  target_ids:
  - WikiPathways:WP287
  field_paths:
  - mechanistic_edges
  - description
  - references
  evidence_ids:
  - native
  - methoxy-mitochondrial-conversion
  - d273-dihydroxy-product
  - ncyc74-mitochondrial-phenol
  - ncyc74-strain-authority
  - predecessor
  - source-bindings
  - wp287-ring-series
  - methoxy-acid-product
  - c1-formal-loss
  - c1-nucleotide-model
  - c1-ferredoxin-model
  - diol-acceptor
  - yeast-coq4-in-hosts
  - ancestral-c1-comparison
  - coq6-mbp-flavin
  - coq8-reference
  - coq8-organization
  - coq8-complex-rescue
  - coq8-ring-tracer
  - coq8-abc1-mutants
  normalization_reason: The phenol’s chromatographic detection in yeast resolves its
    occurrence in an organelle preparation. The pathway-specific elementary reaction
    assignments remain open.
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-q6-oxygen-c1-and-metals
    finding_id: c1-mechanism
  - repository: CultureBotAI/PathwayMech
    review_id: 20261216T011652Z-yeast-ncyc74-mitochondrial-methoxyphenol
    finding_id: c1-mechanism
  disposition_reason: Retain the three proposed transfers as predictions. The labeled
    endpoints, formal balances and comparison systems do not establish the two intervening
    reactions in intact yeast.
actions:
- action_id: resolve-native-c1
  description: Look for source-resolved yeast evidence of the immediate C1 substrate,
    product, enzyme and electron donor. Retain the separate-step transfers as predictions
    until the native sequence is distinguished from a coupled conversion.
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
- The NCYC 74 phenol assignment rests on radio-TLC and rechromatography. Fig. 1 follows
  label from preaccumulated HHB. It does not follow isolated phenol into Q6, quantify
  flux in intact cells or identify the immediate C1 enzyme or donor.
- The methoxy experiment is available here through the authors’ original abstract.
  It identifies the source of the precursor and states the oxidized endpoint, but
  leaves the strain used to prepare those mitochondria unspecified. The D273-10B product
  was identified in a separate experiment. The reported m/z 518 fragment cannot establish
  an intermediate isolated from cells.
- The preprint is version 1. Its yeast assay used the geranyl C10 analog in bacterial
  crude extract. The plant isotope, metal, mutagenesis and purified-protein data are
  distinct. The 2026 ancestral H142A/H146A comparison and the 2024 human D164A complementation
  concern other proteins.
- The original Marbois Fig. 3 image and legend establish the relative HPLC peaks.
  The authors assigned the fraction-15 material by comparison with prior work. The
  2001 COQ4 complementation result comes from the abstract of Belogrudov et al. (PMID:11469793).
  The separate COQ8 evidence comes from the archived full text and figures of Do et
  al. (PMID:11279158). Xie Fig. 7 and the 2026 supplementary figures were read as
  original PDF pages. The geranyl product call comes from the v1 main Results and
  Fig. 5G legend.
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
- For Stefely and Reidenbach the evidence comes from NCBI archival article text and
  legends. The XML versions exclude figure images. The Reidenbach strain list identifies
  BY4742 for the analog-sensitive experiments and W303 for separate rescue assays.
- Do et al. use D273-10B in panel A and D273-10B/A1 in Table I and the Fig. 1 legend.
  The HHB call rests on coelution. The carboxyl-specific tracer result was reported
  without data.
- The Coq3 native gel comparisons span different yeast backgrounds. The proteins carry
  tags, which also affected Coq8 fractionation. Neither complex recovery nor a phosphatase-sensitive
  spot identifies a direct kinase substrate.
- The curator performed this self-review without independent or human sign-off.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261216T011652Z-yeast-ncyc74-mitochondrial-methoxyphenol
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- Coq8 affects Q6 synthesis and the organization of Coq3. The studies leave the order
  of native C1 chemistry and its electron donor open.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
