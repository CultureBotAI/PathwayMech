# Scientific successor review of carnitine shuttle

- Review: 20261215T214147Z-yeast-carnitine-shuttle-native-fractions
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Separated reaction product and organellar fractions support forward Cat2 activity in oleate-grown yeast. Galactose-grown historical strains distinguish loss of mitochondrial Cat2 from residual extract activity that lacks an identified catalyst. The Yat1 sidedness, Yat2 catalysis, and membrane-transfer findings remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4 | data/pathways/carnitine-shuttle.yaml | maintained | carnitine shuttle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4.

Separated reaction product and organellar fractions support forward Cat2 activity in oleate-grown yeast. Galactose-grown historical strains distinguish loss of mitochondrial Cat2 from residual extract activity that lacks an identified catalyst. The Yat1 sidedness, Yat2 catalysis, and membrane-transfer findings remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4.

Elgersma detected radiolabeled acetylcarnitine after separation from labeled acetyl-CoA. Wild-type organellar markers and the YCAT deletion link activity to Cat2 in oleate-grown BJ1991. In PSY 142, Kispál measured fraction activity and cellular acetylcarnitine and compared mitochondrial immunoreactivity between parental and disrupted cells. The two original papers distinguish organelle-resolved forward activity from the formal mitochondrial reverse reaction. The 2004 JBC article and its author’s dissertation document one FY23 control experiment. The 1993 DL1 paper’s retained Results specify the intact-to-lysed ratios, with explicit leakage and import-model limitations. The independent 2016 detection bound and the original FY23 growth and localization evidence remain applicable in their respective preparations.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-4.

Carry all three findings forward. A CAT2 disruption, cytosolic residual, or no-signal FY23 background does not isolate Yat2 catalysis. Approximately 20% of the in vitro-translated label remained bound after two washes. The DL1 fraction ratios cannot identify the orientation of native Yat1. Product formation in isolated fractions does not identify the route across an intact peroxisomal or mitochondrial outer membrane.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### yat2-catalysis: Cytosolic Yat2 and its conditional shuttle role are established, while direct catalysis remains unresolved

major / open / confirmed; issue key: carnitine-shuttle-20261212-yat2-catalysis.

The FY23 deletion reduces total extract activity. A later same-laboratory thesis reports negative spectrophotometric and ES-MS assays, with underlying results unshown. In Table 4 the CEN.PK wild-type and P58R constructs and the ethanol-grown cat2Δ yat1Δ YAT2 strain are below 0.01 µmol per mg protein per minute. Two independent GFP designs place the protein in the cytosol. Direct turnover remains unassigned. An additional galactose-grown FY23 cat2 deletion retaining both Yat genes gave no detectable endogenous transferase in an empty-vector control. Galactose-grown PSY 142 retained cytosolic activity after CAT disruption. Neither assigns a specific Yat enzyme.

### yat1-topology: The DL-1 sequence is resolved; Yat1 membrane location and sidedness remain open

minor / open / confirmed; issue key: carnitine-shuttle-20261212-yat1-topology.

The 688-residue DL-1 protein differs at five documented intervals from S288C Yat1. FY23 fluorescence supports mitochondrial association, and the 2017 proteomics workbook leaves the experimental subcompartment blank. The historical outer-association interpretation and the inner-membrane annotation remain distinct. Quantitative intact-to-lysed ratios for DL1 and its YAT1 variants accompany an explicit inner-enzyme leakage limitation. The independently fractionated BJ1991 and PSY 142 experiments concern Cat2 and cannot resolve Yat1 sidedness.

### shuttle-membrane-transfer: Peroxisomal exit and outer-mitochondrial transfer remain unidentified

minor / open / confirmed; issue key: carnitine-shuttle-20261212-shuttle-membrane-transfer.

Gene-specific growth rescue in cit2 mutants establishes a conditional pathway contribution. The data do not track transfer through a particular membrane. Crc1 reconstitution continues to support the measured exchange. Direct acetylcarnitine formation in isolated fractions supports the chemical step. Marker-resolved activity in peroxisomes does not measure movement across either missing membrane.

## Recommended Actions And Acceptance Checks

### resolve-yat2-catalysis

Seek an allele-identified Yat2 preparation and a donor/acceptor-specific product measurement with stated detection limits and positive controls. Test the contextual activity underlying the FY23 extract phenotype while retaining the two independent localization observations and the measured CEN.PK bounds.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

### resolve-yat1-topology

Seek direct membrane and sidedness measurements for Yat1 in an identified preparation. Retain the resolved DL-1 sequence and report the strain and construct used for each localization assay.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

### resolve-shuttle-membrane-transfer

