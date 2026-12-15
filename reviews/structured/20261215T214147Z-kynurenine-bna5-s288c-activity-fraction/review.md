# Scientific successor review of L-tryptophan degradation to 2-amino-3-carboxymuconate semialdehyde

- Review: 20261215T214147Z-kynurenine-bna5-s288c-activity-fraction
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Wild-type S288C activity fraction 145 directly converts L-3-hydroxykynurenine to fluorescent 3-hydroxyanthranilate. The substrate and PLP observations now have preparation-specific evidence in the graph. The existing W303 genetic assignment and both open Bna1/Bna4 findings retain their scope.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5651 | data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml | maintained | L-tryptophan degradation to 2-amino-3-carboxymuconate semialdehyde |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5651 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-5651 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5651 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY-5651.

Wild-type S288C activity fraction 145 directly converts L-3-hydroxykynurenine to fluorescent 3-hydroxyanthranilate. The substrate and PLP observations now have preparation-specific evidence in the graph. The existing W303 genetic assignment and both open Bna1/Bna4 findings retain their scope.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY-5651.

The original kinetic series used two defined L substrates in the same partially purified preparation, with separate product fluorescence traces in the presence and absence of added PLP. Its species, strain and purification are explicit. The graph independently retains gene deletion and rescue from the W303-derived strain series. Printed 1973 Methods, Table 2 and Figs. 2–4 distinguish the native S288C preparation, the L-substrate titration and the measured effect of added PLP. The 2002 gene-specific assay used DL-3-hydroxykynurenine in cell extracts. The Bna1 construct and Bna4 organellar evidence from the immediate predecessor remain relevant.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_PWY-5651.

The prior Bna5 deletion-and-rescue finding stays resolved. The independent L-specific-substrate and cofactor supplementation experiments improve evidence placement. The Bna1 structural allele and Bna4 catalytic face remain open with their unchanged actions.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5651.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### bna5-substrate: Available Bna5 extract assays are integrated with their experimental limits

major / resolved / confirmed; issue key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna5-substrate.

The W303-derived 2002 assay ties turnover of the racemic hydroxylated substrate to BNA5. Independent 1973 native S288C fractionation and kinetic assays establish L-3-hydroxykynurenine turnover, 3-hydroxyanthranilate formation and a PLP supplementation response. Gene identity in the chromatographic peak, D-substrate turnover and native cofactor occupancy remain unmeasured.

Disposition: The predecessor had already resolved the omitted extract evidence; the new work preserves the exact finding status and limitations.

### bna1-structural-allele: The yeast rescue cosmid encodes Gly47 and both chains of the nickel-bound 1ZVF construct contain Asp47

minor / open / confirmed; issue key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna1-structural-allele.

The sequenced αS288C donor cosmid used in the 1998 functional rescue encodes the entire 177-residue P47096 sequence. W303-derived extracts establish BNA1-dependent 3-hydroxyanthranilate turnover. The independent pET28a crystal preparation contains Asp47 in both chains. Its yeast genomic donor, sequence provenance of Asp47 and in vivo metal occupancy remain unresolved.

Disposition: The functional clone donor is identified and the crystal discrepancy is verified at residue level. The structural allele donor and native metal requirement remain open.

### bna4-compartment: Native organelle and protease data support Bna4 outer-membrane localization while its catalytic face remains unresolved

minor / open / confirmed; issue key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna4-compartment.

S288c mitochondria had hydroxylase activity, D273-10B activity enriched in outer membranes, and YPH499 outer-membrane vesicles contained Bna4 peptides. Endogenous Bna4 partly depleted after proteolysis of intact mitochondria but entered cluster 4 in three-condition profiling. These preparations did not localize the catalytic site or measure transfer of the substrate or product.

Disposition: The new assays narrow the compartment evidence to native organelle activity and protein-level accessibility. Neither the physiological catalytic face nor metabolite transport is experimentally localized.

## Recommended Actions And Acceptance Checks

### resolve-bna1-structural-allele

Identify the yeast donor or contemporaneous insert sequence for the separate 1ZVF Asp47 clone and seek native iron occupancy or metal-dependence evidence for the Gly47 protein. Preserve the original pEJ103 sequence and functional rescue as separate evidence.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

### resolve-bna4-compartment

