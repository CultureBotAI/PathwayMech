# Scientific successor review of adenosine nucleotides degradation II

- Review: 20261217T133729Z-ecoli-xanthine-oxidation
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-17T13:37:27.607410Z
- Finished UTC: 2026-12-17T13:37:29.780845Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The MG1655 data connect xanthine disappearance to xdhA and show uric acid accumulation when downstream degradation is impaired. The proposed XdhABC complex has sequence and genetic support. Its electron acceptor and bound cofactor remain unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 1d41c3bbdeababde154d9107a17b4df03614387c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:SALVADEHYPOX-PWY | data/pathways/adenosine-nucleotides-degradation-ii.yaml | maintained | adenosine nucleotides degradation II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/ecoli-xanthine-1217/kgx | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:SALVADEHYPOX-PWY | 8422 passed, 3 skipped, 22 warnings in 7938.59s (2:12:18) |
| git diff --check | passed | True | MetaCyc:SALVADEHYPOX-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

The MG1655 data connect xanthine disappearance to xdhA and show uric acid accumulation when downstream degradation is impaired. The proposed XdhABC complex has sequence and genetic support. Its electron acceptor and bound cofactor remain unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

The paired MG1655 panels document xanthine consumption and uric acid accumulation in the same strain background. The W3110 tracer and BW25113 growth comparisons have distinct endpoints. The XdhA, XdhB and XdhC sequence comparisons support a three-subunit hypothesis. The curated locus and Keio catalog agree with each other and conflict with Table 1 of the MocA paper. The metal and nucleotide measurements in Table 2 concern a different enzyme.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: MetaCyc:SALVADEHYPOX-PWY.

The W3110 tracer measures downstream carbon dioxide. The MG1655 study measures extracellular xanthine and uric acid. The 2009 paper and Keio catalog disagree on the two single-mutant strain labels. The double-mutant growth phenotype and domain comparisons cannot resolve the cofactor or the physiological electron acceptor of XdhABC.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### xdhabc-physiological-support: Physiological acceptor and cofactor of E. coli XdhABC remain unresolved

major / open / confirmed; issue key: adenosine-degradation-bacteria-20261213-xdhabc-physiological-support.

The W3110 tracer measures downstream carbon dioxide. The MG1655 study measures extracellular xanthine and uric acid. The 2009 paper and Keio catalog disagree on the two single-mutant strain labels. The double-mutant growth phenotype and domain comparisons cannot resolve the cofactor or the physiological electron acceptor of XdhABC.

## Recommended Actions And Acceptance Checks

### resolve-xdhabc-physiological-support

Find a direct acceptor or cofactor measurement on native or verified reconstituted E. coli XdhABC. Keep strain, input substrate and readout explicit when comparing purified-protein, feeding and deletion experiments. Resolve the discrepancy between the published strain numbers and the Keio catalog before assigning either 2009 single-mutant curve.

