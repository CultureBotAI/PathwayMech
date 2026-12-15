# Scientific successor review of glutaryl-CoA degradation

- Review: 20261215T214147Z-glutaryl-native-product-inhibition-and-separation
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The first-member substrate and product now carry direct HPLC/MS evidence from the recombinant DSM2059 nondecarboxylating enzyme. A separate signed edge captures glutaconyl-CoA inhibition in that preparation and records the Methods/Results concentration discrepancy. The two historical findings remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-5177 | data/pathways/glutaryl-coa-degradation.yaml | maintained | glutaryl-CoA degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-5177 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:PWY-5177 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-5177.

The first-member substrate and product now carry direct HPLC/MS evidence from the recombinant DSM2059 nondecarboxylating enzyme. A separate signed edge captures glutaconyl-CoA inhibition in that preparation and records the Methods/Results concentration discrepancy. The two historical findings remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-5177.

Figure 2 separates native extract, recombinant DSM2059 and native Geobacter assay panels. The 20-minute DSM2059 product measurement and its no-enzyme zero-time control belong to the same comparison. The Results report the two residual initial rates for the purified recombinant enzyme. The Methods and Results describe different substrate and lower inhibitor concentrations. The original 2009 article names the recombinant construct, the GCDH gene deposit, artificial acceptor, product masses, both sets of added-product and substrate concentrations, Results-scoped residual rates and the approximate inhibition-constant estimate. Its native Geobacter preparation and the separate 1993 K172 study retain distinct attributions.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:PWY-5177.

The verified chemical product and inhibitor do not identify a native ETF or explain the issuer’s separate historical Michaelis constant and unit discrepancy. Both previous findings and their actions remain open.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-5177.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### physiological-acceptor: External physiological acceptor and assignment to the isolated nondecarboxylating member remain unresolved

major / open / confirmed; issue key: glutaryl-20261212-physiological-acceptor.

The recombinant DSM2059 GDH directly converts glutaryl-CoA to glutaconyl-CoA with artificial ferrocenium and is inhibited by added product. Its bound FAD is sequence- and structure-supported. The measured BamOP partner belongs to the Geobacter decarboxylating composite. The physiological partner of the DSM2059 enzyme remains unknown.

### kinetic-provenance: Historical source of the C3UVB0 Km and Vmax unit discrepancy remains unresolved

major / open / confirmed; issue key: glutaryl-20261212-kinetic-provenance.

The 2009 enzyme gave Km 52 ± 5 µM and Vmax 11 ± 1 µmol/min/mg. Paired historical issuer versions establish that Km 25 µM and Vmax 11 mmol/min/mg already appeared on first Swiss-Prot review in 2012. Later entries retain the pair without per-value provenance. Neither the original coordinates nor the 2010 supplement identifies the source of those values.

## Recommended Actions And Acceptance Checks

### resolve-physiological-acceptor

Seek a member-specific experiment identifying the external physiological electron-transfer partner of the exact nondecarboxylating protein. Distinguish FAD bound in tagged crystals, the 2009 ferrocenium assay, K172/KB740 bifunctional enzymes and the Geobacter BamM/BamOP composite.

- Retain inspected original source, exact preparation and evidence locator.
- Write supported changes through native history and save a successor scientific review.

### resolve-kinetic-provenance

Recover experimental preparation/assay rows or curator-attributed provenance for the historical 25 µM and 11 mmol/min/mg values, with units and construct explicitly verified. Continue comparing the authentic 2010 full article or an equivalent primary source to 2009. Preserve the documented issuer chronology and the separate abstract/deposit ligand discrepancy.