Seek membrane-resolved transport evidence for peroxisomal exit and outer-mitochondrial passage, retaining the measured Crc1 exchange and genetic rescue separately.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/carnitine-shuttle.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 44 top-level edges, 0 detailed contexts, and 23 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T184330Z-yeast-carnitine-shuttle-localization/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Carry all three findings forward. A CAT2 disruption, cytosolic residual, or no-signal FY23 background does not isolate Yat2 catalysis. Approximately 20% of the in vitro-translated label remained bound after two washes. The DL1 fraction ratios cannot identify the orientation of native Yat1. Product formation in isolated fractions does not identify the route across an intact peroxisomal or mitochondrial outer membrane. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Elgersma detected radiolabeled acetylcarnitine after separation from labeled acetyl-CoA. Wild-type organellar markers and the YCAT deletion link activity to Cat2 in oleate-grown BJ1991. In PSY 142, Kispál measured fraction activity and cellular acetylcarnitine and compared mitochondrial immunoreactivity between parental and disrupted cells. |
| yat1-deposit | NCBIProtein:CAA52647.1 https://www.ncbi.nlm.nih.gov/protein/CAA52647.1; Protein flat file, source, CDS /coded_by and ORIGIN. | supports | The historical YAT1 CDS from DL-1 encodes the deposited 688-residue CAA52647.1 protein. |
| yat1-primary-cds | ENA:X74553.1 https://www.ebi.ac.uk/ena/browser/view/X74553.1; EMBL FT source and CDS qualifiers, author and journal lines. | supports | The original sequence deposit lists DL-1, the 1993 authors, and the Yat1 translation. Its amino acid sequence matches CAA52647.1. |
| s288c-yat1-comparison | UniProtKB:P80235 https://www.uniprot.org/uniprotkb/P80235; 687-residue sequence, five sequence conflicts referencing CAA52647, and EMBL cross-reference. | supports | Applying the changes at positions 25, 392, 595–596, 653 and 660 to S288C Yat1 reproduces the complete DL-1 translation. |
| fy23-gfp-imaging | PMID:18427809 https://doi.org/10.1007/s00294-008-0191-0; Original article pp. 352–354, fluorescent microscopy and Figure 3. Compare panel labels and caption with Results. | supports | Native-promoter C-terminal GFP fusions in FY23 associate Yat1 with mitochondria and place Yat2 in the cytosol. The Yat1/Cat2 caption letters are reversed relative to the panel labels. Signals and marker permit organelle-level inference. |
| fy23-deletion-rescue | PMID:18427809 https://doi.org/10.1007/s00294-008-0191-0; Complementation Results p. 354, Figures 4 and 5A–C, strain-layout key p. 356. | supports | In each corresponding cit2 double mutant the cognate untagged gene restored growth on carnitine-supplemented nonfermentable medium. Cross-complementation failed. This experiment supports a conditional contribution to pathway function. |
| yat1-submitochondrial-table | PMID:28658629 https://doi.org/10.1016/j.celrep.2017.06.014; Original Table S1, Results - Summary of Study, headings and YAR035W row 224, especially M/T, BE–BJ. | supports | The mitochondrial-proteome flag is present and the reference sequence agrees with P80235. The inner-membrane annotation flag predates the experimental subcompartment assignment columns, which are blank for this protein. |
| yat2-swiegers-original | PMID:11329169 https://doi.org/10.1002/yea.712; Original publisher PDF, pp. 588–593, Materials and methods, Figures 1–3 and Table 3. | supports | The YER024W subclone complements CPAM-6 growth. The FY23-versus-yat2Δ extract difference uses equal harvested cells and an NADH-coupled total activity readout. |
| yat2-same-laboratory-assays | hdl:10019.1/4611 https://hdl.handle.net/10019.1/4611; Stellenbosch original dissertation, Chapter 7, printed p. 137. | supports | Franken describes negative Yat1/Yat2 activity tests using spectrophotometry and ES-MS. The thesis gives a Cat2 fraction of at least 95% and explicitly labels the underlying data unshown. |
| yat2-cenpk-extracts | PMID:27143389 https://doi.org/10.1128/mbio.00520-16; Tables 1 and 4 and Results on Yat2-dependent activity. | supports | Yat2-only ethanol extracts and single-copy/multicopy expression of WT or variant Yat2 are below 0.01 µmol per mg protein per minute. Whole-pathway, wild-type ethanol and CAT2 plasmid controls give positive signals. |
| yat2-construct-supplement | DOI:10.1128/mBio.00520-16 https://doi.org/10.1128/mbio.00520-16; Original Table S3 DOCX, two YAT2 rows, underlined coding regions and full expression cassettes. | supports | Wild-type and variant inserts differ at a single base. ORF C173G yields P58R. Tables 1 and 4 link the constructs to pUDE390/pUDE391 and the respective single-copy strains. |
| yat2-cytosolic-atlas | PMID:24150937 https://doi.org/10.1093/nar/gkt933; Proteome summary, Sheet1, header and YER024W/YAT2 row 1394, columns F/K/P/U/V/AA. | supports | All six localization columns assign the tagged protein to the cytosol, independently corroborating the separate FY23 GFP observation. |
| yat2-library-accession | PMID:15090613 https://pubmed.ncbi.nlm.nih.gov/15090613/; Materials and Methods, the SOI3 complementation screen, ATCC accession 77162. | supports | The same accession is identified as a YPH1 CEN ARS LEU2 genomic library. The catalogue join establishes the source library and leaves the exact historical insert and FY23 endogenous allele unresolved. |
| cat2-ps142-fraction | PMID:8420957; Printed pp. 1826–1827, PSY 142 disruption, Table I, Table II and Figure 5. | supports | Galactose-grown parent and CAT-disrupted PSY 142 gave mitochondrial activity of 550 ± 10 and 3 ± 2, whole homogenate 250 ± 10 and 12 ± 3, and cytosol 30 ± 5 and 30 ± 7 nmol/min/mg. The parental mitochondrial band was absent in the deletion. Parental acetylcarnitine was 43.5 nmol/g wet weight and the disrupted preparation was below detection, printed as 0.0. |
| cat2-oleate-product | PMID:7628448; Printed pp. 3473–3474, Figure 2, Table I; p. 3478, strain and CAT assays. | supports | In oleate-grown BJ1991 roughly 95% of homogenate activity was in the organellar fraction and at least 25% of organellar activity was peroxisomal on average. Wild-type and disrupted lysates measured 300 ± 30 and 18 ± 5 nmol/min/mg. Acetylcarnitine derived from labeled acetyl-CoA was separated on a column and counted. No significant deletion activity was reported in either organelle gradient peak, with data unshown. |
| cat2-carbon-source-start | PMID:7628448; Figures 3, 6 and 7 on pp. 3475–3476, Discussion p. 3477, constructs and primer extension p. 3478. | supports | Native oleate-grown cells had additional transcript starts between the two AUGs. Glycerol-grown cells showed mitochondrial-marker-associated CAT, with a similar acetate result described but unshown. The 66-bp-shorter construct started at the second AUG and gave peroxisomal activity under CTA1. Native peroxisomal N-terminal identity remains inferred. |
| fy23-cat2-background | PMID:15155769; Original JBC PDF pp. 33900–33901, yeast expression system and fluorometric assay, Fig. 3 p. 33903. | context_only | The FY23 cat2 deletion retained YAT1 and YAT2. The authors report no detectable background transferase in their expression system. CoA release was assayed with a no-carnitine blank. Heterologous rat CrAT provided the positive preparation. |
| fy23-cat2-background-controls | hdl:2445/36278; University of Barcelona original results chapter, printed pp. 99–100, sections 3.1–3.2. | context_only | The author identifies the galactose-grown pYES control and separately reports heterologous positive-control activities of 392 nmol/min/mg in mitochondrial-enriched pellet and 250 in supernatant. This is the same laboratory experiment, with no quantitative Yat-specific bound. |
| yat1-isotonic-percent | PMID:8262985; Printed p. 27437 Results following Figure 9 and adjoining Table I, from retained page-indexed original PDF reader text. | context_only | About 20% of the translated label remained mitochondria-associated after two washes in the separate import assay. The reported intact-to-lysed percentages for DL1 parental, multicopy and disruption backgrounds were 12.8%, 11.3% and 8.1%, respectively. Leaked inner activity remained in intact preparations, including the deletion, precluding an estimate of purified Yat1 turnover or native membrane orientation. |