Seek an identified catalytic-domain peptide, epitope or substrate-access assay in sided intact yeast membranes with appropriate barrier and lysis controls. Establish substrate or product passage separately before asserting direct material transfer.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 51 top-level edges, 0 detailed contexts, and 26 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T011523Z-bna5-substrate-evidence-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The prior Bna5 deletion-and-rescue finding stays resolved. The independent L-specific-substrate and cofactor supplementation experiments improve evidence placement. The Bna1 structural allele and Bna4 catalytic face remain open with their unchanged actions. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY-5651; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The original kinetic series used two defined L substrates in the same partially purified preparation, with separate product fluorescence traces in the presence and absence of added PLP. Its species, strain and purification are explicit. The graph independently retains gene deletion and rescue from the W303-derived strain series. |
| bna1-extract | PMID:9539135; Original pp. 127–129, §§2.1–2.2/2.4, Fig. 3A–C and Results. | supports | Desalted W303-derived yeast extracts converted 3-hydroxyanthranilate to the A360 semialdehyde product. WT, deletion, centromeric rescue and multicopy rescue gave 0.21, 0.0, 0.62 and 4.93 mmol/min/mg protein as printed in both the table and legend; the independent determinations numbered 2, 2, 3 and 3. Apparent extract Km values were 19.2 and 15.9 µM for WT and centromeric rescue. The Fig. 3C plot and legend disagree on the rescued segregant number. |
| cosmid-sequencing | PMID:8619316; Zagulski et al., pp. 1179–1181, pEJ103 in Methods and Fig. 1. | supports | The authors sequenced the genomic cosmid pEJ103 from an αS288C yeast library. The pEJ103 fragment used for the 1998 complementation has an identifiable donor. |
| cosmid-record | GenBank:X87297.1 / CAA60720.1; Original GenBank CDS J1550, complement(1214..1747), protein CAA60720.1. | supports | The translated 177-residue ORF matches the complete current P47096 sequence, including Gly47. This identifies the source cosmid. The finished plasmids and endogenous W303 allele were not resequenced in the assay. |
| bna1-crystal | PMID:16522801, 1ZVF; wwPDB PDBx/mmCIF 1ZVF release 1.4, _struct_ref_seq_dif, _entity_src_gen and _atom_site. Published Fig. 1, Fig. 3, Table 1 and metal identification. | supports | Both chains contain Asp at author position 47, corresponding to Gly47 in P47096. The 2.4 Å structure has two nickel ions per chain. Atomic absorption detected only Ni among six elements tested. The 2.2 molar Ni/protein ratio follows nickel-affinity purification. The yeast genomic donor strain is unspecified. |
| native-kmo | PMID:7009578; Original print p. 1327 assay method, p. 1330 Results and p. 1331 Fig. 5 center panel, S288c open triangles. | supports | S288c mitochondrial preparations yielded temperature-dependent L-kynurenine hydroxylase activity (12–40 °C in Figure 5, reported activation energy 12.2 kcal). Assays associated activity with a native organelle preparation. Gene dependence, substrate-side access and flux through a Bna4-containing complex were untested. |
| fraction-markers | PMID:16453466; Riezman et al., pp. 1106–1107 Fig. 1 and Table I, p. 1110 strain D273-10B, Figs. 5–7 separate sidedness probes. | supports | The relative specific activities for kynurenine hydroxylase were 1.0 (mitochondria), 0.43 (inner membrane), 5.6 (outer membrane) and 0.06 (rough microsomes). The inner-membrane complex III subunit and 29-kDa outer-membrane marker separated as expected. Protease and antibody orientation controls addressed other proteins. |
| outer-proteomics | PMID:16407407; Zahedi et al., sample isolation and Table 1 BNA4/YBL098w row, including MSF and BAC/SDS-PAGE columns. | supports | Independent peptides from purified YPH499 outer-membrane vesicles identified Bna4 at 33% sequence coverage. The BAC/SDS-PAGE column is marked and the separate mitochondrial surface fraction column is blank. |
| accessibility-data | PMID:28658629 Table S2; Original mmc3.xlsx, Table S2G row 56, N56:W56, and S2I. | supports | The three mean treated/control abundance ratios at the gel slice of maximal untreated Bna4 signal were 0.555, 0.437 and 0.518 (SEM 0.032, 0.016 and 0.033; n=3 for each). This is cluster 4, outside the three compartment signatures. No Bna4 row was found in the original S2I peptide table. |
| accessibility-method | PMID:28658629 supplementary procedures; Figure S6A with its gel-slice selection and Protease accessibility assay, supplement PDF pp. 15, 25–26; main Figure 5A–C. | supports | Untagged proteins in gradient-purified mitochondria were compared by SILAC in three independent replicates. Before trypsin/proteinase K the preparations were intact (S1), treated with digitonin (S2) or lysed with Triton X-100 (S3); M was the untreated comparator. Tom20/Tom22, Pam18/Mic12 and Mdm38/Tim44 calibrate the signature interpretations. |
| bna5-extract | DOI:10.1016/S0014-5793(02)02585-1; Original printed pp. 97–101, §2, Table 1, Table 2 and §3.5; previous resolved occurrence. | supports | The existing W303 deletion/rescue evidence on edge-037 remains source-bound and restricted to DL-3-hydroxykynurenine in extracts; L-specific purified turnover and PLP dependence were not measured. |
| s288c-bna5-preparation | PMID:4266242; p. 1128, Materials and Methods, strain and kinetic preparation. | supports | The authors specify wild-type S288C and chromatographic fractionation of native extracts. |
| s288c-bna5-enrichment | PMID:4266242; p. 1130, Fig. 2 and Table 2, peak fraction 145. | supports | Wild-type S288C DEAE peak fraction 145 was enriched 76.3-fold. Apparent Km was 6.7 µM with L-3-hydroxykynurenine and 540 µM with L-kynurenine. The preparation was not sequence-identified. |
| s288c-bna5-kinetics-plp | PMID:4266242; p. 1131, Fig. 3A–B, Fig. 4 and Results. | supports | The S288C peak fraction converted L-3-hydroxykynurenine to 3-hydroxyanthranilate, monitored by increasing fluorescence. Separate assays followed anthranilate formation from L-kynurenine. The S288C fraction had initial activity without added pyridoxal phosphate. The rate then declined. With supplementation, product formation from L-3-hydroxykynurenine remained linear for 5–10 min and from L-kynurenine for over 40 min. Neither cofactor occupancy nor a PLP Km was measured. |