- Retain inspected original source, exact preparation and evidence locator.
- Write supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/glutaryl-coa-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 84 top-level edges, 0 detailed contexts, and 65 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T143113Z-glutaryl-strain-structures-and-issuer-provenance/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The verified chemical product and inhibitor do not identify a native ETF or explain the issuer’s separate historical Michaelis constant and unit discrepancy. Both previous findings and their actions remain open. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-5177; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Figure 2 separates native extract, recombinant DSM2059 and native Geobacter assay panels. The 20-minute DSM2059 product measurement and its no-enzyme zero-time control belong to the same comparison. The Results report the two residual initial rates for the purified recombinant enzyme. The Methods and Results describe different substrate and lower inhibitor concentrations. |
| native-strain-enzymes | PMID:8439237 https://link.springer.com/article/10.1007/BF00250279; Original Springer, printed pp. 175–179. Table 1 and footnote, separate final fractions in Table 2, reconstitution Table 3, plus denaturing and native measurements distinguished in figures and methods. | supports | Read the original eight-page Springer paper and directly inspected original images of printed pp. 177–179. Table 1 and its footnote distinguish assays of benzoate/nitrate-grown K172 and KB740 from DCIP/PMS alternatives. Table 2 lists K172 final fraction glutaryl/glutaconyl activities 105/170 nkat/mg and KB740 final fraction 170/210 nkat/mg. Dehydrogenase was assayed with ferricenium and glutaconyl-CoA decarboxylation in the coupled auxiliary-enzyme assay. After 30 min with FAD, Table 3 reports K172 23/19% and KB740 30/28% of their respective untreated activities. The K172 three-hour cells are n.d. The three-hour KB740 FAD values are 78/67%. Both show 41-kDa bands by SDS-PAGE; the measured native mass of 170 kDa, 1.1 flavin/subunit titration, and 0.25 µM apparent FAD Km belong to KB740. No new sequence identity or physiological ETF follows. The two strain blots and N-terminal sequences were kept distinct. |
| gdh-crystal-acyl | DOI:10.2210/pdb3mpi/pdb https://www.rcsb.org/structure/3MPI; Original compressed wwPDB PDBx/mmCIF. Protein entity, exact UniProt alignment and construct differences, atom sites and embedded GRA ligand dictionary. | supports | Parsed the original compressed mmCIF using an installed Biopython reader and reconciled the deposited reference/entity sequences with the original C3UVB0 issuer sequence. All four author chains A/B/C/D map 1–389 to C3UVB0 followed by the KGHHHHHH expression tag. The organism is D. multivorans, expression host E. coli. There is one FAD (auth 400) and one GRA (auth 402) on each chain. Embedded GRA is glutaryl-CoA; the S1-C7 carbonyl through C8, C9, C10 to C11 has saturated C-C bonds. The independent CCD GRA record reports the same glutaryl ligand, formula C26H42N7O19P3S. Resolving the actual ligand oxidation state would require additional primary evidence. |
| gdh-crystal-comparison | DOI:10.2210/pdb3mpj/pdb https://www.rcsb.org/structure/3MPJ; Original compressed wwPDB PDBx/mmCIF. Two polymer entities, auth chains, FAD and chloride atom sites and nonpolymer entities. | supports | Six author enzyme chains A/B/D/E/F/G contain one FAD and one chloride each. No acyl-CoA appears in the chemical entities or coordinates. The enzyme aligns to native C3UVB0 1–389 followed by the tagged extension. A separate chain Y is an eight-residue KGHHHHHH peptide. Asymmetric-unit chains, biological assemblies reported in the deposit, solution stoichiometry and physiological cofactor occupancy are independent claims. |
| acyl-ligand-dictionary | PDB CCD GRA https://www.rcsb.org/ligand/GRA; GRA formula, chemical-component bond records and chemical descriptors. | supports | The CCD defines saturated glutaryl-CoA. Its bond definition does not independently determine in-crystal oxidation state. |
| primary-ligand-wording | PMID:20486657 https://pubmed.ncbi.nlm.nih.gov/20486657/; Original author abstract at Europe PMC. First structural comparison, nominal resolution and ligand name. | context_only | The author abstract explicitly names glutaconyl-CoA for the 2.05 Å structure and the comparator at 2.1 Å. The authentic supplement contains construct/primer evidence. The public DORA GetItem API identifies only one publisher PDF with availability intranet/access restricted; MPG lists metadata, the corresponding-author group links to ACS, and the DNB SRU identifies a 120-leaf 2009 print thesis without an electronic-full-text field. No primary 2010 main text, independent experimental account of the relative ligand redox states or kinetic attribution was obtained. |
| dsm-kinetics | PMID:19395484 https://pmc.ncbi.nlm.nih.gov/articles/PMC2698508/; Original HTML, Methods ferrocenium activity, Results on recombinant GDHDes and abstract kinetics. | supports | The original 2009 paper reports a tagged recombinant DSM2059 GDH preparation in a ferrocenium assay. Glutaryl-CoA Km 52 ± 5 µM and Vmax 11 ± 1 µmol/min/mg apply to that preparation. Native and recombinant GS15 decarboxylating GDH, DSM2059 nondecarboxylating GDH, and membrane-extract conversion remain different enzyme and assay contexts. |
| earlier-trembl | UniSave C3UVB0 v20 https://rest.uniprot.org/unisave/C3UVB0?format=txt&amp;versions=20; May 2012 TrEMBL sequence, references, protein annotation and absence of kinetic entries. | supports | The pre-review version has the same 389-residue sequence and no Km or Vmax in its comments. |
| first-reviewed-kinetics | UniSave C3UVB0 v21 https://rest.uniprot.org/unisave/C3UVB0?format=txt&amp;versions=21; Entry audit, references 1 and 2 and kinetic parameters in the first Swiss-Prot entry. | supports | C3UVB0 TrEMBL v20 (May 2012) has no kinetic values. The first reviewed release v21 (5 Sep 2012) introduces Km 25 µM and Vmax 11 mmol/min/mg. Its 2009 and 2010 publication lines and kinetic comment supply no per-value provenance. Current v77 (4 Nov 2026), sequence version 1, retains these values and units without per-value evidence. The original 2009 Vmax differs by a factor of 1000 after conversion, and its Km also differs. The historical record establishes when the pair appeared, not why or which experiment supplied it. |
| current-protein-issuer | UniProtKB:C3UVB0 https://rest.uniprot.org/uniprotkb/C3UVB0.json; Reviewed entry v77, sequence v1, primary accession, protein name, sequence and the separate cofactor and kinetics comments. | supports | Current v77 retains 25 µM and 11 mmol/min/mg without per-value evidence. Cofactor evidence cites both 2009 and 2010 independently. Complete native 389-residue sequence equals the aligned portion of each crystal construct. |
| dsm2059-product-separation | PMID:19395484; HPLC analysis of enzymatic glutaryl-CoA conversion, Fig. 2A/B right and caption; Results, Kinetic properties of recombinant GDHDes. | supports | Fig. 2B right shows formation of glutaconyl-CoA by the recombinant D. multivorans preparation with ferrocenium. The product peak was assigned m/z 880.1 [M+H]+ versus 882.3 for glutaryl-CoA. Crotonyl-CoA was undetected in this preparation. The experiment does not identify a physiological ETF. |
| dsm2059-product-response | PMID:19395484; Materials and Methods, kinetic measurements, sentence beginning “For testing the inhibition of glutaconyl-CoA”. Results, Kinetic properties of recombinant GDHDes, paragraph beginning “HPLC analysis with ferrocenium hexafluorophosphate”. | supports | Results reports 25% and 10% of control initial rate at 15 and 40 µM added glutaconyl-CoA with 100 µM glutaryl-CoA. Methods specifies 16 and 40 µM inhibitor with 80 µM substrate. The lower inhibitor and substrate concentrations differ between accounts. Results estimates an apparent competitive Ki of 5–10 µM for the recombinant DSM2059 GDH. |
| dsm2059-original-chromatogram | PMID:19395484; Original Fig. 2, column II, panels A–C; plotted A260 versus retention time. | supports | IIA shows substrate peak 1 at zero time without enzyme. IIB shows substrate peak 1 and product peak 2 in the 20-min recombinant DSM2059 sample. IIC shows peak 6 with the distinct native Geobacter enzyme. |

