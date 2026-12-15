# Scientific successor review of Ubiquinol-6 biosynthesis from 4-hydroxybenzoate

- Review: 20261215T143113Z-ubiquinol-yeast-coq4-native-and-geranyl
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The record now includes the native yeast coq4 radiolabel phenotype, its assembly context, and a sequence-verified Coq4 geranyl-analog assay at the C1 boundary.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP287 | data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml | maintained | Ubiquinol-6 biosynthesis from 4-hydroxybenzoate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | WikiPathways:WP287 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | WikiPathways:WP287 | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | WikiPathways:WP287 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: WikiPathways:WP287.

The record now includes the native yeast coq4 radiolabel phenotype, its assembly context, and a sequence-verified Coq4 geranyl-analog assay at the C1 boundary.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: WikiPathways:WP287.

The record places native yeast Coq4 genetic evidence at pathway level and limits the geranyl analog assay to the historical C1 intermediate. The complete displayed yeast protein sequence matches S288c, while the native C30 donor and step order remain unresolved. Primary yeast genetic evidence supports a pathway-level effect. The original 2026 supplement identifies the yeast test construct and comparative conditions, and the direction of the reported change is supported for a C10 analog only.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: WikiPathways:WP287.

Three yeast coq4 alleles incorporate [14C]4-hydroxybenzoate into a polar lipid similar to the coq4-null hexaprenyl intermediate, while Q6 remains undetectable. E226K perturbs high-mass assembly, so a direct C1 defect cannot be isolated from these results. The preprint assay converts geranyl hydroxybenzoate to geranylhydroquinone in bacterial crude extract. It leaves open the native order, direct donor and activity on the methoxylated hexaprenyl substrate.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP287.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### c1-mechanism: Yeast Coq4 is required for Q6 output while its native hexaprenyl C1 reaction remains open

major / open / confirmed; issue key: ubiquinol-20261213-c1-mechanism.

Three yeast coq4 alleles incorporate [14C]4-hydroxybenzoate into a polar lipid similar to the coq4-null hexaprenyl intermediate, while Q6 remains undetectable. E226K perturbs high-mass assembly, so a direct C1 defect cannot be isolated from these results. The preprint assay converts geranyl hydroxybenzoate to geranylhydroquinone in bacterial crude extract. It leaves open the native order, direct donor and activity on the methoxylated hexaprenyl substrate.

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
| native | data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 58 top-level edges, 0 detailed contexts, and 31 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T210706Z-ubiquinol-yeast-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Three yeast coq4 alleles incorporate [14C]4-hydroxybenzoate into a polar lipid similar to the coq4-null hexaprenyl intermediate, while Q6 remains undetectable. E226K perturbs high-mass assembly, so a direct C1 defect cannot be isolated from these results. The preprint assay converts geranyl hydroxybenzoate to geranylhydroquinone in bacterial crude extract. It leaves open the native order, direct donor and activity on the methoxylated hexaprenyl substrate. |
| projection | Final generated record page and KGX export for WikiPathways:WP287; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The record places native yeast Coq4 genetic evidence at pathway level and limits the geranyl analog assay to the historical C1 intermediate. The complete displayed yeast protein sequence matches S288c, while the native C30 donor and step order remain unresolved. |
| yeast-complementation | PMID:11469793; Original published abstract, recovery of Q6 synthesis after single- or multicopy COQ4 complementation in yeast. | supports | Introducing COQ4 restored native Q6 synthesis and respiration. Only the published author abstract was used for this observation. |
| yeast-native-q6 | PMID:19022396; PMC2627766.1 author manuscript, Table 1, Fig. 1 genotype, Fig. 3 and corresponding Results, Figs. 4–6 mitochondrial fractionation. | supports | Point-mutant cell lipids lacked labeled Q6 in the fraction where the standard eluted. Fraction 15 contained a polar product matching prior HHB assignment. Coq3 activity persisted in E226K, with displaced high-mass complexes. |
| yeast-tracer-figure | PMID:19022396; Original NIH Fig. 3, HPLC fractions 14–19, printed curve legend and white W303 bars. | supports | The W303 signal peaks near 950 dpm in fraction 17. All three point-mutant traces have smaller peaks in fraction 15 alongside the deletion. Their fraction-17 bars remain near baseline. The Q6 standard elution is specified in the figure legend. |
| yeast-analog-controls | PMID:22593570; JBC p. 23578, Figure 7A–C and caption, and adjacent Results. | supports | Vanillic acid yielded DMQ6 in the coq3 comparator. HHAB was observed with pABA in coq4 strains. The methoxy-amino analog yielded HMAB in both coq4-1 and wild type, limiting inference of a specific C1 block. |
| sc-geranyl-readout | DOI:10.64898/2026.11.29.768455; Version 1 main JATS Fig. 5G and corresponding Results. | supports | The comparative LC-MS experiment reports geranyl hydroxybenzoate to geranylhydroquinone conversion in a bacterial crude extract expressing the yeast protein. |
| sc-geranyl-prep | DOI:10.64898/2026.11.29.768455; Version 1 DC1 supplementary PDF pp. 16–17, 60, 63, 84: comparative assay methods, Figs. S28 and S31, Table S9. | supports | ScCOQ4 cDNA was cloned in pET28a(+) and expressed in BL21(DE3). The geranyl substrate assay used clarified extract. The published alignment spans the complete yeast protein. The catalytic substitutions in Fig. S31 were tested on plant OpC4L. |
| sc-reference-sequence | UniProtKB:O13525; UniProt O13525 entry 163 sequence 2, compared residue-by-residue with Fig. S31. | supports | All 335 displayed yeast residues match O13525. The expression plasmid’s source strain and nucleotide sequence have not been independently established. |
| ancestral-inactive-comparator | DOI:10.1038/s41467-026-74806-2; Original Results, Inactive COQ proteins preserve metabolon integrity and channeling, Fig. 7A–C and Protein expression methods. | supports | Reconstructed ancestral tetrapod H142A/H146A COQ4 supported metabolon assembly by native PAGE and size-exclusion chromatography. Providing precursor 1 and downstream intermediate 4a separately revealed channeling in the reconstructed short-chain system. |
| human-mutant-comparator | PMID:38295803; Author manuscript, Fig. 2A–B and Supplementary Fig. S2E as cited in Results, zinc binding and yeast complementation. | supports | D164A was introduced into human COQ4. Loss of respiratory complementation in yeast and reduced zinc binding belong to that tested human protein. |

