# Scientific successor review of Peptidoglycan cytoplasmic synthesis and recycling pathways

- Review: 20261216T130549Z-wp5060-assembly-activities
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-16T13:05:17.358459Z
- Finished UTC: 2026-12-16T13:05:49.673987Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The graph connects the MurG product to MurJ transport, glycan elongation and DD-transpeptidation in E. coli. Assay evidence distinguishes chain synthesis from peptide transfer. Crr supports MurP-dependent sugar use. Wall remodeling, sugar interconversion and individual phosphate transfers remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base a9824b511ec7dedc57bf06432b03ec5743df14b8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP5060 | data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml | maintained | Peptidoglycan cytoplasmic synthesis and recycling pathways |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/pg-activity-1216/kgx | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | WikiPathways:WP5060 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | WikiPathways:WP5060 | 8422 passed, 3 skipped, 22 warnings in 7981.51s (2:13:01) |
| git diff --check | passed | True | WikiPathways:WP5060 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: WikiPathways:WP5060.

The graph connects the MurG product to MurJ transport, glycan elongation and DD-transpeptidation in E. coli. Assay evidence distinguishes chain synthesis from peptide transfer. Crr supports MurP-dependent sugar use. Wall remodeling, sugar interconversion and individual phosphate transfers remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: WikiPathways:WP5060.

The original GPML event d89b1 remains intact. Precursor accessibility supports MurJ transport. Tagged PBP1B made glycans and peptide-linked dimers from a C55 precursor preparation. The C35 comparison independently distinguishes glycan synthesis and cross-linking by PBP1A and PBP1B. The lysine and meso-DAP analogues both supported chain growth. Only the meso-DAP comparison yielded the diagnostic cross-linked product. The natural carrier assignment depends on other evidence. Protein topology and formal products come from the respective protein and enzyme entries. The crr comparison supports a physiological requirement for Crr under the reported conditions.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: WikiPathways:WP5060.

The three assembly activities have a supported material connection. The MltA sacculus assay leaves the preceding remodeling and chain states unresolved. The Crr growth comparison does not identify individual phosphotransfers to MurP. Interchange between the specific anomers and broader sugar pools also remains unresolved.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP5060.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### periplasmic-assembly-remodeling: Assembly activities are connected, but the transition to the sacculus cleavage substrate remains unresolved

major / open / confirmed; issue key: peptidoglycan-wikipathways-20261213-periplasmic-assembly-remodeling.

The source arrow now has separate transport, elongation and peptide-transfer activities. Product analysis and precursor accessibility support those connections. MltA released the represented muropeptide from an isolated sacculus. These results leave the intervening maturation reactions and their molecular substrates unresolved in vivo.

Disposition: The new links explain how the precursor reaches a peptide-cross-linked polymer. The polymer class alone cannot identify the mature substrate population for wall cleavage or the intervening remodeling reactions.

### sugar-and-pts-handoffs: Sugar-state and phosphotransfer connections remain unresolved

major / open / confirmed; issue key: peptidoglycan-wikipathways-20261213-sugar-and-pts-handoffs.

The NagB-specific anomers and the MurP product N-acetyl-beta-D-muramate 6-phosphate are narrower than the neighboring sugar pools. No direct interconversion is established here. The crr comparison establishes a requirement for glucose-specific EIIA in the tested background. The immediate donor and individual phosphate transfers to MurP remain unresolved.

Disposition: The functional requirement for Crr narrows the physiological assignment. A growth endpoint cannot assign a particular phosphate to a donor protein. The two directed sugar reactions do not measure mutarotation.

## Recommended Actions And Acceptance Checks

### resolve-periplasmic-assembly-remodeling

Seek E. coli product and substrate measurements that connect the peptide-linked polymer through maturation to the specific sacculus material cleaved during recycling. Preserve the distinctions among carrier length, peptide composition and protein preparation.

- Bind exact source files with edge-specific support, construct and compartment scope.
- Validate chemical roles and identities, regenerate projections, and save a successor scientific assessment through native history.

### resolve-sugar-and-pts-handoffs

Check for direct E. coli measurements of sugar interconversion and individual phosphate transfers. Preserve the observed Crr requirement without substituting Crr for the generic histidyl carrier.