## Limits And Additional Notes

- The 2008 Fig. 3 caption reverses the Yat1 and Cat2 panel letters. The Results, panel markings, and weak Yat1 signal support organelle association only.
- The genetic comparison does not measure Yat2 catalytic turnover or a particular carnitine flux.
- The deposited DL-1 sequence identifies the historical protein. The exact protein sequence expressed from each later plasmid was not reported.
- The 2001 FY23 figure measures total extract activity. The 2009 same-laboratory report provides neither underlying data, a detection limit nor strain assignments for those assays. The 2016 CEN.PK detection limit applies to its specified extract preparations.
- The 2000 Swiegers thesis addresses the earlier YAT1 screen and supplies no Yat2 turnover result. The LoQAtE row describes tagged-protein localization, and the 2016 supplement’s plate images report growth.
- The full-length and truncated YCAT constructs, carbon-source-dependent transcripts and current P32796 annotation support a downstream start. The protein N terminus of native peroxisomal Cat2 was not directly sequenced in these experiments. Elgersma’s Discussion says residue 24, while current P32796 places its second methionine at 23.
- Kispál’s PSY 142 and Elgersma’s BJ1991 experiments differ in carbon source, preparation and readout. Residual activities do not identify Yat1 or Yat2. The FY23 negative result has no reported numerical detection limit and its two author sources describe the same experiment.
- The 1993 DL1 ratios are explicit in the publication Results represented in the retained source extract. The original table and figure pixels remain unverified.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-yeast-carnitine-shuttle-native-fractions
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of carnitine shuttle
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
summary: Separated reaction product and organellar fractions support forward Cat2
  activity in oleate-grown yeast. Galactose-grown historical strains distinguish loss
  of mitochondrial Cat2 from residual extract activity that lacks an identified catalyst.
  The Yat1 sidedness, Yat2 catalysis, and membrane-transfer findings remain open.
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
  - path: data/pathways/carnitine-shuttle.yaml
    sha256: a17ee2823d5f156b45ff78e20084579ced400c5b21a46e13033539923cb3dbce
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T184330Z-yeast-carnitine-shuttle-localization/review.yaml
    sha256: 218769b27f957576a656ae24b9a7d834336e094b8fea5ef725f90ab9062deedb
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
- target_id: gomodel:YeastPathways_PWY3O-4
  path: data/pathways/carnitine-shuttle.yaml
  label: carnitine shuttle
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4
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
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/carnitine-shuttle.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: a17ee2823d5f156b45ff78e20084579ced400c5b21a46e13033539923cb3dbce
  summary: The current native record has 44 top-level edges, 0 detailed contexts,
    and 23 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T184330Z-yeast-carnitine-shuttle-localization/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 218769b27f957576a656ae24b9a7d834336e094b8fea5ef725f90ab9062deedb
  summary: Carry all three findings forward. A CAT2 disruption, cytosolic residual,
    or no-signal FY23 background does not isolate Yat2 catalysis. Approximately 20%
    of the in vitro-translated label remained bound after two washes. The DL1 fraction
    ratios cannot identify the orientation of native Yat1. Product formation in isolated
    fractions does not identify the route across an intact peroxisomal or mitochondrial
    outer membrane.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4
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
  summary: Elgersma detected radiolabeled acetylcarnitine after separation from labeled
    acetyl-CoA. Wild-type organellar markers and the YCAT deletion link activity to
    Cat2 in oleate-grown BJ1991. In PSY 142, Kispál measured fraction activity and
    cellular acetylcarnitine and compared mitochondrial immunoreactivity between parental
    and disrupted cells.