## Limits And Additional Notes

- The 1998 mixed extracts did not measure purified Bna1 kinetics, dissolved oxygen uptake, product protonation or the exact W303 allele. Fig. 3C identifies the centromeric rescue but the graph and caption give different segregant numbers.
- The separate 2006 clone came from unspecified yeast genomic DNA. Its 2.4 Å structure and metal panel characterize the nickel-purified recombinant sample. Native physiological metal occupancy and the origin of Asp47 remain unresolved.
- Native S288c mitochondrial activity and D273-10B fractionation were not BNA4 deletion experiments. The 2006 proteomics MSF cell is blank. The 2017 protein-level Bna4 signal did not identify an active-site peptide or the compartment facing the active site. Both flanking pathway relations remain biochemical ordering.
- The S288C DEAE peak was partially purified. Neither its molecular attribution to Bna5, absolute substrate enantioselectivity nor native PLP occupancy follows from the activity, response to supplementation or two L-substrate titrations. The W303 genetic assay used a racemic hydroxylated reagent.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-kynurenine-bna5-s288c-activity-fraction
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-tryptophan degradation to 2-amino-3-carboxymuconate
  semialdehyde
started_at: '2026-12-15T21:41:42.436852Z'
finished_at: '2026-12-15T21:41:47.405889Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same agent curated and reassessed the complete target; no independent
    or human approval.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Wild-type S288C activity fraction 145 directly converts L-3-hydroxykynurenine
  to fluorescent 3-hydroxyanthranilate. The substrate and PLP observations now have
  preparation-specific evidence in the graph. The existing W303 genetic assignment
  and both open Bna1/Bna4 findings retain their scope.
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
  - path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    sha256: 5554eef32a7e31596e687211f1071c01449b704baeddcd93615b6efaf3304053
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261214T011523Z-bna5-substrate-evidence-followup/review.yaml
    sha256: f576b8517db1ef73e94931c308069d265c935121f071b27ecae3f35c18eb16c4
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
- target_id: gomodel:YeastPathways_PWY-5651
  path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
  label: L-tryptophan degradation to 2-amino-3-carboxymuconate semialdehyde
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5651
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
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - gomodel:YeastPathways_PWY-5651
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 5554eef32a7e31596e687211f1071c01449b704baeddcd93615b6efaf3304053
  summary: The current native record has 51 top-level edges, 0 detailed contexts,
    and 26 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T011523Z-bna5-substrate-evidence-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: f576b8517db1ef73e94931c308069d265c935121f071b27ecae3f35c18eb16c4
  summary: The prior Bna5 deletion-and-rescue finding stays resolved. The independent
    L-specific-substrate and cofactor supplementation experiments improve evidence
    placement. The Bna1 structural allele and Bna4 catalytic face remain open with
    their unchanged actions.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY-5651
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
  summary: The original kinetic series used two defined L substrates in the same partially
    purified preparation, with separate product fluorescence traces in the presence
    and absence of added PLP. Its species, strain and purification are explicit. The
    graph independently retains gene deletion and rescue from the W303-derived strain
    series.