## Limits And Additional Notes

- No matched physiological external acceptor, route-wide physiological flux, native occupancy or member-specific catalyst assignment follows from FAD in a recombinant crystal, historical K172/KB740 assays or the other Geobacter experiments.
- Three-hour reconstitution, native gel-filtration mass, 1.1 flavin/subunit titration and apparent FAD Km were measured for KB740. Table 3 also records shorter K172 FAD reconstitutions. N-terminal comparisons cannot assign a full modern sequence.
- The deposited saturated GRA chemical-component model and publication’s unsaturated-glutaconyl name remain inconsistent. Neither the actual oxidation state of the crystallized material nor the full primary account of the 2010 kinetics was recovered.
- The first Swiss-Prot release contained the conflicting values and units. The experiment or annotation process underlying the 25 µM and 11 mmol/min/mg values remains unresolved.
- The 2009 Fig. 2B right reaction used artificial ferrocenium. The no-enzyme control was sampled at 0 min, and Results gives an approximate Ki of 5–10 µM. Materials and Methods specifies 16 and 40 µM inhibitor at 80 µM substrate, whereas Results reports 15 and 40 µM at 100 µM substrate for the 25% and 10% residual rates. No ETF-dependent reconstitution or in-cell inhibition was reported there.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-glutaryl-native-product-inhibition-and-separation
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of glutaryl-CoA degradation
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
summary: The first-member substrate and product now carry direct HPLC/MS evidence
  from the recombinant DSM2059 nondecarboxylating enzyme. A separate signed edge captures
  glutaconyl-CoA inhibition in that preparation and records the Methods/Results concentration
  discrepancy. The two historical findings remain open.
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
  - path: data/pathways/glutaryl-coa-degradation.yaml
    sha256: 9233309e5a7113d69397a3230b826f8a2a4d2ee893468f7ce0a3999b7c869f64
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T143113Z-glutaryl-strain-structures-and-issuer-provenance/review.yaml
    sha256: 9088ba2123a8a172cdcee60b8aa7eafdedde646be4f5dad17bf7d2816a09744d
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
- target_id: MetaCyc:PWY-5177
  path: data/pathways/glutaryl-coa-degradation.yaml
  label: glutaryl-CoA degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutaryl-coa-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-5177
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
  - MetaCyc:PWY-5177
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - MetaCyc:PWY-5177
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-5177
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/glutaryl-coa-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 9233309e5a7113d69397a3230b826f8a2a4d2ee893468f7ce0a3999b7c869f64
  summary: The current native record has 84 top-level edges, 0 detailed contexts,
    and 65 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-glutaryl-strain-structures-and-issuer-provenance/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 9088ba2123a8a172cdcee60b8aa7eafdedde646be4f5dad17bf7d2816a09744d
  summary: The verified chemical product and inhibitor do not identify a native ETF
    or explain the issuer’s separate historical Michaelis constant and unit discrepancy.
    Both previous findings and their actions remain open.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-5177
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
  summary: Figure 2 separates native extract, recombinant DSM2059 and native Geobacter
    assay panels. The 20-minute DSM2059 product measurement and its no-enzyme zero-time
    control belong to the same comparison. The Results report the two residual initial
    rates for the purified recombinant enzyme. The Methods and Results describe different
    substrate and lower inhibitor concentrations.