- evidence_id: yat1-deposit
  kind: database
  reference: NCBIProtein:CAA52647.1 https://www.ncbi.nlm.nih.gov/protein/CAA52647.1
  locator: Protein flat file, source, CDS /coded_by and ORIGIN.
  snapshot_sha256: 6efc19bec674b35cea2f81a1664345b3db7e10c3dbe10e416ba760120e163046
  support: supports
  summary: The historical YAT1 CDS from DL-1 encodes the deposited 688-residue CAA52647.1
    protein.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat1-primary-cds
  kind: database
  reference: ENA:X74553.1 https://www.ebi.ac.uk/ena/browser/view/X74553.1
  locator: EMBL FT source and CDS qualifiers, author and journal lines.
  snapshot_sha256: e451d63d2cf403b03d889615053e47263e528523e12eff155e0fcca1615b312b
  support: supports
  summary: The original sequence deposit lists DL-1, the 1993 authors, and the Yat1
    translation. Its amino acid sequence matches CAA52647.1.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: s288c-yat1-comparison
  kind: database
  reference: UniProtKB:P80235 https://www.uniprot.org/uniprotkb/P80235
  locator: 687-residue sequence, five sequence conflicts referencing CAA52647, and
    EMBL cross-reference.
  snapshot_sha256: 924a32a9bcec388131a16aae963be5384d238aef8b8c60f1395706e61903ffc4
  support: supports
  summary: Applying the changes at positions 25, 392, 595–596, 653 and 660 to S288C
    Yat1 reproduces the complete DL-1 translation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fy23-gfp-imaging
  kind: primary_source
  reference: PMID:18427809 https://doi.org/10.1007/s00294-008-0191-0
  locator: Original article pp. 352–354, fluorescent microscopy and Figure 3. Compare
    panel labels and caption with Results.
  snapshot_sha256: 0c1f5e71a076eec517cdbaa29793b51c07e8e15c883504c6ca638835095371e9
  support: supports
  summary: Native-promoter C-terminal GFP fusions in FY23 associate Yat1 with mitochondria
    and place Yat2 in the cytosol. The Yat1/Cat2 caption letters are reversed relative
    to the panel labels. Signals and marker permit organelle-level inference.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fy23-deletion-rescue
  kind: primary_source
  reference: PMID:18427809 https://doi.org/10.1007/s00294-008-0191-0
  locator: Complementation Results p. 354, Figures 4 and 5A–C, strain-layout key p.
    356.
  snapshot_sha256: 0c1f5e71a076eec517cdbaa29793b51c07e8e15c883504c6ca638835095371e9
  support: supports
  summary: In each corresponding cit2 double mutant the cognate untagged gene restored
    growth on carnitine-supplemented nonfermentable medium. Cross-complementation
    failed. This experiment supports a conditional contribution to pathway function.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat1-submitochondrial-table
  kind: primary_source
  reference: PMID:28658629 https://doi.org/10.1016/j.celrep.2017.06.014
  locator: Original Table S1, Results - Summary of Study, headings and YAR035W row
    224, especially M/T, BE–BJ.
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  summary: The mitochondrial-proteome flag is present and the reference sequence agrees
    with P80235. The inner-membrane annotation flag predates the experimental subcompartment
    assignment columns, which are blank for this protein.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-swiegers-original
  kind: primary_source
  reference: PMID:11329169 https://doi.org/10.1002/yea.712
  locator: Original publisher PDF, pp. 588–593, Materials and methods, Figures 1–3
    and Table 3.
  snapshot_sha256: 2344b2792988f580bb14340b7ea48b9c970163f1becd365ac5d48012b4256a14
  support: supports
  summary: The YER024W subclone complements CPAM-6 growth. The FY23-versus-yat2Δ extract
    difference uses equal harvested cells and an NADH-coupled total activity readout.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-same-laboratory-assays
  kind: primary_source
  reference: hdl:10019.1/4611 https://hdl.handle.net/10019.1/4611
  locator: Stellenbosch original dissertation, Chapter 7, printed p. 137.
  snapshot_sha256: f577b401c5f11eaf8a312adf492c8b6bd20c176052d89a2bfcf97342028bdc34
  support: supports
  summary: Franken describes negative Yat1/Yat2 activity tests using spectrophotometry
    and ES-MS. The thesis gives a Cat2 fraction of at least 95% and explicitly labels
    the underlying data unshown.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-cenpk-extracts
  kind: primary_source
  reference: PMID:27143389 https://doi.org/10.1128/mbio.00520-16
  locator: Tables 1 and 4 and Results on Yat2-dependent activity.
  snapshot_sha256: a92c79588c269d7df1b0766ee19c53b2a059ea593e25cfc461ee44b5d7bdb5c9
  support: supports
  summary: Yat2-only ethanol extracts and single-copy/multicopy expression of WT or
    variant Yat2 are below 0.01 µmol per mg protein per minute. Whole-pathway, wild-type
    ethanol and CAT2 plasmid controls give positive signals.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-construct-supplement
  kind: primary_source
  reference: DOI:10.1128/mBio.00520-16 https://doi.org/10.1128/mbio.00520-16
  locator: Original Table S3 DOCX, two YAT2 rows, underlined coding regions and full
    expression cassettes.
  snapshot_sha256: c9e315cdc6dc06017a9bf6d2bf7f7b380a20c453853dd4e08bd9acb3806ae4af
  support: supports
  summary: Wild-type and variant inserts differ at a single base. ORF C173G yields
    P58R. Tables 1 and 4 link the constructs to pUDE390/pUDE391 and the respective
    single-copy strains.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-cytosolic-atlas
  kind: primary_source
  reference: PMID:24150937 https://doi.org/10.1093/nar/gkt933
  locator: Proteome summary, Sheet1, header and YER024W/YAT2 row 1394, columns F/K/P/U/V/AA.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: All six localization columns assign the tagged protein to the cytosol,
    independently corroborating the separate FY23 GFP observation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-library-accession
  kind: primary_source
  reference: PMID:15090613 https://pubmed.ncbi.nlm.nih.gov/15090613/
  locator: Materials and Methods, the SOI3 complementation screen, ATCC accession
    77162.
  snapshot_sha256: d588ff0d80a8c2a866c300a85842f49ae1fea23e22d1920e5feac8ba75bd622f
  support: supports
  summary: The same accession is identified as a YPH1 CEN ARS LEU2 genomic library.
    The catalogue join establishes the source library and leaves the exact historical
    insert and FY23 endogenous allele unresolved.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cat2-ps142-fraction
  kind: primary_source
  reference: PMID:8420957
  locator: Printed pp. 1826–1827, PSY 142 disruption, Table I, Table II and Figure
    5.
  support: supports
  snapshot_sha256: 56debb0a3166ceab27e0764cbe945377b5ee2de222ee18e6fd799f22acf235f1
  summary: Galactose-grown parent and CAT-disrupted PSY 142 gave mitochondrial activity
    of 550 ± 10 and 3 ± 2, whole homogenate 250 ± 10 and 12 ± 3, and cytosol 30 ±
    5 and 30 ± 7 nmol/min/mg. The parental mitochondrial band was absent in the deletion.
    Parental acetylcarnitine was 43.5 nmol/g wet weight and the disrupted preparation
    was below detection, printed as 0.0.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cat2-oleate-product
  kind: primary_source
  reference: PMID:7628448
  locator: Printed pp. 3473–3474, Figure 2, Table I; p. 3478, strain and CAT assays.
  support: supports
  snapshot_sha256: e836da6e3b34f6b031da646831a6dcf8ef68edabdf94045f6eadfb3f0082767b
  summary: In oleate-grown BJ1991 roughly 95% of homogenate activity was in the organellar
    fraction and at least 25% of organellar activity was peroxisomal on average. Wild-type
    and disrupted lysates measured 300 ± 30 and 18 ± 5 nmol/min/mg. Acetylcarnitine
    derived from labeled acetyl-CoA was separated on a column and counted. No significant
    deletion activity was reported in either organelle gradient peak, with data unshown.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cat2-carbon-source-start
  kind: primary_source
  reference: PMID:7628448
  locator: Figures 3, 6 and 7 on pp. 3475–3476, Discussion p. 3477, constructs and
    primer extension p. 3478.
  support: supports
  snapshot_sha256: e836da6e3b34f6b031da646831a6dcf8ef68edabdf94045f6eadfb3f0082767b
  summary: Native oleate-grown cells had additional transcript starts between the
    two AUGs. Glycerol-grown cells showed mitochondrial-marker-associated CAT, with
    a similar acetate result described but unshown. The 66-bp-shorter construct started
    at the second AUG and gave peroxisomal activity under CTA1. Native peroxisomal
    N-terminal identity remains inferred.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fy23-cat2-background
  kind: primary_source
  reference: PMID:15155769
  locator: Original JBC PDF pp. 33900–33901, yeast expression system and fluorometric
    assay, Fig. 3 p. 33903.
  support: context_only
  snapshot_sha256: 5ce5f0f3cea2ff2779cb59ad88308e4aabd7f62c8aef0fdd9941be59dc4bf13b
  summary: The FY23 cat2 deletion retained YAT1 and YAT2. The authors report no detectable
    background transferase in their expression system. CoA release was assayed with
    a no-carnitine blank. Heterologous rat CrAT provided the positive preparation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fy23-cat2-background-controls
  kind: primary_source
  reference: hdl:2445/36278
  locator: University of Barcelona original results chapter, printed pp. 99–100, sections
    3.1–3.2.
  support: context_only
  snapshot_sha256: 3afe1f18c3eb1453f50319ae77b015d64ad347e16409d1abee324944049ea4a5
  summary: The author identifies the galactose-grown pYES control and separately reports
    heterologous positive-control activities of 392 nmol/min/mg in mitochondrial-enriched
    pellet and 250 in supernatant. This is the same laboratory experiment, with no
    quantitative Yat-specific bound.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat1-isotonic-percent
  kind: primary_source
  reference: PMID:8262985
  locator: Printed p. 27437 Results following Figure 9 and adjoining Table I, from
    retained page-indexed original PDF reader text.
  support: context_only
  snapshot_sha256: a2837582fb43997f9296c9e20c289dd77ae26a309011777c19f5cca71e308bca
  summary: About 20% of the translated label remained mitochondria-associated after
    two washes in the separate import assay. The reported intact-to-lysed percentages
    for DL1 parental, multicopy and disruption backgrounds were 12.8%, 11.3% and 8.1%,
    respectively. Leaked inner activity remained in intact preparations, including
    the deletion, precluding an estimate of purified Yat1 turnover or native membrane
    orientation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Separated reaction product and organellar fractions support forward Cat2
    activity in oleate-grown yeast. Galactose-grown historical strains distinguish
    loss of mitochondrial Cat2 from residual extract activity that lacks an identified
    catalyst. The Yat1 sidedness, Yat2 catalysis, and membrane-transfer findings remain
    open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - native
  - yat1-deposit
  - yat1-primary-cds
  - s288c-yat1-comparison
  - fy23-gfp-imaging
  - fy23-deletion-rescue
  - yat1-submitochondrial-table
  - yat2-swiegers-original
  - yat2-same-laboratory-assays
  - yat2-cenpk-extracts
  - yat2-construct-supplement
  - yat2-cytosolic-atlas
  - yat2-library-accession
  - cat2-ps142-fraction
  - cat2-oleate-product
  - cat2-carbon-source-start
  - fy23-cat2-background
  - fy23-cat2-background-controls
  - yat1-isotonic-percent
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Elgersma detected radiolabeled acetylcarnitine after separation from labeled
    acetyl-CoA. Wild-type organellar markers and the YCAT deletion link activity to
    Cat2 in oleate-grown BJ1991. In PSY 142, Kispál measured fraction activity and
    cellular acetylcarnitine and compared mitochondrial immunoreactivity between parental
    and disrupted cells. The two original papers distinguish organelle-resolved forward
    activity from the formal mitochondrial reverse reaction. The 2004 JBC article
    and its author’s dissertation document one FY23 control experiment. The 1993 DL1
    paper’s retained Results specify the intact-to-lysed ratios, with explicit leakage
    and import-model limitations. The independent 2016 detection bound and the original
    FY23 growth and localization evidence remain applicable in their respective preparations.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - native
  - yat1-deposit
  - yat1-primary-cds
  - s288c-yat1-comparison
  - fy23-gfp-imaging
  - fy23-deletion-rescue
  - yat1-submitochondrial-table
  - yat2-swiegers-original
  - yat2-same-laboratory-assays
  - yat2-cenpk-extracts
  - yat2-construct-supplement
  - yat2-cytosolic-atlas
  - yat2-library-accession
  - cat2-ps142-fraction
  - cat2-oleate-product
  - cat2-carbon-source-start
  - fy23-cat2-background
  - fy23-cat2-background-controls
  - yat1-isotonic-percent
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Carry all three findings forward. A CAT2 disruption, cytosolic residual,
    or no-signal FY23 background does not isolate Yat2 catalysis. Approximately 20%
    of the in vitro-translated label remained bound after two washes. The DL1 fraction
    ratios cannot identify the orientation of native Yat1. Product formation in isolated
    fractions does not identify the route across an intact peroxisomal or mitochondrial
    outer membrane.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - native
  - yat1-deposit
  - yat1-primary-cds
  - s288c-yat1-comparison
  - fy23-gfp-imaging
  - fy23-deletion-rescue
  - yat1-submitochondrial-table
  - yat2-swiegers-original
  - yat2-same-laboratory-assays
  - yat2-cenpk-extracts
  - yat2-construct-supplement
  - yat2-cytosolic-atlas
  - yat2-library-accession
  - cat2-ps142-fraction
  - cat2-oleate-product
  - cat2-carbon-source-start
  - fy23-cat2-background
  - fy23-cat2-background-controls
  - yat1-isotonic-percent
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - projection
findings:
- finding_id: yat2-catalysis
  issue_key: carnitine-shuttle-20261212-yat2-catalysis
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Cytosolic Yat2 and its conditional shuttle role are established, while direct
    catalysis remains unresolved
  description: The FY23 deletion reduces total extract activity. A later same-laboratory
    thesis reports negative spectrophotometric and ES-MS assays, with underlying results
    unshown. In Table 4 the CEN.PK wild-type and P58R constructs and the ethanol-grown
    cat2Δ yat1Δ YAT2 strain are below 0.01 µmol per mg protein per minute. Two independent
    GFP designs place the protein in the cytosol. Direct turnover remains unassigned.
    An additional galactose-grown FY23 cat2 deletion retaining both Yat genes gave
    no detectable endogenous transferase in an empty-vector control. Galactose-grown
    PSY 142 retained cytosolic activity after CAT disruption. Neither assigns a specific
    Yat enzyme.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - reactions[gomodel:YeastPathways_PWY3O-4/6a46ef0600000742]
  - description
  evidence_ids:
  - native
  - yat1-deposit
  - yat1-primary-cds
  - s288c-yat1-comparison
  - fy23-gfp-imaging
  - fy23-deletion-rescue
  - yat1-submitochondrial-table
  - yat2-swiegers-original
  - yat2-same-laboratory-assays
  - yat2-cenpk-extracts
  - yat2-construct-supplement
  - yat2-cytosolic-atlas
  - yat2-library-accession
  - cat2-ps142-fraction
  - cat2-oleate-product
  - cat2-carbon-source-start
  - fy23-cat2-background
  - fy23-cat2-background-controls
  - yat1-isotonic-percent
  - predecessor
  normalization_reason: The background measurements now distinguish galactose-grown
    FY23 and PSY 142 from ethanol-grown FY23, and from the controlled CEN.PK allele
    experiments.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-carnitine-shuttle-yeast-causal-graph
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T021209Z-carnitine-assay-correction
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-carnitine-shuttle-localization
    finding_id: yat2-catalysis