- evidence_id: bna1-extract
  kind: primary_source
  reference: PMID:9539135
  locator: Original pp. 127–129, §§2.1–2.2/2.4, Fig. 3A–C and Results.
  support: supports
  snapshot_sha256: f162623d50733de1862bb5914632585ce6a8431724d501a62311632537aa9f5f
  summary: Desalted W303-derived yeast extracts converted 3-hydroxyanthranilate to
    the A360 semialdehyde product. WT, deletion, centromeric rescue and multicopy
    rescue gave 0.21, 0.0, 0.62 and 4.93 mmol/min/mg protein as printed in both the
    table and legend; the independent determinations numbered 2, 2, 3 and 3. Apparent
    extract Km values were 19.2 and 15.9 µM for WT and centromeric rescue. The Fig.
    3C plot and legend disagree on the rescued segregant number.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cosmid-sequencing
  kind: primary_source
  reference: PMID:8619316
  locator: Zagulski et al., pp. 1179–1181, pEJ103 in Methods and Fig. 1.
  support: supports
  snapshot_sha256: 050784ce638dbc2e97dcc1b422e6fd49e479a5abe6c2b2f6c5e486c71f659b33
  summary: The authors sequenced the genomic cosmid pEJ103 from an αS288C yeast library.
    The pEJ103 fragment used for the 1998 complementation has an identifiable donor.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cosmid-record
  kind: primary_source
  reference: GenBank:X87297.1 / CAA60720.1
  locator: Original GenBank CDS J1550, complement(1214..1747), protein CAA60720.1.
  support: supports
  snapshot_sha256: 0fbc1b9f62c8967ce29b398f26af97533fbb79a82a1666b72f0a4ee557518288
  summary: The translated 177-residue ORF matches the complete current P47096 sequence,
    including Gly47. This identifies the source cosmid. The finished plasmids and
    endogenous W303 allele were not resequenced in the assay.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: bna1-crystal
  kind: primary_source
  reference: PMID:16522801, 1ZVF
  locator: wwPDB PDBx/mmCIF 1ZVF release 1.4, _struct_ref_seq_dif, _entity_src_gen
    and _atom_site. Published Fig. 1, Fig. 3, Table 1 and metal identification.
  support: supports
  snapshot_sha256: 76efd9ab122c9d0175d536b6cf12d0d7f20c2449d32203b4aab7c81a6a318c5b
  summary: Both chains contain Asp at author position 47, corresponding to Gly47 in
    P47096. The 2.4 Å structure has two nickel ions per chain. Atomic absorption detected
    only Ni among six elements tested. The 2.2 molar Ni/protein ratio follows nickel-affinity
    purification. The yeast genomic donor strain is unspecified.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: native-kmo
  kind: primary_source
  reference: PMID:7009578
  locator: Original print p. 1327 assay method, p. 1330 Results and p. 1331 Fig. 5
    center panel, S288c open triangles.
  support: supports
  snapshot_sha256: 1a7a61b043124e66226b4c2a7c2716edd0876127352abb1b13b3a737c2369af3
  summary: S288c mitochondrial preparations yielded temperature-dependent L-kynurenine
    hydroxylase activity (12–40 °C in Figure 5, reported activation energy 12.2 kcal).
    Assays associated activity with a native organelle preparation. Gene dependence,
    substrate-side access and flux through a Bna4-containing complex were untested.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fraction-markers
  kind: primary_source
  reference: PMID:16453466
  locator: Riezman et al., pp. 1106–1107 Fig. 1 and Table I, p. 1110 strain D273-10B,
    Figs. 5–7 separate sidedness probes.
  support: supports
  snapshot_sha256: 3a79e166be55294fd307f979239f8ff75b32dee366389a09ae35a74e681fed20
  summary: The relative specific activities for kynurenine hydroxylase were 1.0 (mitochondria),
    0.43 (inner membrane), 5.6 (outer membrane) and 0.06 (rough microsomes). The inner-membrane
    complex III subunit and 29-kDa outer-membrane marker separated as expected. Protease
    and antibody orientation controls addressed other proteins.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: outer-proteomics
  kind: primary_source
  reference: PMID:16407407
  locator: Zahedi et al., sample isolation and Table 1 BNA4/YBL098w row, including
    MSF and BAC/SDS-PAGE columns.
  support: supports
  snapshot_sha256: 9f95c92d20a6e1c4558082c208b8a18e6a3e7358527407fdf8cc09414d56f961
  summary: Independent peptides from purified YPH499 outer-membrane vesicles identified
    Bna4 at 33% sequence coverage. The BAC/SDS-PAGE column is marked and the separate
    mitochondrial surface fraction column is blank.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: accessibility-data
  kind: primary_source
  reference: PMID:28658629 Table S2
  locator: Original mmc3.xlsx, Table S2G row 56, N56:W56, and S2I.
  support: supports
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  summary: The three mean treated/control abundance ratios at the gel slice of maximal
    untreated Bna4 signal were 0.555, 0.437 and 0.518 (SEM 0.032, 0.016 and 0.033;
    n=3 for each). This is cluster 4, outside the three compartment signatures. No
    Bna4 row was found in the original S2I peptide table.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: accessibility-method
  kind: primary_source
  reference: PMID:28658629 supplementary procedures
  locator: Figure S6A with its gel-slice selection and Protease accessibility assay,
    supplement PDF pp. 15, 25–26; main Figure 5A–C.
  support: supports
  snapshot_sha256: df6965a750e713388342d3af9b948647ad22b6f56b9e39c4fd3b8746dd1ad7e3
  summary: Untagged proteins in gradient-purified mitochondria were compared by SILAC
    in three independent replicates. Before trypsin/proteinase K the preparations
    were intact (S1), treated with digitonin (S2) or lysed with Triton X-100 (S3);
    M was the untreated comparator. Tom20/Tom22, Pam18/Mic12 and Mdm38/Tim44 calibrate
    the signature interpretations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: bna5-extract
  kind: primary_source
  reference: DOI:10.1016/S0014-5793(02)02585-1
  locator: Original printed pp. 97–101, §2, Table 1, Table 2 and §3.5; previous resolved
    occurrence.
  support: supports
  snapshot_sha256: affce6b53ab715e8441067368bc743e97de3f11fcc86c6977787cba875ad75d0
  summary: The existing W303 deletion/rescue evidence on edge-037 remains source-bound
    and restricted to DL-3-hydroxykynurenine in extracts; L-specific purified turnover
    and PLP dependence were not measured.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: s288c-bna5-preparation
  kind: primary_source
  reference: PMID:4266242
  locator: p. 1128, Materials and Methods, strain and kinetic preparation.
  support: supports
  snapshot_sha256: 27364deb9c42064eefe4d060927e94646408ae2c82a0e67ecbdab40d667975c7
  summary: The authors specify wild-type S288C and chromatographic fractionation of
    native extracts.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: s288c-bna5-enrichment
  kind: primary_source
  reference: PMID:4266242
  locator: p. 1130, Fig. 2 and Table 2, peak fraction 145.
  support: supports
  snapshot_sha256: 9fc089ab5372dd439ee2b00dd26d402a05ea5e2a2525ce2d43f622512240beb0
  summary: Wild-type S288C DEAE peak fraction 145 was enriched 76.3-fold. Apparent
    Km was 6.7 µM with L-3-hydroxykynurenine and 540 µM with L-kynurenine. The preparation
    was not sequence-identified.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: s288c-bna5-kinetics-plp
  kind: primary_source
  reference: PMID:4266242
  locator: p. 1131, Fig. 3A–B, Fig. 4 and Results.
  support: supports
  snapshot_sha256: a71f69c2e75e90556876593f889a029423decf3a1de3301394ecb1992de71c85
  summary: The S288C peak fraction converted L-3-hydroxykynurenine to 3-hydroxyanthranilate,
    monitored by increasing fluorescence. Separate assays followed anthranilate formation
    from L-kynurenine. The S288C fraction had initial activity without added pyridoxal
    phosphate. The rate then declined. With supplementation, product formation from
    L-3-hydroxykynurenine remained linear for 5–10 min and from L-kynurenine for over
    40 min. Neither cofactor occupancy nor a PLP Km was measured.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Wild-type S288C activity fraction 145 directly converts L-3-hydroxykynurenine
    to fluorescent 3-hydroxyanthranilate. The substrate and PLP observations now have
    preparation-specific evidence in the graph. The existing W303 genetic assignment
    and both open Bna1/Bna4 findings retain their scope.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  evidence_ids:
  - native
  - bna1-extract
  - cosmid-sequencing
  - cosmid-record
  - bna1-crystal
  - native-kmo
  - fraction-markers
  - outer-proteomics
  - accessibility-data
  - accessibility-method
  - bna5-extract
  - s288c-bna5-preparation
  - s288c-bna5-enrichment
  - s288c-bna5-kinetics-plp
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The original kinetic series used two defined L substrates in the same partially
    purified preparation, with separate product fluorescence traces in the presence
    and absence of added PLP. Its species, strain and purification are explicit. The
    graph independently retains gene deletion and rescue from the W303-derived strain
    series. Printed 1973 Methods, Table 2 and Figs. 2–4 distinguish the native S288C
    preparation, the L-substrate titration and the measured effect of added PLP. The
    2002 gene-specific assay used DL-3-hydroxykynurenine in cell extracts. The Bna1
    construct and Bna4 organellar evidence from the immediate predecessor remain relevant.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  evidence_ids:
  - native
  - bna1-extract
  - cosmid-sequencing
  - cosmid-record
  - bna1-crystal
  - native-kmo
  - fraction-markers
  - outer-proteomics
  - accessibility-data
  - accessibility-method
  - bna5-extract
  - s288c-bna5-preparation
  - s288c-bna5-enrichment
  - s288c-bna5-kinetics-plp
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The prior Bna5 deletion-and-rescue finding stays resolved. The independent
    L-specific-substrate and cofactor supplementation experiments improve evidence
    placement. The Bna1 structural allele and Bna4 catalytic face remain open with
    their unchanged actions.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  evidence_ids:
  - native
  - bna1-extract
  - cosmid-sequencing
  - cosmid-record
  - bna1-crystal
  - native-kmo
  - fraction-markers
  - outer-proteomics
  - accessibility-data
  - accessibility-method
  - bna5-extract
  - s288c-bna5-preparation
  - s288c-bna5-enrichment
  - s288c-bna5-kinetics-plp
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  evidence_ids:
  - projection
