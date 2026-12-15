# Scientific successor review of Acetogenesis

- Review: 20261215T143113Z-woodii-folate-hdcr-preparations
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The A. woodii graph distinguishes NAD(H)-dependent folate dehydrogenase activity from cofactor preference, identifies the Awo_c09280 transcript assignment and separates the demonstrated four-subunit HDCR from the conditionally unexpressed alternative. All 97 native edges and 48 coefficients retain their established directions and contexts.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP5019 | data/pathways/acetogenesis.yaml | maintained | Acetogenesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | WikiPathways:WP5019 | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | WikiPathways:WP5019 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: WikiPathways:WP5019.

The A. woodii graph distinguishes NAD(H)-dependent folate dehydrogenase activity from cofactor preference, identifies the Awo_c09280 transcript assignment and separates the demonstrated four-subunit HDCR from the conditionally unexpressed alternative. All 97 native edges and 48 coefficients retain their established directions and contexts.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: WikiPathways:WP5019.

The homogeneous 1984 enzyme supported both NAD(H) directions and lacked cyclohydrolase. The 2015 enriched fraction showed methylene-THF-dependent NAD+ reduction and supported the methyl-THF coupled experiment with separately purified MTHFR. The 2018 cell-extract assay measured 11.9 and 12.7 U/mg in fructose- and methanol-grown A. woodii DSMZ 1030. These studies support measured NAD(H) activity while the comparative NADP(H) result and sequence-level attribution of the historical preparation remain unverified. The native four-subunit HDCR preparation and the condition-specific expression experiment define the limits of the source-proposed FdhF1/HycB1 alternative. The FolD reaction id192c7b4a has four formal RHEA:22894 material roles. Causal-review-3 and causal-review-4 describe methenyl- and methylene-THF. Curated-material-009 takes NADH(2−), and causal-review-38 releases NAD(+). These four material roles establish the represented direction. The adjoining curated-carbon-handoff-3 and -4 record folate continuity. Neither chemical roles nor handoffs test NAD against NADP. Causal-review-46 carries the preparation-specific activity and provisional catalyst assignment. The upstream FchA edge causal-review-44 is source-assigned separately. Downstream ide2e37f0 and its three curated-mthfr component edges concern a different enzyme, whose NADPH donor test cannot resolve FolD preference. HydABC-specific NAD results on its own partial and coupled reaction edges likewise describe a different complex.

### Explicit predecessor finding reassessment

completeness: concern. Targets: WikiPathways:WP5019.

Keep woodii-protein-assignments open under issue key woodii-20261213-folate-hdcr-assignments. The maintained specificity overclaim is narrowed and multiple new experimental preparations are now distinguished. Awo_c09280 transcript annotation, expected mass and measured activity in mixed extracts cannot identify the historical purified enzyme. The negative expression result under two studied conditions does not verify, or universally exclude, the proposed alternative HDCR complex.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP5019.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### woodii-protein-assignments: Historical folate dehydrogenase identity, cofactor discrimination and alternative HDCR assembly remain unresolved

major / open / confirmed; issue key: woodii-20261213-folate-hdcr-assignments.

NAD(H)-dependent methylene/methenyl-THF interconversion is established for the native purified dehydrogenase. Later enriched and cell-extract preparations confirm NAD+-dependent oxidation in their measured conditions. The sequence identity of the 1984 preparation and its comparative NADP(H) activity remain unresolved. The native four-subunit HDCR has direct purification evidence. FdhF1/HycB1 remains a source-proposed alternative with a bounded expression result under fructose and H2/CO2 growth.

## Recommended Actions And Acceptance Checks

### resolve-woodii-protein-assignments

Recover a preparation-specific NAD(H) versus NADP(H) comparison for the original dehydrogenase and direct evidence linking the historical enzyme to H6LBX6/Awo_c09280. For the proposed alternative, seek physical subunit identification in a defined active FdhF1/HycB1 preparation. Preserve the limited interpretation of extract activities, expression and the independently demonstrated FdhF2/HycB2/HycB3/HydA2 complex.

