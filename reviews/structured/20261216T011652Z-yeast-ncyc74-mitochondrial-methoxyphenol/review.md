# Scientific successor review of Ubiquinol-6 biosynthesis from 4-hydroxybenzoate

- Review: 20261216T011652Z-yeast-ncyc74-mitochondrial-methoxyphenol
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-16T01:16:50.657178Z
- Finished UTC: 2026-12-16T01:16:52.572787Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

An isolated NCYC 74 mitochondrial preparation produced a radiolabeled lipid with the chromatographic mobility of the free methoxyhexaprenylphenol in WP287. The result establishes formation of the assigned phenol from the HHB precursor pool. It leaves the immediate reaction from the methoxylated acid and onward phenol turnover unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 830d7846d9fdcc6c67d626e0184dd434e8edb105.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP287 | data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml | maintained | Ubiquinol-6 biosynthesis from 4-hydroxybenzoate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/postcoverage-q6-casey-1215/kgx | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | WikiPathways:WP287 | 8422 passed, 3 skipped, 22 warnings in 6762.23s (1:52:42) |
| git diff --check | passed | True | WikiPathways:WP287 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: WikiPathways:WP287.

An isolated NCYC 74 mitochondrial preparation produced a radiolabeled lipid with the chromatographic mobility of the free methoxyhexaprenylphenol in WP287. The result establishes formation of the assigned phenol from the HHB precursor pool. It leaves the immediate reaction from the methoxylated acid and onward phenol turnover unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: WikiPathways:WP287.

Goewert et al. isolated 3-methoxy-4-hydroxy-5-hexaprenylbenzoic acid from mutant 26H. Their abstract separately reports conversion to Q6 by isolated yeast mitochondria without identifying the strain of that preparation. Sippel et al. recovered 3,4-dihydroxy-5-hexaprenylbenzoic acid from D273-10B grown with labeled 4-hydroxybenzoate. They reported a molecular ion at m/z 562 and a mass-spectral fragment at m/z 518. In a third preparation Casey and Threlfall assigned a radiolabeled phenol by silica and reversed-phase TLC of NCYC 74 mitochondrial lipids. Table 1 shows the controls and Fig. 1 traces the HHB pool. The original five-page FEBS paper names the experimental deposit and reports chromatographic matching. The issuing NCYC catalogue reconciles its older taxon name. The 26H precursor isolation and previously reported mitochondrial 3-MHHB-to-Q6 endpoint retain their distinct source scopes.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: WikiPathways:WP287.

WT W303 isotope labeling, the coq6/coq4 mutant results, the earlier aggregate yeast mitochondrial conversion, and the NCYC 74 experiment constrain different parts of the C1 route. In NCYC 74, preaccumulated labeled 3-hexaprenyl-4-hydroxybenzoate gave a free methoxyphenol fraction. Direct conversion of 3-methoxy-4-hydroxy-5-hexaprenylbenzoate to this phenol, its onward use and its share of physiological Q6 flux remain open.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP287.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### c1-mechanism: Methoxyphenol forms from an HHB pool in yeast mitochondria while its immediate precursor and onward flux remain unresolved

major / open / confirmed; issue key: ubiquinol-20261213-c1-mechanism.

WT W303 isotope labeling, the coq6/coq4 mutant results, the earlier aggregate yeast mitochondrial conversion, and the NCYC 74 experiment constrain different parts of the C1 route. In NCYC 74, preaccumulated labeled 3-hexaprenyl-4-hydroxybenzoate gave a free methoxyphenol fraction. Direct conversion of 3-methoxy-4-hydroxy-5-hexaprenylbenzoate to this phenol, its onward use and its share of physiological Q6 flux remain open. The native physiological donor, Coq4 reaction with a methoxylated hexaprenyl substrate, and relative contribution of a single oxidative decarboxylation remain unmeasured.

## Recommended Actions And Acceptance Checks

### resolve-native-c1

