# Scientific successor review of zymosterol biosynthesis

- Review: 20261215T143113Z-zymosterol-erg11-ncp1-and-microsomal-c4
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Reconstituted yeast Erg11 and Ncp1 convert lanosterol into the C14-demethylated trienol. A separate microsomal experiment shows cytochrome b5-sensitive C4 demethylation and pathway-level inhibition by added palmitoyl-CoA. The 124-edge graph retains 73 explicit coefficients. The terminal carrier and coenzyme preference of individual Erg25 oxidations remain unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-6074-1 | data/pathways/zymosterol-biosynthesis.yaml | maintained | zymosterol biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-6074-1 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-6074-1 | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-6074-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY-6074-1.

Reconstituted yeast Erg11 and Ncp1 convert lanosterol into the C14-demethylated trienol. A separate microsomal experiment shows cytochrome b5-sensitive C4 demethylation and pathway-level inhibition by added palmitoyl-CoA. The 124-edge graph retains 73 explicit coefficients. The terminal carrier and coenzyme preference of individual Erg25 oxidations remain unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY-6074-1.

Aoyama identified the product of native-protein reconstitution by gas chromatography and mass spectrometry. Kitahama et al. measured turnover with separately purified recombinant yeast proteins and distinguished this comparator from both fusion proteins. Aoyama's microsomal preparation produced 4,4-dimethylzymosterol. Palmitoyl-CoA reduced labeled CO2 from 187 to 52 cpm in the 0.10 mM comparison, and a distinct chromatogram monitored zymosterol and its methyl intermediates. The recombinant assay identifies yeast Ncp1 as a productive reductase for C14 demethylation. Yabusaki and the reviewed UniProt entry establish protein identity but leave historical allele equivalence qualified. The 1981 paper and Aoyama dissertation chapter V report the same C4 experiments. The NADPH-generating sterol assay, NADH-dependent cytochrome-c assay and b5-antibody comparison have separate readouts.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY-6074-1.

Keep the exact Erg25 electron-transfer issue open. Direct pathway-level perturbation narrows the uncertainty to electron delivery to the individual oxidation steps and their coenzyme specificity.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-6074-1.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### erg25-redox-donor: The terminal carrier and individual coenzyme preferences of yeast Erg25 remain unresolved

major / open / confirmed; issue key: zymosterol-yeast-20261212-erg25-donor.

Yeast microsomal C4 demethylation is sensitive to anti-cytochrome b5 and proceeds with an NADPH-generating system. These results identify participation of the microsomal redox system. They do not identify the terminal electron donor to each modeled Erg25 oxidation, or establish an NADH versus NADPH preference across all six reactions.

## Recommended Actions And Acceptance Checks

### resolve-erg25-redox-donor

Seek yeast Erg25 substrate-specific turnover with identified electron carriers and controlled coenzyme comparisons. Preserve the separate evidence for Ncp1 at C14 and b5 involvement in whole-microsome C4 demethylation.

- Verify exact yeast catalyst, donor protein or coenzyme, redox states, substrate scope and assay conditions.
- Update through native curation/history, regenerate projections, pass required gates and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/zymosterol-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 124 top-level edges, 0 detailed contexts, and 43 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261212T101406Z-zymosterol-yeast-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the exact Erg25 electron-transfer issue open. Direct pathway-level perturbation narrows the uncertainty to electron delivery to the individual oxidation steps and their coenzyme specificity. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY-6074-1; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Aoyama identified the product of native-protein reconstitution by gas chromatography and mass spectrometry. Kitahama et al. measured turnover with separately purified recombinant yeast proteins and distinguished this comparator from both fusion proteins. Aoyama's microsomal preparation produced 4,4-dimethylzymosterol. Palmitoyl-CoA reduced labeled CO2 from 187 to 52 cpm in the 0.10 mM comparison, and a distinct chromatogram monitored zymosterol and its methyl intermediates. |
| aoyama-experiments | hdl:11094/22988; 1983 dissertation chapters II–III, Figures II-3 and II-5, Table III-I and Figure III-2. Chapter V methods, Table V-I and Figures V-2 through V-4. | supports | Purified proteins produced the C14 trienol. Intact microsomes produced a reduced dimethyl sterol. The separate labeled CO2 and chromatographic assays support pathway inhibition and b5 participation. |
| reconstituted-ncp1 | PMID:19336884; Original J-STAGE PDF, pp. 558–561, Figure 1, Table 1, construct preparation, kinetic comparison and dilution experiments. | supports | Separate yeast reductase and modified CYP51 catalyzed lanosterol C14 demethylation with NADPH. F1 and F2 were separately characterized fusion constructs. |
| aoyama-c4 | PMID:6163470; NCBI indexed abstract reporting the cytochrome b5 immunoinhibition and palmitoyl-CoA experiments, also documented in dissertation chapter V. | supports | Antibody and lipid perturbations support an effect on yeast microsomal demethylation. |
| cloned-reductase | PMID:3139648; NCBI indexed abstract, cloned cDNA and genomic sequences, native and fragment sequence comparisons. | supports | The cloned yeast NADPH-P450 reductase sequence agrees with native protein segments. |
| ncp1-identity | UniProtKB:P16603; Reviewed entry 240, /genes, SGD xref, protein-sequence reference and residue 423 sequence conflict. | supports | The reviewed NCP1 identity links the biochemical gene name and S288C reference sequence. Historical reagent equivalence remains qualified. |
| palmitoyl-identity | CHEBI:57379; Issuer-provided chemical_data charge and outgoing is-conjugate-base-of relation to CHEBI:15525. | supports | The charged graph participant is an ontology representation of the experimentally named palmitoyl-CoA reagent. |