- Bind exact source files with edge-specific support, construct and compartment scope.
- Validate chemical roles and identities, regenerate projections, and save a successor scientific assessment through native history.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 241 top-level edges and 148 references. Three activities resolve transport, glycan elongation and peptide cross-linking within the original GPML event. |
| predecessor | reviews/structured/20261215T214147Z-peptidoglycan-ftswi-septal-assays/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The three assembly activities have a supported material connection. The MltA sacculus assay leaves the preceding remodeling and chain states unresolved. The Crr growth comparison does not identify individual phosphotransfers to MurP. Interchange between the specific anomers and broader sugar pools also remains unresolved. |
| projection | Final generated record page and KGX export for WikiPathways:WP5060; .temp/causal-graphs-2026-12-10/pg-activity-1216/final-projection-reading.json and .temp/causal-graphs-2026-12-10/pg-activity-1216/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/wp5060-assembly-activities-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The original GPML event d89b1 remains intact. Precursor accessibility supports MurJ transport. Tagged PBP1B made glycans and peptide-linked dimers from a C55 precursor preparation. The C35 comparison independently distinguishes glycan synthesis and cross-linking by PBP1A and PBP1B. |
| murj-accessibility | PMID:25013077; Figure 1 and Figure 3. BioC offsets 805, 4978, 5705 and 10908. | supports | External cleavage reports accessibility of lipid II. The intact membrane protected the precursor in the sensitive MurJ comparison, and lysis restored cleavage. |
| native-pbp1b | PMID:10564478; Author postprint pp. 1–4, 6 and 16. Carrier, tagged preparation and digest assignments. | supports | The tagged PBP1B gamma preparation made linear glycans and cross-linked peptide dimers. Its C55 substrate supports the native carrier choice. The analyzed precursor mixture included pentapeptide and tetrapeptide units. |
| pbp1a-comparison | PMID:23480167; Author manuscript, body paragraphs 5–6 and 9, Figure 2 and note 8. | supports | E. coli PBP1A extended glycans on each of the two C35 analogues. A peptide cross-link was detected only with meso-DAP. |
| pbp1a-figure | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/56f5/3658469/e1d968bd1d24/nihms455925f2.jpg; Figure 2a structures and 2b traces i–iv. | supports | Product C is a cross-linked dimer. The tetrapeptide monomer B alone would be insufficient evidence for peptide transfer. |
| pbp1b-comparison | DOI:10.1021/ja312510m.s001; Supporting information, Figure S2 and the protein descriptions. | supports | The PBP1B comparison also separates glycan formation from cross-linking of meso-DAP stems. These observations concern the shorter synthetic lipid. |
| glycan-equation | EC:2.4.99.28; ENZYME 04-Nov-2026, EC 2.4.99.28 CA and CC. | supports | The n to n+1 equation includes carrier diphosphate and a hydron. The commentary specifically includes meso-diaminopimelate substitution. |
| transfer-activity | EC:3.4.16.4; ENZYME 04-Nov-2026, EC 3.4.16.4 AN and CA. | supports | The DD-transpeptidase synonym and the second catalytic statement cover transfer. The graph selects that activity and excludes hydrolysis. |
| transporter-activity | GO:0015648; GO release 2026-07-26, GO:0015648 label, namespace and definition. | supports | This molecular function covers transport of lipid-linked peptidoglycans. The primary experiment supplies the bacterial and membrane context. |
| wp-assembly | WikiPathways:WP5060; Issued GPML interaction d89b1 and DataNodes d1db8 and b806f. | supports | The source links the lipid precursor to the layer as an aggregate. Subdivision into activities is a curation decision. |
| pbp1a-topology | UniProtKB:P02918; Reviewed K-12 JSON, comments 0–2 and features 3, 6 and 7. | supports | The annotated glycosyltransferase and transpeptidase sites lie within the periplasmic region. This supplies cellular topology independently of the preparation used in each assay. |
| pbp1b-topology | UniProtKB:P02919; Reviewed K-12 JSON, comments 0–2 and features 3, 15 and 16. | supports | The annotated glycosyltransferase and transpeptidase sites lie within the periplasmic region. This supplies cellular topology independently of the preparation used in each assay. |
| crr-identity | UniProtKB:P69783; Reviewed K-12 entry 162. Protein description, primary accession, organism and first gene name. | supports | Crr is the glucose-specific EIIA component. The reference sequence does not establish the precise allele in the growth comparison. |
| crr-utilization | PMID:15060041; Retained publisher excerpts. Results lines 140–143, Discussion line 167 and Tables 1 and 5, lines 214–216 and 276–284. | supports | ET25 grew on MurNAc. Its crr-deficient derivative JJ3 did not, although it grew on GlcNAc and glycerol. The cAMP-independent background helps separate this phenotype from catabolite repression. This endpoint measures growth. |
| murp-reaction | RHEA:33400; Selected Rhea RDF. Directional reaction 33400, equation and sides. | supports | The net equation specifies uptake and phosphorylation of N-acetyl-beta-D-muramate with a generic phosphohistidyl protein donor. It does not identify that donor as Crr. |
| nagb-reaction | RHEA:12173; Selected Rhea RDF. Directional reaction 12173, equation and sides. | supports | The equation specifies alpha-D-glucosamine 6-phosphate and beta-D-fructose 6-phosphate. The neighboring fructofuranose 6-phosphate class has a broader scope. |
| mc4100-microscopy | PMID:9603865; Figures 1–3 (FtsI) and 8–10 (FtsW); Methods, immunofluorescence and western analysis; Results, the two localization subsections. | supports | In exponentially growing MC4100, indirect immunofluorescence of the endogenous proteins produced midcell bands in approximately 50% (FtsI) or more than 50% (FtsW) of cells. Fig. 1B shows the blocking-peptide control. Figs. 2–3 and 9–10 use independent depletion and immunoblot controls. Occasional polar staining and less clear patterns were reported for FtsW. Neither colocalization with FtsZ, ring membership, protein interactions, wall incorporation, direction of catalysis nor whole-event location is measured by these images. |
| septal-glycan-in-cells | PMID:33495624; PMC-deposited author manuscript, Fig. 1a–c and legend; Results, FtsW is an essential septal PGTase in vivo. | supports | Alkyne-NAM labels newly made glycan chains in live E. coli. In the FtsW comparison, septa labeled fell from 34 ± 4% (970 cells) to 22 ± 4% (723 cells) after selective inactivation. Median intensity in labeled cells was 70 ± 4% of untreated. The estimated reduction in total septal signal was about 55%; errors are SEM, three experiments. BW25113 WT retained a robust signal under both conditions. A separate background testing PBP1B gave 32 ± 1% to 14 ± 3% labeled septa and about 72% total signal loss. The dual FtsW/PBP1B condition approached the MurJ control background. This supports septal glycan assembly in cells. It neither measures an elementary isolated-enzyme rate nor identifies the full polymer distribution. |
| purified-ftswi-binding | PMID:34986161; Published PLOS XML; Figs. 9–10, WT W3 row and adjoining Results; Methods, expression/purification of FtsW-FtsI/PBP3 and fluorescence anisotropy. | supports | His-FtsW and untagged FtsI from E. coli were coexpressed in C43(DE3) and purified from detergent-solubilized membranes. Fluorescence anisotropy for the WT complex gave a fitted Kd of 0.13 µM with NBD-lipid II; the plotted anisotropies are means ± SD of triplicates. No uncertainty for the fitted WT Kd is tabulated. The authors reported no detectable enzymatic activity for their WT complex. These are distinct binding and product observations. The assay does not identify the contacted subunit or establish catalysis by the purified preparation. |
| purified-ftswi-products | PMID:28233869; Published Scientific Reports XML; Fig. 2, FtsW/PBP3 association; Fig. 5A and accompanying Results; Fig. 5B control-lane scope. | supports | The E. coli FtsW and FtsW–PBP3 chromatograms in Fig. 5A retain the PentaP peak and the authors report no polymerization under the stated conditions. Figure 5B is a different TLC experiment with no-protein and PBP1b controls; its other test lanes are orthologues. The reconstitution outcome has no negative implication for the separate intact-cell measurement. |
| division-plane-definition | GO:0032153; QuickGO results[0] id, name, aspect, definition and exact synonym; paired P0AD68 and P0ABG4 issuer GO cross-references. | supports | The active cellular component is the plane of division, generally at midcell in bacteria. Both exact K-12 accessions carry IDA:EcoliWiki for this term. The recorded evidence supports spatial localization of each protein. The separate GO:0030428 source defines a peptidoglycan-containing wall structure and its synonym septum is broad. Neither the wall structure nor membership of a specific septal ring or polymerizing assembly is assigned from the immunofluorescence. |
| mrda-species-inference | UniProtKB:Q2TL65; Original UniProt entry, organism, FUNCTION and CAUTION comments. | supports | Taxon 562, unreviewed Q2TL65. The role comes from the HAMAP rule MF_02081 and the record notes missing conserved residues for propagation of feature annotation. |