## Limits And Additional Notes

- The review used the applied record. The regenerated pathway page and KGX export were checked, and the required repository checks passed.
- The preprint is version 1. Its yeast assay used the geranyl C10 analog in bacterial crude extract. The plant isotope, metal, mutagenesis and purified-protein data are distinct. The 2026 ancestral H142A/H146A comparison and the 2024 human D164A complementation concern other proteins.
- The original Marbois Fig. 3 image and legend establish the relative HPLC peaks. The authors assigned the fraction-15 material by comparison with prior work. The 2001 complementation result was read in the authors’ published abstract. Xie Fig. 7 and the 2026 supplementary figures were read as original PDF pages. The geranyl product call comes from the v1 main Results and Fig. 5G legend.
- The displayed yeast protein sequence matches O13525. The individual expression clone was not independently sequenced here.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-ubiquinol-yeast-coq4-native-and-geranyl
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Ubiquinol-6 biosynthesis from 4-hydroxybenzoate
started_at: '2026-12-15T14:30:40.269880Z'
finished_at: '2026-12-15T14:31:13.280409Z'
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
summary: The record now includes the native yeast coq4 radiolabel phenotype, its assembly
  context, and a sequence-verified Coq4 geranyl-analog assay at the C1 boundary.
source:
  git_revision: 55efc0b5d23d60b71dfcc3681438f9ff54771012
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 38dc8dd0f81b9809c1825bdf76c95073783616eaaffd4b5466e46342bbf9af97
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e51da6a8a7b52f3eb58b316a5f4ce1e3582dad89180e97674028061bd132f2c0
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a22108341dfec5720b243e7ee1b1750bc8ecbda1f953d9929648eb5cffe0b67c
    role: context
  - path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
    sha256: 945d389738eaa7b986b290a74a8ff1ee0773ec741588a85315799c2b43fe4c55
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261214T210706Z-ubiquinol-yeast-causal-graph/review.yaml
    sha256: b5cd9ac0ef23426a161ff7f38b751b44c75c6511c8753e3f097aaa75c04ad3be
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 6b9efe0e147ba6356fd7a686bbc8f6325902224f15bcf62ee08a974c37a28d07
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 6b405883e9f4acc68a659cc2f880510cf522294f664a2fcfe1d513af97851484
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
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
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
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 945d389738eaa7b986b290a74a8ff1ee0773ec741588a85315799c2b43fe4c55
  summary: The current native record has 58 top-level edges, 0 detailed contexts,
    and 31 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T210706Z-ubiquinol-yeast-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: b5cd9ac0ef23426a161ff7f38b751b44c75c6511c8753e3f097aaa75c04ad3be
  summary: Three yeast coq4 alleles incorporate [14C]4-hydroxybenzoate into a polar
    lipid similar to the coq4-null hexaprenyl intermediate, while Q6 remains undetectable.
    E226K perturbs high-mass assembly, so a direct C1 defect cannot be isolated from
    these results. The preprint assay converts geranyl hydroxybenzoate to geranylhydroquinone
    in bacterial crude extract. It leaves open the native order, direct donor and
    activity on the methoxylated hexaprenyl substrate.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for WikiPathways:WP287
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
  summary: The record places native yeast Coq4 genetic evidence at pathway level and
    limits the geranyl analog assay to the historical C1 intermediate. The complete
    displayed yeast protein sequence matches S288c, while the native C30 donor and
    step order remain unresolved.
