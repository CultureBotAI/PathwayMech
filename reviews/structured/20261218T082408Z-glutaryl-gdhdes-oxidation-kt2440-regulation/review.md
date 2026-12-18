# Scientific successor review of glutaryl-CoA degradation

- Review: 20261218T082408Z-glutaryl-gdhdes-oxidation-kt2440-regulation
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-18T08:24:02.004669Z
- Finished UTC: 2026-12-18T08:24:08.871121Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Recombinant DSM 2059 GDHDes supports a separate nondecarboxylating oxidation with a generic acceptor. GcdR promotes gcdH transcription in KT2440. Four gene products are identified, while the corresponding reaction assignments remain predictions.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 1e4e3da4b3105638a2a782c6c137deed6d16a7d4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-5177 | data/pathways/glutaryl-coa-degradation.yaml | maintained | glutaryl-CoA degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/kgx | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-5177 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-5177 | 8448 passed, 3 skipped, 22 warnings in 8262.50s (2:17:42) |
| git diff --check | passed | True | MetaCyc:PWY-5177 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-5177.

Recombinant DSM 2059 GDHDes supports a separate nondecarboxylating oxidation with a generic acceptor. GcdR promotes gcdH transcription in KT2440. Four gene products are identified, while the corresponding reaction assignments remain predictions.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-5177.

The deposited protein sequence, formal Rhea equation and purified-enzyme chromatogram support the measured oxidation. The solution flavin measurements and crystal ligand counts describe distinct preparations. Reporter, mobility shift and footprint data support KT2440 transcriptional control. The two DSM 2059 coding loci give the same protein sequence. The PM1 transcript, WCS417 fitness and KT2440 growth and extract evidence leave four exact catalysis assignments inferred. None of those assignments broadens the pathway taxon list.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:PWY-5177.

The identity of the external electron acceptor and the provenance of the conflicting kinetic entries remain open. The proteomics study identifies several carriers, and the BRENDA rows report no matching 25 µM value.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-5177.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### physiological-acceptor: External physiological acceptor and assignment to the isolated nondecarboxylating member remain unresolved

major / open / confirmed; issue key: glutaryl-20261212-physiological-acceptor.

The recombinant enzyme oxidized glutaryl-CoA to glutaconyl-CoA with ferrocenium. Its physiological electron acceptor remains unresolved. The directional Rhea equation leaves the acceptor generic.

Disposition: The DSM 2059 proteome distinguishes several ETF systems. Their expression patterns and the two identical protein translations cannot establish partner specificity. The Geobacter BamM assay concerns a different enzyme and reaction.

### kinetic-provenance: Historical source of the C3UVB0 Km and Vmax unit discrepancy remains unresolved

major / open / confirmed; issue key: glutaryl-20261212-kinetic-provenance.

The 2009 enzyme gave Km 52 ± 5 µM and Vmax 11 ± 1 µmol/min/mg. Paired historical issuer versions establish that Km 25 µM and Vmax 11 mmol/min/mg already appeared on first Swiss-Prot review in 2012. Later entries retain the pair without per-value provenance. Neither the original coordinates nor the 2010 supplement identifies the source of those values.