Test the immediate precursor of the NCYC 74 phenol and its onward conversion to Q6 with substrate-resolved tracing. Identify the responsible yeast C1 enzyme and donor and determine whether the two modeled elementary reactions carry physiological flux.

- Retain original source and distinguish yeast protein assays from ancestral or heterologous inferences.
- Document exact substrate, product, electron donor and construct; do not infer step order from pathway layout.
- Apply supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 63 top-level edges, 0 detailed contexts, and 37 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T214147Z-yeast-q6-oxygen-c1-and-metals/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | WT W303 isotope labeling, the coq6/coq4 mutant results, the earlier aggregate yeast mitochondrial conversion, and the NCYC 74 experiment constrain different parts of the C1 route. In NCYC 74, preaccumulated labeled 3-hexaprenyl-4-hydroxybenzoate gave a free methoxyphenol fraction. Direct conversion of 3-methoxy-4-hydroxy-5-hexaprenylbenzoate to this phenol, its onward use and its share of physiological Q6 flux remain open. |
| projection | Final generated record page and KGX export for WikiPathways:WP287; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/postcoverage-q6-casey-1215/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/postcoverage-q6-casey-1215/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/postcoverage-q6-casey-application.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Goewert et al. isolated 3-methoxy-4-hydroxy-5-hexaprenylbenzoic acid from mutant 26H. Their abstract separately reports conversion to Q6 by isolated yeast mitochondria without identifying the strain of that preparation. Sippel et al. recovered 3,4-dihydroxy-5-hexaprenylbenzoic acid from D273-10B grown with labeled 4-hydroxybenzoate. They reported a molecular ion at m/z 562 and a mass-spectral fragment at m/z 518. In a third preparation Casey and Threlfall assigned a radiolabeled phenol by silica and reversed-phase TLC of NCYC 74 mitochondrial lipids. Table 1 shows the controls and Fig. 1 traces the HHB pool. |
| methoxy-mitochondrial-conversion | PMID:7028108; Authors’ abstract, sentences 1–4. Compound isolated from S. cerevisiae mutant 26H; the separate mitochondrial conversion experiment reports yeast and rat preparations. | supports | The authors isolated carboxylated methoxyhexaprenylbenzoic acid from 26H and reported its conversion to ubiquinone-6 in a separate yeast mitochondrial preparation. |
| d273-dihydroxy-product | PMID:6296069; Sippel et al., p. 1057, Yeast Strains and Media, and p. 1058, Results, right column. D273-10B cells received uniformly radiolabeled 4-hydroxybenzoate. The purified metabolite had UV maxima at 217 and 253 nm and a molecular ion at m/z 562. | supports | The purified D273-10B compound derived from labeled 4-hydroxybenzoate had UV maxima at 217 and 253 nm and a molecular ion at m/z 562. The m/z 518 signal was a fragment of that compound. |
| ncyc74-mitochondrial-phenol | PMID:620805; Methods §§2.2–2.4, pp. 249–250. Table 1 and Results §3.3, p. 251. Figure 1, p. 252. | supports | A labeled lipid matched 6-methoxy-2-hexaprenylphenol by repeated TLC. The HHB-preloading experiment demonstrated its appearance along with labeled quinones. |
| ncyc74-strain-authority | https://www.ncyc.co.uk/catalogue/saccharomyces-cerevisiae-74; NCYC 74 heading, species, equivalent strain designations and Details. | supports | The named NCYC 74 deposit is S. cerevisiae with equivalent deposits ATCC 9080 and CBS 2354. |

## Limits And Additional Notes

