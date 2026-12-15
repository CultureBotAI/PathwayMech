# Scientific successor review of tryptophan degradation

- Review: 20261215T143113Z-tryptophan-ehrlich-primary-aminotransferases
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Original 1982 and 1998 assays support tryptophan transamination with 2-oxoglutarate by native aminotransferase I and with phenylpyruvate by native aminotransferase II. The molecular assignments come from independent mutant genetics and cloned S. cerevisiae genomic material. The PDC and aldehyde-reductase findings remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-214 | data/pathways/tryptophan-degradation.yaml | maintained | tryptophan degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-214 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-214 | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-214 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-214.

Original 1982 and 1998 assays support tryptophan transamination with 2-oxoglutarate by native aminotransferase I and with phenylpyruvate by native aminotransferase II. The molecular assignments come from independent mutant genetics and cloned S. cerevisiae genomic material. The PDC and aldehyde-reductase findings remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-214.

Radioactive indolepyruvate formation links ARO8 to Trp/2-oxoglutarate in native extracts. Separately, the S288C ARO9 genomic-library construct restored Trp/phenylpyruvate activity in recipient yeast. Fig. 3 and Table 3 distinguish the partially purified native enzyme activities and their acceptors. The 1998 tetrad and cloning experiments resolve the gene assignments. The cloned S288C transformants and the separately sequenced Σ1278b genomic fragments have separate provenance.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-214.

Resolve tryptophan-20261212-aminotransferase (finding aminotransferase, action resolve-aminotransferase). Carry tryptophan-20261212-pdc-decarboxylase and tryptophan-20261212-aldehyde-reductase forward as open with their predecessor actions.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-214.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### aminotransferase: Verify exact aromatic aminotransferase substrate pairs

major / resolved / confirmed; issue key: tryptophan-20261212-aminotransferase.

Original 1982 and 1998 assays support tryptophan transamination with 2-oxoglutarate by native aminotransferase I and with phenylpyruvate by native aminotransferase II. The molecular assignments come from independent mutant genetics and cloned S. cerevisiae genomic material. The induced fraction failed to use 2-oxoglutarate under the tested conditions. The generic annotation remains attributed.

Disposition: Original 1982 and 1998 assays support tryptophan transamination with 2-oxoglutarate by native aminotransferase I and with phenylpyruvate by native aminotransferase II. The molecular assignments come from independent mutant genetics and cloned S. cerevisiae genomic material. The induced fraction failed to use 2-oxoglutarate under the tested conditions. The generic annotation remains attributed.

### pdc-decarboxylase: Resolve pdc decarboxylase substrate-specific support

major / open / confirmed; issue key: tryptophan-20261212-pdc-decarboxylase.

Whole-cell PDC-family/ARO10 redundancy is supported, but TableIII does not isolate PDC1/PDC5/PDC6 individually and does not prove every purified indolepyruvate-decaboxylating isozyme assignment.

### aldehyde-reductase: Resolve aldehyde reductase substrate-specific support

major / open / confirmed; issue key: tryptophan-20261212-aldehyde-reductase.

General whole-cell ADH redundancy and the imported pathway do not resolve all six exact indolacetaldehyde/isozyme/cofactor combinations; TableIV tests leucine, and other amino-acid results are described collectively.

## Recommended Actions And Acceptance Checks

### resolve-aminotransferase

The applied record fulfilled the primary pair and construct action for edge-087, edge-043. The validated record retained the preparation-specific limits and the separate generic annotation.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-pdc-decarboxylase

Inspect exact enzyme/substrate/cofactor experiments and donor/host constructs; reconcile source conflicts and refine the listed assignments to their support. Preserve original source assertions in history and do not infer missing transport.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-aldehyde-reductase