- finding_id: yat1-topology
  issue_key: carnitine-shuttle-20261212-yat1-topology
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The DL-1 sequence is resolved; Yat1 membrane location and sidedness remain
    open
  description: The 688-residue DL-1 protein differs at five documented intervals from
    S288C Yat1. FY23 fluorescence supports mitochondrial association, and the 2017
    proteomics workbook leaves the experimental subcompartment blank. The historical
    outer-association interpretation and the inner-membrane annotation remain distinct.
    Quantitative intact-to-lysed ratios for DL1 and its YAT1 variants accompany an
    explicit inner-enzyme leakage limitation. The independently fractionated BJ1991
    and PSY 142 experiments concern Cat2 and cannot resolve Yat1 sidedness.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - mechanistic_edges[location-302dac6a15dc]
  evidence_ids:
  - native
  - yat1-deposit
  - yat1-primary-cds
  - s288c-yat1-comparison
  - fy23-gfp-imaging
  - fy23-deletion-rescue
  - yat1-submitochondrial-table
  - yat2-swiegers-original
  - yat2-same-laboratory-assays
  - yat2-cenpk-extracts
  - yat2-construct-supplement
  - yat2-cytosolic-atlas
  - yat2-library-accession
  - cat2-ps142-fraction
  - cat2-oleate-product
  - cat2-carbon-source-start
  - fy23-cat2-background
  - fy23-cat2-background-controls
  - yat1-isotonic-percent
  - predecessor
  normalization_reason: The deposited sequence permits a complete comparison. The
    added microscopy and table establish mitochondrial evidence at organelle resolution.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-carnitine-shuttle-yeast-causal-graph
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T021209Z-carnitine-assay-correction
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-carnitine-shuttle-localization
    finding_id: yat1-topology