- Distinguish native strain, purified enzyme, recombinant construct and inferred homology evidence.
- Do not substitute NADP/cyclohydrolase or membrane-Rnf automatic annotations for organism-specific experiments.
- Preserve original source assertions, save corrections through native history and persist a successor scientific assessment after all gates and generated review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/acetogenesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 97 top-level edges, 0 detailed contexts, and 40 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T173557Z-acetogenesis-woodii-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep woodii-protein-assignments open under issue key woodii-20261213-folate-hdcr-assignments. The maintained specificity overclaim is narrowed and multiple new experimental preparations are now distinguished. Awo_c09280 transcript annotation, expected mass and measured activity in mixed extracts cannot identify the historical purified enzyme. The negative expression result under two studied conditions does not verify, or universally exclude, the proposed alternative HDCR complex. |
| projection | Final generated record page and KGX export for WikiPathways:WP5019; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The homogeneous 1984 enzyme supported both NAD(H) directions and lacked cyclohydrolase. The 2015 enriched fraction showed methylene-THF-dependent NAD+ reduction and supported the methyl-THF coupled experiment with separately purified MTHFR. The 2018 cell-extract assay measured 11.9 and 12.7 U/mg in fructose- and methanol-grown A. woodii DSMZ 1030. These studies support measured NAD(H) activity while the comparative NADP(H) result and sequence-level attribution of the historical preparation remain unverified. The native four-subunit HDCR preparation and the condition-specific expression experiment define the limits of the source-proposed FdhF1/HycB1 alternative. |
| folate-kinetics | PMID:6608524 https://pubmed.ncbi.nlm.nih.gov/6608524/; Europe PMC author abstract, kinetics and enzyme properties. | supports | The purified A. woodii enzyme reduced methenyl-THF with NADH and oxidized methylene-THF with NAD+. The abstract gives Km values for NAD, NADH and the folates, and reports no cyclohydrolase activity in this preparation. The original comparative NADP(H) data and protein sequence remain unverified. |
| folate-preparations | PMID:25733614 https://pubmed.ncbi.nlm.nih.gov/25733614/; Original PMC HTML. Experimental methods, MTHF-DH activity assay. Results, electron-donor experiment for purified MTHFR and final paragraph on stimulation of methyl-THF oxidation. Figure 5. | supports | The separate enriched dehydrogenase fraction oxidized methylene-THF with NAD+ and had a major band near 33 kDa. The coupled assay used this fraction with purified MTHFR to oxidize methyl-THF and reduce NAD+. The negative NADPH result concerns purified MTHFR in the separate electron-donor experiment. |
| woodii-extracts | PMID:30003650 https://publikationen.ub.uni-frankfurt.de/files/54776/kremp_2018_postprint.pdf; Institutional PDF, Results p. 4371, right column. Strain and cell-extract preparation pp. 4380–4381. Enzyme assays p. 4381. | supports | Kremp et al. associate methylene-THF dehydrogenase transcripts with Awo_c09280 and report activities of 11.9 and 12.7 U/mg in native extracts from fructose- and methanol-grown DSMZ 1030, respectively. The assay monitored methylene-THF-dependent reduction of 1 mM NAD+. These extract measurements do not isolate activity of a sequence-identified protein. |
| locus-identity | UniProtKB:H6LBX6 https://rest.uniprot.org/uniprotkb/H6LBX6.json; Exact unreviewed entry, primaryAccession, genes[0].orderedLocusNames, sequence, proteinDescription, annotation attribution. | supports | H6LBX6 is the 301-residue Awo_c09280 product with predicted mass 32,784 Da. The bifunctional NADP/cyclohydrolase annotation has homology-based evidence. Mass agreement with an enriched band cannot establish sequence identity. |
| conditional-hdcr-expression | PMID:34313456 https://pmc.ncbi.nlm.nih.gov/articles/PMC8407422/; NCBI JATS, Results, Genome-scale determination of translation levels. First HDCR comparison at Fig. 1B and Text S1. Growth conditions and profiling methods. | supports | The authors classified fdhF1 and hycB1 as unexpressed at transcript and ribosome-profiling levels in both fructose- and H2/CO2-grown cells. Other HDCR genes showed higher transcription and translation under H2/CO2. The experiment does not measure assembly or establish protein absence under other conditions. |
| purified-hdcr | PMID:26833643 https://pubmed.ncbi.nlm.nih.gov/26833643/; Original Wiley PDF, Results, p. 1312 and Fig. 1A on p. 1313. | supports | The native heterotrophic preparation contains four subunits. Fig. 1A identifies FdhF2, HycB2, HycB3 and HydA2. The study discusses FdhF1 as a possible alternative. No FdhF1/HycB1 complex was isolated in the inspected preparation. |
| diagram-catalysts | WikiPathways:WP5019 https://raw.githubusercontent.com/wikipathways/wikipathways-assets/main/pathways/WP5019/WP5019.gpml; Exact original GPML id192c7b4a, cffef, id58e440b7 and ide2e37f0. | supports | The source assigns FolD on the methenyl-to-methylene step and proposes FdhF1/HycB1 in a separate alternative HDCR. These source assertions identify the scope of each retained positive edge. |