Disposition: The BRENDA summaries give 52 and 53 µM for the two studies. Neither the second database nor the matching protein sequences establish the source of the 25 µM entry or explain the thousandfold difference in the units of specific activity.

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
| native | data/pathways/glutaryl-coa-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 95 top-level edges and 89 references. Four predicted catalyst assignments are distinct from four encoding links and the measured nondecarboxylating oxidation. |
| predecessor | reviews/structured/20261215T214147Z-glutaryl-native-product-inhibition-and-separation/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The identity of the external electron acceptor and the provenance of the conflicting kinetic entries remain open. The proteomics study identifies several carriers, and the BRENDA rows report no matching 25 µM value. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-5177; .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-acyl-reactions-application.json; Record-specific candidate, primary and structured source bindings and separate evidence limitations. | supports | The deposited protein sequence, formal Rhea equation and purified-enzyme chromatogram support the measured oxidation. The solution flavin measurements and crystal ligand counts describe distinct preparations. Reporter, mobility shift and footprint data support KT2440 transcriptional control. |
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
| formal-oxidation | RHEA:47421; Release 142 RDF, substrates of 47421 via 47420_L, products via 47420_R, contains1 on all four participants. | supports | The directional equation couples glutaryl-CoA oxidation to reduction of a generic hydrogen acceptor. The product is the trans pentaanion. No named external protein is specified. |
| solution-flavin | PMID:19395484; Fig. 3B, Table 1, GDHDes RC, and Results on molecular properties of recombinant GDHDes. | supports | HPLC measured 0.45 FAD per subunit initially and 0.65 after reconstitution. The tagged preparation had apparent masses of about 43 kDa per subunit and 180 ± 10 kDa in solution. Crystal ligand counts cannot establish native occupancy. |
| mixed-fractions | PMID:19395484; Fig. 2B, left, and Results describing addition of the membrane fraction. | supports | The soluble extract accumulated glutaconyl-CoA. Crotonyl-CoA appeared after addition of the membrane fraction, and the authors describe further conversion to 3-hydroxybutyryl-CoA. They did not establish sodium translocation or identify the electron carrier in this experiment. |
| acd-deposit | NCBIProtein:ACP50614.1; FJ688103.1, acd CDS 2713..3882 between bcl and partial gcd. Compare PMID 19395484, Fig. 4 and the accession statement. | supports | The reported open reading frame length exceeds the deposited 1,170 bases by three. Translation of the deposited coding feature agrees with all 389 residues of C3UVB0. |
| acd-five | NCBIProtein:AOY59275.1; CP015381.1, Dmul_25030 at 2812328..2813497, flanking features and upstream sequence. | supports | The same translation occurs at acdA5. The neighboring bclA and gcdB and 1,000 identical upstream bases support the context of the older deposit, but eight coding nucleotides differ. |
| acd-thirteen | NCBIProtein:AOY60259.1; CP015381.1, Dmul_34900 at 3938700..3939869 and adjacent coding features. | supports | The same translation occurs at acdA13. Its coding sequence differs from the earlier deposit at only one base, but the neighbors differ. No copy-specific assay is inferred. |
| acd-refseq | RefSeq WP_070962329.1 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&amp;id=WP_070962329.1&amp;rettype=gp&amp;retmode=text; DEFINITION, VERSION and sequence of WP_070962329.1. | supports | The 389-residue nonredundant record is multispecies. It cannot resolve which DSM 2059 locus supplied the protein. |
| dsm-carriers | PMID:27846794; Table 1, genome deposition, and Electron transfer flavoproteins, p. 13. | supports | The authors report seven ETF systems and detect five. They associate BamOP with aromatic growth, EtfA1B1 with cyclohexane carboxylate and three others with all conditions tested. These data do not identify a specific GDHDes partner. |
| dsm-carrier-loci | PMID:27846794 Additional file 1 https://pmc-oa-opendata.s3.amazonaws.com/PMC5109826.1/12864_2016_3236_MOESM1_ESM.pdf; Table S1, pp. 5, 6 and 12, Dmul_24470/24480, Dmul_01010/01020 and Dmul_28320/28330. | supports | The three pairs identify distinct BamP/O, EtfB1/A1 and EtfB5/A5 subunits. The table reports annotations and genomic positions. It supplies no selective electron-transfer measurement. |
| brenda-earlier | BRENDA EC 1.3.99.32 record 712280 https://www.brenda-enzymes.info/literature.php?e=1.3.99.32&amp;r=712280; KM Value [mM], glutaryl-CoA entry for D. multivorans. | supports | The 2009 BRENDA summary gives 0.052 mM, consistent with the reported 52 µM. This secondary source does not explain the 25 µM UniProt entry. |
| brenda-later | BRENDA EC 1.3.99.32 record 711251 https://www.brenda-enzymes.info/literature.php?e=1.3.99.32&amp;r=711251; KM Value [mM] and kcat/KM rows for wild-type D. multivorans with glutaryl-CoA. | supports | BRENDA lists 0.053 mM for the wild type in the 2010 study. Its catalytic efficiency entry is a different quantity from Vmax. These secondary rows do not establish either disputed UniProt value. |
| pm1-transcripts | PMID:17890343; Table 1, Mpe_B0547 and Mpe_A3367 rows, and the comparative sequence analysis in Results and Discussion. | supports | The authors call MdpX a candidate dehydrogenase and MdpP the proposed ligase. The table gives 1.7-fold induction of mdpX and the text gives 1.6-fold. The Mpe_A3367 thiolase proposal also rests on indirect evidence. |
| wcs417-fitness | PMID:30746495; Fig. 1B–C, Figs. 2 and 3, PS417_10515, and individual biochemical tests on p. 5. | supports | Pooled fitness and protein abundance implicate PS417_10515 in deoxyribose and deoxyribonate metabolism. Individual growth and enzyme tests in these figures and text concern other genes. The thiolase assignment remains a prediction. |
| kt2440-phenotype | PMID:29844506; Fig. 1b and Fig. 4a–c, especially the 36-hour growth comparison. | supports | The alternative CsiD route affects the phenotype associated with PP_0158. Loss of both routes eliminated growth on glutarate under the reported conditions. These comparisons do not isolate the coupled redox reaction. |
| kt2440-oxidation | PMID:31363033; Fig. 1B–D and enzymatic assays on p. 12. | supports | Glutarate-grown cells had higher gcdH transcript levels and higher glutaryl-CoA oxidation activity than the pyruvate comparison. The crude extract assay used ferricenium. ETF reduction by isolated GcdH was not measured. |
| kt2440-regulator | PMID:31363033; Fig. 3A and 3C–E, Fig. 4A and 4C–D, Fig. 6A–B and the corresponding Results. | supports | His-tagged GcdR bound and protected DNA in the gcdH promoter region. Glutarate still induced the promoter when conversion from lysine and 5-aminovalerate was impaired. This does not establish direct ligand binding. |
| kt2440-reporter | DOI:10.1128/mBio.01570-19; Supplementary Fig. S5, wild type and gcdR deletion on glutarate or pyruvate. | supports | The strong glutarate response of the gcdH promoter depends on GcdR. Both pyruvate signals were low and the difference was marked nonsignificant. |
| strain-control | NCBI Gene 83677406 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=83677406&amp;rettype=xml; Entrezgene_source, Org-ref, strain modifier and protein accession. | supports | Gene 83677406 belongs to NMI24_14. The shared WP_010951547 accession does not establish a KT2440 gene identifier. The encoding edge uses the KT2440 gene frame for PP_0158. |