findings:
- finding_id: bna5-substrate
  issue_key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna5-substrate
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Available Bna5 extract assays are integrated with their experimental limits
  description: The W303-derived 2002 assay ties turnover of the racemic hydroxylated
    substrate to BNA5. Independent 1973 native S288C fractionation and kinetic assays
    establish L-3-hydroxykynurenine turnover, 3-hydroxyanthranilate formation and
    a PLP supplementation response. Gene identity in the chromatographic peak, D-substrate
    turnover and native cofactor occupancy remain unmeasured.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  field_paths:
  - mechanistic_edges[edge-037]
  evidence_ids:
  - native
  - bna5-extract
  - predecessor
  normalization_reason: The previously resolved gene-specific extract assignment is
    retained; the second preparation establishes complementary material and cofactor
    observations.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
  disposition_reason: The predecessor had already resolved the omitted extract evidence;
    the new work preserves the exact finding status and limitations.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-kynurenine-yeast-causal-graph
    finding_id: bna5-substrate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T011523Z-bna5-substrate-evidence-followup
    finding_id: bna5-substrate
- finding_id: bna1-structural-allele
  issue_key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna1-structural-allele
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The yeast rescue cosmid encodes Gly47 and both chains of the nickel-bound
    1ZVF construct contain Asp47
  description: The sequenced αS288C donor cosmid used in the 1998 functional rescue
    encodes the entire 177-residue P47096 sequence. W303-derived extracts establish
    BNA1-dependent 3-hydroxyanthranilate turnover. The independent pET28a crystal
    preparation contains Asp47 in both chains. Its yeast genomic donor, sequence provenance
    of Asp47 and in vivo metal occupancy remain unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  field_paths:
  - mechanistic_edges[edge-012]
  - mechanistic_edges[edge-013]
  - mechanistic_edges[edge-028]
  - mechanistic_edges[cofactor-aad2d86e86e3]
  evidence_ids:
  - native
  - bna1-extract
  - cosmid-sequencing
  - cosmid-record
  - bna1-crystal
  - predecessor
  normalization_reason: A sequenced parent cosmid, a deletion/rescue assay, a coordinate
    difference and a metal measurement in a nickel-purified sample support different
    claims.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-kynurenine-yeast-causal-graph
    finding_id: bna1-structural-allele
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T011523Z-bna5-substrate-evidence-followup
    finding_id: bna1-structural-allele
  disposition_reason: The functional clone donor is identified and the crystal discrepancy
    is verified at residue level. The structural allele donor and native metal requirement
    remain open.
