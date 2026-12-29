# Scientific successor review of thiamine biosynthesis

- Review: 20261215T214147Z-thiamine-biosynthesis-knowledge-level
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The single-intact-paralog growth and HMP rescue support a genetic role upstream of HMP. Specific protein-bound substrate inputs, HMP-P chemistry and iron are assigned to Thi13 by similarity to Thi5. The deposits distinguish both yeast proteins. Thi20 and Thi21 accept the modeled HMP-P. The material link to each kinase depends on assigning the particular source reaction and product to Thi13. The whole-cell genetic experiment did not measure either transfer.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-17 | data/pathways/thiamine-biosynthesis.yaml | maintained | thiamine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-17 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-17 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-17 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-17.

The single-intact-paralog growth and HMP rescue support a genetic role upstream of HMP. Specific protein-bound substrate inputs, HMP-P chemistry and iron are assigned to Thi13 by similarity to Thi5. The deposits distinguish both yeast proteins. Thi20 and Thi21 accept the modeled HMP-P. The material link to each kinase depends on assigning the particular source reaction and product to Thi13. The whole-cell genetic experiment did not measure either transfer.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-17.

The genotype and growth comparison places THI13 upstream of HMP in the aerobic pathway. The source-specific qualifier records the RNA measurements in the same single-intact-paralog background. Three deposited yeast Thi5 structures identify their expressed constructs and localize PLP in two structures. Table 1 identifies the strains and Figure 7 compares their growth. Table 5 normalizes the hybridization signal within each strain. The deposited sequences and atom records identify the engineered Thi5 proteins. Their native-reference comparison with Thi13 preserves distinct protein identities.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-17.

The pathway page and KGX export now distinguish 7 indirect assignments as predictions. Growth and HMP rescue establish a gene-specific pathway role. Full chemical turnover by isolated Thi13 remains open. Both other predecessor findings retain their source-bound scope.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-17.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### thi13-net-chemistry: THI13 supports the aerobic HMP branch while its complete enzyme chemistry remains unresolved

major / open / confirmed; issue key: thiamin-yeast-20261211-thi13-net-chemistry.

The triple mutant retaining THI13 grew comparably to BY4705 without thiamin under the conditions of Figure 7. HMP rescued the quadruple mutant. The engineered Thi5 structural comparators retain Met37 or SeMet37 where Thi13 has Ile37. Purified Thi13 products, bound metal, oxygen and electron balance, and coefficients remain unresolved.

### adt-conversion: The yeast enzyme and physiological steps connecting ADT to thiazole phosphate remain unresolved

major / open / confirmed; issue key: thiamin-yeast-20261211-adt-conversion.

A snake-venom pyrophosphatase cleaved ADT isolated from recombinant yeast Thi4 to AMP and a carboxylated thiazole phosphate. The coupled assay detected thiochrome phosphate after oxidation. These measurements establish the chemical cleavage in vitro. The yeast enzyme, the physiological sequence leading to the decarboxylated product and any cellular CO2-release step remain unresolved.

### cytosolic-tmp-phosphatase: The physiological contribution of cytosolic Cto1 to de novo TMP hydrolysis remains unresolved

major / open / confirmed; issue key: thiamin-yeast-20261211-cytosolic-tmp-phosphatase.

Tagged Cto1 localizes to the cytosol in six atlas conditions. Recombinant yeast Cto1 hydrolyzes TMP in separate Mg²⁺ and Mn²⁺ assays. BY4741 cells lacking Cto1 showed no significant TMP accumulation in the tested condition. The direct native contribution of Cto1 or another phosphatase to de novo flux still requires evidence.

## Recommended Actions And Acceptance Checks

### resolve-thi13-net-chemistry

Seek direct measurements on sequence-identified Thi13 for substrates, products and redox stoichiometry. Retain the established aerobic genetic phenotype and the separately measured Thi5 structures.

- Inspect exact source, organism, protein and experimental preparation for any new mechanistic assignment.
- Record supported chemistry and remaining uncertainty through native curation, regenerate projections, pass required gates and save a successor scientific review.