## Limits And Additional Notes

- Scientific self-review. The 2003 yeast/plant Erg25 paper remains available here at abstract level. The thesis catalogue entry for Darnet describes plant work and does not establish yeast assay conditions.
- The intact C4 assay combines several enzymes. The concentration in the Figure V-4 caption differs from the body text, so the numerical dose and count comparison is restricted to Table V-I.
- The cloned Ncp1 construct was not resequenced in the inspected 2009 report. Its assignment is at protein identity level. The unfused recombinant CYP51 has an altered N terminus.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-zymosterol-erg11-ncp1-and-microsomal-c4
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of zymosterol biosynthesis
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
summary: Reconstituted yeast Erg11 and Ncp1 convert lanosterol into the C14-demethylated
  trienol. A separate microsomal experiment shows cytochrome b5-sensitive C4 demethylation
  and pathway-level inhibition by added palmitoyl-CoA. The 124-edge graph retains
  73 explicit coefficients. The terminal carrier and coenzyme preference of individual
  Erg25 oxidations remain unresolved.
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
  - path: data/pathways/zymosterol-biosynthesis.yaml
    sha256: 15afc4ef31c589d1bdfb9e86d1851f06f9940957680ea8811eed2823a63efdc6
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261212T101406Z-zymosterol-yeast-causal-graph/review.yaml
    sha256: 5d76846b2f958ceed26fc370f5da538ee8d245257d899090a2890057482d649a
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
- target_id: gomodel:YeastPathways_PWY-6074-1
  path: data/pathways/zymosterol-biosynthesis.yaml
  label: zymosterol biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/zymosterol-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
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
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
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
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 15afc4ef31c589d1bdfb9e86d1851f06f9940957680ea8811eed2823a63efdc6
  summary: The current native record has 124 top-level edges, 0 detailed contexts,
    and 43 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261212T101406Z-zymosterol-yeast-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: 5d76846b2f958ceed26fc370f5da538ee8d245257d899090a2890057482d649a
  summary: Keep the exact Erg25 electron-transfer issue open. Direct pathway-level
    perturbation narrows the uncertainty to electron delivery to the individual oxidation
    steps and their coenzyme specificity.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY-6074-1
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
  summary: Aoyama identified the product of native-protein reconstitution by gas chromatography
    and mass spectrometry. Kitahama et al. measured turnover with separately purified
    recombinant yeast proteins and distinguished this comparator from both fusion
    proteins. Aoyama's microsomal preparation produced 4,4-dimethylzymosterol. Palmitoyl-CoA
    reduced labeled CO2 from 187 to 52 cpm in the 0.10 mM comparison, and a distinct
    chromatogram monitored zymosterol and its methyl intermediates.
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
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Reconstituted yeast Erg11 and Ncp1 convert lanosterol into the C14-demethylated
    trienol. A separate microsomal experiment shows cytochrome b5-sensitive C4 demethylation
    and pathway-level inhibition by added palmitoyl-CoA. The 124-edge graph retains
    73 explicit coefficients. The terminal carrier and coenzyme preference of individual
    Erg25 oxidations remain unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
  evidence_ids:
  - native
  - aoyama-experiments
  - reconstituted-ncp1
  - aoyama-c4
  - cloned-reductase
  - ncp1-identity
  - palmitoyl-identity
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Aoyama identified the product of native-protein reconstitution by gas chromatography
    and mass spectrometry. Kitahama et al. measured turnover with separately purified
    recombinant yeast proteins and distinguished this comparator from both fusion
    proteins. Aoyama's microsomal preparation produced 4,4-dimethylzymosterol. Palmitoyl-CoA
    reduced labeled CO2 from 187 to 52 cpm in the 0.10 mM comparison, and a distinct
    chromatogram monitored zymosterol and its methyl intermediates. The recombinant
    assay identifies yeast Ncp1 as a productive reductase for C14 demethylation. Yabusaki
    and the reviewed UniProt entry establish protein identity but leave historical
    allele equivalence qualified. The 1981 paper and Aoyama dissertation chapter V
    report the same C4 experiments. The NADPH-generating sterol assay, NADH-dependent
    cytochrome-c assay and b5-antibody comparison have separate readouts.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
  evidence_ids:
  - native
  - aoyama-experiments
  - reconstituted-ncp1
  - aoyama-c4
  - cloned-reductase
  - ncp1-identity
  - palmitoyl-identity
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Keep the exact Erg25 electron-transfer issue open. Direct pathway-level
    perturbation narrows the uncertainty to electron delivery to the individual oxidation
    steps and their coenzyme specificity.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
  evidence_ids:
  - native
  - aoyama-experiments
  - reconstituted-ncp1
  - aoyama-c4
  - cloned-reductase
  - ncp1-identity
  - palmitoyl-identity
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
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
  description: Yeast microsomal C4 demethylation is sensitive to anti-cytochrome b5
    and proceeds with an NADPH-generating system. These results identify participation
    of the microsomal redox system. They do not identify the terminal electron donor
    to each modeled Erg25 oxidation, or establish an NADH versus NADPH preference
    across all six reactions.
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
actions:
- action_id: resolve-erg25-redox-donor
  description: Seek yeast Erg25 substrate-specific turnover with identified electron
    carriers and controlled coenzyme comparisons. Preserve the separate evidence for
    Ncp1 at C14 and b5 involvement in whole-microsome C4 demethylation.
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
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261212T101406Z-zymosterol-yeast-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