## Limits And Additional Notes

- The polymer class does not specify the number of repeat units, the retained carrier or individual cross-links. Material links express substrate use without requiring direct protein contact. The formal hydron and leaving groups were not individually quantified in the comparative assay.
- The native diagram combines several distinct material transformations. Septal alkyne-NAM incorporation and a purified ligand-binding curve do not determine complete native polymer turnover, chain length, exact stoichiometry or a reconstituted E. coli FtsW product. The simple wild-type FtsW complex was inactive under the two inspected purified assay conditions.
- The 1998 localization is protein- and cell-state-specific. The division-plane identifier does not assign the material to the septal wall or a specific ring, or localize every other controller of d89b1.
- Q2TL65 remains a predicted source-diagram assignment at species scope. No K-12 construct is matched to that accession. The predecessor sugar-state and PTS-transfer limitations also remain.
- The MurP growth study is represented by previously retained publisher text and tables. Those excerpts do not report a direct phosphate-transfer measurement.
- The comparative short-carrier assays test polymer formation and peptide transfer. Evidence for the native precursor is recorded separately.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T130549Z-wp5060-assembly-activities
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Peptidoglycan cytoplasmic synthesis and recycling
  pathways
started_at: '2026-12-16T13:05:17.358459Z'
finished_at: '2026-12-16T13:05:49.673987Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The assessment uses the primary-source readings and curation
    performed within the same Codex session.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: The graph connects the MurG product to MurJ transport, glycan elongation
  and DD-transpeptidation in E. coli. Assay evidence distinguishes chain synthesis
  from peptide transfer. Crr supports MurP-dependent sugar use. Wall remodeling, sugar
  interconversion and individual phosphate transfers remain open.