## Limits And Additional Notes

- No matched physiological external acceptor, route-wide physiological flux, native occupancy or member-specific catalyst assignment follows from FAD in a recombinant crystal, historical K172/KB740 assays or the other Geobacter experiments.
- Three-hour reconstitution, native gel-filtration mass, 1.1 flavin/subunit titration and apparent FAD Km were measured for KB740. Table 3 also records shorter K172 FAD reconstitutions. N-terminal comparisons cannot assign a full modern sequence.
- The deposited saturated GRA chemical-component model and publication’s unsaturated-glutaconyl name remain inconsistent. Neither the actual oxidation state of the crystallized material nor the full primary account of the 2010 kinetics was recovered.
- The first Swiss-Prot release contained the conflicting values and units. The experiment or annotation process underlying the 25 µM and 11 mmol/min/mg values remains unresolved.
- The 2009 Fig. 2B right reaction used artificial ferrocenium. The no-enzyme control was sampled at 0 min, and Results gives an approximate Ki of 5–10 µM. Materials and Methods specifies 16 and 40 µM inhibitor at 80 µM substrate, whereas Results reports 15 and 40 µM at 100 µM substrate for the 25% and 10% residual rates. No ETF-dependent reconstitution or in-cell inhibition was reported there.
- The DSM 2059 genome has two matching translations. Neither locus is uniquely assigned. The ETF proteomics and BRENDA summaries do not replace partner-specific assays or the missing primary kinetic account.
- The PM1 and WCS417 data concern other carbon sources. In KT2440, the reporter and promoter-binding measurements establish regulation, while the specific ETF-coupled catalytic assignment rests on indirect evidence.
- The two DSM 2059 loci encode the same protein sequence. KT2440 promoter evidence identifies a regulatory role for GcdR. The specific carrier and kinetic provenance remain unresolved.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T082408Z-glutaryl-gdhdes-oxidation-kt2440-regulation
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of glutaryl-CoA degradation
started_at: '2026-12-18T08:24:02.004669Z'
finished_at: '2026-12-18T08:24:08.871121Z'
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
summary: Recombinant DSM 2059 GDHDes supports a separate nondecarboxylating oxidation
  with a generic acceptor. GcdR promotes gcdH transcription in KT2440. Four gene products
  are identified, while the corresponding reaction assignments remain predictions.