## Limits And Additional Notes

- The original 1984 article remains available here only through its author abstract. The unreviewed 301-residue UniProt assignment and 33-kDa major band do not establish a sequence correspondence.
- The 2015 negative NADPH result applies to purified MTHFR. Its coupled Figure 5 assayed NAD+ and does not rank the dinucleotide preferences of the enriched dehydrogenase.
- The 2018 rates refer to complete cell extracts. The source assigns a locus to transcripts and does not give a purified, sequence-identified Awo_c09280 cofactor comparison.
- The 2021 expression classification applies to the sampled fructose and H2/CO2 cultures. Other conditions and the physical existence and polarity of an alternative HDCR remain open.
- The earlier limits for additional diagram catalysts, FMN site attribution, HydC/HydD preparation scope, model ferredoxin, membrane-Rnf connections and adapted CO-growth phenotypes remain.
- This scientific self-review used the applied record. The regenerated pathway page and KGX export were checked, and the required repository checks passed.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-woodii-folate-hdcr-preparations
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Acetogenesis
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
summary: The A. woodii graph distinguishes NAD(H)-dependent folate dehydrogenase activity
  from cofactor preference, identifies the Awo_c09280 transcript assignment and separates
  the demonstrated four-subunit HDCR from the conditionally unexpressed alternative.
  All 97 native edges and 48 coefficients retain their established directions and
  contexts.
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
  - path: data/pathways/acetogenesis.yaml
    sha256: 7065238ba3113ebf67aeea3fc75b9faf0b3685d262af1950f18914f44872bd92
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261214T173557Z-acetogenesis-woodii-causal-graph/review.yaml
    sha256: 9a2967acbcb902ea04ed05cbc8dd91b7f0bda5a2c1576c726f77f951965334ce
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
- target_id: WikiPathways:WP5019
  path: data/pathways/acetogenesis.yaml
  label: Acetogenesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetogenesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP5019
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
  - WikiPathways:WP5019
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - WikiPathways:WP5019
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP5019
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/acetogenesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 7065238ba3113ebf67aeea3fc75b9faf0b3685d262af1950f18914f44872bd92
  summary: The current native record has 97 top-level edges, 0 detailed contexts,
    and 40 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T173557Z-acetogenesis-woodii-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: 9a2967acbcb902ea04ed05cbc8dd91b7f0bda5a2c1576c726f77f951965334ce
  summary: Keep woodii-protein-assignments open under issue key woodii-20261213-folate-hdcr-assignments.
    The maintained specificity overclaim is narrowed and multiple new experimental
    preparations are now distinguished. Awo_c09280 transcript annotation, expected
    mass and measured activity in mixed extracts cannot identify the historical purified
    enzyme. The negative expression result under two studied conditions does not verify,
    or universally exclude, the proposed alternative HDCR complex.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for WikiPathways:WP5019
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
  summary: The homogeneous 1984 enzyme supported both NAD(H) directions and lacked
    cyclohydrolase. The 2015 enriched fraction showed methylene-THF-dependent NAD+
    reduction and supported the methyl-THF coupled experiment with separately purified
    MTHFR. The 2018 cell-extract assay measured 11.9 and 12.7 U/mg in fructose- and
    methanol-grown A. woodii DSMZ 1030. These studies support measured NAD(H) activity
    while the comparative NADP(H) result and sequence-level attribution of the historical
    preparation remain unverified. The native four-subunit HDCR preparation and the
    condition-specific expression experiment define the limits of the source-proposed
    FdhF1/HycB1 alternative.