Inspect exact enzyme/substrate/cofactor experiments and donor/host constructs; reconcile source conflicts and refine the listed assignments to their support. Preserve original source assertions in history and do not infer missing transport.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/tryptophan-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 145 top-level edges, 0 detailed contexts, and 23 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T001035Z-tryptophan-ehrlich-yeast-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Resolve tryptophan-20261212-aminotransferase (finding aminotransferase, action resolve-aminotransferase). Carry tryptophan-20261212-pdc-decarboxylase and tryptophan-20261212-aldehyde-reductase forward as open with their predecessor actions. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-214; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Radioactive indolepyruvate formation links ARO8 to Trp/2-oxoglutarate in native extracts. Separately, the S288C ARO9 genomic-library construct restored Trp/phenylpyruvate activity in recipient yeast. |
| tryptophan-kradolfer | PMID:6763508 https://link.springer.com/content/pdf/10.1007/BF00415010.pdf; Original publisher PDF pp. 242–247, strain and cell-extract preparation, transaminase assays, chromatographic separation, Fig. 3A–D and Table 3 including both acceptor footnotes. Figure 3 and Table 3 pixels read. | supports | Wild-type X2180-series extracts were separated by DEAE chromatography. Constitutive peak I yielded apparent Km values for tryptophan and tyrosine of 6 and 0.3 mM with 0.75 mM 2-oxoglutarate. Induced peak II yielded 0.4 mM for tryptophan with 0.2 mM phenylpyruvate. Fig. 3D shows tyrosine turnover with pyruvate in the second peak after growth on phenylalanine. This peak had no detected 2-oxoglutarate turnover. The enzyme names were biochemical assignments before molecular cloning. |
| tryptophan-urrestarazu | PMID:9491082 https://link.springer.com/content/pdf/10.1007/s004380050643.pdf; Original publisher PDF pp. 231–234, preparation, assay readouts, Tables 1–4, genotype and growth conditions. Tables 2 and 4 pixels read. | supports | Cell-free native extracts were desalted and assayed at 30 °C. Table 2 identifies 3962c-derived aro8 mutants MG3100 and MG3101 separately from isogenic wild-type comparator Σ1278b. Tryptophan/2-oxoglutarate activity was strongly reduced in both mutants, with radioactive indolepyruvate measured. Table 4 associates tyrosine/2-oxoglutarate product formation with ARO8 and induced tryptophan/phenylpyruvate activity with ARO9 in tetrad 30151. |
| tryptophan-iraqui | PMID:9491083 https://link.springer.com/content/pdf/10.1007/s004380050644.pdf; Original publisher PDF pp. 239–243, plasmid construction, cloning/sequence, complementation and Table 2. Table 2 pixels read. | supports | S288C YCp50 genomic-library transformants T451 and T458 complemented 26704c (aro8-2 aro9-1 ura3). After growth on urea plus tryptophan, Trp/phenylpyruvate activity was 158, 1, 11 and 166 nmol/min/mg in Σ1278b, 26704c, T451 and T458, respectively. The genomic-library donor is distinct from the Σ1278b fragments used for the independent sequencing work. There is no tyrosine/pyruvate measurement in the T458 assay. |

## Limits And Additional Notes

- The amino acceptors were added to assay mixtures. Intracellular flux, isozyme dominance and compartmental metabolite transport remain unresolved.
- The 1982 X2180-series fractions were partially purified. The identity of each historical assayed polypeptide at sequence resolution remains unverified. Whole-cell complementation and PLP structural evidence retain distinct scopes.
- The PDC, ADH and compartmental findings retain the primary-source and preparation limits documented in the predecessor.
- This scientific self-review used the applied record. The regenerated pathway page and KGX export were checked, and the required repository checks passed.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-tryptophan-ehrlich-primary-aminotransferases
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of tryptophan degradation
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
summary: Original 1982 and 1998 assays support tryptophan transamination with 2-oxoglutarate
  by native aminotransferase I and with phenylpyruvate by native aminotransferase
  II. The molecular assignments come from independent mutant genetics and cloned S.
  cerevisiae genomic material. The PDC and aldehyde-reductase findings remain open.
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
  - path: data/pathways/tryptophan-degradation.yaml
    sha256: 68d85579aefc1ad5601cb718413277fef35021e03e21111a774416e04ca05766
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261214T001035Z-tryptophan-ehrlich-yeast-causal-graph/review.yaml
    sha256: ff87d466c0b6660168627c06cd87f08b3518b52cc176162be4f1e3b994d00146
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
- target_id: gomodel:YeastPathways_PWY3O-214
  path: data/pathways/tryptophan-degradation.yaml
  label: tryptophan degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-214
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
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/tryptophan-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 68d85579aefc1ad5601cb718413277fef35021e03e21111a774416e04ca05766
  summary: The current native record has 145 top-level edges, 0 detailed contexts,
    and 23 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T001035Z-tryptophan-ehrlich-yeast-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: ff87d466c0b6660168627c06cd87f08b3518b52cc176162be4f1e3b994d00146
  summary: Resolve tryptophan-20261212-aminotransferase (finding aminotransferase,
    action resolve-aminotransferase). Carry tryptophan-20261212-pdc-decarboxylase
    and tryptophan-20261212-aldehyde-reductase forward as open with their predecessor
    actions.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-214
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
  summary: Radioactive indolepyruvate formation links ARO8 to Trp/2-oxoglutarate in
    native extracts. Separately, the S288C ARO9 genomic-library construct restored
    Trp/phenylpyruvate activity in recipient yeast.
