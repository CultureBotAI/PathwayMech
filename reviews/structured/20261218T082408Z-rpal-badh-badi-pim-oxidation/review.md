# Scientific successor review of benzoyl-CoA degradation III (anaerobic)

- Review: 20261218T082408Z-rpal-badh-badi-pim-oxidation
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-18T08:24:02.004669Z
- Finished UTC: 2026-12-18T08:24:08.871121Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Two purified activities support the link from BadH oxidation to BadI ring cleavage. The proposed PimF oxidation and its two material transfers are now marked as predictions. The catalyst for the linear hydroxy intermediate remains unresolved. Four CGA009 gene products match both genome releases and the corresponding UniProtKB entries.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 1e4e3da4b3105638a2a782c6c137deed6d16a7d4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:P321-PWY | data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml | maintained | benzoyl-CoA degradation III (anaerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/kgx | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:P321-PWY | 8448 passed, 3 skipped, 22 warnings in 8262.50s (2:17:42) |
| git diff --check | passed | True | MetaCyc:P321-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:P321-PWY.

Two purified activities support the link from BadH oxidation to BadI ring cleavage. The proposed PimF oxidation and its two material transfers are now marked as predictions. The catalyst for the linear hydroxy intermediate remains unresolved. Four CGA009 gene products match both genome releases and the corresponding UniProtKB entries.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:P321-PWY.

The hydratase product mass, BadH substrate preference, hydrolase-dependent change in the redox trace and BadI product analysis support the cyclic sequence through pimeloyl-CoA. The purified preparation discriminates between the cyclic and linear hydroxy substrates. The 2005 diagram is a proposed sequence. The whole-operon growth table and the later CGA010 protein ratios are indirect support for the lower pathway. The formal reaction equations and directions retain their database scope. Two material transfers and the second PimF role join three earlier predictions.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:P321-PWY.

The paired preparation yielded the linear hydroxy thioester. His-BadH did not oxidize it. Figure 1b proposes a second PimF activity, but the authors also consider a separate dehydrogenase. Growth after deletion of the whole operon and abundance shifts in CGA010 do not assign the individual C7 reactions.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:P321-PWY.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### lower-catalyst-gap: Individual lower C7 catalysts in R. palustris remain unresolved

major / open / confirmed; issue key: p321-20261212-lower-catalysts.

The paired preparation yielded the linear hydroxy thioester. His-BadH did not oxidize it. Figure 1b proposes a second PimF activity, but the authors also consider a separate dehydrogenase. Growth after deletion of the whole operon and abundance shifts in CGA010 do not assign the individual C7 reactions.

Disposition: The experiment behind three database annotations tests an operon deletion. The CGA009 sequence correction preserves the pimE frameshift. The additional proteomics measurements are from CGA010. Neither the genotype comparison nor protein abundance identifies the catalyst or the electron acceptor.

## Recommended Actions And Acceptance Checks

### resolve-lower-catalysts

Seek isolated or specifically perturbed R. palustris C7 dehydrogenation, hydration and thiolysis with product identification and protein identity. Resolve electron coupling and any bifunctional PimF assignment within the tested preparation.

- Verify enzyme identity, taxon or strain, construct, reaction substrates/products and direct biochemical or genetic evidence.
- Preserve prediction versus measurement and cross-species distinctions; save supported changes through native history with a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 117 top-level edges and 123 references. Six predictions distinguish a proposed lower route from measured cyclic reactions and the four new CGA009 encoding links. |
| predecessor | reviews/structured/20261215T214147Z-rpal-pim-predictions-badl-expression/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The paired preparation yielded the linear hydroxy thioester. His-BadH did not oxidize it. Figure 1b proposes a second PimF activity, but the authors also consider a separate dehydrogenase. Growth after deletion of the whole operon and abundance shifts in CGA010 do not assign the individual C7 reactions. |
| projection | Final generated record page and KGX export for MetaCyc:P321-PWY; .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-acyl-reactions-application.json; Record-specific candidate, primary and structured source bindings and separate evidence limitations. | supports | The hydratase product mass, BadH substrate preference, hydrolase-dependent change in the redox trace and BadI product analysis support the cyclic sequence through pimeloyl-CoA. The purified preparation discriminates between the cyclic and linear hydroxy substrates. |
| 1994-extract | PMID:16349272 https://doi.org/10.1128/aem.60.6.1775-1782.1994; Original scan pp. 1778–1781, Figures 3, 4 and 6, and Table 3 including its direction-specific footnotes. | supports | Benzoate-induced extracts supported coupled hydration and oxidation. Cell TLC did not resolve the two cyclic keto/hydroxy compounds. The hydrolase extract yielded derivatized pimelate for GC–MS. |
| lower-fractions | PMID:10781543; Materials and Methods, substrate synthesis paragraph; Results, purified tagged BadH substrate comparisons. | supports | The authors generated the C7 hydroxy product with two partially purified activities. They identify neither protein and give no underlying fractionation dataset. Purified BadH separately lacked detected activity on the C7 hydroxyacyl-CoA. |
| harrison-genetics | PMID:15758219; 2005 article pp. 728–734, Table 2, Figure 1 and Discussion of the −1 frameshift at historical genomic position 4192036. | supports | The lower operon deletion has a growth phenotype. The authors propose PimF bifunctionality based on sequence motifs and discuss alternative dehydrogenases. |
| lower-transcripts | PMID:31732577 https://doi.org/10.1128/AEM.01888-19; Oshlag et al. Tables 1–2 and Methods, RNA-seq and construction of SAΔbadE. | supports | SA008.1.07 has higher pimC, pimD, pimF and pimB RNA on hydroxybenzoate than succinate. In the bad-locus mutant benzoate remained after mixed-substrate feeding. The deletion includes flanking badD and badF segments. |
| genome-correction | PMID:37078874 https://doi.org/10.1128/mra.01285-22; Table 1, accession numbers in Data availability, and comparison of the two sequenced strains. | supports | The three corrections to CGA009 lie outside PimE. The reported difference in the related CGA0092 strain lies in ppsR2. |
| pime-feature-1 | https://www.ncbi.nlm.nih.gov/nuccore/BX571963.1; Reverse-strand CDS at 4191642 through 4192413, locus RPA3712, /pseudo and frameshift note. | supports | The full 772-base feature span matches the historic CGA009 sequence. The deposited feature is annotated as a pseudogene. |
| pime-feature-2 | https://www.ncbi.nlm.nih.gov/nuccore/NC_005296.1; Reverse-strand CDS at 4191642 through 4192413, locus TX73_RS18950, /pseudo and frameshift note. | supports | The full 772-base feature span matches the historic CGA009 sequence. The deposited feature is annotated as a pseudogene. |
| pime-feature-3 | https://www.ncbi.nlm.nih.gov/nuccore/CP116810.1; Reverse-strand CDS at 4191643 through 4192414, locus TX73_019230, /pseudo and frameshift note. | supports | The full 772-base feature span matches the historic CGA009 sequence. The deposited feature is annotated as a pseudogene. |
| pime-feature-4 | https://www.ncbi.nlm.nih.gov/nuccore/CP113083.1; Reverse-strand CDS at 4190965 through 4191736, locus OR798_19235, /pseudo and frameshift note. | supports | The full 772-base feature span matches the historic CGA009 sequence. The deposited feature is annotated as a pseudogene. |
| badl-badd-qrtpcr | PMID:30327443; Original Figs. 3–4 and Methods, RNA isolation. In Fig. 4 transcript measurements used fixJ normalization in succinate plus benzoate. | supports | Fig. 4A records the badL-dependent badD expression difference. Fig. 4B separately resolves its badM genetic dependence. The growth experiment and proposed effector model are distinct. |
| badk-extract-mass | PMID:9177244; Results and Discussion, the three reactions leading to the cyclic keto thioester. Methods, Expression of BadI and BadK, and Enzyme Assays. | supports | An extract expressing R. palustris badK hydrated the cyclic monoene. HPLC and electrospray MS support the expected product mass. They leave the stereochemistry unresolved. |
| badh-substrate-boundary | PMID:10781543; Pelletier and Harwood (2000), Results, BadH is a 2-hydroxychc-CoA dehydrogenase, substrate tests and kinetic constants adjacent to Figure 5. | supports | The apparent constants for cyclic 2-hydroxy thioester and NAD+ were 10 ± 5 and 200 µM. Tagged BadH showed no detectable activity on linear 3-hydroxypimeloyl-CoA or with NADP+ under the reported conditions. |
| badh-badi-coupling | PMID:10781543; Pelletier and Harwood (2000), Figure 5, circles, triangles and squares, and the adjacent Results paragraph. | supports | Adding purified hydrolase sustained NAD+ reduction by His-BadH, as did trapping the keto product. The assay supports sequential use of the intermediate without demonstrating substrate channeling. |
| badi-intact-product | PMID:9573182; Pelletier and Harwood (1998), Results, Substrate synthesis and product analysis. The minor substrate peak decreased as the pimeloyl-CoA peak appeared. Electrospray MS gave m/z 908 for the product ion and 892 for the predominant semialdehyde in the starting mixture. | supports | HPLC distinguished the minor substrate from the predominant semialdehyde. The product ion at m/z 908 and its coelution with pimeloyl-CoA support hydrolytic ring cleavage. Free CoA did not stimulate activity. |
| pim-proposal | PMID:15758219; Harrison and Harwood (2005), Figure 1b on p. 728, proposed pimelate sequence. See the alternative dehydrogenase explanations on p. 734. | supports | The authors draw PimF on two consecutive arrows. They offer another dehydrogenase as an alternative for the second one. The hydroxy and oxo intermediate transfers through this proposed step remain predictions. |
| pim-operon-growth | PMID:15758219; Harrison and Harwood (2005), Table 2, p. 732, anaerobic rows for benzoate, pimelate and succinate, and Figure 3 for the CGA151 deletion. | supports | Compared with CGA009, CGA151 lacking the operon grew more slowly on benzoate and pimelate under anaerobic conditions. Growth continued on each substrate. No single blocked enzyme reaction follows from this comparison. |
| pim-proteomics | PMID:18156135; Pan et al. (2008), Table II on p. 945, benzoate versus succinate, protein and mRNA log2 columns. See the strain description on p. 939 and protein significance criteria on p. 940. | supports | CGA010 protein log2 ratios for RPA3713, RPA3714, RPA3715 and RPA3717 were +1.5, +1.7, +1.6 and +1.4. The RPA3717 RNA comparison did not meet the paper’s differential expression criteria. These measurements establish abundance changes. |
| c7-orphan-source | MetaCyc:1.1.1.259-RXN; /ptools-xml/Reaction[@frameid='1.1.1.259-RXN']/orphan; complete reaction object | supports | The reversible formal oxidation is marked YES-PUTATIVE and lacks an enzyme link. The separate prediction for PimF comes from the 2005 paper. |
| pimcd-code | MetaCyc:ENZRXN-26771; /ptools-xml/Enzymatic-Reaction[@frameid='ENZRXN-26771']/evidence, Evidence-Code/@frameid and Publication/pubmed-id. | supports | The native activity cites PMID 15758219 under EV-EXP-IMP-REACTION-BLOCKED. The cited operon comparison does not isolate the reaction, so this assignment remains a prediction. |
| pimf-code | MetaCyc:ENZRXN-26772; /ptools-xml/Enzymatic-Reaction[@frameid='ENZRXN-26772']/evidence, Evidence-Code/@frameid and Publication/pubmed-id. | supports | The native activity cites PMID 15758219 under EV-EXP-IMP-REACTION-BLOCKED. The cited operon comparison does not isolate the reaction, so this assignment remains a prediction. |
| pimb-code | MetaCyc:ENZRXN-26773; /ptools-xml/Enzymatic-Reaction[@frameid='ENZRXN-26773']/evidence, Evidence-Code/@frameid and Publication/pubmed-id. | supports | The native activity cites PMID 15758219 under EV-EXP-IMP-REACTION-BLOCKED. The cited operon comparison does not isolate the reaction, so this assignment remains a prediction. |
| pimc-translation | UniProtKB:Q6N3I0; UniProtKB primaryAccession, sequence, organism, EMBL and BioCyc cross-references. Compare the deposited translations on BX571963.1 and CP116810.1 at the original and corrected CGA009 features. | supports | pimC at RPA3714 and TX73_019240 has matching 396-residue translations. The identical sequence supports the encoding link. |
| pimd-translation | UniProtKB:Q6N3I1; UniProtKB primaryAccession, sequence, organism, EMBL and BioCyc cross-references. Compare the deposited translations on BX571963.1 and CP116810.1 at the original and corrected CGA009 features. | supports | pimD at RPA3713 and TX73_019235 has matching 380-residue translations. The identical sequence supports the encoding link. |
| pimf-translation | UniProtKB:Q6N3H7; UniProtKB primaryAccession, sequence, organism, EMBL and BioCyc cross-references. Compare the deposited translations on BX571963.1 and CP116810.1 at the original and corrected CGA009 features. | supports | pimF at RPA3717 and TX73_019255 has matching 699-residue translations. The identical sequence supports the encoding link. |
| pimb-translation | UniProtKB:Q6N3H9; UniProtKB primaryAccession, sequence, organism, EMBL and BioCyc cross-references. Compare the deposited translations on BX571963.1 and CP116810.1 at the original and corrected CGA009 features. | supports | pimB at RPA3715 and TX73_019245 has matching 395-residue translations. The identical sequence supports the encoding link. |

## Limits And Additional Notes

- Scientific self-review. The two partially purified lower activities were reported in a methods paragraph citing unpublished fractionation work. Individual rates, cofactors and protein sequences were not given.
- The 1994 TLC system did not resolve cyclic keto and hydroxy intermediates. Its mass spectrum reports the derivatized free acid following extraction. The native thioester is supported separately.
- The two historic genome files represent an archival annotation and its RefSeq counterpart. An intact substrate assay is still needed to determine which protein replaces PimE. The RNA-seq strain SA008.1.07 was an adapted derivative.
- The His-BadH assay follows NADH, and the hydrolase experiment identifies the ring-cleavage product. The studies do not establish a stable enzyme complex. The 2008 protein ratios compare substrates in CGA010, a CGA009 derivative.
- The two CGA009 deposits give the same four translations. The protein abundance ratios apply to CGA010. The proposed second PimF activity remains open.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T082408Z-rpal-badh-badi-pim-oxidation
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of benzoyl-CoA degradation III (anaerobic)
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
summary: Two purified activities support the link from BadH oxidation to BadI ring
  cleavage. The proposed PimF oxidation and its two material transfers are now marked
  as predictions. The catalyst for the linear hydroxy intermediate remains unresolved.
  Four CGA009 gene products match both genome releases and the corresponding UniProtKB
  entries.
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
  - path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    sha256: 043e306b81d0b0452121f401711262816d3aca015c44cbf07fa99543b3334336
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-acyl-reactions-application.json
    sha256: b4fdbae76ca5b1b8ccd26d2fcfb66223092b8371cecb73afeb364abf6aa63790
    role: context
  - path: reviews/structured/20261215T214147Z-rpal-pim-predictions-badl-expression/review.yaml
    sha256: f355eff5b4cd8902c38b64e6906a6b7eb4782035145ea9deaffd2279b72b44cc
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
- target_id: MetaCyc:P321-PWY
  path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
  label: benzoyl-CoA degradation III (anaerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:P321-PWY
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
  - MetaCyc:P321-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-acyl-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8262.50s (2:17:42)
  target_ids:
  - MetaCyc:P321-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:P321-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-18T08:24:08.871121Z'
  support: supports
  snapshot_sha256: 043e306b81d0b0452121f401711262816d3aca015c44cbf07fa99543b3334336
  summary: The record has 117 top-level edges and 123 references. Six predictions
    distinguish a proposed lower route from measured cyclic reactions and the four
    new CGA009 encoding links.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-rpal-pim-predictions-badl-expression/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-18T08:24:08.871121Z'
  support: context_only
  snapshot_sha256: f355eff5b4cd8902c38b64e6906a6b7eb4782035145ea9deaffd2279b72b44cc
  summary: The paired preparation yielded the linear hydroxy thioester. His-BadH did
    not oxidize it. Figure 1b proposes a second PimF activity, but the authors also
    consider a separate dehydrogenase. Growth after deletion of the whole operon and
    abundance shifts in CGA010 do not assign the individual C7 reactions.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:P321-PWY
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
  summary: The hydratase product mass, BadH substrate preference, hydrolase-dependent
    change in the redox trace and BadI product analysis support the cyclic sequence
    through pimeloyl-CoA. The purified preparation discriminates between the cyclic
    and linear hydroxy substrates.
- evidence_id: 1994-extract
  kind: primary_source
  reference: PMID:16349272 https://doi.org/10.1128/aem.60.6.1775-1782.1994
  locator: Original scan pp. 1778–1781, Figures 3, 4 and 6, and Table 3 including
    its direction-specific footnotes.
  snapshot_sha256: 6c79818e36612e7507e0a61752395556a49da13671292de3cb97786878cdbce0
  support: supports
  summary: Benzoate-induced extracts supported coupled hydration and oxidation. Cell
    TLC did not resolve the two cyclic keto/hydroxy compounds. The hydrolase extract
    yielded derivatized pimelate for GC–MS.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lower-fractions
  kind: primary_source
  reference: PMID:10781543
  locator: Materials and Methods, substrate synthesis paragraph; Results, purified
    tagged BadH substrate comparisons.
  snapshot_sha256: ca41160644aceaf3565144d651519b2baa940cd2907b5cc6e6c0e6944cf88eb7
  support: supports
  summary: The authors generated the C7 hydroxy product with two partially purified
    activities. They identify neither protein and give no underlying fractionation
    dataset. Purified BadH separately lacked detected activity on the C7 hydroxyacyl-CoA.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: harrison-genetics
  kind: primary_source
  reference: PMID:15758219
  locator: 2005 article pp. 728–734, Table 2, Figure 1 and Discussion of the −1 frameshift
    at historical genomic position 4192036.
  snapshot_sha256: d3cb08cb4c39d928e7c3b0e9591306823c7f7fad152d99359229a17da94e9344
  support: supports
  summary: The lower operon deletion has a growth phenotype. The authors propose PimF
    bifunctionality based on sequence motifs and discuss alternative dehydrogenases.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lower-transcripts
  kind: primary_source
  reference: PMID:31732577 https://doi.org/10.1128/AEM.01888-19
  locator: Oshlag et al. Tables 1–2 and Methods, RNA-seq and construction of SAΔbadE.
  snapshot_sha256: 9139bca059e0c391e2d76366830fb35fbf35b4cd8b8be94d98b387e63497fd71
  support: supports
  summary: SA008.1.07 has higher pimC, pimD, pimF and pimB RNA on hydroxybenzoate
    than succinate. In the bad-locus mutant benzoate remained after mixed-substrate
    feeding. The deletion includes flanking badD and badF segments.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: genome-correction
  kind: primary_source
  reference: PMID:37078874 https://doi.org/10.1128/mra.01285-22
  locator: Table 1, accession numbers in Data availability, and comparison of the
    two sequenced strains.
  snapshot_sha256: 50befabd77ab8f24115a9e3ac7efecc304056ff47b4ff62c1107b0e03a44b3a4
  support: supports
  summary: The three corrections to CGA009 lie outside PimE. The reported difference
    in the related CGA0092 strain lies in ppsR2.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pime-feature-1
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/BX571963.1
  locator: Reverse-strand CDS at 4191642 through 4192413, locus RPA3712, /pseudo and
    frameshift note.
  snapshot_sha256: 623f93e39aa4b8751b995b2982b9f6d609f53dc8679c55a1c7492bcbd49e95bb
  support: supports
  summary: The full 772-base feature span matches the historic CGA009 sequence. The
    deposited feature is annotated as a pseudogene.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pime-feature-2
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/NC_005296.1
  locator: Reverse-strand CDS at 4191642 through 4192413, locus TX73_RS18950, /pseudo
    and frameshift note.
  snapshot_sha256: cc17dfed6ac1aac6aaf780137f7a8678938c294e0ec21b7faa1aec75c044d67d
  support: supports
  summary: The full 772-base feature span matches the historic CGA009 sequence. The
    deposited feature is annotated as a pseudogene.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pime-feature-3
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/CP116810.1
  locator: Reverse-strand CDS at 4191643 through 4192414, locus TX73_019230, /pseudo
    and frameshift note.
  snapshot_sha256: 2d68002ff2704f98de315a04dc89dce27a320adae33c889e37482ca8591e900e
  support: supports
  summary: The full 772-base feature span matches the historic CGA009 sequence. The
    deposited feature is annotated as a pseudogene.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pime-feature-4
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/CP113083.1
  locator: Reverse-strand CDS at 4190965 through 4191736, locus OR798_19235, /pseudo
    and frameshift note.
  snapshot_sha256: 2a17fdb8a67a3a2841d59477fe36f6e124272fd4788ae9acb1af4280933d8d51
  support: supports
  summary: The full 772-base feature span matches the historic CGA009 sequence. The
    deposited feature is annotated as a pseudogene.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: badl-badd-qrtpcr
  kind: primary_source
  reference: PMID:30327443
  locator: Original Figs. 3–4 and Methods, RNA isolation. In Fig. 4 transcript measurements
    used fixJ normalization in succinate plus benzoate.
  summary: Fig. 4A records the badL-dependent badD expression difference. Fig. 4B
    separately resolves its badM genetic dependence. The growth experiment and proposed
    effector model are distinct.
  snapshot_sha256: 9573c41c1fd934e717b401ee80dc58146e13b4ccb2fb287ba7b5b5b52261cced
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: badk-extract-mass
  kind: primary_source
  reference: PMID:9177244
  locator: Results and Discussion, the three reactions leading to the cyclic keto
    thioester. Methods, Expression of BadI and BadK, and Enzyme Assays.
  snapshot_sha256: f3b8ce845719965b28841882aff9802aba4a7a42588e44bad3c39fc75ff75c98
  support: supports
  summary: An extract expressing R. palustris badK hydrated the cyclic monoene. HPLC
    and electrospray MS support the expected product mass. They leave the stereochemistry
    unresolved.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: badh-substrate-boundary
  kind: primary_source
  reference: PMID:10781543
  locator: Pelletier and Harwood (2000), Results, BadH is a 2-hydroxychc-CoA dehydrogenase,
    substrate tests and kinetic constants adjacent to Figure 5.
  snapshot_sha256: ca41160644aceaf3565144d651519b2baa940cd2907b5cc6e6c0e6944cf88eb7
  support: supports
  summary: The apparent constants for cyclic 2-hydroxy thioester and NAD+ were 10
    ± 5 and 200 µM. Tagged BadH showed no detectable activity on linear 3-hydroxypimeloyl-CoA
    or with NADP+ under the reported conditions.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: badh-badi-coupling
  kind: primary_source
  reference: PMID:10781543
  locator: Pelletier and Harwood (2000), Figure 5, circles, triangles and squares,
    and the adjacent Results paragraph.
  snapshot_sha256: ca41160644aceaf3565144d651519b2baa940cd2907b5cc6e6c0e6944cf88eb7
  support: supports
  summary: Adding purified hydrolase sustained NAD+ reduction by His-BadH, as did
    trapping the keto product. The assay supports sequential use of the intermediate
    without demonstrating substrate channeling.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: badi-intact-product
  kind: primary_source
  reference: PMID:9573182
  locator: Pelletier and Harwood (1998), Results, Substrate synthesis and product
    analysis. The minor substrate peak decreased as the pimeloyl-CoA peak appeared.
    Electrospray MS gave m/z 908 for the product ion and 892 for the predominant semialdehyde
    in the starting mixture.
  snapshot_sha256: a8d81a6deb74b19eed4e371f09ceb30f0fd380c031d7410b8516eca7e5374e88
  support: supports
  summary: HPLC distinguished the minor substrate from the predominant semialdehyde.
    The product ion at m/z 908 and its coelution with pimeloyl-CoA support hydrolytic
    ring cleavage. Free CoA did not stimulate activity.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pim-proposal
  kind: primary_source
  reference: PMID:15758219
  locator: Harrison and Harwood (2005), Figure 1b on p. 728, proposed pimelate sequence.
    See the alternative dehydrogenase explanations on p. 734.
  snapshot_sha256: d3cb08cb4c39d928e7c3b0e9591306823c7f7fad152d99359229a17da94e9344
  support: supports
  summary: The authors draw PimF on two consecutive arrows. They offer another dehydrogenase
    as an alternative for the second one. The hydroxy and oxo intermediate transfers
    through this proposed step remain predictions.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pim-operon-growth
  kind: primary_source
  reference: PMID:15758219
  locator: Harrison and Harwood (2005), Table 2, p. 732, anaerobic rows for benzoate,
    pimelate and succinate, and Figure 3 for the CGA151 deletion.
  snapshot_sha256: d3cb08cb4c39d928e7c3b0e9591306823c7f7fad152d99359229a17da94e9344
  support: supports
  summary: Compared with CGA009, CGA151 lacking the operon grew more slowly on benzoate
    and pimelate under anaerobic conditions. Growth continued on each substrate. No
    single blocked enzyme reaction follows from this comparison.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pim-proteomics
  kind: primary_source
  reference: PMID:18156135
  locator: Pan et al. (2008), Table II on p. 945, benzoate versus succinate, protein
    and mRNA log2 columns. See the strain description on p. 939 and protein significance
    criteria on p. 940.
  snapshot_sha256: 969be067a4b4f1b85e867868171634429155f36713c54efcfab72ba6d467a912
  support: supports
  summary: CGA010 protein log2 ratios for RPA3713, RPA3714, RPA3715 and RPA3717 were
    +1.5, +1.7, +1.6 and +1.4. The RPA3717 RNA comparison did not meet the paper’s
    differential expression criteria. These measurements establish abundance changes.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: c7-orphan-source
  kind: database
  reference: MetaCyc:1.1.1.259-RXN
  locator: /ptools-xml/Reaction[@frameid='1.1.1.259-RXN']/orphan; complete reaction
    object
  snapshot_sha256: b6591668c106849c13141da28a39ee82a6364e085b0dbd4ac30692af9567c502
  support: supports
  summary: The reversible formal oxidation is marked YES-PUTATIVE and lacks an enzyme
    link. The separate prediction for PimF comes from the 2005 paper.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pimcd-code
  kind: database
  reference: MetaCyc:ENZRXN-26771
  locator: /ptools-xml/Enzymatic-Reaction[@frameid='ENZRXN-26771']/evidence, Evidence-Code/@frameid
    and Publication/pubmed-id.
  snapshot_sha256: c1446f497bc25a621c396fc0f5ad26ca8229fc082445d35b6971ee7125bed7c5
  support: supports
  summary: The native activity cites PMID 15758219 under EV-EXP-IMP-REACTION-BLOCKED.
    The cited operon comparison does not isolate the reaction, so this assignment
    remains a prediction.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pimf-code
  kind: database
  reference: MetaCyc:ENZRXN-26772
  locator: /ptools-xml/Enzymatic-Reaction[@frameid='ENZRXN-26772']/evidence, Evidence-Code/@frameid
    and Publication/pubmed-id.
  snapshot_sha256: 53c97fa81dbf4ed5f027633058e250a8586f4d204e751c4fd21ab65c1ebdea30
  support: supports
  summary: The native activity cites PMID 15758219 under EV-EXP-IMP-REACTION-BLOCKED.
    The cited operon comparison does not isolate the reaction, so this assignment
    remains a prediction.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pimb-code
  kind: database
  reference: MetaCyc:ENZRXN-26773
  locator: /ptools-xml/Enzymatic-Reaction[@frameid='ENZRXN-26773']/evidence, Evidence-Code/@frameid
    and Publication/pubmed-id.
  snapshot_sha256: 9677c4bfc4b02aed713044291908bb71a9d44d74ff5e06799819f0f1ab2ee8a3
  support: supports
  summary: The native activity cites PMID 15758219 under EV-EXP-IMP-REACTION-BLOCKED.
    The cited operon comparison does not isolate the reaction, so this assignment
    remains a prediction.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pimc-translation
  kind: database
  reference: UniProtKB:Q6N3I0
  locator: UniProtKB primaryAccession, sequence, organism, EMBL and BioCyc cross-references.
    Compare the deposited translations on BX571963.1 and CP116810.1 at the original
    and corrected CGA009 features.
  snapshot_sha256: 51cf5e6d8416247d6740245b4acde3ac329ce854b35ad4be3d063d33f852eded
  support: supports
  summary: pimC at RPA3714 and TX73_019240 has matching 396-residue translations.
    The identical sequence supports the encoding link.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pimd-translation
  kind: database
  reference: UniProtKB:Q6N3I1
  locator: UniProtKB primaryAccession, sequence, organism, EMBL and BioCyc cross-references.
    Compare the deposited translations on BX571963.1 and CP116810.1 at the original
    and corrected CGA009 features.
  snapshot_sha256: ba05dd6e24b069531fb7ba5b03dc20e29e02ff20b6dff32138f55e8a671960d0
  support: supports
  summary: pimD at RPA3713 and TX73_019235 has matching 380-residue translations.
    The identical sequence supports the encoding link.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pimf-translation
  kind: database
  reference: UniProtKB:Q6N3H7
  locator: UniProtKB primaryAccession, sequence, organism, EMBL and BioCyc cross-references.
    Compare the deposited translations on BX571963.1 and CP116810.1 at the original
    and corrected CGA009 features.
  snapshot_sha256: e80b47e1c24bf7364e5b069ca9ae0d43db5031151a34ac7c1aeec5c58ad39cdb
  support: supports
  summary: pimF at RPA3717 and TX73_019255 has matching 699-residue translations.
    The identical sequence supports the encoding link.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pimb-translation
  kind: database
  reference: UniProtKB:Q6N3H9
  locator: UniProtKB primaryAccession, sequence, organism, EMBL and BioCyc cross-references.
    Compare the deposited translations on BX571963.1 and CP116810.1 at the original
    and corrected CGA009 features.
  snapshot_sha256: 014f126359728a5e14f213600df78216983b54919ccd34283aa9662101e2338b
  support: supports
  summary: pimB at RPA3715 and TX73_019245 has matching 395-residue translations.
    The identical sequence supports the encoding link.
  accessed_at: '2026-12-18T08:24:08.871121Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Two purified activities support the link from BadH oxidation to BadI ring
    cleavage. The proposed PimF oxidation and its two material transfers are now marked
    as predictions. The catalyst for the linear hydroxy intermediate remains unresolved.
    Four CGA009 gene products match both genome releases and the corresponding UniProtKB
    entries.
  target_ids:
  - MetaCyc:P321-PWY
  evidence_ids:
  - native
  - badk-extract-mass
  - badh-substrate-boundary
  - badh-badi-coupling
  - badi-intact-product
  - pim-proposal
  - pim-operon-growth
  - pim-proteomics
  - c7-orphan-source
  - pimcd-code
  - pimf-code
  - pimb-code
  - pimc-translation
  - pimd-translation
  - pimf-translation
  - pimb-translation
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The hydratase product mass, BadH substrate preference, hydrolase-dependent
    change in the redox trace and BadI product analysis support the cyclic sequence
    through pimeloyl-CoA. The purified preparation discriminates between the cyclic
    and linear hydroxy substrates. The 2005 diagram is a proposed sequence. The whole-operon
    growth table and the later CGA010 protein ratios are indirect support for the
    lower pathway. The formal reaction equations and directions retain their database
    scope. Two material transfers and the second PimF role join three earlier predictions.
  target_ids:
  - MetaCyc:P321-PWY
  evidence_ids:
  - native
  - badk-extract-mass
  - badh-substrate-boundary
  - badh-badi-coupling
  - badi-intact-product
  - pim-proposal
  - pim-operon-growth
  - pim-proteomics
  - c7-orphan-source
  - pimcd-code
  - pimf-code
  - pimb-code
  - pimc-translation
  - pimd-translation
  - pimf-translation
  - pimb-translation
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The paired preparation yielded the linear hydroxy thioester. His-BadH did
    not oxidize it. Figure 1b proposes a second PimF activity, but the authors also
    consider a separate dehydrogenase. Growth after deletion of the whole operon and
    abundance shifts in CGA010 do not assign the individual C7 reactions.
  target_ids:
  - MetaCyc:P321-PWY
  evidence_ids:
  - native
  - badk-extract-mass
  - badh-substrate-boundary
  - badh-badi-coupling
  - badi-intact-product
  - pim-proposal
  - pim-operon-growth
  - pim-proteomics
  - c7-orphan-source
  - pimcd-code
  - pimf-code
  - pimb-code
  - pimc-translation
  - pimd-translation
  - pimf-translation
  - pimb-translation
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - MetaCyc:P321-PWY
  evidence_ids:
  - projection
findings:
- finding_id: lower-catalyst-gap
  issue_key: p321-20261212-lower-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Individual lower C7 catalysts in R. palustris remain unresolved
  description: The paired preparation yielded the linear hydroxy thioester. His-BadH
    did not oxidize it. Figure 1b proposes a second PimF activity, but the authors
    also consider a separate dehydrogenase. Growth after deletion of the whole operon
    and abundance shifts in CGA010 do not assign the individual C7 reactions.
  target_ids:
  - MetaCyc:P321-PWY
  field_paths:
  - reactions
  - mechanistic_edges
  - mechanistic_edges[id=e041]
  - mechanistic_edges[id=e058]
  - mechanistic_edges[id=e059]
  - mechanistic_edges[id=e066]
  - mechanistic_edges[id=e067]
  - mechanistic_edges[id=e068]
  - mechanistic_edges[id=pimf-linear-c7-oxidation]
  evidence_ids:
  - native
  - 1994-extract
  - lower-fractions
  - harrison-genetics
  - lower-transcripts
  - genome-correction
  - pime-feature-1
  - pime-feature-2
  - pime-feature-3
  - pime-feature-4
  - badl-badd-qrtpcr
  - predecessor
  - badk-extract-mass
  - badh-substrate-boundary
  - badh-badi-coupling
  - badi-intact-product
  - pim-proposal
  - pim-operon-growth
  - pim-proteomics
  - c7-orphan-source
  - pimcd-code
  - pimf-code
  - pimb-code
  - pimc-translation
  - pimd-translation
  - pimf-translation
  - pimb-translation
  normalization_reason: The deposited locus, operon phenotype, distinct substrate-dependent
    transcripts and measured coupled preparation each answer a different part of the
    mechanism. They cannot specify the missing catalyst.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T053831Z-benzoyl-coa-anaerobic-iii-causal-graph
    finding_id: lower-catalyst-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-benzoyl-palustris-pime-and-c7-fractions
    finding_id: lower-catalyst-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-rpal-pim-predictions-badl-expression
    finding_id: lower-catalyst-gap
  disposition_reason: The experiment behind three database annotations tests an operon
    deletion. The CGA009 sequence correction preserves the pimE frameshift. The additional
    proteomics measurements are from CGA010. Neither the genotype comparison nor protein
    abundance identifies the catalyst or the electron acceptor.
actions:
- action_id: resolve-lower-catalysts
  description: Seek isolated or specifically perturbed R. palustris C7 dehydrogenation,
    hydration and thiolysis with product identification and protein identity. Resolve
    electron coupling and any bifunctional PimF assignment within the tested preparation.
  finding_ids:
  - lower-catalyst-gap
  target_ids:
  - MetaCyc:P321-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme identity, taxon or strain, construct, reaction substrates/products
    and direct biochemical or genetic evidence.
  - Preserve prediction versus measurement and cross-species distinctions; save supported
    changes through native history with a successor scientific review.
limitations:
- Scientific self-review. The two partially purified lower activities were reported
  in a methods paragraph citing unpublished fractionation work. Individual rates,
  cofactors and protein sequences were not given.
- The 1994 TLC system did not resolve cyclic keto and hydroxy intermediates. Its mass
  spectrum reports the derivatized free acid following extraction. The native thioester
  is supported separately.
- The two historic genome files represent an archival annotation and its RefSeq counterpart.
  An intact substrate assay is still needed to determine which protein replaces PimE.
  The RNA-seq strain SA008.1.07 was an adapted derivative.
- The His-BadH assay follows NADH, and the hydrolase experiment identifies the ring-cleavage
  product. The studies do not establish a stable enzyme complex. The 2008 protein
  ratios compare substrates in CGA010, a CGA009 derivative.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-rpal-pim-predictions-badl-expression
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The two CGA009 deposits give the same four translations. The protein abundance ratios
  apply to CGA010. The proposed second PimF activity remains open.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
