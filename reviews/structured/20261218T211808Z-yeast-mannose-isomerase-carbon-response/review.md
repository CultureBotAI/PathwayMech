# Scientific successor review of mannose degradation

- Review: 20261218T211808Z-yeast-mannose-isomerase-carbon-response
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-18T21:18:02.537928Z
- Finished UTC: 2026-12-18T21:18:08.345339Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Yeast extract activity connects mannose 6-phosphate to fructose 6-phosphate by coupled detection. Complementation and peptide evidence identify Pmi40. Mannose changes expression of the kinase genes and PMI40 in distinct strain comparisons. Purified Hxk1 kinetics and preparation-specific Hxk2 product controls remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 929feb48b2c6104d33e2a1f80b5f48f5309c2a4c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-1743 | data/pathways/mannose-degradation.yaml | maintained | mannose degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/mannose-isomerase-release-1218/kgx | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-1743 | 8448 passed, 3 skipped, 22 warnings in 9662.21s (2:41:02) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-1743 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

Yeast extract activity connects mannose 6-phosphate to fructose 6-phosphate by coupled detection. Complementation and peptide evidence identify Pmi40. Mannose changes expression of the kinase genes and PMI40 in distinct strain comparisons. Purified Hxk1 kinetics and preparation-specific Hxk2 product controls remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

Mannose 6-phosphate served as the initial substrate for the PMI assay. The same compound inhibited a distinct glycolytic enzyme in a lysate from a PMI40 disruption strain. Four gene-to-protein links separate carbon-source responses from catalytic evidence. The original scanned articles resolve the PMI assay and the strain identities behind the earlier abstract. The Northern, immunoblot and coupled activity measurements distinguish the levels of regulation. The public GEO series and platform annotation reproduce the printed kinase RNA ratios with unique probes.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-1743.

Retain the open kinase assay finding. The downstream PMI assay, transcript changes and reference gene identities do not establish individual kinase kinetics or a sugar readout for the original Hxk2 preparations.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### hexokinase-mannose-assays: Purified Hxk1 mannose kinetics and product verification in specific Hxk2 preparations remain unresolved

major / open / confirmed; issue key: mannose-yeast-20261212-hexokinase-mannose.

The 1977 single-isozyme studies support mannose growth and a strain-level phosphorylation comparison. RNA abundance and the S288C gene assignments do not establish purified Hxk1 kinetics. The commercial PII study measured nucleotide turnover, and the two 1989 Hxk2 preparations still lack explicit mannose-specific coupling and independent sugar-product detection. The coupling described for G-517 glucokinase and the downstream yeast PMI assay cannot supply those missing controls.

## Recommended Actions And Acceptance Checks

### inspect-hexokinase-mannose-assays

Seek direct purified Hxk1 mannose turnover with preparation, donor, kinetic values and product detection. Inspect the separate 1977 strain phosphorylation source and establish the mannose-specific detection and product controls used with the 1989 Hxk2 preparations.