- finding_id: bna4-compartment
  issue_key: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde-20261212-bna4-compartment
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Native organelle and protease data support Bna4 outer-membrane localization
    while its catalytic face remains unresolved
  description: S288c mitochondria had hydroxylase activity, D273-10B activity enriched
    in outer membranes, and YPH499 outer-membrane vesicles contained Bna4 peptides.
    Endogenous Bna4 partly depleted after proteolysis of intact mitochondria but entered
    cluster 4 in three-condition profiling. These preparations did not localize the
    catalytic site or measure transfer of the substrate or product.
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  field_paths:
  - mechanistic_edges[edge-015]
  - mechanistic_edges[location-815c04a28bf2]
  - mechanistic_edges[bna7-to-bna4]
  - mechanistic_edges[bna4-to-bna5]
  evidence_ids:
  - native
  - native-kmo
  - fraction-markers
  - outer-proteomics
  - accessibility-data
  - accessibility-method
  - predecessor
  normalization_reason: Mitochondrial activity, outer-membrane protein identification
    and intact-organelle protease response are separately supported. Cluster 4 gives
    no site-specific orientation.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-kynurenine-yeast-causal-graph
    finding_id: bna4-compartment
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T011523Z-bna5-substrate-evidence-followup
    finding_id: bna4-compartment
  disposition_reason: The new assays narrow the compartment evidence to native organelle
    activity and protein-level accessibility. Neither the physiological catalytic
    face nor metabolite transport is experimentally localized.