### resolve-adt-conversion

Seek direct measurements of ADT cleavage and thiazole-phosphate formation with a defined yeast preparation. Establish which yeast proteins and products participate and where decarboxylation occurs.

- Inspect exact source, organism, protein and experimental preparation for any new mechanistic assignment.
- Record supported chemistry and remaining uncertainty through native curation, regenerate projections, pass required gates and save a successor scientific review.

### resolve-cytosolic-tmp-phosphatase

Find direct organism-specific evidence linking Cto1 or another phosphatase to de novo TMP turnover in living yeast. Preserve the independently measured cytosolic distribution, the recombinant metal assay results and the separate Pho3 salvage reaction.

- Inspect exact source, organism, protein and experimental preparation for any new mechanistic assignment.
- Record supported chemistry and remaining uncertainty through native curation, regenerate projections, pass required gates and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/thiamine-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 100 top-level edges, 0 detailed contexts, and 45 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T184330Z-yeast-thiamine-cto1-localization/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The pathway page and KGX export now distinguish 7 indirect assignments as predictions. Growth and HMP rescue establish a gene-specific pathway role. Full chemical turnover by isolated Thi13 remains open. Both other predecessor findings retain their source-bound scope. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-17; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The genotype and growth comparison places THI13 upstream of HMP in the aerobic pathway. The source-specific qualifier records the RNA measurements in the same single-intact-paralog background. Three deposited yeast Thi5 structures identify their expressed constructs and localize PLP in two structures. |
| cto1-tagged-location | PMID:24150937 https://www.weizmann.ac.il/molgen/loqate/downloads; Proteome Summary workbook, Sheet1 header and row 2586, A/B and F/K/P/U/V/AA. | supports | The YCR015C fluorescence strain has a cytosol assignment in control medium, three environmental stresses and the two further genetic conditions. |
| cto1-microscopy-design | DOI:10.1093/nar/gkt933; Original atlas publication, p. D726, GFP collection and quantitative fluorescence. | supports | The atlas used C-terminal GFP fusions under natural promoters. Protein distribution can be interpreted independently of enzymatic activity. |
| cto1-metal-activation | DOI:10.1074/jbc.M115.657916 supplemental material; Publisher supplement, Tables 5–6, pp. 9, 12–13: row 9 YCR015C, column headings and footnotes. | supports | Substrate kinetics and separate Mg²⁺ and Mn²⁺ titrations establish recombinant TMP hydrolysis under each assay condition. Native occupancy and binding stoichiometry remain unresolved. |
| cto1-deletion-data | DOI:10.1074/jbc.M115.657916 supplemental material; Publisher supplement, figure legend p. 2 and Figure 2 p. 4. | supports | Three independent BY4741 and ycr015c deletion cultures were assessed by HPLC. The authors report no significant rise in TMP; the plotted whole-cell concentrations do not assign physiological flux. |
| cto1-cellular-assay | PMID:26071590; Methods: HPLC determination of thiamine and its phosphates; YCR015C Results and Fig. 2. | supports | The recombinant assays used an affinity-purified bacterial expression product. The separate identified yeast deletion comparison used defined medium without thiamine. |
| thi4-bound-adt | PMID:16734458; Original Figure 1a–d. Thi4-bound metabolites and purified peak A, NMR and negative-ion MS. | supports | Recombinant yeast Thi4 released four peaks on denaturation. Purified peak A gave the adenylated thiazole spectral assignment, with ions at m/z 595 and 297. |
| adt-assay-cleavage | PMID:16734458; Original Figure 2a–c. Compare the paired UV traces in 2b with the separate coupled fluorescence analysis in 2c. | supports | Added nucleotide pyrophosphatase consumed isolated ADT and produced peaks labeled AMP and compound 3, the carboxylated thiazole phosphate. The no-enzyme control retained ADT. ThiE, HMP-PP and oxidation yielded a thiochrome-phosphate readout with low background in the no-HMP-PP control. |
| adt-assay-preparations | DOI:10.1021/ja061413o.s001; Supporting information pp. S1–S2, sections A–H. The purified compound A assay in section G refers to the enzyme and control in section C. | supports | Full-length yeast Thi4 was expressed in E. coli BL21(DE3). The cleavage reaction used a commercial snake-venom nucleotide pyrophosphatase. The authors describe a magnesium-only control and a separate reagent-only analysis. |
| thi4-crystal-product | PMID:16734458; Original Figure 3a–b, bound compound 2 and composite omit density. | supports | The ligand is positioned beside Arg301. The density supports the carboxylated thiazole moiety of the intact Thi4-bound adenylated product. |
| thi4-2gjc-assembly | DOI:10.2210/pdb2gjc/pdb; 2GJC deposited mmCIF, gene-source strain, expression host, _struct_ref_seq, AHZ, AC1/AC2 binding sites and biological assembly 1. | supports | 2GJC identifies S288C Thi4 and E. coli expression. The two deposited protein chains match P32318. Both have a site for AHZ, and the author-defined biological assembly is an octamer. These are structural observations on the crystal preparation. |
| thi13-only-aerobic-phenotype | PMID:12777485; Table 1, p. 1448, BY4705 and RWY11–RWY16. Figure 7a–c, p. 1455, genotype key and aerobic growth on supplemented media. | supports | RWY11 retains THI13 as its sole intact family member. With pyridoxine and no thiamin, RWY11 grew comparably to BY4705. The quadruple mutant RWY15 grew minimally. Adding hydroxymethylpyrimidine restored RWY15 growth. |
| thi13-only-rna-response | PMID:12777485; Table 5, p. 1456, RWY11 column. Slot-blot hybridization and PhosphorImager normalization in the adjacent text. | supports | With only THI13 intact, the normalized hybridizing mRNA signal was 100 without thiamin, 7 with thiamin, 8 with HMP and 40 with HET. Percentages use the unsupplemented signal for the same strain; they do not compare absolute transcript levels between strains. |
| thi5-comparator-4h65 | DOI:10.2210/pdb4h65/pdb; PDBx/mmCIF _entity_poly, _struct_ref_seq_dif, _atom_site and _struct_conn. Author residue and chain identifiers. | supports | The SeMet-labelled preparation has selenomethionine at residue 37 in chains A and B. Its polymer sequence contains K240S, E241G and Q317T relative to reviewed Thi5 and a C-terminal hexahistidine tag. |
| thi5-comparator-4h67 | DOI:10.2210/pdb4h67/pdb; PDBx/mmCIF _entity_poly, _struct_ref_seq_dif, _atom_site and _struct_conn. Author residue and chain identifiers. | supports | All eight chains retain Met37 and the deposited polymer carries K240S, E241G and Q317T relative to Thi5, plus a C-terminal hexahistidine tag. PLP is modeled in author chain B. |
| thi5-comparator-4h6d | DOI:10.2210/pdb4h6d/pdb; PDBx/mmCIF _entity_poly, _struct_ref_seq_dif, _atom_site and _struct_conn. Author residue and chain identifiers. | supports | The PLP-soaked crystal has Met37 in all eight chains, E101K, D102S and Q317T relative to Thi5, and a C-terminal hexahistidine tag. The deposit links PLP to Lys62 in author chains A, B, E and H. |