- Verify exact yeast isozyme, preparation, mannose substrate, product, co-substrate, controls and experimental conditions.
- Update through native curation/history, regenerate projections, pass required checks and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/mannose-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 50 top-level edges and 26 references. Mannose 6-phosphate served as the initial substrate for the PMI assay. The same compound inhibited a distinct glycolytic enzyme in a lysate from a PMI40 disruption strain. Four gene-to-protein links separate carbon-source responses from catalytic evidence. |
| predecessor | reviews/structured/20261215T214147Z-mannose-commercial-pii-kinetics/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the open kinase assay finding. The downstream PMI assay, transcript changes and reference gene identities do not establish individual kinase kinetics or a sugar readout for the original Hxk2 preparations. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-1743; .temp/causal-graphs-2026-12-10/mannose-isomerase-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/mannose-isomerase-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-mannose-isomerase-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Mannose 6-phosphate served as the initial substrate for the PMI assay. The same compound inhibited a distinct glycolytic enzyme in a lysate from a PMI40 disruption strain. Four gene-to-protein links separate carbon-source responses from catalytic evidence. |
| 1977-genetics-growth | PMID:17248750; Publisher PDF, printed pp. 727–730, Tables 1–2 and their legends, and pp. 742–743, reversion results. DOI 10.1093/genetics/86.4.727. | supports | P1+ P2− GK− and P1− P2+ GK− segregants and the glucokinase-positive double-hexokinase mutant D308 each had confluent growth on mannose-supplemented YEP agar in two days. The strain deficient for all three tested activities grew on galactose and showed no visible growth on mannose after seven days. HXK1 and HXK2 encode P1 and P2, respectively, in the authors’ genetic interpretation. |
| 1977-isozyme-strains | PMID:332086; Indian Academy of Sciences item 31314, archived authors’ abstract, single-enzyme genetic crosses and P1 versus P2 strain result. DOI 10.1016/0003-9861(77)90544-6. | supports | The abstract reports the mannose phosphorylation ranking for strains carrying one hexokinase. The partially purified enzyme ratios concern fructose relative to glucose. Quantitative mannose kinetics and assay conditions are unavailable from the inspected source. |
| 1989-hxk2-assay-recheck | PMID:2674934; Original publisher PDF, printed p. 220 assay Methods, pp. 221–222, Table II with footnotes, Table IV and its footnote. | supports | Table II gives mannose Km and activity for purified wild-type Hxk2 and the first-15-residue deletion. Table IV uses fructose for the activity measurements even for cells grown on mannose. The stated assay method does not specify how mannose 6-phosphate enters the reported glucose-6-phosphate detection system. |
| 1982-c302-mannose | PMID:7041974; Printed pp. 1295–1297, Methods, Tables I–II and footnotes. | supports | Table II reports forward mannose Km 0.091 ± 0.005 mM and 42% relative velocity (glucose reference), with ADP measured via pyruvate kinase/lactate dehydrogenase. The reverse mannose-6-phosphate row has Km 0.66 ± 0.10 mM and 95% relative velocity (glucose-6-phosphate reference) with ATP detected via glycerol kinase/glycerophosphate dehydrogenase. |
| 2003-sigma-type | PMID:12611889; Printed pp. 18709–18710, abstract and Experimental Procedures, Materials. | supports | The two Sigma preparations are explicitly identified as C-301/PI and C-302/PII. The paper’s own quantitative calorimetric experiments used glucose. |
| 1985-native-glucokinase | PMID:3906028; Original publisher PDF, pp. 2706–2707, Methods, Results, Fig. 1 and Table 1. | supports | G-517 glucokinase showed a mannose Km of 0.04 mM using a phosphomannose isomerase/phosphoglucose isomerase/glucose-6-phosphate dehydrogenase assay. PI/PII were recognized according to fructose/glucose activity. Fig. 1 measured those two sugars. Table 1 gives percentages of total glucose-phosphorylating activity. |
| pmi40-ncbi-gene | Entrez:856720; Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD cross-reference and organism in the S288C XML. | supports | The mapped PMI40 gene at YER003C links to SGD S000000805. The reviewed P29952 entry links the same gene and SGD identifiers. |
| hxk1-ncbi-gene | Entrez:850614; Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD cross-reference and organism in the S288C XML. | supports | The mapped HXK1 gene at YFR053C links to SGD S000001949. The reviewed P04806 entry links the same gene and SGD identifiers. |
| hxk2-ncbi-gene | Entrez:852639; Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD cross-reference and organism in the S288C XML. | supports | The mapped HXK2 gene at YGL253W links to SGD S000003222. The reviewed P04807 entry links the same gene and SGD identifiers. |
| glk1-ncbi-gene | Entrez:850317; Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD cross-reference and organism in the S288C XML. | supports | The mapped GLK1 gene at YCL040W links to SGD S000000545. The reviewed P17709 entry links the same gene and SGD identifiers. |
| pmi-assay | PMID:2002003; PMC207734, pp. 2006–2010. Table 1, enzyme assays on p. 2007, Table 2 and Fig. 4. | supports | The coupled assay starts with mannose 6-phosphate. The parent and S-40 extracts differ in activity and heat stability. For mutant cells grown at 37 °C, the table prints 0.09 despite the text reporting no detection. The extract assay ran at 25 °C. The S-40 growth phenotype distinguishes mixed from single sugars. |
| pmi-identity | PMID:1377774; PMC364505, pp. 2924–2930. Strain definitions, Fig. 1, 17A complementation, Figs. 2–4, disruption, Table 1 and Figs. 6–7. | supports | pSPMI2 restored growth in the mutant segregant, and internal PMI peptides map to the predicted protein. S-150-2B showed relative PMI40 RNA of 12.4 on mannose and 1.0 on glucose with specific activities of 0.088 and 0.112 respectively. The immunoblot showed comparable protein signals. |
| pmi-zinc | PMID:8448139; Europe PMC indexed abstract truncated at 250 words, opening and pH-dependent inhibition sentences. | supports | The abstract distinguishes zinc dependence from competitive inhibition by excess zinc with mannose 6-phosphate as substrate. The authors assigned inhibition to Zn(OH)+. |
| pmi-reviewed | UniProtKB:P29952; Version 199, comments[2], [3] and [7]. | supports | The reviewed entry assigns one Zn(2+) per subunit and reports excess zinc inhibition and induction by mannose. These annotations alone do not identify the level of induction. |
| db-y1315-northerns | PMID:7732723; pp. 138–141, Fig. 1a–c, Man and Gal lanes and ACT1 controls. Compare the caption and general RNA method. | supports | In DBY1315, mannose versus galactose gave relative signals of 0.11 versus 2.3 for HXK1 and 1.93 versus 0.06 for HXK2. GLK1 was undetectable versus 2.1. The figure caption gives OD600 2.0 while the general method says 1.0. |
| hxk2-kinetics-growth | PMID:2674934; p. 220, Enzyme Assays, and p. 222, Tables II–IV with footnotes. | supports | The two Hxk2 forms have reported mannose kinetics. Both supported growth with mannose in the double-null host. The stated coupling exception concerns fructose. Table IV used fructose as assay substrate even for cells grown with mannose. |
| pgi-identity | UniProtKB:P12709; Version 220, genes[0], cross-reference 24 and comments[1].reaction. | supports | PGI1 at YBR196C identifies the S288C glucose-6-phosphate isomerase, SGD S000000400. Its identity is distinct from the preparation used to test inhibition. |
| pgi-inhibition | PMID:15520001; JBC 279, pp. 55737–55742, strain and sampling definitions, Table I, Fig. 2 open circles and Fig. 4. | supports | Added mannose 6-phosphate reduced phosphoglucose isomerase activity in a common lysate. The separate cellular series varied mannose with glucose present. The disrupted strain showed higher mannose 6-phosphate and lower kinase RNA signals at 5 versus 1 g/L mannose. |
| geo-platform | https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPLnnn/GPL90/annot/GPL90.annot.gz; GPL90, annotation of 2016-08-09. Gene symbol, Gene ID and Platform_ORF columns of the platform table. | supports | 5307_at, 5260_at and 6937_at map uniquely to HXK1, HXK2 and GLK1 respectively. The separate 6936_g_at assignment includes YCL042W. PGI1 maps to 7152_at and PMI40 to 5702_at. |
| geo-replay | https://ftp.ncbi.nlm.nih.gov/geo/series/GSE1nnn/GSE1938/matrix/GSE1938_series_matrix.txt.gz; GSE1938, 15 samples, 9,335 rows. Compare GSM34758–60 with GSM34764–66. Divide by each chip median and each resulting probe median, then take the log2 ratio of group means. | supports | The 5 versus 1 g/L values round to −1.9, −1.0 and −0.6 for HXK1, HXK2 and GLK1, −0.5 for PGI1 and +0.5 for the PMI40 probe. All five agree with Fig. 4 of the same study. Signal from the disrupted locus cannot establish active protein. |