source:
  git_revision: a9824b511ec7dedc57bf06432b03ec5743df14b8
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 49c5f94a0304116372d31f8b271f859bb82324089092f24e2c7bd579400bfd59
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: f0d47ab5ae043f0b73ed3e546ba6254938dd8c01ca84830c44f3dc8eedcd39df
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d4f43798bbb42b6c919567b2f94f5dfa839cbd50bd27a8a5274024bba2760f1f
    role: context
  - path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    sha256: 8e90d0e40eb77ff4591c80d6647dc4b15d6b2d67f356d9dd7f871d294f08e51c
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/wp5060-assembly-activities-application.json
    sha256: 16ba5cbb19f39b1fc0289e22c7e2914a6f5b0b36677d904481d1fc1474b54fc7
    role: context
  - path: reviews/structured/20261215T214147Z-peptidoglycan-ftswi-septal-assays/review.yaml
    sha256: bca71780e9db7c7ffb0904df61774c6e42d33d3e8106d4425350f6b8d5214b3c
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
- target_id: WikiPathways:WP5060
  path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
  label: Peptidoglycan cytoplasmic synthesis and recycling pathways
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP5060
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
  - WikiPathways:WP5060
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/pg-activity-1216/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/pg-activity-1216/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5060
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8422 passed, 3 skipped, 22 warnings in 7981.51s (2:13:01)
  target_ids:
  - WikiPathways:WP5060
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP5060
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-16T13:05:19.528867Z'
  support: supports
  snapshot_sha256: 8e90d0e40eb77ff4591c80d6647dc4b15d6b2d67f356d9dd7f871d294f08e51c
  summary: The record has 241 top-level edges and 148 references. Three activities
    resolve transport, glycan elongation and peptide cross-linking within the original
    GPML event.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-peptidoglycan-ftswi-septal-assays/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-16T13:05:19.528867Z'
  support: context_only
  snapshot_sha256: bca71780e9db7c7ffb0904df61774c6e42d33d3e8106d4425350f6b8d5214b3c
  summary: The three assembly activities have a supported material connection. The
    MltA sacculus assay leaves the preceding remodeling and chain states unresolved.
    The Crr growth comparison does not identify individual phosphotransfers to MurP.
    Interchange between the specific anomers and broader sugar pools also remains
    unresolved.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for WikiPathways:WP5060
  locator: .temp/causal-graphs-2026-12-10/pg-activity-1216/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/pg-activity-1216/final-output-checks.json
  accessed_at: '2026-12-16T13:05:19.528867Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/wp5060-assembly-activities-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-16T13:05:19.528867Z'
  support: supports
  snapshot_sha256: 16ba5cbb19f39b1fc0289e22c7e2914a6f5b0b36677d904481d1fc1474b54fc7
  summary: The original GPML event d89b1 remains intact. Precursor accessibility supports
    MurJ transport. Tagged PBP1B made glycans and peptide-linked dimers from a C55
    precursor preparation. The C35 comparison independently distinguishes glycan synthesis
    and cross-linking by PBP1A and PBP1B.
- evidence_id: murj-accessibility
  kind: primary_source
  reference: PMID:25013077
  locator: Figure 1 and Figure 3. BioC offsets 805, 4978, 5705 and 10908.
  snapshot_sha256: cebed91c06f7518d08b922c7d950afeb199a4040ccb2fc891f94dc9f1eb79197
  support: supports
  summary: External cleavage reports accessibility of lipid II. The intact membrane
    protected the precursor in the sensitive MurJ comparison, and lysis restored cleavage.
  accessed_at: '2026-12-16T13:05:19.528867Z'
- evidence_id: native-pbp1b
  kind: primary_source
  reference: PMID:10564478
  locator: Author postprint pp. 1–4, 6 and 16. Carrier, tagged preparation and digest
    assignments.
  snapshot_sha256: f5a0304297488cb2b6b160836f097fd4283f2b9c9e02ebeb600c4c5afbdb68df
  support: supports
  summary: The tagged PBP1B gamma preparation made linear glycans and cross-linked
    peptide dimers. Its C55 substrate supports the native carrier choice. The analyzed
    precursor mixture included pentapeptide and tetrapeptide units.
  accessed_at: '2026-12-16T13:05:19.528867Z'
- evidence_id: pbp1a-comparison
  kind: primary_source
  reference: PMID:23480167
  locator: Author manuscript, body paragraphs 5–6 and 9, Figure 2 and note 8.
  snapshot_sha256: d1737b5eac2a11fa94e57ba274a534e3d0504e558dba0702d537c9d469f4face
  support: supports
  summary: E. coli PBP1A extended glycans on each of the two C35 analogues. A peptide
    cross-link was detected only with meso-DAP.
  accessed_at: '2026-12-16T13:05:19.528867Z'
- evidence_id: pbp1a-figure
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/56f5/3658469/e1d968bd1d24/nihms455925f2.jpg
  locator: Figure 2a structures and 2b traces i–iv.
  snapshot_sha256: 6fe4022a373df970add7379e8806ada14963f810704ecb9dc0c3844eb1242ec9
  support: supports
  summary: Product C is a cross-linked dimer. The tetrapeptide monomer B alone would
    be insufficient evidence for peptide transfer.
  accessed_at: '2026-12-16T13:05:19.528867Z'
- evidence_id: pbp1b-comparison
  kind: primary_source
  reference: DOI:10.1021/ja312510m.s001
  locator: Supporting information, Figure S2 and the protein descriptions.
  snapshot_sha256: 59f1bfafdaaa918342e18b77072c94dde7ddf5af91ff7a6abfe5f8b8c0d3eec7
  support: supports
  summary: The PBP1B comparison also separates glycan formation from cross-linking
    of meso-DAP stems. These observations concern the shorter synthetic lipid.
  accessed_at: '2026-12-16T13:05:19.528867Z'