- Retain exact inspected source bytes, claim-specific locators and preparation or structure identity.
- Write supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/adenosine-nucleotides-degradation-ii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 106 top-level edges and 52 references. The six represented reactions and all nine predictions retain their scope. The terminal substrate and product observations are separated from the proposed enzyme composition and electron acceptor. |
| predecessor | reviews/structured/20261215T214147Z-adenosine-nucleotides-degradation-ii-add-zinc/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The W3110 tracer measures downstream carbon dioxide. The MG1655 study measures extracellular xanthine and uric acid. The 2009 paper and Keio catalog disagree on the two single-mutant strain labels. The double-mutant growth phenotype and domain comparisons cannot resolve the cofactor or the physiological electron acceptor of XdhABC. |
| projection | Final generated record page and KGX export for MetaCyc:SALVADEHYPOX-PWY; .temp/causal-graphs-2026-12-10/ecoli-xanthine-1217/final-projection-reading.json and .temp/causal-graphs-2026-12-10/ecoli-xanthine-1217/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/ecoli-xanthine-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The paired MG1655 panels document xanthine consumption and uric acid accumulation in the same strain background. The W3110 tracer and BW25113 growth comparisons have distinct endpoints. |
| mg1655-xanthine | PMID:41070194; Li et al., Results p. 5 and Figure 4b–c on p. 7, anaerobic MG1655 cultures. | supports | The final xanthine signal fell below the blank for wild type and ΔxdhD. Only ΔxdhD showed substantial uric acid accumulation. ΔxdhA retained xanthine. These are extracellular relative abundances. |
| xdh-domain-map | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e0c9/110974/6b56be55105c/jb1900365005.jpg; Xi et al., Figure 5A–B. Compare xdhA, xdhB and xdhC with the labeled domains of the reference proteins. | supports | The alignments support distinct molybdenum, FAD and iron–sulfur domain assignments by homology. They leave the physical assembly and bound ligands unresolved. |
| w3110-tracer | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e0c9/110974/5b51dc8887d0/jb1900365006.jpg; Xi et al., Figure 6. W3110, HX1, HX2 and HX3. | supports | The xdhA single and double mutants released less labelled carbon dioxide from adenine than W3110. The b2881 single mutant resembled W3110. The nonzero means agree with the reduction described in Results #sec14. Discussion #sec20 calls the signal eliminated. |
| xdh-assay-limit | PMID:10986234; PMC110974, Table 1 and Results #sec13–14, Discussion #sec20. | supports | The authors propose the three subunits and report that they could not directly assay XDH or xanthine oxidase. Neither substrate-specific turnover nor the physiological electron acceptor follows from the tracer. |
| moca-growth | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/abeb/2755913/b6966d560071/zbc0380985640001.jpg; Neumann et al., Figure 1B. Compare the reported double mutant and mocA mutant with BW25113. | supports | Adenine impaired growth of both mutants more than that of the parent. The double-mutant phenotype cannot identify the chemical form of the cofactor on either protein. |
| moca-strains | PMID:19542235; PMC2755913, Table 1, Figure 1B legend and Table 2 with notes b–d. | supports | The paper assigns JW2849 to xdhA and JW5462 to xdhD. The quantitative molybdenum and CMP measurements were on YagTSR. |
| keio-strain-check | https://www.ecgrc.net/CGSC/KeioList.php; CGSC Keio list, rows 11407 (JW5462-1) and 10213 (JW2849-1), controls 11825 and 8491. | supports | The collection lists JW5462-1 under xdhA and JW2849-1 under xdhD. The correspondence is reversed in the 2009 paper. This discrepancy prevents secure assignment of either individual curve to a particular gene. |
| xdha-locus | UniProtKB:Q46799; K-12 entry, genes[0].orderedLocusNames, cofactor comment and subunit annotation. | supports | The entry identifies xdhA with b2866 and JW5462, consistent with the Keio catalog. The molybdopterin assignment is inferred from similarity. |
| mg1655-feeding | PMID:35488433; DOI:10.1002/bit.28126; Wiley original publisher PDF, Methods §§2.2–2.3, strain and plasmid entries in Table 1, Results §3.1 on pp. 2523–2524, and original Figure 3 pixels. | supports | The MG1655 xdhABC construct gave control-level xanthine in a whole-cell hypoxanthine-feeding assay. The positive comparator used P. putida genes. The overall readout did not isolate the second reaction or test the physiological electron acceptor. |
| add-zinc-source-1 | PMID:25580842; Figure 1, expression and purification of ADA, and Table 2 including the absorbance normalization footnote. | supports | The Add gene came from E. coli 1655 and was expressed in BL21(DE3). Purified enzyme showed 15.5 U/mg. Adding 10 mM ZnCl₂ gave 124.5% of the complete color assay signal for 2 mM adenosine in water. The authors measured medium interference, without determining zinc occupancy or the activity of metal-depleted Add. |
| add-zinc-source-2 | PMID:42352227; Methods, purification of E. coli AdeC and Add; Figure 4B (Add preparation), Figure 5B (TLC) and Figure 6B (HPLC). | supports | A recombinant E. coli Add preparation obtained after zinc sulfate addition to the expression culture converted adenosine and N6-methyladenosine into inosine. TLC and HPLC distinguished these substrates from the dimethyl compound. The experiment did not compare zinc depletion and reconstitution of purified Add. |

## Limits And Additional Notes