## Limits And Additional Notes

- The 1982 commercial C-302 lot, strain, complete sequence and N-terminal state were unspecified. The independent commercial type mapping does not identify the assayed material as sequence-confirmed S288C protein. Forward and reverse rates had different reference substrates. The assay measured ADP or ATP and did not independently identify its sugar product or select a named anomer.
- The 1985 G-517/CECT 1317 glucokinase fraction was partially purified. Its coupled sugar-phosphate readout supplies no independent structural product identification and does not supply the missing 1989 Hxk2 readout.
- The single-isozyme growth genetics, the preserved abstract for the separate 1977 phosphorylation comparison, transcribed-gene measurements in DBY1315 and the two 1989 Hxk2 preparations retain their own experimental scopes. Purified Hxk1 mannose kinetics, exact historical alleles, endogenous Emi2 contribution and individual branch fluxes remain unmeasured.
- The DBY1315 blots, S-150-2B measurements and CEN.PK-derived disruption series use different genetic backgrounds and carbon-source comparisons. The deposited data check the published RNA ratios within one study. Neither the lysate assay nor the pool measurements quantify a specific kinase contribution to intracellular flux.
- The gene identities link the transcriptional responses to the enzymes in the reference graph. The historical assays and the measurements in the PMI40 disruption strain have distinct experimental limits.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T211808Z-yeast-mannose-isomerase-carbon-response
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of mannose degradation
started_at: '2026-12-18T21:18:02.537928Z'
finished_at: '2026-12-18T21:18:08.345339Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed the pathway; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: Yeast extract activity connects mannose 6-phosphate to fructose 6-phosphate
  by coupled detection. Complementation and peptide evidence identify Pmi40. Mannose
  changes expression of the kinase genes and PMI40 in distinct strain comparisons.
  Purified Hxk1 kinetics and preparation-specific Hxk2 product controls remain open.