- evidence_id: glycan-equation
  kind: database
  reference: EC:2.4.99.28
  locator: ENZYME 04-Nov-2026, EC 2.4.99.28 CA and CC.
  snapshot_sha256: 8864b3b5312248ffbc30dbc8443f925d71a031eec62886648f2415f38ed06942
  support: supports
  summary: The n to n+1 equation includes carrier diphosphate and a hydron. The commentary
    specifically includes meso-diaminopimelate substitution.
  accessed_at: '2026-12-16T13:05:19.528867Z'
- evidence_id: transfer-activity
  kind: database
  reference: EC:3.4.16.4
  locator: ENZYME 04-Nov-2026, EC 3.4.16.4 AN and CA.
  snapshot_sha256: 8864b3b5312248ffbc30dbc8443f925d71a031eec62886648f2415f38ed06942
  support: supports
  summary: The DD-transpeptidase synonym and the second catalytic statement cover
    transfer. The graph selects that activity and excludes hydrolysis.
  accessed_at: '2026-12-16T13:05:19.528867Z'
- evidence_id: transporter-activity
  kind: database
  reference: GO:0015648
  locator: GO release 2026-07-26, GO:0015648 label, namespace and definition.
  snapshot_sha256: 018a7ef0a5bd1c0767abc3d71b413264a25be7579533daf5349f739cd9a122cd
  support: supports
  summary: This molecular function covers transport of lipid-linked peptidoglycans.
    The primary experiment supplies the bacterial and membrane context.
  accessed_at: '2026-12-16T13:05:19.528867Z'
- evidence_id: wp-assembly
  kind: database
  reference: WikiPathways:WP5060
  locator: Issued GPML interaction d89b1 and DataNodes d1db8 and b806f.
  snapshot_sha256: 89ff3159afa8467e032b242c748fc0127c4c5f4d0a936ca0669ad8d45ae3a16e
  support: supports
  summary: The source links the lipid precursor to the layer as an aggregate. Subdivision
    into activities is a curation decision.
  accessed_at: '2026-12-16T13:05:19.528867Z'
- evidence_id: pbp1a-topology
  kind: database
  reference: UniProtKB:P02918
  locator: Reviewed K-12 JSON, comments 0–2 and features 3, 6 and 7.
  snapshot_sha256: 3b827538db68224178fef5b5df5632e333089c659b94aadd4cbd586f0bf94a21
  support: supports
  summary: The annotated glycosyltransferase and transpeptidase sites lie within the
    periplasmic region. This supplies cellular topology independently of the preparation
    used in each assay.
  accessed_at: '2026-12-16T13:05:19.528867Z'
- evidence_id: pbp1b-topology
  kind: database
  reference: UniProtKB:P02919
  locator: Reviewed K-12 JSON, comments 0–2 and features 3, 15 and 16.
  snapshot_sha256: f7678d688131513852ee353b3fa3883ba371c9f33412b1416d4397168796c8e8
  support: supports
  summary: The annotated glycosyltransferase and transpeptidase sites lie within the
    periplasmic region. This supplies cellular topology independently of the preparation
    used in each assay.
  accessed_at: '2026-12-16T13:05:19.528867Z'
- evidence_id: crr-identity
  kind: database
  reference: UniProtKB:P69783
  locator: Reviewed K-12 entry 162. Protein description, primary accession, organism
    and first gene name.
  snapshot_sha256: 1d77d8975fbff60a7c7fc727eeb2d8ecfa3b4d6edd85bf335dadd49d69dcb9c6
  support: supports
  summary: Crr is the glucose-specific EIIA component. The reference sequence does
    not establish the precise allele in the growth comparison.
  accessed_at: '2026-12-16T13:05:19.528867Z'
- evidence_id: crr-utilization
  kind: primary_source
  reference: PMID:15060041
  locator: Retained publisher excerpts. Results lines 140–143, Discussion line 167
    and Tables 1 and 5, lines 214–216 and 276–284.
  snapshot_sha256: 288031abb05106c3ba14cdceab1908212832ebd69956a7efe18751837f6f2656
  support: supports
  summary: ET25 grew on MurNAc. Its crr-deficient derivative JJ3 did not, although
    it grew on GlcNAc and glycerol. The cAMP-independent background helps separate
    this phenotype from catabolite repression. This endpoint measures growth.
  accessed_at: '2026-12-16T13:05:19.528867Z'
- evidence_id: murp-reaction
  kind: database
  reference: RHEA:33400
  locator: Selected Rhea RDF. Directional reaction 33400, equation and sides.
  snapshot_sha256: 5b1bcc94ff4f3cabe14aca1dd3c9f810799c04d2a4f78ae36ad035f4ddcfa0f4
  support: supports
  summary: The net equation specifies uptake and phosphorylation of N-acetyl-beta-D-muramate
    with a generic phosphohistidyl protein donor. It does not identify that donor
    as Crr.
  accessed_at: '2026-12-16T13:05:19.528867Z'