- evidence_id: folate-kinetics
  kind: primary_source
  reference: PMID:6608524 https://pubmed.ncbi.nlm.nih.gov/6608524/
  locator: Europe PMC author abstract, kinetics and enzyme properties.
  support: supports
  snapshot_sha256: 8b50bdf90ea4498473e5adaf47104cc45278616db3f6b7f73fc8ac4175c83ff3
  summary: The purified A. woodii enzyme reduced methenyl-THF with NADH and oxidized
    methylene-THF with NAD+. The abstract gives Km values for NAD, NADH and the folates,
    and reports no cyclohydrolase activity in this preparation. The original comparative
    NADP(H) data and protein sequence remain unverified.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: folate-preparations
  kind: primary_source
  reference: PMID:25733614 https://pubmed.ncbi.nlm.nih.gov/25733614/
  locator: Original PMC HTML. Experimental methods, MTHF-DH activity assay. Results,
    electron-donor experiment for purified MTHFR and final paragraph on stimulation
    of methyl-THF oxidation. Figure 5.
  support: supports
  snapshot_sha256: 5ed710896af8baec495b404fd1738ab93b24a13ca2cce1b5074a428683213d7e
  summary: The separate enriched dehydrogenase fraction oxidized methylene-THF with
    NAD+ and had a major band near 33 kDa. The coupled assay used this fraction with
    purified MTHFR to oxidize methyl-THF and reduce NAD+. The negative NADPH result
    concerns purified MTHFR in the separate electron-donor experiment.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: woodii-extracts
  kind: primary_source
  reference: PMID:30003650 https://publikationen.ub.uni-frankfurt.de/files/54776/kremp_2018_postprint.pdf
  locator: Institutional PDF, Results p. 4371, right column. Strain and cell-extract
    preparation pp. 4380–4381. Enzyme assays p. 4381.
  support: supports
  snapshot_sha256: 8039afeb8cd7d50cebb8e2589bf8f858f7840955cf8828320486c6cada8135a0
  summary: Kremp et al. associate methylene-THF dehydrogenase transcripts with Awo_c09280
    and report activities of 11.9 and 12.7 U/mg in native extracts from fructose-
    and methanol-grown DSMZ 1030, respectively. The assay monitored methylene-THF-dependent
    reduction of 1 mM NAD+. These extract measurements do not isolate activity of
    a sequence-identified protein.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: locus-identity
  kind: database
  reference: UniProtKB:H6LBX6 https://rest.uniprot.org/uniprotkb/H6LBX6.json
  locator: Exact unreviewed entry, primaryAccession, genes[0].orderedLocusNames, sequence,
    proteinDescription, annotation attribution.
  support: supports
  snapshot_sha256: cddefdbe1e0c4b2919ff5132cc4591a8029d7cfd256ed846cbffb50d200d9ba9
  summary: H6LBX6 is the 301-residue Awo_c09280 product with predicted mass 32,784
    Da. The bifunctional NADP/cyclohydrolase annotation has homology-based evidence.
    Mass agreement with an enriched band cannot establish sequence identity.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: conditional-hdcr-expression
  kind: primary_source
  reference: PMID:34313456 https://pmc.ncbi.nlm.nih.gov/articles/PMC8407422/
  locator: NCBI JATS, Results, Genome-scale determination of translation levels. First
    HDCR comparison at Fig. 1B and Text S1. Growth conditions and profiling methods.
  support: supports
  snapshot_sha256: a1c986818d93a9ef5b9618d89cef9e48294fa8737bceee980b91fdfc95a264c6
  summary: The authors classified fdhF1 and hycB1 as unexpressed at transcript and
    ribosome-profiling levels in both fructose- and H2/CO2-grown cells. Other HDCR
    genes showed higher transcription and translation under H2/CO2. The experiment
    does not measure assembly or establish protein absence under other conditions.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: purified-hdcr
  kind: primary_source
  reference: PMID:26833643 https://pubmed.ncbi.nlm.nih.gov/26833643/
  locator: Original Wiley PDF, Results, p. 1312 and Fig. 1A on p. 1313.
  support: supports
  snapshot_sha256: 8b5519b0a938a1d6495dcce485d0017c3d6b6c3ea1aa7db2bae3dd76dd487e60
  summary: The native heterotrophic preparation contains four subunits. Fig. 1A identifies
    FdhF2, HycB2, HycB3 and HydA2. The study discusses FdhF1 as a possible alternative.
    No FdhF1/HycB1 complex was isolated in the inspected preparation.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: diagram-catalysts
  kind: database
  reference: WikiPathways:WP5019 https://raw.githubusercontent.com/wikipathways/wikipathways-assets/main/pathways/WP5019/WP5019.gpml
  locator: Exact original GPML id192c7b4a, cffef, id58e440b7 and ide2e37f0.
  support: supports
  snapshot_sha256: 6e9813b9ec10cf602774230591614b93cc000004b2c91e241ab253239f47924a
  summary: The source assigns FolD on the methenyl-to-methylene step and proposes
    FdhF1/HycB1 in a separate alternative HDCR. These source assertions identify the
    scope of each retained positive edge.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The A. woodii graph distinguishes NAD(H)-dependent folate dehydrogenase
    activity from cofactor preference, identifies the Awo_c09280 transcript assignment
    and separates the demonstrated four-subunit HDCR from the conditionally unexpressed
    alternative. All 97 native edges and 48 coefficients retain their established
    directions and contexts.
  target_ids:
  - WikiPathways:WP5019
  evidence_ids:
  - native
  - folate-kinetics
  - folate-preparations
  - woodii-extracts
  - locus-identity
  - conditional-hdcr-expression
  - purified-hdcr
  - diagram-catalysts
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The homogeneous 1984 enzyme supported both NAD(H) directions and lacked
    cyclohydrolase. The 2015 enriched fraction showed methylene-THF-dependent NAD+
    reduction and supported the methyl-THF coupled experiment with separately purified
    MTHFR. The 2018 cell-extract assay measured 11.9 and 12.7 U/mg in fructose- and
    methanol-grown A. woodii DSMZ 1030. These studies support measured NAD(H) activity
    while the comparative NADP(H) result and sequence-level attribution of the historical
    preparation remain unverified. The native four-subunit HDCR preparation and the
    condition-specific expression experiment define the limits of the source-proposed
    FdhF1/HycB1 alternative. The FolD reaction id192c7b4a has four formal RHEA:22894
    material roles. Causal-review-3 and causal-review-4 describe methenyl- and methylene-THF.
    Curated-material-009 takes NADH(2−), and causal-review-38 releases NAD(+). These
    four material roles establish the represented direction. The adjoining curated-carbon-handoff-3
    and -4 record folate continuity. Neither chemical roles nor handoffs test NAD
    against NADP. Causal-review-46 carries the preparation-specific activity and provisional
    catalyst assignment. The upstream FchA edge causal-review-44 is source-assigned
    separately. Downstream ide2e37f0 and its three curated-mthfr component edges concern
    a different enzyme, whose NADPH donor test cannot resolve FolD preference. HydABC-specific
    NAD results on its own partial and coupled reaction edges likewise describe a
    different complex.
  target_ids:
  - WikiPathways:WP5019
  evidence_ids:
  - native
  - folate-kinetics
  - folate-preparations
  - woodii-extracts
  - locus-identity
  - conditional-hdcr-expression
  - purified-hdcr
  - diagram-catalysts
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Keep woodii-protein-assignments open under issue key woodii-20261213-folate-hdcr-assignments.
    The maintained specificity overclaim is narrowed and multiple new experimental
    preparations are now distinguished. Awo_c09280 transcript annotation, expected
    mass and measured activity in mixed extracts cannot identify the historical purified
    enzyme. The negative expression result under two studied conditions does not verify,
    or universally exclude, the proposed alternative HDCR complex.
  target_ids:
  - WikiPathways:WP5019
  evidence_ids:
  - native
  - folate-kinetics
  - folate-preparations
  - woodii-extracts
  - locus-identity
  - conditional-hdcr-expression
  - purified-hdcr
  - diagram-catalysts
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - WikiPathways:WP5019
  evidence_ids:
  - projection