- Scientific self-review. Supplementary Figure S4 was not available for direct inspection. The range for the three constructs comes from the main text, so an individual value is not assigned to ZFJ13.
- In the 2022 study the hypoxanthine-fed BW25113(F′) experiment did not isolate the second oxidation or measure a physiological electron acceptor. The 2025 study supplied xanthine directly to MG1655 cultures.
- The 2022 result does not measure all culture conditions. Protein and cofactor assignments in the immutable predecessor retain their original evidence grades.
- The E. coli Add zinc cofactor and one-ion-per-subunit assignment are predicted by HAMAP MF_00540. Zinc affected a coupled color readout in one study and was supplied to the expression culture in another. These experiments establish adenosine deamination but leave the native metal and its occupancy unresolved.
- The 2025 Results specify M9 glucose with xanthine for Figure 4b–c. Its general metabolite preparation section describes LB conditions with other substrates. The graph uses the Results and panel-specific caption. Abundance is in arbitrary units.
- The catalog verifies the stock identifiers. It cannot establish which cultures the authors actually assayed. The conflicting single-mutant observations remain unassigned.
- The XdhABC cofactor and subunit assignments remain predictions. Neumann et al. measured purified YagTSR. Li et al. characterized the separate reductive XdhD reaction. Neither result identifies the cofactor bound to XdhABC.
- W3110 tracer experiments, BW25113 growth comparisons and MG1655 metabolite measurements have different endpoints. The separately cited BW25113(F′) experiment used genes from MG1655.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T133729Z-ecoli-xanthine-oxidation
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of adenosine nucleotides degradation II
started_at: '2026-12-17T13:37:27.607410Z'
finished_at: '2026-12-17T13:37:29.780845Z'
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
summary: The MG1655 data connect xanthine disappearance to xdhA and show uric acid
  accumulation when downstream degradation is impaired. The proposed XdhABC complex
  has sequence and genetic support. Its electron acceptor and bound cofactor remain
  unresolved.
source:
  git_revision: 1d41c3bbdeababde154d9107a17b4df03614387c
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 3a96651751b5a91e17efdc683c503bc1ad53333cfe2a80316a18f1793b01ce07
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: f0d47ab5ae043f0b73ed3e546ba6254938dd8c01ca84830c44f3dc8eedcd39df
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 15f7e5acedd2276d9fdccdc1b22b0734592c5284570bf02cb79da6fbab0e5306
    role: context
  - path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    sha256: b15ab10a4468b61f1e2750bb63d0ca8b265877a33129b13255d958422f9fd56a
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/ecoli-xanthine-application.json
    sha256: a8086baccd7b2fe144866eea8f9833a26cb24403682975264a564d002a284e60
    role: context
  - path: reviews/structured/20261215T214147Z-adenosine-nucleotides-degradation-ii-add-zinc/review.yaml
    sha256: dc17d673424078b153294f5fbbe607d2496366824998e3b7b0e85f4d48b78fa4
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
- target_id: MetaCyc:SALVADEHYPOX-PWY
  path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
  label: adenosine nucleotides degradation II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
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
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/ecoli-xanthine-1217/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/ecoli-xanthine-1217/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8422 passed, 3 skipped, 22 warnings in 7938.59s (2:12:18)
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/adenosine-nucleotides-degradation-ii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-17T13:37:29.780845Z'
  support: supports
  snapshot_sha256: b15ab10a4468b61f1e2750bb63d0ca8b265877a33129b13255d958422f9fd56a
  summary: The record has 106 top-level edges and 52 references. The six represented
    reactions and all nine predictions retain their scope. The terminal substrate
    and product observations are separated from the proposed enzyme composition and
    electron acceptor.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-adenosine-nucleotides-degradation-ii-add-zinc/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-17T13:37:29.780845Z'
  support: context_only
  snapshot_sha256: dc17d673424078b153294f5fbbe607d2496366824998e3b7b0e85f4d48b78fa4
  summary: The W3110 tracer measures downstream carbon dioxide. The MG1655 study measures
    extracellular xanthine and uric acid. The 2009 paper and Keio catalog disagree
    on the two single-mutant strain labels. The double-mutant growth phenotype and
    domain comparisons cannot resolve the cofactor or the physiological electron acceptor
    of XdhABC.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:SALVADEHYPOX-PWY
  locator: .temp/causal-graphs-2026-12-10/ecoli-xanthine-1217/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/ecoli-xanthine-1217/final-output-checks.json
  accessed_at: '2026-12-17T13:37:29.780845Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/ecoli-xanthine-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-17T13:37:29.780845Z'
  support: supports
  snapshot_sha256: a8086baccd7b2fe144866eea8f9833a26cb24403682975264a564d002a284e60
  summary: The paired MG1655 panels document xanthine consumption and uric acid accumulation
    in the same strain background. The W3110 tracer and BW25113 growth comparisons
    have distinct endpoints.