- evidence_id: nagb-reaction
  kind: database
  reference: RHEA:12173
  locator: Selected Rhea RDF. Directional reaction 12173, equation and sides.
  snapshot_sha256: 5b1bcc94ff4f3cabe14aca1dd3c9f810799c04d2a4f78ae36ad035f4ddcfa0f4
  support: supports
  summary: The equation specifies alpha-D-glucosamine 6-phosphate and beta-D-fructose
    6-phosphate. The neighboring fructofuranose 6-phosphate class has a broader scope.
  accessed_at: '2026-12-16T13:05:19.528867Z'
- evidence_id: mc4100-microscopy
  kind: primary_source
  reference: PMID:9603865
  locator: Figures 1–3 (FtsI) and 8–10 (FtsW); Methods, immunofluorescence and western
    analysis; Results, the two localization subsections.
  summary: In exponentially growing MC4100, indirect immunofluorescence of the endogenous
    proteins produced midcell bands in approximately 50% (FtsI) or more than 50% (FtsW)
    of cells. Fig. 1B shows the blocking-peptide control. Figs. 2–3 and 9–10 use independent
    depletion and immunoblot controls. Occasional polar staining and less clear patterns
    were reported for FtsW. Neither colocalization with FtsZ, ring membership, protein
    interactions, wall incorporation, direction of catalysis nor whole-event location
    is measured by these images.
  support: supports
  snapshot_sha256: 1c889db8a6f9b237693394282461e56a5d7bdd0705994c9daaba2b4c664e80b7
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: septal-glycan-in-cells
  kind: primary_source
  reference: PMID:33495624
  locator: PMC-deposited author manuscript, Fig. 1a–c and legend; Results, FtsW is
    an essential septal PGTase in vivo.
  summary: Alkyne-NAM labels newly made glycan chains in live E. coli. In the FtsW
    comparison, septa labeled fell from 34 ± 4% (970 cells) to 22 ± 4% (723 cells)
    after selective inactivation. Median intensity in labeled cells was 70 ± 4% of
    untreated. The estimated reduction in total septal signal was about 55%; errors
    are SEM, three experiments. BW25113 WT retained a robust signal under both conditions.
    A separate background testing PBP1B gave 32 ± 1% to 14 ± 3% labeled septa and
    about 72% total signal loss. The dual FtsW/PBP1B condition approached the MurJ
    control background. This supports septal glycan assembly in cells. It neither
    measures an elementary isolated-enzyme rate nor identifies the full polymer distribution.
  support: supports
  snapshot_sha256: a56462ade5ce40ed5360a2636d846ce567d2bdc59effbf19b68189aaea5606d9
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: purified-ftswi-binding
  kind: primary_source
  reference: PMID:34986161
  locator: Published PLOS XML; Figs. 9–10, WT W3 row and adjoining Results; Methods,
    expression/purification of FtsW-FtsI/PBP3 and fluorescence anisotropy.
  summary: His-FtsW and untagged FtsI from E. coli were coexpressed in C43(DE3) and
    purified from detergent-solubilized membranes. Fluorescence anisotropy for the
    WT complex gave a fitted Kd of 0.13 µM with NBD-lipid II; the plotted anisotropies
    are means ± SD of triplicates. No uncertainty for the fitted WT Kd is tabulated.
    The authors reported no detectable enzymatic activity for their WT complex. These
    are distinct binding and product observations. The assay does not identify the
    contacted subunit or establish catalysis by the purified preparation.
  support: supports
  snapshot_sha256: f483f2b17ba3cb4fb635849279a4b940e062f93027d39c41863cdb3b89610c5c
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: purified-ftswi-products
  kind: primary_source
  reference: PMID:28233869
  locator: Published Scientific Reports XML; Fig. 2, FtsW/PBP3 association; Fig. 5A
    and accompanying Results; Fig. 5B control-lane scope.
  summary: The E. coli FtsW and FtsW–PBP3 chromatograms in Fig. 5A retain the PentaP
    peak and the authors report no polymerization under the stated conditions. Figure
    5B is a different TLC experiment with no-protein and PBP1b controls; its other
    test lanes are orthologues. The reconstitution outcome has no negative implication
    for the separate intact-cell measurement.
  support: supports
  snapshot_sha256: 1bcac61e5634eb2e6ae7d4678779b3aeb713846282493a0a16c05e0300bf0f52
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: division-plane-definition
  kind: database
  reference: GO:0032153
  locator: QuickGO results[0] id, name, aspect, definition and exact synonym; paired
    P0AD68 and P0ABG4 issuer GO cross-references.
  summary: The active cellular component is the plane of division, generally at midcell
    in bacteria. Both exact K-12 accessions carry IDA:EcoliWiki for this term. The
    recorded evidence supports spatial localization of each protein. The separate
    GO:0030428 source defines a peptidoglycan-containing wall structure and its synonym
    septum is broad. Neither the wall structure nor membership of a specific septal
    ring or polymerizing assembly is assigned from the immunofluorescence.
  support: supports
  snapshot_sha256: 2488b76a166c17d9721dba8697cd6111c9120b5663960fd8c3414377b6f41de9
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: mrda-species-inference
  kind: database
  reference: UniProtKB:Q2TL65
  locator: Original UniProt entry, organism, FUNCTION and CAUTION comments.
  summary: Taxon 562, unreviewed Q2TL65. The role comes from the HAMAP rule MF_02081
    and the record notes missing conserved residues for propagation of feature annotation.
  snapshot_sha256: 4dcb72b8eeb84d0f947b8f902e36fb6f33d64d35c702eae8f0b27abefd30f99d
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The graph connects the MurG product to MurJ transport, glycan elongation
    and DD-transpeptidation in E. coli. Assay evidence distinguishes chain synthesis
    from peptide transfer. Crr supports MurP-dependent sugar use. Wall remodeling,
    sugar interconversion and individual phosphate transfers remain open.
  target_ids:
  - WikiPathways:WP5060
  evidence_ids:
  - native
  - murj-accessibility
  - native-pbp1b
  - pbp1a-comparison
  - pbp1a-figure
  - pbp1b-comparison
  - glycan-equation
  - transfer-activity
  - transporter-activity
  - wp-assembly
  - pbp1a-topology
  - pbp1b-topology
  - crr-identity
  - crr-utilization
  - murp-reaction
  - nagb-reaction
  - mc4100-microscopy
  - septal-glycan-in-cells
  - purified-ftswi-binding
  - purified-ftswi-products
  - division-plane-definition
  - mrda-species-inference
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The original GPML event d89b1 remains intact. Precursor accessibility supports
    MurJ transport. Tagged PBP1B made glycans and peptide-linked dimers from a C55
    precursor preparation. The C35 comparison independently distinguishes glycan synthesis
    and cross-linking by PBP1A and PBP1B. The lysine and meso-DAP analogues both supported
    chain growth. Only the meso-DAP comparison yielded the diagnostic cross-linked
    product. The natural carrier assignment depends on other evidence. Protein topology
    and formal products come from the respective protein and enzyme entries. The crr
    comparison supports a physiological requirement for Crr under the reported conditions.
  target_ids:
  - WikiPathways:WP5060
  evidence_ids:
  - native
  - murj-accessibility
  - native-pbp1b
  - pbp1a-comparison
  - pbp1a-figure
  - pbp1b-comparison
  - glycan-equation
  - transfer-activity
  - transporter-activity
  - wp-assembly
  - pbp1a-topology
  - pbp1b-topology
  - crr-identity
  - crr-utilization
  - murp-reaction
  - nagb-reaction
  - mc4100-microscopy
  - septal-glycan-in-cells
  - purified-ftswi-binding
  - purified-ftswi-products
  - division-plane-definition
  - mrda-species-inference
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The three assembly activities have a supported material connection. The
    MltA sacculus assay leaves the preceding remodeling and chain states unresolved.
    The Crr growth comparison does not identify individual phosphotransfers to MurP.
    Interchange between the specific anomers and broader sugar pools also remains
    unresolved.
  target_ids:
  - WikiPathways:WP5060
  evidence_ids:
  - native
  - murj-accessibility
  - native-pbp1b
  - pbp1a-comparison
  - pbp1a-figure
  - pbp1b-comparison
  - glycan-equation
  - transfer-activity
  - transporter-activity
  - wp-assembly
  - pbp1a-topology
  - pbp1b-topology
  - crr-identity
  - crr-utilization
  - murp-reaction
  - nagb-reaction
  - mc4100-microscopy
  - septal-glycan-in-cells
  - purified-ftswi-binding
  - purified-ftswi-products
  - division-plane-definition
  - mrda-species-inference
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - WikiPathways:WP5060
  evidence_ids:
  - projection