- evidence_id: native-strain-enzymes
  kind: primary_source
  reference: PMID:8439237 https://link.springer.com/article/10.1007/BF00250279
  locator: Original Springer, printed pp. 175–179. Table 1 and footnote, separate
    final fractions in Table 2, reconstitution Table 3, plus denaturing and native
    measurements distinguished in figures and methods.
  support: supports
  snapshot_sha256: b72fb2b6d7bcec38ead9ccfc30b00e4f18bc13fbd5510d2570e93a29d38460f6
  summary: Read the original eight-page Springer paper and directly inspected original
    images of printed pp. 177–179. Table 1 and its footnote distinguish assays of
    benzoate/nitrate-grown K172 and KB740 from DCIP/PMS alternatives. Table 2 lists
    K172 final fraction glutaryl/glutaconyl activities 105/170 nkat/mg and KB740 final
    fraction 170/210 nkat/mg. Dehydrogenase was assayed with ferricenium and glutaconyl-CoA
    decarboxylation in the coupled auxiliary-enzyme assay. After 30 min with FAD,
    Table 3 reports K172 23/19% and KB740 30/28% of their respective untreated activities.
    The K172 three-hour cells are n.d. The three-hour KB740 FAD values are 78/67%.
    Both show 41-kDa bands by SDS-PAGE; the measured native mass of 170 kDa, 1.1 flavin/subunit
    titration, and 0.25 µM apparent FAD Km belong to KB740. No new sequence identity
    or physiological ETF follows. The two strain blots and N-terminal sequences were
    kept distinct.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gdh-crystal-acyl
  kind: database
  reference: DOI:10.2210/pdb3mpi/pdb https://www.rcsb.org/structure/3MPI
  locator: Original compressed wwPDB PDBx/mmCIF. Protein entity, exact UniProt alignment
    and construct differences, atom sites and embedded GRA ligand dictionary.
  support: supports
  snapshot_sha256: acaefb91c2bbbe159228ffa9d9a009580fd7aa8bba1dc29ae7322515bfee4fb1
  summary: Parsed the original compressed mmCIF using an installed Biopython reader
    and reconciled the deposited reference/entity sequences with the original C3UVB0
    issuer sequence. All four author chains A/B/C/D map 1–389 to C3UVB0 followed by
    the KGHHHHHH expression tag. The organism is D. multivorans, expression host E.
    coli. There is one FAD (auth 400) and one GRA (auth 402) on each chain. Embedded
    GRA is glutaryl-CoA; the S1-C7 carbonyl through C8, C9, C10 to C11 has saturated
    C-C bonds. The independent CCD GRA record reports the same glutaryl ligand, formula
    C26H42N7O19P3S. Resolving the actual ligand oxidation state would require additional
    primary evidence.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gdh-crystal-comparison
  kind: database
  reference: DOI:10.2210/pdb3mpj/pdb https://www.rcsb.org/structure/3MPJ
  locator: Original compressed wwPDB PDBx/mmCIF. Two polymer entities, auth chains,
    FAD and chloride atom sites and nonpolymer entities.
  support: supports
  snapshot_sha256: 044a2f5a2e92f37c351a21736957afb4352068ea595cc9ac88d90a607076cbc9
  summary: Six author enzyme chains A/B/D/E/F/G contain one FAD and one chloride each.
    No acyl-CoA appears in the chemical entities or coordinates. The enzyme aligns
    to native C3UVB0 1–389 followed by the tagged extension. A separate chain Y is
    an eight-residue KGHHHHHH peptide. Asymmetric-unit chains, biological assemblies
    reported in the deposit, solution stoichiometry and physiological cofactor occupancy
    are independent claims.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: acyl-ligand-dictionary
  kind: database
  reference: PDB CCD GRA https://www.rcsb.org/ligand/GRA
  locator: GRA formula, chemical-component bond records and chemical descriptors.
  support: supports
  snapshot_sha256: 41e2e219022cd04681ef530cbb13e6463fc551d8943b6b7210972fe479f7390b
  summary: The CCD defines saturated glutaryl-CoA. Its bond definition does not independently
    determine in-crystal oxidation state.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: primary-ligand-wording
  kind: primary_source
  reference: PMID:20486657 https://pubmed.ncbi.nlm.nih.gov/20486657/
  locator: Original author abstract at Europe PMC. First structural comparison, nominal
    resolution and ligand name.
  support: context_only
  snapshot_sha256: a719443f415f7931925771858a20851ae0e5be07720affb16810a36cbe9ca8db
  summary: The author abstract explicitly names glutaconyl-CoA for the 2.05 Å structure
    and the comparator at 2.1 Å. The authentic supplement contains construct/primer
    evidence. The public DORA GetItem API identifies only one publisher PDF with availability
    intranet/access restricted; MPG lists metadata, the corresponding-author group
    links to ACS, and the DNB SRU identifies a 120-leaf 2009 print thesis without
    an electronic-full-text field. No primary 2010 main text, independent experimental
    account of the relative ligand redox states or kinetic attribution was obtained.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: dsm-kinetics
  kind: primary_source
  reference: PMID:19395484 https://pmc.ncbi.nlm.nih.gov/articles/PMC2698508/
  locator: Original HTML, Methods ferrocenium activity, Results on recombinant GDHDes
    and abstract kinetics.
  support: supports
  snapshot_sha256: e0583c654b603e47848c1f97405022cce2e8bb0540afa84926472570eabfd70f
  summary: The original 2009 paper reports a tagged recombinant DSM2059 GDH preparation
    in a ferrocenium assay. Glutaryl-CoA Km 52 ± 5 µM and Vmax 11 ± 1 µmol/min/mg
    apply to that preparation. Native and recombinant GS15 decarboxylating GDH, DSM2059
    nondecarboxylating GDH, and membrane-extract conversion remain different enzyme
    and assay contexts.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: earlier-trembl
  kind: database
  reference: UniSave C3UVB0 v20 https://rest.uniprot.org/unisave/C3UVB0?format=txt&versions=20
  locator: May 2012 TrEMBL sequence, references, protein annotation and absence of
    kinetic entries.
  support: supports
  snapshot_sha256: 7d1bba9c9885db4f728d3aa741f3e4af38db7cd8bb83a9cd6769f631e046b98f
  summary: The pre-review version has the same 389-residue sequence and no Km or Vmax
    in its comments.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: first-reviewed-kinetics
  kind: database
  reference: UniSave C3UVB0 v21 https://rest.uniprot.org/unisave/C3UVB0?format=txt&versions=21
  locator: Entry audit, references 1 and 2 and kinetic parameters in the first Swiss-Prot
    entry.
  support: supports
  snapshot_sha256: a757982527d15ddc417447edac9283a96e96e9202a0cdb59326a912d02ec1246
  summary: C3UVB0 TrEMBL v20 (May 2012) has no kinetic values. The first reviewed
    release v21 (5 Sep 2012) introduces Km 25 µM and Vmax 11 mmol/min/mg. Its 2009
    and 2010 publication lines and kinetic comment supply no per-value provenance.
    Current v77 (4 Nov 2026), sequence version 1, retains these values and units without
    per-value evidence. The original 2009 Vmax differs by a factor of 1000 after conversion,
    and its Km also differs. The historical record establishes when the pair appeared,
    not why or which experiment supplied it.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: current-protein-issuer
  kind: database
  reference: UniProtKB:C3UVB0 https://rest.uniprot.org/uniprotkb/C3UVB0.json
  locator: Reviewed entry v77, sequence v1, primary accession, protein name, sequence
    and the separate cofactor and kinetics comments.
  support: supports
  snapshot_sha256: 298f1a8cce2be92b99c51f2d6fe2dddf6384a077b5add4b8f9bcfac97dd426ea
  summary: Current v77 retains 25 µM and 11 mmol/min/mg without per-value evidence.
    Cofactor evidence cites both 2009 and 2010 independently. Complete native 389-residue
    sequence equals the aligned portion of each crystal construct.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: dsm2059-product-separation
  kind: primary_source
  reference: PMID:19395484
  locator: HPLC analysis of enzymatic glutaryl-CoA conversion, Fig. 2A/B right and
    caption; Results, Kinetic properties of recombinant GDHDes.
  support: supports
  snapshot_sha256: e0583c654b603e47848c1f97405022cce2e8bb0540afa84926472570eabfd70f
  summary: Fig. 2B right shows formation of glutaconyl-CoA by the recombinant D. multivorans
    preparation with ferrocenium. The product peak was assigned m/z 880.1 [M+H]+ versus
    882.3 for glutaryl-CoA. Crotonyl-CoA was undetected in this preparation. The experiment
    does not identify a physiological ETF.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: dsm2059-product-response
  kind: primary_source
  reference: PMID:19395484
  locator: Materials and Methods, kinetic measurements, sentence beginning “For testing
    the inhibition of glutaconyl-CoA”. Results, Kinetic properties of recombinant
    GDHDes, paragraph beginning “HPLC analysis with ferrocenium hexafluorophosphate”.
  support: supports
  snapshot_sha256: e0583c654b603e47848c1f97405022cce2e8bb0540afa84926472570eabfd70f
  summary: Results reports 25% and 10% of control initial rate at 15 and 40 µM added
    glutaconyl-CoA with 100 µM glutaryl-CoA. Methods specifies 16 and 40 µM inhibitor
    with 80 µM substrate. The lower inhibitor and substrate concentrations differ
    between accounts. Results estimates an apparent competitive Ki of 5–10 µM for
    the recombinant DSM2059 GDH.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: dsm2059-original-chromatogram
  kind: primary_source
  reference: PMID:19395484
  locator: Original Fig. 2, column II, panels A–C; plotted A260 versus retention time.
  support: supports
  snapshot_sha256: 44b23b82c98fb1816770a27307ee3beec1ca2b0fd73d6c72dc4b2696ad611030
  summary: IIA shows substrate peak 1 at zero time without enzyme. IIB shows substrate
    peak 1 and product peak 2 in the 20-min recombinant DSM2059 sample. IIC shows
    peak 6 with the distinct native Geobacter enzyme.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The first-member substrate and product now carry direct HPLC/MS evidence
    from the recombinant DSM2059 nondecarboxylating enzyme. A separate signed edge
    captures glutaconyl-CoA inhibition in that preparation and records the Methods/Results
    concentration discrepancy. The two historical findings remain open.
  target_ids:
  - MetaCyc:PWY-5177
  evidence_ids:
  - native
  - native-strain-enzymes
  - gdh-crystal-acyl
  - gdh-crystal-comparison
  - acyl-ligand-dictionary
  - primary-ligand-wording
  - dsm-kinetics
  - earlier-trembl
  - first-reviewed-kinetics
  - current-protein-issuer
  - dsm2059-product-separation
  - dsm2059-product-response
  - dsm2059-original-chromatogram
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Figure 2 separates native extract, recombinant DSM2059 and native Geobacter
    assay panels. The 20-minute DSM2059 product measurement and its no-enzyme zero-time
    control belong to the same comparison. The Results report the two residual initial
    rates for the purified recombinant enzyme. The Methods and Results describe different
    substrate and lower inhibitor concentrations. The original 2009 article names
    the recombinant construct, the GCDH gene deposit, artificial acceptor, product
    masses, both sets of added-product and substrate concentrations, Results-scoped
    residual rates and the approximate inhibition-constant estimate. Its native Geobacter
    preparation and the separate 1993 K172 study retain distinct attributions.
  target_ids:
  - MetaCyc:PWY-5177
  evidence_ids:
  - native
  - native-strain-enzymes
  - gdh-crystal-acyl
  - gdh-crystal-comparison
  - acyl-ligand-dictionary
  - primary-ligand-wording
  - dsm-kinetics
  - earlier-trembl
  - first-reviewed-kinetics
  - current-protein-issuer
  - dsm2059-product-separation
  - dsm2059-product-response
  - dsm2059-original-chromatogram
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The verified chemical product and inhibitor do not identify a native ETF
    or explain the issuer’s separate historical Michaelis constant and unit discrepancy.
    Both previous findings and their actions remain open.
  target_ids:
  - MetaCyc:PWY-5177
  evidence_ids:
  - native
  - native-strain-enzymes
  - gdh-crystal-acyl
  - gdh-crystal-comparison
  - acyl-ligand-dictionary
  - primary-ligand-wording
  - dsm-kinetics
  - earlier-trembl
  - first-reviewed-kinetics
  - current-protein-issuer
  - dsm2059-product-separation
  - dsm2059-product-response
  - dsm2059-original-chromatogram
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:PWY-5177
  evidence_ids:
  - projection