- evidence_id: mg1655-xanthine
  kind: primary_source
  reference: PMID:41070194
  locator: Li et al., Results p. 5 and Figure 4b–c on p. 7, anaerobic MG1655 cultures.
  snapshot_sha256: 2edfe99bfb142ecec00175b86218aa7566add43983e8fd112c9b0cdbf9e6f690
  support: supports
  summary: The final xanthine signal fell below the blank for wild type and ΔxdhD.
    Only ΔxdhD showed substantial uric acid accumulation. ΔxdhA retained xanthine.
    These are extracellular relative abundances.
  accessed_at: '2026-12-17T13:37:29.780845Z'
- evidence_id: xdh-domain-map
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e0c9/110974/6b56be55105c/jb1900365005.jpg
  locator: Xi et al., Figure 5A–B. Compare xdhA, xdhB and xdhC with the labeled domains
    of the reference proteins.
  snapshot_sha256: dbaaf46e42891426b6fae38e2117ae5b8beda25e1420aba47651f76524a87ac5
  support: supports
  summary: The alignments support distinct molybdenum, FAD and iron–sulfur domain
    assignments by homology. They leave the physical assembly and bound ligands unresolved.
  accessed_at: '2026-12-17T13:37:29.780845Z'
- evidence_id: w3110-tracer
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e0c9/110974/5b51dc8887d0/jb1900365006.jpg
  locator: Xi et al., Figure 6. W3110, HX1, HX2 and HX3.
  snapshot_sha256: 7510e12d11df087060f05aff547a96086b601fc9cbca4d7f0543832ca47d5268
  support: supports
  summary: 'The xdhA single and double mutants released less labelled carbon dioxide
    from adenine than W3110. The b2881 single mutant resembled W3110. The nonzero
    means agree with the reduction described in Results #sec14. Discussion #sec20
    calls the signal eliminated.'
  accessed_at: '2026-12-17T13:37:29.780845Z'
- evidence_id: xdh-assay-limit
  kind: primary_source
  reference: PMID:10986234
  locator: 'PMC110974, Table 1 and Results #sec13–14, Discussion #sec20.'
  snapshot_sha256: f4b17cbf088d70acaf7f9e39eb8275208941eff46def37dadcbbe2da5913453d
  support: supports
  summary: The authors propose the three subunits and report that they could not directly
    assay XDH or xanthine oxidase. Neither substrate-specific turnover nor the physiological
    electron acceptor follows from the tracer.
  accessed_at: '2026-12-17T13:37:29.780845Z'
- evidence_id: moca-growth
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/abeb/2755913/b6966d560071/zbc0380985640001.jpg
  locator: Neumann et al., Figure 1B. Compare the reported double mutant and mocA
    mutant with BW25113.
  snapshot_sha256: d5828b3886f4ee65ae07c8418b615aba65f4080bba883cdfa628932a2b134daa
  support: supports
  summary: Adenine impaired growth of both mutants more than that of the parent. The
    double-mutant phenotype cannot identify the chemical form of the cofactor on either
    protein.
  accessed_at: '2026-12-17T13:37:29.780845Z'
- evidence_id: moca-strains
  kind: primary_source
  reference: PMID:19542235
  locator: PMC2755913, Table 1, Figure 1B legend and Table 2 with notes b–d.
  snapshot_sha256: 7a4a17691bfad457e9b826b7a124c93f39f9c27575e132f0ac4fe4ee872b63d9
  support: supports
  summary: The paper assigns JW2849 to xdhA and JW5462 to xdhD. The quantitative molybdenum
    and CMP measurements were on YagTSR.
  accessed_at: '2026-12-17T13:37:29.780845Z'
- evidence_id: keio-strain-check
  kind: database
  reference: https://www.ecgrc.net/CGSC/KeioList.php
  locator: CGSC Keio list, rows 11407 (JW5462-1) and 10213 (JW2849-1), controls 11825
    and 8491.
  snapshot_sha256: 78575e96d864ca1a3214710ad9635bf2cc3e4579cb0655b419cec510c8360538
  support: supports
  summary: The collection lists JW5462-1 under xdhA and JW2849-1 under xdhD. The correspondence
    is reversed in the 2009 paper. This discrepancy prevents secure assignment of
    either individual curve to a particular gene.
  accessed_at: '2026-12-17T13:37:29.780845Z'