## Limits And Additional Notes

- The LoQAtE evidence is a protein-level localization call on the GFP fusion. Raw image fields for this exact strain were not inspected.
- The Cto1 construct donor allele, resting cellular metal occupancy and fractional contribution to in vivo pathway flux are unmeasured.
- The thiamine pool data concern one growth condition. Growth and transcript measurements on RWY11 establish the in vivo contribution and regulation of its single intact paralog. They leave the molecular turnover of purified Thi13 unmeasured.
- Neither the heterologous cleavage reaction nor the crystal ligand identifies an endogenous yeast ADT hydrolase or directly measures CO2 release. The second HPLC experiment measures thiochrome phosphate following coupling and oxidation.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-thiamine-biosynthesis-knowledge-level
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of thiamine biosynthesis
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
summary: The single-intact-paralog growth and HMP rescue support a genetic role upstream
  of HMP. Specific protein-bound substrate inputs, HMP-P chemistry and iron are assigned
  to Thi13 by similarity to Thi5. The deposits distinguish both yeast proteins. Thi20
  and Thi21 accept the modeled HMP-P. The material link to each kinase depends on
  assigning the particular source reaction and product to Thi13. The whole-cell genetic
  experiment did not measure either transfer.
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
  - path: data/pathways/thiamine-biosynthesis.yaml
    sha256: cfd53cf30c42f511cb95106a9cdc960e4fd3553c8d788bd76fd1f1920acb601a
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T184330Z-yeast-thiamine-cto1-localization/review.yaml
    sha256: 88c95c2cf555b670579bad18dbe4e9ae9f52bc1eed2c1d12b21a4a942c2e2698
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
- target_id: gomodel:YeastPathways_PWY3O-17
  path: data/pathways/thiamine-biosynthesis.yaml
  label: thiamine biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-17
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
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/thiamine-biosynthesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: cfd53cf30c42f511cb95106a9cdc960e4fd3553c8d788bd76fd1f1920acb601a
  summary: The current native record has 100 top-level edges, 0 detailed contexts,
    and 45 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T184330Z-yeast-thiamine-cto1-localization/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 88c95c2cf555b670579bad18dbe4e9ae9f52bc1eed2c1d12b21a4a942c2e2698
  summary: The pathway page and KGX export now distinguish 7 indirect assignments
    as predictions. Growth and HMP rescue establish a gene-specific pathway role.
    Full chemical turnover by isolated Thi13 remains open. Both other predecessor
    findings retain their source-bound scope.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-17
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
  summary: The genotype and growth comparison places THI13 upstream of HMP in the
    aerobic pathway. The source-specific qualifier records the RNA measurements in
    the same single-intact-paralog background. Three deposited yeast Thi5 structures
    identify their expressed constructs and localize PLP in two structures.