findings:
- finding_id: physiological-acceptor
  issue_key: glutaryl-20261212-physiological-acceptor
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: External physiological acceptor and assignment to the isolated nondecarboxylating
    member remain unresolved
  description: The recombinant DSM2059 GDH directly converts glutaryl-CoA to glutaconyl-CoA
    with artificial ferrocenium and is inhibited by added product. Its bound FAD is
    sequence- and structure-supported. The measured BamOP partner belongs to the Geobacter
    decarboxylating composite. The physiological partner of the DSM2059 enzyme remains
    unknown.
  target_ids:
  - MetaCyc:PWY-5177
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - native-strain-enzymes
  - gdh-crystal-acyl
  - gdh-crystal-comparison
  - acyl-ligand-dictionary
  - primary-ligand-wording
  - dsm-kinetics
  - earlier-trembl
  - first-reviewed-kinetics
  - current-protein-issuer
  - dsm2059-product-separation
  - dsm2059-product-response
  - dsm2059-original-chromatogram
  - predecessor
  normalization_reason: The product-resolved reaction and controlled initial-rate
    assay narrow material chemistry without measuring transfer to a native ETF.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutaryl-coa-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T111722Z-glutaryl-microbes-causal-graph
    finding_id: physiological-acceptor
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-glutaryl-primary-followup
    finding_id: physiological-acceptor
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-glutaryl-strain-structures-and-issuer-provenance
    finding_id: physiological-acceptor