source:
  git_revision: 929feb48b2c6104d33e2a1f80b5f48f5309c2a4c
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 280245c30313ef0bed0de673e71d24ff26380c7406806fd03fee0258f5e076ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e30c73a3b7063981134e72a11b67ad852161afb0ab330ccbd9dfedd37416656b
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 726eda4ff7897d597a54fb8957a45f3c3d4063db5ed03af86d83b773df7c839b
    role: context
  - path: data/pathways/mannose-degradation.yaml
    sha256: 95ab08e73ce9e8e4e91831f22fd74710e49ebf1dede63607668a82af705ea08d
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-mannose-isomerase-application.json
    sha256: e88faf17a34b8449f92e3ebed5dbbf3f15677823a302cd31c39f8dbbefced8b0
    role: context
  - path: reviews/structured/20261215T214147Z-mannose-commercial-pii-kinetics/review.yaml
    sha256: 3520868dc62e96260e4a6caa19f4fe067f9f35fe27f111dfe91a8a62e2f14f58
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
- target_id: gomodel:YeastPathways_PWY3O-1743
  path: data/pathways/mannose-degradation.yaml
  label: mannose degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-1743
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
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/mannose-isomerase-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/mannose-isomerase-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 9662.21s (2:41:02)
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/mannose-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-18T21:18:08.345339Z'
  support: supports
  snapshot_sha256: 95ab08e73ce9e8e4e91831f22fd74710e49ebf1dede63607668a82af705ea08d
  summary: The record has 50 top-level edges and 26 references. Mannose 6-phosphate
    served as the initial substrate for the PMI assay. The same compound inhibited
    a distinct glycolytic enzyme in a lysate from a PMI40 disruption strain. Four
    gene-to-protein links separate carbon-source responses from catalytic evidence.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-mannose-commercial-pii-kinetics/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-18T21:18:08.345339Z'
  support: context_only
  snapshot_sha256: 3520868dc62e96260e4a6caa19f4fe067f9f35fe27f111dfe91a8a62e2f14f58
  summary: Retain the open kinase assay finding. The downstream PMI assay, transcript
    changes and reference gene identities do not establish individual kinase kinetics
    or a sugar readout for the original Hxk2 preparations.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-1743
  locator: .temp/causal-graphs-2026-12-10/mannose-isomerase-release-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/mannose-isomerase-release-1218/final-output-checks.json
  accessed_at: '2026-12-18T21:18:08.345339Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-mannose-isomerase-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-18T21:18:08.345339Z'
  support: supports
  snapshot_sha256: e88faf17a34b8449f92e3ebed5dbbf3f15677823a302cd31c39f8dbbefced8b0
  summary: Mannose 6-phosphate served as the initial substrate for the PMI assay.
    The same compound inhibited a distinct glycolytic enzyme in a lysate from a PMI40
    disruption strain. Four gene-to-protein links separate carbon-source responses
    from catalytic evidence.