- evidence_id: cto1-tagged-location
  kind: database
  reference: PMID:24150937 https://www.weizmann.ac.il/molgen/loqate/downloads
  locator: Proteome Summary workbook, Sheet1 header and row 2586, A/B and F/K/P/U/V/AA.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: The YCR015C fluorescence strain has a cytosol assignment in control medium,
    three environmental stresses and the two further genetic conditions.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cto1-microscopy-design
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Original atlas publication, p. D726, GFP collection and quantitative fluorescence.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas used C-terminal GFP fusions under natural promoters. Protein
    distribution can be interpreted independently of enzymatic activity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cto1-metal-activation
  kind: primary_source
  reference: DOI:10.1074/jbc.M115.657916 supplemental material
  locator: 'Publisher supplement, Tables 5–6, pp. 9, 12–13: row 9 YCR015C, column
    headings and footnotes.'
  snapshot_sha256: faf9a10cb04812ad4a33664e0715d8be507ba9fc3df914434062617c7ac6b43b
  support: supports
  summary: Substrate kinetics and separate Mg²⁺ and Mn²⁺ titrations establish recombinant
    TMP hydrolysis under each assay condition. Native occupancy and binding stoichiometry
    remain unresolved.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cto1-deletion-data
  kind: primary_source
  reference: DOI:10.1074/jbc.M115.657916 supplemental material
  locator: Publisher supplement, figure legend p. 2 and Figure 2 p. 4.
  snapshot_sha256: faf9a10cb04812ad4a33664e0715d8be507ba9fc3df914434062617c7ac6b43b
  support: supports
  summary: Three independent BY4741 and ycr015c deletion cultures were assessed by
    HPLC. The authors report no significant rise in TMP; the plotted whole-cell concentrations
    do not assign physiological flux.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cto1-cellular-assay
  kind: primary_source
  reference: PMID:26071590
  locator: 'Methods: HPLC determination of thiamine and its phosphates; YCR015C Results
    and Fig. 2.'
  snapshot_sha256: 973ac481b87ca0eebefd4a72fb4f2da2d16224bb923c2b072a64d382970365b4
  support: supports
  summary: The recombinant assays used an affinity-purified bacterial expression product.
    The separate identified yeast deletion comparison used defined medium without
    thiamine.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi4-bound-adt
  kind: primary_source
  reference: PMID:16734458
  locator: Original Figure 1a–d. Thi4-bound metabolites and purified peak A, NMR and
    negative-ion MS.
  snapshot_sha256: c7b5bdc0a6661691bd445a6e02e9b604925ed75ea2cc9e6f5c0280fafac9b40d
  support: supports
  summary: Recombinant yeast Thi4 released four peaks on denaturation. Purified peak
    A gave the adenylated thiazole spectral assignment, with ions at m/z 595 and 297.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: adt-assay-cleavage
  kind: primary_source
  reference: PMID:16734458
  locator: Original Figure 2a–c. Compare the paired UV traces in 2b with the separate
    coupled fluorescence analysis in 2c.
  snapshot_sha256: 99fd5838554650dcbcb9cf132ce27279187993bbe013928dac2617cd7990dc1a
  support: supports
  summary: Added nucleotide pyrophosphatase consumed isolated ADT and produced peaks
    labeled AMP and compound 3, the carboxylated thiazole phosphate. The no-enzyme
    control retained ADT. ThiE, HMP-PP and oxidation yielded a thiochrome-phosphate
    readout with low background in the no-HMP-PP control.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: adt-assay-preparations
  kind: primary_source
  reference: DOI:10.1021/ja061413o.s001
  locator: Supporting information pp. S1–S2, sections A–H. The purified compound A
    assay in section G refers to the enzyme and control in section C.
  snapshot_sha256: 81d2238e818bcf5479243f2ad2234e5804274b690b03a11cc22f135f78927f0b
  support: supports
  summary: Full-length yeast Thi4 was expressed in E. coli BL21(DE3). The cleavage
    reaction used a commercial snake-venom nucleotide pyrophosphatase. The authors
    describe a magnesium-only control and a separate reagent-only analysis.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi4-crystal-product
  kind: primary_source
  reference: PMID:16734458
  locator: Original Figure 3a–b, bound compound 2 and composite omit density.
  snapshot_sha256: b913efd26cdcff211567901de96627997ff974439759354d6e7312b3de29f2c5
  support: supports
  summary: The ligand is positioned beside Arg301. The density supports the carboxylated
    thiazole moiety of the intact Thi4-bound adenylated product.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi4-2gjc-assembly
  kind: primary_source
  reference: DOI:10.2210/pdb2gjc/pdb
  locator: 2GJC deposited mmCIF, gene-source strain, expression host, _struct_ref_seq,
    AHZ, AC1/AC2 binding sites and biological assembly 1.
  snapshot_sha256: e9ecd8716808c11d71c5a55345a1aa52b24146a6e66bfa1636efc55a47804078
  support: supports
  summary: 2GJC identifies S288C Thi4 and E. coli expression. The two deposited protein
    chains match P32318. Both have a site for AHZ, and the author-defined biological
    assembly is an octamer. These are structural observations on the crystal preparation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi13-only-aerobic-phenotype
  kind: primary_source
  reference: PMID:12777485
  locator: Table 1, p. 1448, BY4705 and RWY11–RWY16. Figure 7a–c, p. 1455, genotype
    key and aerobic growth on supplemented media.
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
  summary: RWY11 retains THI13 as its sole intact family member. With pyridoxine and
    no thiamin, RWY11 grew comparably to BY4705. The quadruple mutant RWY15 grew minimally.
    Adding hydroxymethylpyrimidine restored RWY15 growth.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi13-only-rna-response
  kind: primary_source
  reference: PMID:12777485
  locator: Table 5, p. 1456, RWY11 column. Slot-blot hybridization and PhosphorImager
    normalization in the adjacent text.
  snapshot_sha256: 0f2513979b7458a4a5f09c2e2f5a8daa859fc2dc6c6e784b7dc1f99edfbfe2cf
  support: supports
  summary: With only THI13 intact, the normalized hybridizing mRNA signal was 100
    without thiamin, 7 with thiamin, 8 with HMP and 40 with HET. Percentages use the
    unsupplemented signal for the same strain; they do not compare absolute transcript
    levels between strains.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi5-comparator-4h65
  kind: primary_source
  reference: DOI:10.2210/pdb4h65/pdb
  locator: PDBx/mmCIF _entity_poly, _struct_ref_seq_dif, _atom_site and _struct_conn.
    Author residue and chain identifiers.
  snapshot_sha256: b6c5be5dc4cea9617a635ad4d5ce7939e1596eb5abd1c61673fe87e4089c99a5
  support: supports
  summary: The SeMet-labelled preparation has selenomethionine at residue 37 in chains
    A and B. Its polymer sequence contains K240S, E241G and Q317T relative to reviewed
    Thi5 and a C-terminal hexahistidine tag.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi5-comparator-4h67
  kind: primary_source
  reference: DOI:10.2210/pdb4h67/pdb
  locator: PDBx/mmCIF _entity_poly, _struct_ref_seq_dif, _atom_site and _struct_conn.
    Author residue and chain identifiers.
  snapshot_sha256: 07d2794debb860b2292f4de35bcde56bb805771a21f8a4b46a0d7da09599bf60
  support: supports
  summary: All eight chains retain Met37 and the deposited polymer carries K240S,
    E241G and Q317T relative to Thi5, plus a C-terminal hexahistidine tag. PLP is
    modeled in author chain B.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: thi5-comparator-4h6d
  kind: primary_source
  reference: DOI:10.2210/pdb4h6d/pdb
  locator: PDBx/mmCIF _entity_poly, _struct_ref_seq_dif, _atom_site and _struct_conn.
    Author residue and chain identifiers.
  snapshot_sha256: 96efe504823d067ef1e9b267ef5818baa68f1465cccdbd093b77f7c386f073f1
  support: supports
  summary: The PLP-soaked crystal has Met37 in all eight chains, E101K, D102S and
    Q317T relative to Thi5, and a C-terminal hexahistidine tag. The deposit links
    PLP to Lys62 in author chains A, B, E and H.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The single-intact-paralog growth and HMP rescue support a genetic role
    upstream of HMP. Specific protein-bound substrate inputs, HMP-P chemistry and
    iron are assigned to Thi13 by similarity to Thi5. The deposits distinguish both
    yeast proteins. Thi20 and Thi21 accept the modeled HMP-P. The material link to
    each kinase depends on assigning the particular source reaction and product to
    Thi13. The whole-cell genetic experiment did not measure either transfer.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - native
  - cto1-tagged-location
  - cto1-microscopy-design
  - cto1-metal-activation
  - cto1-deletion-data
  - cto1-cellular-assay
  - thi4-bound-adt
  - adt-assay-cleavage
  - adt-assay-preparations
  - thi4-crystal-product
  - thi4-2gjc-assembly
  - thi13-only-aerobic-phenotype
  - thi13-only-rna-response
  - thi5-comparator-4h65
  - thi5-comparator-4h67
  - thi5-comparator-4h6d
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The genotype and growth comparison places THI13 upstream of HMP in the
    aerobic pathway. The source-specific qualifier records the RNA measurements in
    the same single-intact-paralog background. Three deposited yeast Thi5 structures
    identify their expressed constructs and localize PLP in two structures. Table
    1 identifies the strains and Figure 7 compares their growth. Table 5 normalizes
    the hybridization signal within each strain. The deposited sequences and atom
    records identify the engineered Thi5 proteins. Their native-reference comparison
    with Thi13 preserves distinct protein identities.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - native
  - cto1-tagged-location
  - cto1-microscopy-design
  - cto1-metal-activation
  - cto1-deletion-data
  - cto1-cellular-assay
  - thi4-bound-adt
  - adt-assay-cleavage
  - adt-assay-preparations
  - thi4-crystal-product
  - thi4-2gjc-assembly
  - thi13-only-aerobic-phenotype
  - thi13-only-rna-response
  - thi5-comparator-4h65
  - thi5-comparator-4h67
  - thi5-comparator-4h6d
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The pathway page and KGX export now distinguish 7 indirect assignments
    as predictions. Growth and HMP rescue establish a gene-specific pathway role.
    Full chemical turnover by isolated Thi13 remains open. Both other predecessor
    findings retain their source-bound scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - native
  - cto1-tagged-location
  - cto1-microscopy-design
  - cto1-metal-activation
  - cto1-deletion-data
  - cto1-cellular-assay
  - thi4-bound-adt
  - adt-assay-cleavage
  - adt-assay-preparations
  - thi4-crystal-product
  - thi4-2gjc-assembly
  - thi13-only-aerobic-phenotype
  - thi13-only-rna-response
  - thi5-comparator-4h65
  - thi5-comparator-4h67
  - thi5-comparator-4h6d
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  evidence_ids:
  - projection