- finding_id: kinetic-provenance
  issue_key: glutaryl-20261212-kinetic-provenance
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Historical source of the C3UVB0 Km and Vmax unit discrepancy remains unresolved
  description: The 2009 enzyme gave Km 52 ± 5 µM and Vmax 11 ± 1 µmol/min/mg. Paired
    historical issuer versions establish that Km 25 µM and Vmax 11 mmol/min/mg already
    appeared on first Swiss-Prot review in 2012. Later entries retain the pair without
    per-value provenance. Neither the original coordinates nor the 2010 supplement
    identifies the source of those values.
  target_ids:
  - MetaCyc:PWY-5177
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - native-strain-enzymes
  - gdh-crystal-acyl
  - gdh-crystal-comparison
  - acyl-ligand-dictionary
  - primary-ligand-wording
  - dsm-kinetics
  - earlier-trembl
  - first-reviewed-kinetics
  - current-protein-issuer
  - dsm2059-product-separation
  - dsm2059-product-response
  - dsm2059-original-chromatogram
  - predecessor
  normalization_reason: The appearance of values in an issuer revision establishes
    chronology. Neither the publication cited for a crystal structure nor its modeled
    ligand determines assay preparation or kinetic units.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutaryl-coa-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T111722Z-glutaryl-microbes-causal-graph
    finding_id: kinetic-provenance
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-glutaryl-primary-followup
    finding_id: kinetic-provenance
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-glutaryl-strain-structures-and-issuer-provenance
    finding_id: kinetic-provenance