- evidence_id: 1977-genetics-growth
  kind: primary_source
  reference: PMID:17248750
  locator: Publisher PDF, printed pp. 727–730, Tables 1–2 and their legends, and pp.
    742–743, reversion results. DOI 10.1093/genetics/86.4.727.
  support: supports
  snapshot_sha256: b3092269762ca857af20c1f9271d29ec3d699abf738556d165b0ddd5c74d5201
  summary: P1+ P2− GK− and P1− P2+ GK− segregants and the glucokinase-positive double-hexokinase
    mutant D308 each had confluent growth on mannose-supplemented YEP agar in two
    days. The strain deficient for all three tested activities grew on galactose and
    showed no visible growth on mannose after seven days. HXK1 and HXK2 encode P1
    and P2, respectively, in the authors’ genetic interpretation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 1977-isozyme-strains
  kind: primary_source
  reference: PMID:332086
  locator: Indian Academy of Sciences item 31314, archived authors’ abstract, single-enzyme
    genetic crosses and P1 versus P2 strain result. DOI 10.1016/0003-9861(77)90544-6.
  support: supports
  snapshot_sha256: a64be2f6587950ed14b97238728159e42bc6bcc783d4dd491551e65ea3a0d6c5
  summary: The abstract reports the mannose phosphorylation ranking for strains carrying
    one hexokinase. The partially purified enzyme ratios concern fructose relative
    to glucose. Quantitative mannose kinetics and assay conditions are unavailable
    from the inspected source.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 1989-hxk2-assay-recheck
  kind: primary_source
  reference: PMID:2674934
  locator: Original publisher PDF, printed p. 220 assay Methods, pp. 221–222, Table
    II with footnotes, Table IV and its footnote.
  support: supports
  snapshot_sha256: e72b3ff8072316f582b1dd011b1cd1e95184f6d136bdc44161634cc678b76ab3
  summary: Table II gives mannose Km and activity for purified wild-type Hxk2 and
    the first-15-residue deletion. Table IV uses fructose for the activity measurements
    even for cells grown on mannose. The stated assay method does not specify how
    mannose 6-phosphate enters the reported glucose-6-phosphate detection system.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 1982-c302-mannose
  kind: primary_source
  reference: PMID:7041974
  locator: Printed pp. 1295–1297, Methods, Tables I–II and footnotes.
  support: supports
  snapshot_sha256: 3e9893ea662248cbaa8e5af57ceba5c5b0fd1ec2b28de0b506b6294893d2cbab
  summary: Table II reports forward mannose Km 0.091 ± 0.005 mM and 42% relative velocity
    (glucose reference), with ADP measured via pyruvate kinase/lactate dehydrogenase.
    The reverse mannose-6-phosphate row has Km 0.66 ± 0.10 mM and 95% relative velocity
    (glucose-6-phosphate reference) with ATP detected via glycerol kinase/glycerophosphate
    dehydrogenase.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 2003-sigma-type
  kind: primary_source
  reference: PMID:12611889
  locator: Printed pp. 18709–18710, abstract and Experimental Procedures, Materials.
  support: supports
  snapshot_sha256: 6e43633dd67c62a2a19016224f587aa85d48d2130f8d58dd701c24fdbfe67540
  summary: The two Sigma preparations are explicitly identified as C-301/PI and C-302/PII.
    The paper’s own quantitative calorimetric experiments used glucose.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 1985-native-glucokinase
  kind: primary_source
  reference: PMID:3906028
  locator: Original publisher PDF, pp. 2706–2707, Methods, Results, Fig. 1 and Table
    1.
  support: supports
  snapshot_sha256: 1eef199f6a203e5949010cb62847c5efad9a66ce2b3c477ef8c6aebf5aa14f7e
  summary: G-517 glucokinase showed a mannose Km of 0.04 mM using a phosphomannose
    isomerase/phosphoglucose isomerase/glucose-6-phosphate dehydrogenase assay. PI/PII
    were recognized according to fructose/glucose activity. Fig. 1 measured those
    two sugars. Table 1 gives percentages of total glucose-phosphorylating activity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pmi40-ncbi-gene
  kind: database
  reference: Entrez:856720
  locator: Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD cross-reference
    and organism in the S288C XML.
  snapshot_sha256: 86c338341e8839d6e2819d35efa1baa5b1bfd35bf573d7080de7bfc3f81d5394
  support: supports
  summary: The mapped PMI40 gene at YER003C links to SGD S000000805. The reviewed
    P29952 entry links the same gene and SGD identifiers.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: hxk1-ncbi-gene
  kind: database
  reference: Entrez:850614
  locator: Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD cross-reference
    and organism in the S288C XML.
  snapshot_sha256: 313e63a7bc7892a50bf62512a96d766934a23f6faa751bca0dc7f01f40337693
  support: supports
  summary: The mapped HXK1 gene at YFR053C links to SGD S000001949. The reviewed P04806
    entry links the same gene and SGD identifiers.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: hxk2-ncbi-gene
  kind: database
  reference: Entrez:852639
  locator: Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD cross-reference
    and organism in the S288C XML.
  snapshot_sha256: 26682749cf35dcdb4f7e79cd89d640a2cc6038818fe25141350ab234c4598120
  support: supports
  summary: The mapped HXK2 gene at YGL253W links to SGD S000003222. The reviewed P04807
    entry links the same gene and SGD identifiers.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: glk1-ncbi-gene
  kind: database
  reference: Entrez:850317
  locator: Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD cross-reference
    and organism in the S288C XML.
  snapshot_sha256: 12c4f427d03af5212b0b319965886e089232589079188169a4325fc2d4e7e5d7
  support: supports
  summary: The mapped GLK1 gene at YCL040W links to SGD S000000545. The reviewed P17709
    entry links the same gene and SGD identifiers.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: pmi-assay
  kind: primary_source
  reference: PMID:2002003
  locator: PMC207734, pp. 2006–2010. Table 1, enzyme assays on p. 2007, Table 2 and
    Fig. 4.
  snapshot_sha256: 91f20fbc653b858f9a96420aef71865159e25f9d0af1fa79691f878b4119fe59
  support: supports
  summary: The coupled assay starts with mannose 6-phosphate. The parent and S-40
    extracts differ in activity and heat stability. For mutant cells grown at 37 °C,
    the table prints 0.09 despite the text reporting no detection. The extract assay
    ran at 25 °C. The S-40 growth phenotype distinguishes mixed from single sugars.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: pmi-identity
  kind: primary_source
  reference: PMID:1377774
  locator: PMC364505, pp. 2924–2930. Strain definitions, Fig. 1, 17A complementation,
    Figs. 2–4, disruption, Table 1 and Figs. 6–7.
  snapshot_sha256: 239da516c663f9b946d10f9df5aa52e4ad7b47a35d9df22c57e2f47d86405575
  support: supports
  summary: pSPMI2 restored growth in the mutant segregant, and internal PMI peptides
    map to the predicted protein. S-150-2B showed relative PMI40 RNA of 12.4 on mannose
    and 1.0 on glucose with specific activities of 0.088 and 0.112 respectively. The
    immunoblot showed comparable protein signals.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: pmi-zinc
  kind: primary_source
  reference: PMID:8448139
  locator: Europe PMC indexed abstract truncated at 250 words, opening and pH-dependent
    inhibition sentences.
  snapshot_sha256: e824e1e032ad32260910f5703f3d0cddc72216e0833bd21f3c767cb395bb168d
  support: supports
  summary: The abstract distinguishes zinc dependence from competitive inhibition
    by excess zinc with mannose 6-phosphate as substrate. The authors assigned inhibition
    to Zn(OH)+.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: pmi-reviewed
  kind: database
  reference: UniProtKB:P29952
  locator: Version 199, comments[2], [3] and [7].
  snapshot_sha256: 3cc39b402e428bf0393b0c278e30e37f8403c11e452520b9c5182a0fffebdaea
  support: supports
  summary: The reviewed entry assigns one Zn(2+) per subunit and reports excess zinc
    inhibition and induction by mannose. These annotations alone do not identify the
    level of induction.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: db-y1315-northerns
  kind: primary_source
  reference: PMID:7732723
  locator: pp. 138–141, Fig. 1a–c, Man and Gal lanes and ACT1 controls. Compare the
    caption and general RNA method.
  snapshot_sha256: cf59186ff722186c9e0c1da279cabf8e85fc7ab5896683f5e1ba27a817aa4524
  support: supports
  summary: In DBY1315, mannose versus galactose gave relative signals of 0.11 versus
    2.3 for HXK1 and 1.93 versus 0.06 for HXK2. GLK1 was undetectable versus 2.1.
    The figure caption gives OD600 2.0 while the general method says 1.0.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: hxk2-kinetics-growth
  kind: primary_source
  reference: PMID:2674934
  locator: p. 220, Enzyme Assays, and p. 222, Tables II–IV with footnotes.
  snapshot_sha256: e72b3ff8072316f582b1dd011b1cd1e95184f6d136bdc44161634cc678b76ab3
  support: supports
  summary: The two Hxk2 forms have reported mannose kinetics. Both supported growth
    with mannose in the double-null host. The stated coupling exception concerns fructose.
    Table IV used fructose as assay substrate even for cells grown with mannose.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: pgi-identity
  kind: database
  reference: UniProtKB:P12709
  locator: Version 220, genes[0], cross-reference 24 and comments[1].reaction.
  snapshot_sha256: 0b7b92685a911d79e61d2272b34a6dfbb38c0c7c9ea422bfbf1c7881dd0074c8
  support: supports
  summary: PGI1 at YBR196C identifies the S288C glucose-6-phosphate isomerase, SGD
    S000000400. Its identity is distinct from the preparation used to test inhibition.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: pgi-inhibition
  kind: primary_source
  reference: PMID:15520001
  locator: JBC 279, pp. 55737–55742, strain and sampling definitions, Table I, Fig.
    2 open circles and Fig. 4.
  snapshot_sha256: bef5ea4f836dfa0f1eec91af3f96a786e1e630b29b08c45c4a72e169656032a5
  support: supports
  summary: Added mannose 6-phosphate reduced phosphoglucose isomerase activity in
    a common lysate. The separate cellular series varied mannose with glucose present.
    The disrupted strain showed higher mannose 6-phosphate and lower kinase RNA signals
    at 5 versus 1 g/L mannose.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: geo-platform
  kind: database
  reference: https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPLnnn/GPL90/annot/GPL90.annot.gz
  locator: GPL90, annotation of 2016-08-09. Gene symbol, Gene ID and Platform_ORF
    columns of the platform table.
  snapshot_sha256: b6f4ffe7d97bb2af64cff3e7799b1cb530475ad97ac489cf1230819eda2e4586
  support: supports
  summary: 5307_at, 5260_at and 6937_at map uniquely to HXK1, HXK2 and GLK1 respectively.
    The separate 6936_g_at assignment includes YCL042W. PGI1 maps to 7152_at and PMI40
    to 5702_at.
  accessed_at: '2026-12-18T21:18:08.345339Z'