- evidence_id: tryptophan-kradolfer
  kind: primary_source
  reference: PMID:6763508 https://link.springer.com/content/pdf/10.1007/BF00415010.pdf
  locator: Original publisher PDF pp. 242–247, strain and cell-extract preparation,
    transaminase assays, chromatographic separation, Fig. 3A–D and Table 3 including
    both acceptor footnotes. Figure 3 and Table 3 pixels read.
  support: supports
  snapshot_sha256: 6c76e1d662961351d50f9aa9c345e237f83db1575b7995f0c486f8011bc4e374
  summary: Wild-type X2180-series extracts were separated by DEAE chromatography.
    Constitutive peak I yielded apparent Km values for tryptophan and tyrosine of
    6 and 0.3 mM with 0.75 mM 2-oxoglutarate. Induced peak II yielded 0.4 mM for tryptophan
    with 0.2 mM phenylpyruvate. Fig. 3D shows tyrosine turnover with pyruvate in the
    second peak after growth on phenylalanine. This peak had no detected 2-oxoglutarate
    turnover. The enzyme names were biochemical assignments before molecular cloning.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: tryptophan-urrestarazu
  kind: primary_source
  reference: PMID:9491082 https://link.springer.com/content/pdf/10.1007/s004380050643.pdf
  locator: Original publisher PDF pp. 231–234, preparation, assay readouts, Tables
    1–4, genotype and growth conditions. Tables 2 and 4 pixels read.
  support: supports
  snapshot_sha256: 6d45544f16cd9e2317c52944b870fd6e8617bffd0dd255373247b5f438c3976d
  summary: Cell-free native extracts were desalted and assayed at 30 °C. Table 2 identifies
    3962c-derived aro8 mutants MG3100 and MG3101 separately from isogenic wild-type
    comparator Σ1278b. Tryptophan/2-oxoglutarate activity was strongly reduced in
    both mutants, with radioactive indolepyruvate measured. Table 4 associates tyrosine/2-oxoglutarate
    product formation with ARO8 and induced tryptophan/phenylpyruvate activity with
    ARO9 in tetrad 30151.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: tryptophan-iraqui
  kind: primary_source
  reference: PMID:9491083 https://link.springer.com/content/pdf/10.1007/s004380050644.pdf
  locator: Original publisher PDF pp. 239–243, plasmid construction, cloning/sequence,
    complementation and Table 2. Table 2 pixels read.
  support: supports
  snapshot_sha256: a2580461a26c00ea98363eee6be904b47d8d88259618300b52b5529dd5d719e3
  summary: S288C YCp50 genomic-library transformants T451 and T458 complemented 26704c
    (aro8-2 aro9-1 ura3). After growth on urea plus tryptophan, Trp/phenylpyruvate
    activity was 158, 1, 11 and 166 nmol/min/mg in Σ1278b, 26704c, T451 and T458,
    respectively. The genomic-library donor is distinct from the Σ1278b fragments
    used for the independent sequencing work. There is no tyrosine/pyruvate measurement
    in the T458 assay.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Original 1982 and 1998 assays support tryptophan transamination with 2-oxoglutarate
    by native aminotransferase I and with phenylpyruvate by native aminotransferase
    II. The molecular assignments come from independent mutant genetics and cloned
    S. cerevisiae genomic material. The PDC and aldehyde-reductase findings remain
    open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - native
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Radioactive indolepyruvate formation links ARO8 to Trp/2-oxoglutarate in
    native extracts. Separately, the S288C ARO9 genomic-library construct restored
    Trp/phenylpyruvate activity in recipient yeast. Fig. 3 and Table 3 distinguish
    the partially purified native enzyme activities and their acceptors. The 1998
    tetrad and cloning experiments resolve the gene assignments. The cloned S288C
    transformants and the separately sequenced Σ1278b genomic fragments have separate
    provenance.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - native
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Resolve tryptophan-20261212-aminotransferase (finding aminotransferase,
    action resolve-aminotransferase). Carry tryptophan-20261212-pdc-decarboxylase
    and tryptophan-20261212-aldehyde-reductase forward as open with their predecessor
    actions.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - native
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - projection
findings:
- finding_id: aminotransferase
  issue_key: tryptophan-20261212-aminotransferase
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Verify exact aromatic aminotransferase substrate pairs
  description: Original 1982 and 1998 assays support tryptophan transamination with
    2-oxoglutarate by native aminotransferase I and with phenylpyruvate by native
    aminotransferase II. The molecular assignments come from independent mutant genetics
    and cloned S. cerevisiae genomic material. The induced fraction failed to use
    2-oxoglutarate under the tested conditions. The generic annotation remains attributed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  field_paths:
  - mechanistic_edges[id=edge-087]
  - mechanistic_edges[id=edge-043]
  evidence_ids:
  - native
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - predecessor
  normalization_reason: The exact pair-specific experiments, native preparations and
    molecular assignment were inspected and the positive edges are bounded to those
    measurements.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tryptophan-ehrlich-yeast-causal-graph
    finding_id: aminotransferase
  disposition_reason: Original 1982 and 1998 assays support tryptophan transamination
    with 2-oxoglutarate by native aminotransferase I and with phenylpyruvate by native
    aminotransferase II. The molecular assignments come from independent mutant genetics
    and cloned S. cerevisiae genomic material. The induced fraction failed to use
    2-oxoglutarate under the tested conditions. The generic annotation remains attributed.