- evidence_id: yeast-complementation
  kind: primary_source
  reference: PMID:11469793
  locator: Original published abstract, recovery of Q6 synthesis after single- or
    multicopy COQ4 complementation in yeast.
  summary: Introducing COQ4 restored native Q6 synthesis and respiration. Only the
    published author abstract was used for this observation.
  snapshot_sha256: 090e16c370a0ef9c5f67a3c8fda2ca42d3d8f0616ddec85f5d3568b345ed067a
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: yeast-analog-controls
  kind: primary_source
  reference: PMID:22593570
  locator: JBC p. 23578, Figure 7A–C and caption, and adjacent Results.
  summary: Vanillic acid yielded DMQ6 in the coq3 comparator. HHAB was observed with
    pABA in coq4 strains. The methoxy-amino analog yielded HMAB in both coq4-1 and
    wild type, limiting inference of a specific C1 block.
  snapshot_sha256: e4abc186d9c87a94f6e6a5538ef42b7551ca87955ea1510db43a27abca027db0
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: sc-geranyl-readout
  kind: primary_source
  reference: DOI:10.64898/2026.11.29.768455
  locator: Version 1 main JATS Fig. 5G and corresponding Results.
  summary: The comparative LC-MS experiment reports geranyl hydroxybenzoate to geranylhydroquinone
    conversion in a bacterial crude extract expressing the yeast protein.
  snapshot_sha256: ba0321d13460d3c93f41ded88f76468003e2b86b9817d97af5a5cba24a43abc1
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: sc-reference-sequence
  kind: primary_source
  reference: UniProtKB:O13525
  locator: UniProt O13525 entry 163 sequence 2, compared residue-by-residue with Fig.
    S31.
  summary: All 335 displayed yeast residues match O13525. The expression plasmid’s
    source strain and nucleotide sequence have not been independently established.
  snapshot_sha256: 28d8cd8f948ce11859b50efec1e69ab32a3fe98e4363502453b07bb242cfa7a2
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: human-mutant-comparator
  kind: primary_source
  reference: PMID:38295803
  locator: Author manuscript, Fig. 2A–B and Supplementary Fig. S2E as cited in Results,
    zinc binding and yeast complementation.
  summary: D164A was introduced into human COQ4. Loss of respiratory complementation
    in yeast and reduced zinc binding belong to that tested human protein.
  snapshot_sha256: fb98a3f28ff2106d97a593225199ff5fdf50332e77fe90e21cea98644a98d4fa
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The record now includes the native yeast coq4 radiolabel phenotype, its
    assembly context, and a sequence-verified Coq4 geranyl-analog assay at the C1
    boundary.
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
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The record places native yeast Coq4 genetic evidence at pathway level and
    limits the geranyl analog assay to the historical C1 intermediate. The complete
    displayed yeast protein sequence matches S288c, while the native C30 donor and
    step order remain unresolved. Primary yeast genetic evidence supports a pathway-level
    effect. The original 2026 supplement identifies the yeast test construct and comparative
    conditions, and the direction of the reported change is supported for a C10 analog
    only.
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
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: Three yeast coq4 alleles incorporate [14C]4-hydroxybenzoate into a polar
    lipid similar to the coq4-null hexaprenyl intermediate, while Q6 remains undetectable.
    E226K perturbs high-mass assembly, so a direct C1 defect cannot be isolated from
    these results. The preprint assay converts geranyl hydroxybenzoate to geranylhydroquinone
    in bacterial crude extract. It leaves open the native order, direct donor and
    activity on the methoxylated hexaprenyl substrate.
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
    direct donor and activity on the methoxylated hexaprenyl substrate.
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
- The review used the applied record. The regenerated pathway page and KGX export
  were checked, and the required repository checks passed.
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
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T210706Z-ubiquinol-yeast-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