findings:
- finding_id: thi13-net-chemistry
  issue_key: thiamin-yeast-20261211-thi13-net-chemistry
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: THI13 supports the aerobic HMP branch while its complete enzyme chemistry
    remains unresolved
  description: The triple mutant retaining THI13 grew comparably to BY4705 without
    thiamin under the conditions of Figure 7. HMP rescued the quadruple mutant. The
    engineered Thi5 structural comparators retain Met37 or SeMet37 where Thi13 has
    Ile37. Purified Thi13 products, bound metal, oxygen and electron balance, and
    coefficients remain unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - cto1-tagged-location
  - cto1-microscopy-design
  - cto1-metal-activation
  - cto1-deletion-data
  - cto1-cellular-assay
  - thi4-bound-adt
  - adt-assay-cleavage
  - adt-assay-preparations
  - thi4-crystal-product
  - thi4-2gjc-assembly
  - thi13-only-aerobic-phenotype
  - thi13-only-rna-response
  - thi5-comparator-4h65
  - thi5-comparator-4h67
  - thi5-comparator-4h6d
  - predecessor
  normalization_reason: The direct genotype and growth comparison establishes pathway
    participation. The deposited structural measurements identify Thi5 constructs.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101113Z-thiamin-yeast-causal-graph
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-thiamin-primary-followup
    finding_id: thi13-net-chemistry
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-thiamine-cto1-localization
    finding_id: thi13-net-chemistry