findings:
- finding_id: woodii-protein-assignments
  issue_key: woodii-20261213-folate-hdcr-assignments
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Historical folate dehydrogenase identity, cofactor discrimination and alternative
    HDCR assembly remain unresolved
  description: NAD(H)-dependent methylene/methenyl-THF interconversion is established
    for the native purified dehydrogenase. Later enriched and cell-extract preparations
    confirm NAD+-dependent oxidation in their measured conditions. The sequence identity
    of the 1984 preparation and its comparative NADP(H) activity remain unresolved.
    The native four-subunit HDCR has direct purification evidence. FdhF1/HycB1 remains
    a source-proposed alternative with a bounded expression result under fructose
    and H2/CO2 growth.
  target_ids:
  - WikiPathways:WP5019
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetogenesis.yaml
    role: maintained pathway record
  field_paths:
  - mechanistic_edges[id=causal-review-46]
  - mechanistic_edges[id=causal-review-30]
  - mechanistic_edges[id=causal-review-31]
  - references[id=PMID:6608524]
  - references[id=PMID:30003650]
  - references[id=PMID:34313456]
  evidence_ids:
  - native
  - folate-kinetics
  - folate-preparations
  - woodii-extracts
  - locus-identity
  - conditional-hdcr-expression
  - purified-hdcr
  - diagram-catalysts
  - predecessor
  normalization_reason: Cofactor use can be assigned to the measured preparation.
    Comparative cofactor preference and historical locus identity require separate
    direct evidence. RNA-seq and ribosome profiling delimit expression in sampled
    cultures and do not identify a purified alternative complex.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T173557Z-acetogenesis-woodii-causal-graph
    finding_id: woodii-protein-assignments