- finding_id: shuttle-membrane-transfer
  issue_key: carnitine-shuttle-20261212-shuttle-membrane-transfer
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Peroxisomal exit and outer-mitochondrial transfer remain unidentified
  description: Gene-specific growth rescue in cit2 mutants establishes a conditional
    pathway contribution. The data do not track transfer through a particular membrane.
    Crc1 reconstitution continues to support the measured exchange. Direct acetylcarnitine
    formation in isolated fractions supports the chemical step. Marker-resolved activity
    in peroxisomes does not measure movement across either missing membrane.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - mechanistic_edges[edge-018]
  - mechanistic_edges[edge-029]
  evidence_ids:
  - native
  - yat1-deposit
  - yat1-primary-cds
  - s288c-yat1-comparison
  - fy23-gfp-imaging
  - fy23-deletion-rescue
  - yat1-submitochondrial-table
  - yat2-swiegers-original
  - yat2-same-laboratory-assays
  - yat2-cenpk-extracts
  - yat2-construct-supplement
  - yat2-cytosolic-atlas
  - yat2-library-accession
  - cat2-ps142-fraction
  - cat2-oleate-product
  - cat2-carbon-source-start
  - fy23-cat2-background
  - fy23-cat2-background-controls
  - yat1-isotonic-percent
  - predecessor
  normalization_reason: Neither fluorescence nor growth rescue identifies the two
    missing membrane transfer routes.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-carnitine-shuttle-yeast-causal-graph
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T021209Z-carnitine-assay-correction
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-carnitine-shuttle-localization
    finding_id: shuttle-membrane-transfer