- finding_id: adt-conversion
  issue_key: thiamin-yeast-20261211-adt-conversion
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The yeast enzyme and physiological steps connecting ADT to thiazole phosphate
    remain unresolved
  description: A snake-venom pyrophosphatase cleaved ADT isolated from recombinant
    yeast Thi4 to AMP and a carboxylated thiazole phosphate. The coupled assay detected
    thiochrome phosphate after oxidation. These measurements establish the chemical
    cleavage in vitro. The yeast enzyme, the physiological sequence leading to the
    decarboxylated product and any cellular CO2-release step remain unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - cto1-tagged-location
  - cto1-microscopy-design
  - cto1-metal-activation
  - cto1-deletion-data
  - cto1-cellular-assay
  - thi4-bound-adt
  - adt-assay-cleavage
  - adt-assay-preparations
  - thi4-crystal-product
  - thi4-2gjc-assembly
  - thi13-only-aerobic-phenotype
  - thi13-only-rna-response
  - thi5-comparator-4h65
  - thi5-comparator-4h67
  - thi5-comparator-4h6d
  - predecessor
  normalization_reason: The primary chromatograms and deposited structure establish
    product identity and reagent-specific cleavage. Native yeast catalytic attribution
    and component order still require independent evidence.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101113Z-thiamin-yeast-causal-graph
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-thiamin-primary-followup
    finding_id: adt-conversion
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-thiamine-cto1-localization
    finding_id: adt-conversion