findings:
- finding_id: periplasmic-assembly-remodeling
  issue_key: peptidoglycan-wikipathways-20261213-periplasmic-assembly-remodeling
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Assembly activities are connected, but the transition to the sacculus cleavage
    substrate remains unresolved
  description: The source arrow now has separate transport, elongation and peptide-transfer
    activities. Product analysis and precursor accessibility support those connections.
    MltA released the represented muropeptide from an isolated sacculus. These results
    leave the intervening maturation reactions and their molecular substrates unresolved
    in vivo.
  target_ids:
  - WikiPathways:WP5060
  field_paths:
  - reactions
  - mechanistic_edges[causal-review-95]
  - mechanistic_edges[causal-review-43]
  - mechanistic_edges[causal-review-44]
  - participants
  - mechanistic_edges[mlta-2013-sacculus-assay]
  - mechanistic_edges[causal-review-64]
  - mechanistic_edges[causal-review-94]
  - mechanistic_edges[septal-location-ftsi]
  - mechanistic_edges[septal-location-ftsw]
  - mechanistic_edges[pg-lipid-ii-to-transport]
  - mechanistic_edges[pg-murj-transport]
  - mechanistic_edges[pg-transport-to-polymerization]
  - mechanistic_edges[pg-glycan-chain]
  - mechanistic_edges[pg-glycan-to-crosslink]
  - mechanistic_edges[pg-crosslink-polymer]
  - mechanistic_edges[pg-pbp1a-glycan]
  - mechanistic_edges[pg-pbp1a-crosslink]
  - mechanistic_edges[pg-pbp1b-glycan]
  - mechanistic_edges[pg-pbp1b-crosslink]
  evidence_ids:
  - native
  - murj-accessibility
  - native-pbp1b
  - pbp1a-comparison
  - pbp1a-figure
  - pbp1b-comparison
  - glycan-equation
  - transfer-activity
  - transporter-activity
  - wp-assembly
  - pbp1a-topology
  - pbp1b-topology
  - mc4100-microscopy
  - septal-glycan-in-cells
  - purified-ftswi-binding
  - purified-ftswi-products
  - division-plane-definition
  - mrda-species-inference
  - predecessor
  normalization_reason: The new links explain how the precursor reaches a peptide-cross-linked
    polymer. The polymer class alone cannot identify the mature substrate population
    for wall cleavage or the intervening remodeling reactions.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000813Z-peptidoglycan-wikipathways-causal-graph
    finding_id: periplasmic-assembly-remodeling
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-murp-primary-followup
    finding_id: periplasmic-assembly-remodeling
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T110447Z-mlta-pbp1b-primary-followup
    finding_id: periplasmic-assembly-remodeling
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-peptidoglycan-ftswi-septal-assays
    finding_id: periplasmic-assembly-remodeling
  disposition_reason: The new links explain how the precursor reaches a peptide-cross-linked
    polymer. The polymer class alone cannot identify the mature substrate population
    for wall cleavage or the intervening remodeling reactions.