actions:
- action_id: resolve-physiological-acceptor
  description: Seek a member-specific experiment identifying the external physiological
    electron-transfer partner of the exact nondecarboxylating protein. Distinguish
    FAD bound in tagged crystals, the 2009 ferrocenium assay, K172/KB740 bifunctional
    enzymes and the Geobacter BamM/BamOP composite.
  finding_ids:
  - physiological-acceptor
  target_ids:
  - MetaCyc:PWY-5177
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutaryl-coa-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain inspected original source, exact preparation and evidence locator.
  - Write supported changes through native history and save a successor scientific
    review.
- action_id: resolve-kinetic-provenance
  description: Recover experimental preparation/assay rows or curator-attributed provenance
    for the historical 25 µM and 11 mmol/min/mg values, with units and construct explicitly
    verified. Continue comparing the authentic 2010 full article or an equivalent
    primary source to 2009. Preserve the documented issuer chronology and the separate
    abstract/deposit ligand discrepancy.
  finding_ids:
  - kinetic-provenance
  target_ids:
  - MetaCyc:PWY-5177
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutaryl-coa-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain inspected original source, exact preparation and evidence locator.
  - Write supported changes through native history and save a successor scientific
    review.
limitations:
- No matched physiological external acceptor, route-wide physiological flux, native
  occupancy or member-specific catalyst assignment follows from FAD in a recombinant
  crystal, historical K172/KB740 assays or the other Geobacter experiments.
- Three-hour reconstitution, native gel-filtration mass, 1.1 flavin/subunit titration
  and apparent FAD Km were measured for KB740. Table 3 also records shorter K172 FAD
  reconstitutions. N-terminal comparisons cannot assign a full modern sequence.
- The deposited saturated GRA chemical-component model and publication’s unsaturated-glutaconyl
  name remain inconsistent. Neither the actual oxidation state of the crystallized
  material nor the full primary account of the 2010 kinetics was recovered.
- The first Swiss-Prot release contained the conflicting values and units. The experiment
  or annotation process underlying the 25 µM and 11 mmol/min/mg values remains unresolved.
- The 2009 Fig. 2B right reaction used artificial ferrocenium. The no-enzyme control
  was sampled at 0 min, and Results gives an approximate Ki of 5–10 µM. Materials
  and Methods specifies 16 and 40 µM inhibitor at 80 µM substrate, whereas Results
  reports 15 and 40 µM at 100 µM substrate for the 25% and 10% residual rates. No
  ETF-dependent reconstitution or in-cell inhibition was reported there.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-glutaryl-strain-structures-and-issuer-provenance
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