- finding_id: cytosolic-tmp-phosphatase
  issue_key: thiamin-yeast-20261211-cytosolic-tmp-phosphatase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The physiological contribution of cytosolic Cto1 to de novo TMP hydrolysis
    remains unresolved
  description: Tagged Cto1 localizes to the cytosol in six atlas conditions. Recombinant
    yeast Cto1 hydrolyzes TMP in separate Mg²⁺ and Mn²⁺ assays. BY4741 cells lacking
    Cto1 showed no significant TMP accumulation in the tested condition. The direct
    native contribution of Cto1 or another phosphatase to de novo flux still requires
    evidence.
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - cto1-tagged-location
  - cto1-microscopy-design
  - cto1-metal-activation
  - cto1-deletion-data
  - cto1-cellular-assay
  - thi4-bound-adt
  - adt-assay-cleavage
  - adt-assay-preparations
  - thi4-crystal-product
  - thi4-2gjc-assembly
  - thi13-only-aerobic-phenotype
  - thi13-only-rna-response
  - thi5-comparator-4h65
  - thi5-comparator-4h67
  - thi5-comparator-4h6d
  - predecessor
  normalization_reason: The earlier uncertainty about tagged Cto1 localization has
    been resolved. Whole-cell concentration data and purified-enzyme activation leave
    the physiological assignment open.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101113Z-thiamin-yeast-causal-graph
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-thiamin-primary-followup
    finding_id: cytosolic-tmp-phosphatase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-thiamine-cto1-localization
    finding_id: cytosolic-tmp-phosphatase