- finding_id: sugar-and-pts-handoffs
  issue_key: peptidoglycan-wikipathways-20261213-sugar-and-pts-handoffs
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Sugar-state and phosphotransfer connections remain unresolved
  description: The NagB-specific anomers and the MurP product N-acetyl-beta-D-muramate
    6-phosphate are narrower than the neighboring sugar pools. No direct interconversion
    is established here. The crr comparison establishes a requirement for glucose-specific
    EIIA in the tested background. The immediate donor and individual phosphate transfers
    to MurP remain unresolved.
  target_ids:
  - WikiPathways:WP5060
  field_paths:
  - mechanistic_edges
  - reactions
  - participants
  - mechanistic_edges[pg-crr-murp]
  - mechanistic_edges[causal-review-103]
  - mechanistic_edges[causal-review-1]
  - mechanistic_edges[causal-review-36]
  evidence_ids:
  - native
  - crr-identity
  - crr-utilization
  - murp-reaction
  - nagb-reaction
  - predecessor
  normalization_reason: The functional requirement for Crr narrows the physiological
    assignment. A growth endpoint cannot assign a particular phosphate to a donor
    protein. The two directed sugar reactions do not measure mutarotation.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000813Z-peptidoglycan-wikipathways-causal-graph
    finding_id: sugar-and-pts-handoffs
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-murp-primary-followup
    finding_id: sugar-and-pts-handoffs
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T110447Z-mlta-pbp1b-primary-followup
    finding_id: sugar-and-pts-handoffs
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-peptidoglycan-ftswi-septal-assays
    finding_id: sugar-and-pts-handoffs
  disposition_reason: The functional requirement for Crr narrows the physiological
    assignment. A growth endpoint cannot assign a particular phosphate to a donor
    protein. The two directed sugar reactions do not measure mutarotation.
actions:
- action_id: resolve-periplasmic-assembly-remodeling
  description: Seek E. coli product and substrate measurements that connect the peptide-linked
    polymer through maturation to the specific sacculus material cleaved during recycling.
    Preserve the distinctions among carrier length, peptide composition and protein
    preparation.
  finding_ids:
  - periplasmic-assembly-remodeling
  target_ids:
  - WikiPathways:WP5060
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
  acceptance_checks:
  - Bind exact source files with edge-specific support, construct and compartment
    scope.
  - Validate chemical roles and identities, regenerate projections, and save a successor
    scientific assessment through native history.
- action_id: resolve-sugar-and-pts-handoffs
  description: Check for direct E. coli measurements of sugar interconversion and
    individual phosphate transfers. Preserve the observed Crr requirement without
    substituting Crr for the generic histidyl carrier.
  finding_ids:
  - sugar-and-pts-handoffs
  target_ids:
  - WikiPathways:WP5060
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained pathway record
  acceptance_checks:
  - Bind exact source files with edge-specific support, construct and compartment
    scope.
  - Validate chemical roles and identities, regenerate projections, and save a successor
    scientific assessment through native history.
limitations:
- The polymer class does not specify the number of repeat units, the retained carrier
  or individual cross-links. Material links express substrate use without requiring
  direct protein contact. The formal hydron and leaving groups were not individually
  quantified in the comparative assay.
- The native diagram combines several distinct material transformations. Septal alkyne-NAM
  incorporation and a purified ligand-binding curve do not determine complete native
  polymer turnover, chain length, exact stoichiometry or a reconstituted E. coli FtsW
  product. The simple wild-type FtsW complex was inactive under the two inspected
  purified assay conditions.
- The 1998 localization is protein- and cell-state-specific. The division-plane identifier
  does not assign the material to the septal wall or a specific ring, or localize
  every other controller of d89b1.
- Q2TL65 remains a predicted source-diagram assignment at species scope. No K-12 construct
  is matched to that accession. The predecessor sugar-state and PTS-transfer limitations
  also remain.
- The MurP growth study is represented by previously retained publisher text and tables.
  Those excerpts do not report a direct phosphate-transfer measurement.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-peptidoglycan-ftswi-septal-assays
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The comparative short-carrier assays test polymer formation and peptide transfer.
  Evidence for the native precursor is recorded separately.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