- evidence_id: xdha-locus
  kind: database
  reference: UniProtKB:Q46799
  locator: K-12 entry, genes[0].orderedLocusNames, cofactor comment and subunit annotation.
  snapshot_sha256: 2f61ae644762d44230ce1c3f005a6524256f84635e2708cd5694dc77220dd4e2
  support: supports
  summary: The entry identifies xdhA with b2866 and JW5462, consistent with the Keio
    catalog. The molybdopterin assignment is inferred from similarity.
  accessed_at: '2026-12-17T13:37:29.780845Z'
- evidence_id: mg1655-feeding
  kind: primary_source
  reference: PMID:35488433; DOI:10.1002/bit.28126
  snapshot_sha256: 60a8afafb8f2c0ba830e7294cb9e0bf0f888c559368a7943be61a8288e68dc9c
  locator: Wiley original publisher PDF, Methods §§2.2–2.3, strain and plasmid entries
    in Table 1, Results §3.1 on pp. 2523–2524, and original Figure 3 pixels.
  support: supports
  summary: The MG1655 xdhABC construct gave control-level xanthine in a whole-cell
    hypoxanthine-feeding assay. The positive comparator used P. putida genes. The
    overall readout did not isolate the second reaction or test the physiological
    electron acceptor.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: add-zinc-source-1
  kind: primary_source
  reference: PMID:25580842
  locator: Figure 1, expression and purification of ADA, and Table 2 including the
    absorbance normalization footnote.
  summary: The Add gene came from E. coli 1655 and was expressed in BL21(DE3). Purified
    enzyme showed 15.5 U/mg. Adding 10 mM ZnCl₂ gave 124.5% of the complete color
    assay signal for 2 mM adenosine in water. The authors measured medium interference,
    without determining zinc occupancy or the activity of metal-depleted Add.
  snapshot_sha256: 9fd2aa4fa935686079ffc3f84c4d48dbf5088930ee2d7fbc9f79c48d84848ffa
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: add-zinc-source-2
  kind: primary_source
  reference: PMID:42352227
  locator: Methods, purification of E. coli AdeC and Add; Figure 4B (Add preparation),
    Figure 5B (TLC) and Figure 6B (HPLC).
  summary: A recombinant E. coli Add preparation obtained after zinc sulfate addition
    to the expression culture converted adenosine and N6-methyladenosine into inosine.
    TLC and HPLC distinguished these substrates from the dimethyl compound. The experiment
    did not compare zinc depletion and reconstitution of purified Add.
  snapshot_sha256: acb460eefd64678cd421f064b0d1ac364bf34087e78c42423d54141679ddc2ae
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The MG1655 data connect xanthine disappearance to xdhA and show uric acid
    accumulation when downstream degradation is impaired. The proposed XdhABC complex
    has sequence and genetic support. Its electron acceptor and bound cofactor remain
    unresolved.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - native
  - mg1655-xanthine
  - xdh-domain-map
  - w3110-tracer
  - xdh-assay-limit
  - moca-growth
  - moca-strains
  - keio-strain-check
  - xdha-locus
  - mg1655-feeding
  - add-zinc-source-1
  - add-zinc-source-2
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The paired MG1655 panels document xanthine consumption and uric acid accumulation
    in the same strain background. The W3110 tracer and BW25113 growth comparisons
    have distinct endpoints. The XdhA, XdhB and XdhC sequence comparisons support
    a three-subunit hypothesis. The curated locus and Keio catalog agree with each
    other and conflict with Table 1 of the MocA paper. The metal and nucleotide measurements
    in Table 2 concern a different enzyme.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - native
  - mg1655-xanthine
  - xdh-domain-map
  - w3110-tracer
  - xdh-assay-limit
  - moca-growth
  - moca-strains
  - keio-strain-check
  - xdha-locus
  - mg1655-feeding
  - add-zinc-source-1
  - add-zinc-source-2
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The W3110 tracer measures downstream carbon dioxide. The MG1655 study measures
    extracellular xanthine and uric acid. The 2009 paper and Keio catalog disagree
    on the two single-mutant strain labels. The double-mutant growth phenotype and
    domain comparisons cannot resolve the cofactor or the physiological electron acceptor
    of XdhABC.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - native
  - mg1655-xanthine
  - xdh-domain-map
  - w3110-tracer
  - xdh-assay-limit
  - moca-growth
  - moca-strains
  - keio-strain-check
  - xdha-locus
  - mg1655-feeding
  - add-zinc-source-1
  - add-zinc-source-2
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - projection
findings:
- finding_id: xdhabc-physiological-support
  issue_key: adenosine-degradation-bacteria-20261213-xdhabc-physiological-support
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Physiological acceptor and cofactor of E. coli XdhABC remain unresolved
  description: The W3110 tracer measures downstream carbon dioxide. The MG1655 study
    measures extracellular xanthine and uric acid. The 2009 paper and Keio catalog
    disagree on the two single-mutant strain labels. The double-mutant growth phenotype
    and domain comparisons cannot resolve the cofactor or the physiological electron
    acceptor of XdhABC.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  field_paths:
  - mechanistic_edges
  - references
  - mechanistic_edges[id=adenosine-degradation-024]
  - mechanistic_edges[id=adenosine-degradation-027]
  - mechanistic_edges[id=adenosine-degradation-041]
  - mechanistic_edges[id=adenosine-degradation-042]
  - mechanistic_edges[id=adenosine-degradation-043]
  - mechanistic_edges[id=adenosine-degradation-053]
  - mechanistic_edges[id=adenosine-degradation-054]
  - mechanistic_edges[id=adenosine-degradation-068]
  - mechanistic_edges[id=adenosine-degradation-069]
  - mechanistic_edges[id=adenosine-degradation-070]
  evidence_ids:
  - native
  - mg1655-xanthine
  - xdh-domain-map
  - w3110-tracer
  - xdh-assay-limit
  - moca-growth
  - moca-strains
  - keio-strain-check
  - xdha-locus
  - mg1655-feeding
  - add-zinc-source-1
  - add-zinc-source-2
  - predecessor
  normalization_reason: Both the reference domain map and the growth phenotypes are
    indirect. The strain conflict precludes assigning the two individual curves. Separate
    metabolite measurements support oxidation in whole cells but leave the NAD-linked
    reaction and cofactor identity unverified.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000111Z-adenosine-degradation-bacteria-causal-graph
    finding_id: xdhabc-physiological-support
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-adenosine-xdhabc-strain-feeding
    finding_id: xdhabc-physiological-support
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-adenosine-nucleotides-degradation-ii-add-zinc
    finding_id: xdhabc-physiological-support