- evidence_id: geo-replay
  kind: database
  reference: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE1nnn/GSE1938/matrix/GSE1938_series_matrix.txt.gz
  locator: GSE1938, 15 samples, 9,335 rows. Compare GSM34758–60 with GSM34764–66.
    Divide by each chip median and each resulting probe median, then take the log2
    ratio of group means.
  snapshot_sha256: 2a1a98ecf5f61c967b8c1d794d47a72c1eca1daf34dfb808d893bf38c2b3636b
  support: supports
  summary: The 5 versus 1 g/L values round to −1.9, −1.0 and −0.6 for HXK1, HXK2 and
    GLK1, −0.5 for PGI1 and +0.5 for the PMI40 probe. All five agree with Fig. 4 of
    the same study. Signal from the disrupted locus cannot establish active protein.
  accessed_at: '2026-12-18T21:18:08.345339Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Yeast extract activity connects mannose 6-phosphate to fructose 6-phosphate
    by coupled detection. Complementation and peptide evidence identify Pmi40. Mannose
    changes expression of the kinase genes and PMI40 in distinct strain comparisons.
    Purified Hxk1 kinetics and preparation-specific Hxk2 product controls remain open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - pmi40-ncbi-gene
  - hxk1-ncbi-gene
  - hxk2-ncbi-gene
  - glk1-ncbi-gene
  - pmi-assay
  - pmi-identity
  - pmi-zinc
  - pmi-reviewed
  - db-y1315-northerns
  - hxk2-kinetics-growth
  - pgi-identity
  - pgi-inhibition
  - geo-platform
  - geo-replay
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Mannose 6-phosphate served as the initial substrate for the PMI assay.
    The same compound inhibited a distinct glycolytic enzyme in a lysate from a PMI40
    disruption strain. Four gene-to-protein links separate carbon-source responses
    from catalytic evidence. The original scanned articles resolve the PMI assay and
    the strain identities behind the earlier abstract. The Northern, immunoblot and
    coupled activity measurements distinguish the levels of regulation. The public
    GEO series and platform annotation reproduce the printed kinase RNA ratios with
    unique probes.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - pmi40-ncbi-gene
  - hxk1-ncbi-gene
  - hxk2-ncbi-gene
  - glk1-ncbi-gene
  - pmi-assay
  - pmi-identity
  - pmi-zinc
  - pmi-reviewed
  - db-y1315-northerns
  - hxk2-kinetics-growth
  - pgi-identity
  - pgi-inhibition
  - geo-platform
  - geo-replay
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain the open kinase assay finding. The downstream PMI assay, transcript
    changes and reference gene identities do not establish individual kinase kinetics
    or a sugar readout for the original Hxk2 preparations.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - pmi40-ncbi-gene
  - hxk1-ncbi-gene
  - hxk2-ncbi-gene
  - glk1-ncbi-gene
  - pmi-assay
  - pmi-identity
  - pmi-zinc
  - pmi-reviewed
  - db-y1315-northerns
  - hxk2-kinetics-growth
  - pgi-identity
  - pgi-inhibition
  - geo-platform
  - geo-replay
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - projection
findings:
- finding_id: hexokinase-mannose-assays
  issue_key: mannose-yeast-20261212-hexokinase-mannose
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Purified Hxk1 mannose kinetics and product verification in specific Hxk2
    preparations remain unresolved
  description: The 1977 single-isozyme studies support mannose growth and a strain-level
    phosphorylation comparison. RNA abundance and the S288C gene assignments do not
    establish purified Hxk1 kinetics. The commercial PII study measured nucleotide
    turnover, and the two 1989 Hxk2 preparations still lack explicit mannose-specific
    coupling and independent sugar-product detection. The coupling described for G-517
    glucokinase and the downstream yeast PMI assay cannot supply those missing controls.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  field_paths:
  - mechanistic_edges[edge-009]
  - mechanistic_edges[edge-023]
  - mechanistic_edges[edge-027]
  evidence_ids:
  - native
  - 1977-genetics-growth
  - 1977-isozyme-strains
  - 1989-hxk2-assay-recheck
  - 1982-c302-mannose
  - 2003-sigma-type
  - 1985-native-glucokinase
  - predecessor
  - source-bindings
  - hxk1-ncbi-gene
  - hxk2-ncbi-gene
  - glk1-ncbi-gene
  - db-y1315-northerns
  - hxk2-kinetics-growth
  - pgi-inhibition
  - geo-platform
  - geo-replay
  normalization_reason: The persisted occurrence remains open and distinguishes preparation-specific
    nucleotide turnover, enzyme-coupled sugar detection, commercial type identity
    and whole-cell growth.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101442Z-mannose-yeast-causal-graph
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-mannose-evidence-followup
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-mannose-primary-followup
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-mannose-historical-isozyme-followup
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-mannose-isoenzyme-segregant-growth
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-mannose-commercial-pii-kinetics
    finding_id: hexokinase-mannose-assays