actions:
- action_id: resolve-bna1-structural-allele
  description: Identify the yeast donor or contemporaneous insert sequence for the
    separate 1ZVF Asp47 clone and seek native iron occupancy or metal-dependence evidence
    for the Gly47 protein. Preserve the original pEJ103 sequence and functional rescue
    as separate evidence.
  finding_ids:
  - bna1-structural-allele
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
- action_id: resolve-bna4-compartment
  description: Seek an identified catalytic-domain peptide, epitope or substrate-access
    assay in sided intact yeast membranes with appropriate barrier and lysis controls.
    Establish substrate or product passage separately before asserting direct material
    transfer.
  finding_ids:
  - bna4-compartment
  target_ids:
  - gomodel:YeastPathways_PWY-5651
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
limitations:
- The 1998 mixed extracts did not measure purified Bna1 kinetics, dissolved oxygen
  uptake, product protonation or the exact W303 allele. Fig. 3C identifies the centromeric
  rescue but the graph and caption give different segregant numbers.
- The separate 2006 clone came from unspecified yeast genomic DNA. Its 2.4 Å structure
  and metal panel characterize the nickel-purified recombinant sample. Native physiological
  metal occupancy and the origin of Asp47 remain unresolved.
- Native S288c mitochondrial activity and D273-10B fractionation were not BNA4 deletion
  experiments. The 2006 proteomics MSF cell is blank. The 2017 protein-level Bna4
  signal did not identify an active-site peptide or the compartment facing the active
  site. Both flanking pathway relations remain biochemical ordering.
- The S288C DEAE peak was partially purified. Neither its molecular attribution to
  Bna5, absolute substrate enantioselectivity nor native PLP occupancy follows from
  the activity, response to supplementation or two L-substrate titrations. The W303
  genetic assay used a racemic hydroxylated reagent.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T011523Z-bna5-substrate-evidence-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