actions:
- action_id: resolve-xdhabc-physiological-support
  description: Find a direct acceptor or cofactor measurement on native or verified
    reconstituted E. coli XdhABC. Keep strain, input substrate and readout explicit
    when comparing purified-protein, feeding and deletion experiments. Resolve the
    discrepancy between the published strain numbers and the Keio catalog before assigning
    either 2009 single-mutant curve.
  finding_ids:
  - xdhabc-physiological-support
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected source bytes, claim-specific locators and preparation or
    structure identity.
  - Write supported changes through native history and save a successor scientific
    review.
limitations:
- Scientific self-review. Supplementary Figure S4 was not available for direct inspection.
  The range for the three constructs comes from the main text, so an individual value
  is not assigned to ZFJ13.
- In the 2022 study the hypoxanthine-fed BW25113(F′) experiment did not isolate the
  second oxidation or measure a physiological electron acceptor. The 2025 study supplied
  xanthine directly to MG1655 cultures.
- The 2022 result does not measure all culture conditions. Protein and cofactor assignments
  in the immutable predecessor retain their original evidence grades.
- The E. coli Add zinc cofactor and one-ion-per-subunit assignment are predicted by
  HAMAP MF_00540. Zinc affected a coupled color readout in one study and was supplied
  to the expression culture in another. These experiments establish adenosine deamination
  but leave the native metal and its occupancy unresolved.
- The 2025 Results specify M9 glucose with xanthine for Figure 4b–c. Its general metabolite
  preparation section describes LB conditions with other substrates. The graph uses
  the Results and panel-specific caption. Abundance is in arbitrary units.
- The catalog verifies the stock identifiers. It cannot establish which cultures the
  authors actually assayed. The conflicting single-mutant observations remain unassigned.
- The XdhABC cofactor and subunit assignments remain predictions. Neumann et al. measured
  purified YagTSR. Li et al. characterized the separate reductive XdhD reaction. Neither
  result identifies the cofactor bound to XdhABC.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-adenosine-nucleotides-degradation-ii-add-zinc
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- W3110 tracer experiments, BW25113 growth comparisons and MG1655 metabolite measurements
  have different endpoints. The separately cited BW25113(F′) experiment used genes
  from MG1655.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