actions:
- action_id: resolve-woodii-protein-assignments
  description: Recover a preparation-specific NAD(H) versus NADP(H) comparison for
    the original dehydrogenase and direct evidence linking the historical enzyme to
    H6LBX6/Awo_c09280. For the proposed alternative, seek physical subunit identification
    in a defined active FdhF1/HycB1 preparation. Preserve the limited interpretation
    of extract activities, expression and the independently demonstrated FdhF2/HycB2/HycB3/HydA2
    complex.
  finding_ids:
  - woodii-protein-assignments
  target_ids:
  - WikiPathways:WP5019
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetogenesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Distinguish native strain, purified enzyme, recombinant construct and inferred
    homology evidence.
  - Do not substitute NADP/cyclohydrolase or membrane-Rnf automatic annotations for
    organism-specific experiments.
  - Preserve original source assertions, save corrections through native history and
    persist a successor scientific assessment after all gates and generated review.
limitations:
- The original 1984 article remains available here only through its author abstract.
  The unreviewed 301-residue UniProt assignment and 33-kDa major band do not establish
  a sequence correspondence.
- The 2015 negative NADPH result applies to purified MTHFR. Its coupled Figure 5 assayed
  NAD+ and does not rank the dinucleotide preferences of the enriched dehydrogenase.
- The 2018 rates refer to complete cell extracts. The source assigns a locus to transcripts
  and does not give a purified, sequence-identified Awo_c09280 cofactor comparison.
- The 2021 expression classification applies to the sampled fructose and H2/CO2 cultures.
  Other conditions and the physical existence and polarity of an alternative HDCR
  remain open.
- The earlier limits for additional diagram catalysts, FMN site attribution, HydC/HydD
  preparation scope, model ferredoxin, membrane-Rnf connections and adapted CO-growth
  phenotypes remain.
- This scientific self-review used the applied record. The regenerated pathway page
  and KGX export were checked, and the required repository checks passed.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T173557Z-acetogenesis-woodii-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