actions:
- action_id: inspect-hexokinase-mannose-assays
  description: Seek direct purified Hxk1 mannose turnover with preparation, donor,
    kinetic values and product detection. Inspect the separate 1977 strain phosphorylation
    source and establish the mannose-specific detection and product controls used
    with the 1989 Hxk2 preparations.
  finding_ids:
  - hexokinase-mannose-assays
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast isozyme, preparation, mannose substrate, product, co-substrate,
    controls and experimental conditions.
  - Update through native curation/history, regenerate projections, pass required
    checks and save a successor scientific assessment.
limitations:
- The 1982 commercial C-302 lot, strain, complete sequence and N-terminal state were
  unspecified. The independent commercial type mapping does not identify the assayed
  material as sequence-confirmed S288C protein. Forward and reverse rates had different
  reference substrates. The assay measured ADP or ATP and did not independently identify
  its sugar product or select a named anomer.
- The 1985 G-517/CECT 1317 glucokinase fraction was partially purified. Its coupled
  sugar-phosphate readout supplies no independent structural product identification
  and does not supply the missing 1989 Hxk2 readout.
- The single-isozyme growth genetics, the preserved abstract for the separate 1977
  phosphorylation comparison, transcribed-gene measurements in DBY1315 and the two
  1989 Hxk2 preparations retain their own experimental scopes. Purified Hxk1 mannose
  kinetics, exact historical alleles, endogenous Emi2 contribution and individual
  branch fluxes remain unmeasured.
- The DBY1315 blots, S-150-2B measurements and CEN.PK-derived disruption series use
  different genetic backgrounds and carbon-source comparisons. The deposited data
  check the published RNA ratios within one study. Neither the lysate assay nor the
  pool measurements quantify a specific kinase contribution to intracellular flux.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-mannose-commercial-pii-kinetics
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The gene identities link the transcriptional responses to the enzymes in the reference
  graph. The historical assays and the measurements in the PMI40 disruption strain
  have distinct experimental limits.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