actions:
- action_id: resolve-yat2-catalysis
  description: Seek an allele-identified Yat2 preparation and a donor/acceptor-specific
    product measurement with stated detection limits and positive controls. Test the
    contextual activity underlying the FY23 extract phenotype while retaining the
    two independent localization observations and the measured CEN.PK bounds.
  finding_ids:
  - yat2-catalysis
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
- action_id: resolve-yat1-topology
  description: Seek direct membrane and sidedness measurements for Yat1 in an identified
    preparation. Retain the resolved DL-1 sequence and report the strain and construct
    used for each localization assay.
  finding_ids:
  - yat1-topology
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
- action_id: resolve-shuttle-membrane-transfer
  description: Seek membrane-resolved transport evidence for peroxisomal exit and
    outer-mitochondrial passage, retaining the measured Crc1 exchange and genetic
    rescue separately.
  finding_ids:
  - shuttle-membrane-transfer
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
limitations:
- The 2008 Fig. 3 caption reverses the Yat1 and Cat2 panel letters. The Results, panel
  markings, and weak Yat1 signal support organelle association only.
- The genetic comparison does not measure Yat2 catalytic turnover or a particular
  carnitine flux.
- The deposited DL-1 sequence identifies the historical protein. The exact protein
  sequence expressed from each later plasmid was not reported.
- The 2001 FY23 figure measures total extract activity. The 2009 same-laboratory report
  provides neither underlying data, a detection limit nor strain assignments for those
  assays. The 2016 CEN.PK detection limit applies to its specified extract preparations.
- The 2000 Swiegers thesis addresses the earlier YAT1 screen and supplies no Yat2
  turnover result. The LoQAtE row describes tagged-protein localization, and the 2016
  supplement’s plate images report growth.
- The full-length and truncated YCAT constructs, carbon-source-dependent transcripts
  and current P32796 annotation support a downstream start. The protein N terminus
  of native peroxisomal Cat2 was not directly sequenced in these experiments. Elgersma’s
  Discussion says residue 24, while current P32796 places its second methionine at
  23.
- Kispál’s PSY 142 and Elgersma’s BJ1991 experiments differ in carbon source, preparation
  and readout. Residual activities do not identify Yat1 or Yat2. The FY23 negative
  result has no reported numerical detection limit and its two author sources describe
  the same experiment.
- The 1993 DL1 ratios are explicit in the publication Results represented in the retained
  source extract. The original table and figure pixels remain unverified.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T184330Z-yeast-carnitine-shuttle-localization
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