- finding_id: pdc-decarboxylase
  issue_key: tryptophan-20261212-pdc-decarboxylase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve pdc decarboxylase substrate-specific support
  description: Whole-cell PDC-family/ARO10 redundancy is supported, but TableIII does
    not isolate PDC1/PDC5/PDC6 individually and does not prove every purified indolepyruvate-decaboxylating
    isozyme assignment.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  field_paths:
  - mechanistic_edges[edge-037]
  - mechanistic_edges[edge-082]
  - mechanistic_edges[edge-085]
  evidence_ids:
  - native
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - predecessor
  normalization_reason: The new aminotransferase experiments supply no additional
    evidence for this separate enzyme/substrate assignment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tryptophan-ehrlich-yeast-causal-graph
    finding_id: pdc-decarboxylase
- finding_id: aldehyde-reductase
  issue_key: tryptophan-20261212-aldehyde-reductase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve aldehyde reductase substrate-specific support
  description: General whole-cell ADH redundancy and the imported pathway do not resolve
    all six exact indolacetaldehyde/isozyme/cofactor combinations; TableIV tests leucine,
    and other amino-acid results are described collectively.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  field_paths:
  - mechanistic_edges[edge-007]
  - mechanistic_edges[edge-012]
  - mechanistic_edges[edge-017]
  - mechanistic_edges[edge-035]
  - mechanistic_edges[edge-036]
  - mechanistic_edges[edge-066]
  evidence_ids:
  - native
  - tryptophan-kradolfer
  - tryptophan-urrestarazu
  - tryptophan-iraqui
  - predecessor
  normalization_reason: The new aminotransferase experiments supply no additional
    evidence for this separate enzyme/substrate assignment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tryptophan-ehrlich-yeast-causal-graph
    finding_id: aldehyde-reductase
actions:
- action_id: resolve-aminotransferase
  description: The applied record fulfilled the primary pair and construct action
    for edge-087, edge-043. The validated record retained the preparation-specific
    limits and the separate generic annotation.
  finding_ids:
  - aminotransferase
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
- action_id: resolve-pdc-decarboxylase
  description: Inspect exact enzyme/substrate/cofactor experiments and donor/host
    constructs; reconcile source conflicts and refine the listed assignments to their
    support. Preserve original source assertions in history and do not infer missing
    transport.
  finding_ids:
  - pdc-decarboxylase
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
- action_id: resolve-aldehyde-reductase
  description: Inspect exact enzyme/substrate/cofactor experiments and donor/host
    constructs; reconcile source conflicts and refine the listed assignments to their
    support. Preserve original source assertions in history and do not infer missing
    transport.
  finding_ids:
  - aldehyde-reductase
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
limitations:
- The amino acceptors were added to assay mixtures. Intracellular flux, isozyme dominance
  and compartmental metabolite transport remain unresolved.
- The 1982 X2180-series fractions were partially purified. The identity of each historical
  assayed polypeptide at sequence resolution remains unverified. Whole-cell complementation
  and PLP structural evidence retain distinct scopes.
- The PDC, ADH and compartmental findings retain the primary-source and preparation
  limits documented in the predecessor.
- This scientific self-review used the applied record. The regenerated pathway page
  and KGX export were checked, and the required repository checks passed.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T001035Z-tryptophan-ehrlich-yeast-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