source:
  git_revision: 1e4e3da4b3105638a2a782c6c137deed6d16a7d4
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 961aee85c6cf2362c90163feafab33ce4705e4f329b0b19d889bfdc9bfc0aee4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e30c73a3b7063981134e72a11b67ad852161afb0ab330ccbd9dfedd37416656b
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: bd0b0f221c509e91258e6474ae28cabd2cac88e0d2420896c80c7565305098a0
    role: context
  - path: data/pathways/glutaryl-coa-degradation.yaml
    sha256: d1fac1ea35e97129af184e606f942700e3781c43954d8ea153f5bbaf9b9bed3d
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-acyl-reactions-application.json
    sha256: b4fdbae76ca5b1b8ccd26d2fcfb66223092b8371cecb73afeb364abf6aa63790
    role: context
  - path: reviews/structured/20261215T214147Z-glutaryl-native-product-inhibition-and-separation/review.yaml
    sha256: 78d94b34c8efe2dafa8e13b580188dfd12364b845ad4d0071176afb2d0053e7c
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
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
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
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8262.50s (2:17:42)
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
  accessed_at: '2026-12-18T08:24:08.871121Z'
  support: supports
  snapshot_sha256: d1fac1ea35e97129af184e606f942700e3781c43954d8ea153f5bbaf9b9bed3d
  summary: The record has 95 top-level edges and 89 references. Four predicted catalyst
    assignments are distinct from four encoding links and the measured nondecarboxylating
    oxidation.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-glutaryl-native-product-inhibition-and-separation/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-18T08:24:08.871121Z'
  support: context_only
  snapshot_sha256: 78d94b34c8efe2dafa8e13b580188dfd12364b845ad4d0071176afb2d0053e7c
  summary: The identity of the external electron acceptor and the provenance of the
    conflicting kinetic entries remain open. The proteomics study identifies several
    carriers, and the BRENDA rows report no matching 25 µM value.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-5177
  locator: .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/final-output-checks.json
  accessed_at: '2026-12-18T08:24:08.871121Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-acyl-reactions-application.json
  locator: Record-specific candidate, primary and structured source bindings and separate
    evidence limitations.
  accessed_at: '2026-12-18T08:24:08.871121Z'
  support: supports
  snapshot_sha256: b4fdbae76ca5b1b8ccd26d2fcfb66223092b8371cecb73afeb364abf6aa63790
  summary: The deposited protein sequence, formal Rhea equation and purified-enzyme
    chromatogram support the measured oxidation. The solution flavin measurements
    and crystal ligand counts describe distinct preparations. Reporter, mobility shift
    and footprint data support KT2440 transcriptional control.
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
- evidence_id: formal-oxidation
  kind: database
  reference: RHEA:47421
  locator: Release 142 RDF, substrates of 47421 via 47420_L, products via 47420_R,
    contains1 on all four participants.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The directional equation couples glutaryl-CoA oxidation to reduction of
    a generic hydrogen acceptor. The product is the trans pentaanion. No named external
    protein is specified.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: solution-flavin
  kind: primary_source
  reference: PMID:19395484
  locator: Fig. 3B, Table 1, GDHDes RC, and Results on molecular properties of recombinant
    GDHDes.
  snapshot_sha256: e0583c654b603e47848c1f97405022cce2e8bb0540afa84926472570eabfd70f
  support: supports
  summary: HPLC measured 0.45 FAD per subunit initially and 0.65 after reconstitution.
    The tagged preparation had apparent masses of about 43 kDa per subunit and 180
    ± 10 kDa in solution. Crystal ligand counts cannot establish native occupancy.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: mixed-fractions
  kind: primary_source
  reference: PMID:19395484
  locator: Fig. 2B, left, and Results describing addition of the membrane fraction.
  snapshot_sha256: e0583c654b603e47848c1f97405022cce2e8bb0540afa84926472570eabfd70f
  support: supports
  summary: The soluble extract accumulated glutaconyl-CoA. Crotonyl-CoA appeared after
    addition of the membrane fraction, and the authors describe further conversion
    to 3-hydroxybutyryl-CoA. They did not establish sodium translocation or identify
    the electron carrier in this experiment.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: acd-deposit
  kind: database
  reference: NCBIProtein:ACP50614.1
  locator: FJ688103.1, acd CDS 2713..3882 between bcl and partial gcd. Compare PMID
    19395484, Fig. 4 and the accession statement.
  snapshot_sha256: 41203f4e54b4def92f736f78960b902f581eda606c7ef85924e8da43a61112ee
  support: supports
  summary: The reported open reading frame length exceeds the deposited 1,170 bases
    by three. Translation of the deposited coding feature agrees with all 389 residues
    of C3UVB0.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: acd-five
  kind: database
  reference: NCBIProtein:AOY59275.1
  locator: CP015381.1, Dmul_25030 at 2812328..2813497, flanking features and upstream
    sequence.
  snapshot_sha256: dd57d42234a566a926f887a806989a977067d0cbaec3f3d151039e99fc543a71
  support: supports
  summary: The same translation occurs at acdA5. The neighboring bclA and gcdB and
    1,000 identical upstream bases support the context of the older deposit, but eight
    coding nucleotides differ.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: acd-thirteen
  kind: database
  reference: NCBIProtein:AOY60259.1
  locator: CP015381.1, Dmul_34900 at 3938700..3939869 and adjacent coding features.
  snapshot_sha256: 806733b256b04cbae7125d4f171f830d22a3b34f5336e5e51f2cb89c1c82d42a
  support: supports
  summary: The same translation occurs at acdA13. Its coding sequence differs from
    the earlier deposit at only one base, but the neighbors differ. No copy-specific
    assay is inferred.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: acd-refseq
  kind: database
  reference: RefSeq WP_070962329.1 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=WP_070962329.1&rettype=gp&retmode=text
  locator: DEFINITION, VERSION and sequence of WP_070962329.1.
  snapshot_sha256: 2b4a7cc41fc03cc6a71e42da06b83a997354298c594d667921d2742fdbc3f3b1
  support: supports
  summary: The 389-residue nonredundant record is multispecies. It cannot resolve
    which DSM 2059 locus supplied the protein.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: dsm-carriers
  kind: primary_source
  reference: PMID:27846794
  locator: Table 1, genome deposition, and Electron transfer flavoproteins, p. 13.
  snapshot_sha256: f5fc23474df00be961a24b82ca731216c3c1643dfab17c3dc4232843eccf9bf6
  support: supports
  summary: The authors report seven ETF systems and detect five. They associate BamOP
    with aromatic growth, EtfA1B1 with cyclohexane carboxylate and three others with
    all conditions tested. These data do not identify a specific GDHDes partner.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: dsm-carrier-loci
  kind: primary_source
  reference: PMID:27846794 Additional file 1 https://pmc-oa-opendata.s3.amazonaws.com/PMC5109826.1/12864_2016_3236_MOESM1_ESM.pdf
  locator: Table S1, pp. 5, 6 and 12, Dmul_24470/24480, Dmul_01010/01020 and Dmul_28320/28330.
  snapshot_sha256: 146e02b9de0e5d2c98aa72b44005cac1dd6f762f68ad1bbce3a035bd7750ef73
  support: supports
  summary: The three pairs identify distinct BamP/O, EtfB1/A1 and EtfB5/A5 subunits.
    The table reports annotations and genomic positions. It supplies no selective
    electron-transfer measurement.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: brenda-earlier
  kind: database
  reference: BRENDA EC 1.3.99.32 record 712280 https://www.brenda-enzymes.info/literature.php?e=1.3.99.32&r=712280
  locator: KM Value [mM], glutaryl-CoA entry for D. multivorans.
  snapshot_sha256: a415959b900aad08c0786a110e92773cec017beb0057d2154a2cb8f0f5a5185d
  support: supports
  summary: The 2009 BRENDA summary gives 0.052 mM, consistent with the reported 52
    µM. This secondary source does not explain the 25 µM UniProt entry.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: brenda-later
  kind: database
  reference: BRENDA EC 1.3.99.32 record 711251 https://www.brenda-enzymes.info/literature.php?e=1.3.99.32&r=711251
  locator: KM Value [mM] and kcat/KM rows for wild-type D. multivorans with glutaryl-CoA.
  snapshot_sha256: f84ecb7e6b4879681b485285d851cbb947f9ba448b9e79c0e7f62449344d45ac
  support: supports
  summary: BRENDA lists 0.053 mM for the wild type in the 2010 study. Its catalytic
    efficiency entry is a different quantity from Vmax. These secondary rows do not
    establish either disputed UniProt value.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pm1-transcripts
  kind: primary_source
  reference: PMID:17890343
  locator: Table 1, Mpe_B0547 and Mpe_A3367 rows, and the comparative sequence analysis
    in Results and Discussion.
  snapshot_sha256: bb305e26f9c7859aadc3888d733fdb195d1ef8c7e75942dc9389b05d5d2b86a1
  support: supports
  summary: The authors call MdpX a candidate dehydrogenase and MdpP the proposed ligase.
    The table gives 1.7-fold induction of mdpX and the text gives 1.6-fold. The Mpe_A3367
    thiolase proposal also rests on indirect evidence.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: wcs417-fitness
  kind: primary_source
  reference: PMID:30746495
  locator: Fig. 1B–C, Figs. 2 and 3, PS417_10515, and individual biochemical tests
    on p. 5.
  snapshot_sha256: 0bba1618c803d475ffe5d5d5328853ed686410dd57f945d0c50d8621754ff69a
  support: supports
  summary: Pooled fitness and protein abundance implicate PS417_10515 in deoxyribose
    and deoxyribonate metabolism. Individual growth and enzyme tests in these figures
    and text concern other genes. The thiolase assignment remains a prediction.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: kt2440-phenotype
  kind: primary_source
  reference: PMID:29844506
  locator: Fig. 1b and Fig. 4a–c, especially the 36-hour growth comparison.
  snapshot_sha256: dd0ef9a45fb99fc7c1bc03c638d8e23f0f9aceb1fb6b3c4913ebd802b60af2d0
  support: supports
  summary: The alternative CsiD route affects the phenotype associated with PP_0158.
    Loss of both routes eliminated growth on glutarate under the reported conditions.
    These comparisons do not isolate the coupled redox reaction.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: kt2440-oxidation
  kind: primary_source
  reference: PMID:31363033
  locator: Fig. 1B–D and enzymatic assays on p. 12.
  snapshot_sha256: a1a14d5eb2f822d2593c05f1714ad81ab67926e8ba31295f9ff900c42fa75f2b
  support: supports
  summary: Glutarate-grown cells had higher gcdH transcript levels and higher glutaryl-CoA
    oxidation activity than the pyruvate comparison. The crude extract assay used
    ferricenium. ETF reduction by isolated GcdH was not measured.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: kt2440-regulator
  kind: primary_source
  reference: PMID:31363033
  locator: Fig. 3A and 3C–E, Fig. 4A and 4C–D, Fig. 6A–B and the corresponding Results.
  snapshot_sha256: a1a14d5eb2f822d2593c05f1714ad81ab67926e8ba31295f9ff900c42fa75f2b
  support: supports
  summary: His-tagged GcdR bound and protected DNA in the gcdH promoter region. Glutarate
    still induced the promoter when conversion from lysine and 5-aminovalerate was
    impaired. This does not establish direct ligand binding.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: kt2440-reporter
  kind: primary_source
  reference: DOI:10.1128/mBio.01570-19
  locator: Supplementary Fig. S5, wild type and gcdR deletion on glutarate or pyruvate.
  snapshot_sha256: 62961259ffce39697dabfad0bf90dc80302d8c446249405fee33fd8c38f27e7d
  support: supports
  summary: The strong glutarate response of the gcdH promoter depends on GcdR. Both
    pyruvate signals were low and the difference was marked nonsignificant.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: strain-control
  kind: database
  reference: NCBI Gene 83677406 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=83677406&rettype=xml
  locator: Entrezgene_source, Org-ref, strain modifier and protein accession.
  snapshot_sha256: 80476b9491cec546d7c11b5e00fdfbbae3926e769c6f0c80f453ec0ec8731665
  support: supports
  summary: Gene 83677406 belongs to NMI24_14. The shared WP_010951547 accession does
    not establish a KT2440 gene identifier. The encoding edge uses the KT2440 gene
    frame for PP_0158.
  accessed_at: '2026-12-18T08:24:08.871121Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Recombinant DSM 2059 GDHDes supports a separate nondecarboxylating oxidation
    with a generic acceptor. GcdR promotes gcdH transcription in KT2440. Four gene
    products are identified, while the corresponding reaction assignments remain predictions.
  target_ids:
  - MetaCyc:PWY-5177
  evidence_ids:
  - native
  - formal-oxidation
  - solution-flavin
  - mixed-fractions
  - acd-deposit
  - acd-five
  - acd-thirteen
  - acd-refseq
  - dsm-carriers
  - dsm-carrier-loci
  - brenda-earlier
  - brenda-later
  - pm1-transcripts
  - wcs417-fitness
  - kt2440-phenotype
  - kt2440-oxidation
  - kt2440-regulator
  - kt2440-reporter
  - strain-control
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The deposited protein sequence, formal Rhea equation and purified-enzyme
    chromatogram support the measured oxidation. The solution flavin measurements
    and crystal ligand counts describe distinct preparations. Reporter, mobility shift
    and footprint data support KT2440 transcriptional control. The two DSM 2059 coding
    loci give the same protein sequence. The PM1 transcript, WCS417 fitness and KT2440
    growth and extract evidence leave four exact catalysis assignments inferred. None
    of those assignments broadens the pathway taxon list.
  target_ids:
  - MetaCyc:PWY-5177
  evidence_ids:
  - native
  - formal-oxidation
  - solution-flavin
  - mixed-fractions
  - acd-deposit
  - acd-five
  - acd-thirteen
  - acd-refseq
  - dsm-carriers
  - dsm-carrier-loci
  - brenda-earlier
  - brenda-later
  - pm1-transcripts
  - wcs417-fitness
  - kt2440-phenotype
  - kt2440-oxidation
  - kt2440-regulator
  - kt2440-reporter
  - strain-control
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The identity of the external electron acceptor and the provenance of the
    conflicting kinetic entries remain open. The proteomics study identifies several
    carriers, and the BRENDA rows report no matching 25 µM value.
  target_ids:
  - MetaCyc:PWY-5177
  evidence_ids:
  - native
  - formal-oxidation
  - solution-flavin
  - mixed-fractions
  - acd-deposit
  - acd-five
  - acd-thirteen
  - acd-refseq
  - dsm-carriers
  - dsm-carrier-loci
  - brenda-earlier
  - brenda-later
  - pm1-transcripts
  - wcs417-fitness
  - kt2440-phenotype
  - kt2440-oxidation
  - kt2440-regulator
  - kt2440-reporter
  - strain-control
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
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
  description: The recombinant enzyme oxidized glutaryl-CoA to glutaconyl-CoA with
    ferrocenium. Its physiological electron acceptor remains unresolved. The directional
    Rhea equation leaves the acceptor generic.
  target_ids:
  - MetaCyc:PWY-5177
  field_paths:
  - mechanistic_edges
  - references
  - mechanistic_edges[id=gdhdes-acceptor-input]
  - mechanistic_edges[id=gdhdes-donor-output]
  - mechanistic_edges[id=gdhdes-nondecarboxylating-oxidation]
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
  - formal-oxidation
  - solution-flavin
  - mixed-fractions
  - acd-deposit
  - acd-five
  - acd-thirteen
  - acd-refseq
  - dsm-carriers
  - dsm-carrier-loci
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-glutaryl-native-product-inhibition-and-separation
    finding_id: physiological-acceptor
  disposition_reason: The DSM 2059 proteome distinguishes several ETF systems. Their
    expression patterns and the two identical protein translations cannot establish
    partner specificity. The Geobacter BamM assay concerns a different enzyme and
    reaction.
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
  - mechanistic_edges[id=dsm2059-gdh-product-inhibition]
  - mechanistic_edges[id=gdhdes-nondecarboxylating-oxidation]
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
  - solution-flavin
  - acd-deposit
  - acd-five
  - acd-thirteen
  - brenda-earlier
  - brenda-later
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-glutaryl-native-product-inhibition-and-separation
    finding_id: kinetic-provenance
  disposition_reason: The BRENDA summaries give 52 and 53 µM for the two studies.
    Neither the second database nor the matching protein sequences establish the source
    of the 25 µM entry or explain the thousandfold difference in the units of specific
    activity.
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
- The DSM 2059 genome has two matching translations. Neither locus is uniquely assigned.
  The ETF proteomics and BRENDA summaries do not replace partner-specific assays or
  the missing primary kinetic account.
- The PM1 and WCS417 data concern other carbon sources. In KT2440, the reporter and
  promoter-binding measurements establish regulation, while the specific ETF-coupled
  catalytic assignment rests on indirect evidence.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-glutaryl-native-product-inhibition-and-separation
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The two DSM 2059 loci encode the same protein sequence. KT2440 promoter evidence
  identifies a regulatory role for GcdR. The specific carrier and kinetic provenance
  remain unresolved.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