- The NCYC 74 phenol assignment rests on radio-TLC and rechromatography. Fig. 1 follows label from preaccumulated HHB. It does not follow isolated phenol into Q6, quantify flux in intact cells or identify the immediate C1 enzyme or donor.
- The methoxy experiment is available here through the authors’ original abstract. It identifies the source of the precursor and states the oxidized endpoint, but leaves the strain used to prepare those mitochondria unspecified. The D273-10B product was identified in a separate experiment. The reported m/z 518 fragment cannot establish an intermediate isolated from cells.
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
review_id: 20261216T011652Z-yeast-ncyc74-mitochondrial-methoxyphenol
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Ubiquinol-6 biosynthesis from 4-hydroxybenzoate
started_at: '2026-12-16T01:16:50.657178Z'
finished_at: '2026-12-16T01:16:52.572787Z'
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
summary: An isolated NCYC 74 mitochondrial preparation produced a radiolabeled lipid
  with the chromatographic mobility of the free methoxyhexaprenylphenol in WP287.
  The result establishes formation of the assigned phenol from the HHB precursor pool.
  It leaves the immediate reaction from the methoxylated acid and onward phenol turnover
  unresolved.
source:
  git_revision: 830d7846d9fdcc6c67d626e0184dd434e8edb105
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
    sha256: 03f17011e02178f1d8253fa9c1b220532e1091b0c3240227f51a70b0e1b709d5
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/postcoverage-q6-application.json
    sha256: 64b4cc12c01481e5ef11f9cee9d3c4341c376ee9b67fc183f96ab2482340d219
    role: context
  - path: research/causal_graphs/2026-12-10/postcoverage-q6-casey-application.json
    sha256: a3b5b67a91efdb3e64736f576a3904c8dfe49196bf462fe72abab0f160ed234a
    role: context
  - path: reviews/structured/20261215T214147Z-yeast-q6-oxygen-c1-and-metals/review.yaml
    sha256: 27971a959400cbdcddc27a88886b8455be16480454c8b8264b184a6ee5b96f30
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
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/postcoverage-q6-casey-1215/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/postcoverage-q6-casey-1215/kgx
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
  summary: 8422 passed, 3 skipped, 22 warnings in 6762.23s (1:52:42)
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
  accessed_at: '2026-12-16T01:16:52.572787Z'
  support: supports
  snapshot_sha256: 03f17011e02178f1d8253fa9c1b220532e1091b0c3240227f51a70b0e1b709d5
  summary: The current native record has 63 top-level edges, 0 detailed contexts,
    and 37 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-yeast-q6-oxygen-c1-and-metals/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-16T01:16:52.572787Z'
  support: context_only
  snapshot_sha256: 27971a959400cbdcddc27a88886b8455be16480454c8b8264b184a6ee5b96f30
  summary: WT W303 isotope labeling, the coq6/coq4 mutant results, the earlier aggregate
    yeast mitochondrial conversion, and the NCYC 74 experiment constrain different
    parts of the C1 route. In NCYC 74, preaccumulated labeled 3-hexaprenyl-4-hydroxybenzoate
    gave a free methoxyphenol fraction. Direct conversion of 3-methoxy-4-hydroxy-5-hexaprenylbenzoate
    to this phenol, its onward use and its share of physiological Q6 flux remain open.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for WikiPathways:WP287
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/postcoverage-q6-casey-1215/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/postcoverage-q6-casey-1215/final-output-checks.json
  accessed_at: '2026-12-16T01:16:52.572787Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/postcoverage-q6-casey-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-16T01:16:52.572787Z'
  support: supports
  snapshot_sha256: a3b5b67a91efdb3e64736f576a3904c8dfe49196bf462fe72abab0f160ed234a
  summary: Goewert et al. isolated 3-methoxy-4-hydroxy-5-hexaprenylbenzoic acid from
    mutant 26H. Their abstract separately reports conversion to Q6 by isolated yeast
    mitochondria without identifying the strain of that preparation. Sippel et al.
    recovered 3,4-dihydroxy-5-hexaprenylbenzoic acid from D273-10B grown with labeled
    4-hydroxybenzoate. They reported a molecular ion at m/z 562 and a mass-spectral
    fragment at m/z 518. In a third preparation Casey and Threlfall assigned a radiolabeled
    phenol by silica and reversed-phase TLC of NCYC 74 mitochondrial lipids. Table
    1 shows the controls and Fig. 1 traces the HHB pool.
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
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: An isolated NCYC 74 mitochondrial preparation produced a radiolabeled lipid
    with the chromatographic mobility of the free methoxyhexaprenylphenol in WP287.
    The result establishes formation of the assigned phenol from the HHB precursor
    pool. It leaves the immediate reaction from the methoxylated acid and onward phenol
    turnover unresolved.
  target_ids:
  - WikiPathways:WP287
  evidence_ids:
  - native
  - methoxy-mitochondrial-conversion
  - d273-dihydroxy-product
  - ncyc74-mitochondrial-phenol
  - ncyc74-strain-authority
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Goewert et al. isolated 3-methoxy-4-hydroxy-5-hexaprenylbenzoic acid from
    mutant 26H. Their abstract separately reports conversion to Q6 by isolated yeast
    mitochondria without identifying the strain of that preparation. Sippel et al.
    recovered 3,4-dihydroxy-5-hexaprenylbenzoic acid from D273-10B grown with labeled
    4-hydroxybenzoate. They reported a molecular ion at m/z 562 and a mass-spectral
    fragment at m/z 518. In a third preparation Casey and Threlfall assigned a radiolabeled
    phenol by silica and reversed-phase TLC of NCYC 74 mitochondrial lipids. Table
    1 shows the controls and Fig. 1 traces the HHB pool. The original five-page FEBS
    paper names the experimental deposit and reports chromatographic matching. The
    issuing NCYC catalogue reconciles its older taxon name. The 26H precursor isolation
    and previously reported mitochondrial 3-MHHB-to-Q6 endpoint retain their distinct
    source scopes.
  target_ids:
  - WikiPathways:WP287
  evidence_ids:
  - native
  - methoxy-mitochondrial-conversion
  - d273-dihydroxy-product
  - ncyc74-mitochondrial-phenol
  - ncyc74-strain-authority
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: WT W303 isotope labeling, the coq6/coq4 mutant results, the earlier aggregate
    yeast mitochondrial conversion, and the NCYC 74 experiment constrain different
    parts of the C1 route. In NCYC 74, preaccumulated labeled 3-hexaprenyl-4-hydroxybenzoate
    gave a free methoxyphenol fraction. Direct conversion of 3-methoxy-4-hydroxy-5-hexaprenylbenzoate
    to this phenol, its onward use and its share of physiological Q6 flux remain open.
  target_ids:
  - WikiPathways:WP287
  evidence_ids:
  - native
  - methoxy-mitochondrial-conversion
  - d273-dihydroxy-product
  - ncyc74-mitochondrial-phenol
  - ncyc74-strain-authority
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
  title: Methoxyphenol forms from an HHB pool in yeast mitochondria while its immediate
    precursor and onward flux remain unresolved
  description: WT W303 isotope labeling, the coq6/coq4 mutant results, the earlier
    aggregate yeast mitochondrial conversion, and the NCYC 74 experiment constrain
    different parts of the C1 route. In NCYC 74, preaccumulated labeled 3-hexaprenyl-4-hydroxybenzoate
    gave a free methoxyphenol fraction. Direct conversion of 3-methoxy-4-hydroxy-5-hexaprenylbenzoate
    to this phenol, its onward use and its share of physiological Q6 flux remain open.
    The native physiological donor, Coq4 reaction with a methoxylated hexaprenyl substrate,
    and relative contribution of a single oxidative decarboxylation remain unmeasured.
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
actions:
- action_id: resolve-native-c1
  description: Test the immediate precursor of the NCYC 74 phenol and its onward conversion
    to Q6 with substrate-resolved tracing. Identify the responsible yeast C1 enzyme
    and donor and determine whether the two modeled elementary reactions carry physiological
    flux.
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
  review_id: 20261215T214147Z-yeast-q6-oxygen-c1-and-metals
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