actions:
- action_id: resolve-thi13-net-chemistry
  description: Seek direct measurements on sequence-identified Thi13 for substrates,
    products and redox stoichiometry. Retain the established aerobic genetic phenotype
    and the separately measured Thi5 structures.
  finding_ids:
  - thi13-net-chemistry
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact source, organism, protein and experimental preparation for any new
    mechanistic assignment.
  - Record supported chemistry and remaining uncertainty through native curation,
    regenerate projections, pass required gates and save a successor scientific review.
- action_id: resolve-adt-conversion
  description: Seek direct measurements of ADT cleavage and thiazole-phosphate formation
    with a defined yeast preparation. Establish which yeast proteins and products
    participate and where decarboxylation occurs.
  finding_ids:
  - adt-conversion
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact source, organism, protein and experimental preparation for any new
    mechanistic assignment.
  - Record supported chemistry and remaining uncertainty through native curation,
    regenerate projections, pass required gates and save a successor scientific review.
- action_id: resolve-cytosolic-tmp-phosphatase
  description: Find direct organism-specific evidence linking Cto1 or another phosphatase
    to de novo TMP turnover in living yeast. Preserve the independently measured cytosolic
    distribution, the recombinant metal assay results and the separate Pho3 salvage
    reaction.
  finding_ids:
  - cytosolic-tmp-phosphatase
  target_ids:
  - gomodel:YeastPathways_PWY3O-17
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact source, organism, protein and experimental preparation for any new
    mechanistic assignment.
  - Record supported chemistry and remaining uncertainty through native curation,
    regenerate projections, pass required gates and save a successor scientific review.
limitations:
- The LoQAtE evidence is a protein-level localization call on the GFP fusion. Raw
  image fields for this exact strain were not inspected.
- The Cto1 construct donor allele, resting cellular metal occupancy and fractional
  contribution to in vivo pathway flux are unmeasured.
- The thiamine pool data concern one growth condition. Growth and transcript measurements
  on RWY11 establish the in vivo contribution and regulation of its single intact
  paralog. They leave the molecular turnover of purified Thi13 unmeasured.
- Neither the heterologous cleavage reaction nor the crystal ligand identifies an
  endogenous yeast ADT hydrolase or directly measures CO2 release. The second HPLC
  experiment measures thiochrome phosphate following coupling and oxidation.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T184330Z-yeast-thiamine-cto1-localization
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
