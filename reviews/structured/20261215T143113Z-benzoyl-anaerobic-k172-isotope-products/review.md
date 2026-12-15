# Scientific successor review of benzoyl-CoA degradation II (anaerobic)

- Review: 20261215T143113Z-benzoyl-anaerobic-k172-isotope-products
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The record now includes the K172 carbon-tracer and NMR result at 3-hydroxypimelyl-CoA and qualifies its proposed onward conversion to glutaryl-CoA.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:CENTBENZCOA-PWY | data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml | maintained | benzoyl-CoA degradation II (anaerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:CENTBENZCOA-PWY | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | MetaCyc:CENTBENZCOA-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:CENTBENZCOA-PWY.

The record now includes the K172 carbon-tracer and NMR result at 3-hydroxypimelyl-CoA and qualifies its proposed onward conversion to glutaryl-CoA.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:CENTBENZCOA-PWY.

The record places the K172 isotope evidence on 3-hydroxypimelyl-CoA accumulation and preserves the authors’ stated boundary at its onward oxidation and thiolysis. Benzoate-grown K172 extracts yielded 3-hydroxypimelyl-CoA labeled at C2–C7. Compound 7 appeared after one minute in the radiotracer series. The authors explicitly left its absolute configuration unresolved. The authors identify the route from measured compound 7 to glutaryl-CoA (12) as hypothetical. Their comparator glutaryl-CoA dehydrogenase study starts downstream of both targeted reactions.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: MetaCyc:CENTBENZCOA-PWY.

K172 extracts form the noncyclic 3-hydroxypimelyl-CoA tracer product. Table 1 establishes carbon connectivity. The configuration of C3 remained unresolved. The authors labeled the onward route to glutaryl-CoA hypothetical. The identity and direct activity of a K172 lower dehydrogenase and thiolase remain open.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:CENTBENZCOA-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### lower-catalyst-gap: K172 tracer evidence reaches 3-hydroxypimelyl-CoA while its lower oxidation and thiolysis lack assigned catalysts

major / open / confirmed; issue key: centbenzcoa-20261212-lower-catalysts.

K172 extracts form the noncyclic 3-hydroxypimelyl-CoA tracer product. Table 1 establishes carbon connectivity. The configuration of C3 remained unresolved. The authors labeled the onward route to glutaryl-CoA hypothetical. The identity and direct activity of a K172 lower dehydrogenase and thiolase remain open.

## Recommended Actions And Acceptance Checks

### resolve-lower-catalysts

Retain the open action for native enzyme-specific oxidation of defined 3-hydroxypimelyl-CoA and thiolysis of 3-oxopimeloyl-CoA. The tracer product gives an experimentally supported boundary for the historical extract.

- Verify enzyme identity, taxon or strain, construct, reaction substrates/products and direct biochemical or genetic evidence.
- Preserve prediction versus measurement and cross-species distinctions; save supported changes through native history with a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 87 top-level edges, 0 detailed contexts, and 93 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261213T053831Z-benzoyl-coa-anaerobic-ii-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | K172 extracts form the noncyclic 3-hydroxypimelyl-CoA tracer product. Table 1 establishes carbon connectivity. The configuration of C3 remained unresolved. The authors labeled the onward route to glutaryl-CoA hypothetical. The identity and direct activity of a K172 lower dehydrogenase and thiolase remain open. |
| projection | Final generated record page and KGX export for MetaCyc:CENTBENZCOA-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The record places the K172 isotope evidence on 3-hydroxypimelyl-CoA accumulation and preserves the authors’ stated boundary at its onward oxidation and thiolysis. |
| k172-nmr-timecourse | PMID:8436125; Koch et al., Eur. J. Biochem. 211, pp. 649–650, K172 identity and extract; pp. 654–655, Table 1 and compound 7 configuration; pp. 656–657 and p. 659, Fig. 7A filled circles. | supports | Benzoate-grown K172 extracts yielded 3-hydroxypimelyl-CoA labeled at C2–C7. Compound 7 appeared after one minute in the radiotracer series. The authors explicitly left its absolute configuration unresolved. |
| k172-onward-hypothesis | PMID:8436125; Koch et al., p. 660, Fig. 8, compounds 7 and 12 and caption; p. 659 discussion adjacent to Fig. 7. | supports | The authors identify the route from measured compound 7 to glutaryl-CoA (12) as hypothetical. Their comparator glutaryl-CoA dehydrogenase study starts downstream of both targeted reactions. |

## Limits And Additional Notes

- The review used the applied record. The regenerated pathway page and KGX export were checked, and the required repository checks passed.
- Historical K172 refers to the subject of the benzoate-extract experiment. The separated other-organism assays do not contribute a K172 enzyme identity.
- Oah net catalysis and possible individual co-purifying activities retain their predecessor qualifications. Evidence from strain LP-1 was excluded.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-benzoyl-anaerobic-k172-isotope-products
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of benzoyl-CoA degradation II (anaerobic)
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
summary: The record now includes the K172 carbon-tracer and NMR result at 3-hydroxypimelyl-CoA
  and qualifies its proposed onward conversion to glutaryl-CoA.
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
  - path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    sha256: 49b5c38f60bb6850bd7937957971bce2c4b02c94d2e8f12cbf8b4936e69ac397
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261213T053831Z-benzoyl-coa-anaerobic-ii-causal-graph/review.yaml
    sha256: 3a34c9197ead96b6964253b2a7f23916a8030c2e7ca33fa1abf995058db0360d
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
- target_id: MetaCyc:CENTBENZCOA-PWY
  path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
  label: benzoyl-CoA degradation II (anaerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:CENTBENZCOA-PWY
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
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 49b5c38f60bb6850bd7937957971bce2c4b02c94d2e8f12cbf8b4936e69ac397
  summary: The current native record has 87 top-level edges, 0 detailed contexts,
    and 93 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261213T053831Z-benzoyl-coa-anaerobic-ii-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: 3a34c9197ead96b6964253b2a7f23916a8030c2e7ca33fa1abf995058db0360d
  summary: K172 extracts form the noncyclic 3-hydroxypimelyl-CoA tracer product. Table
    1 establishes carbon connectivity. The configuration of C3 remained unresolved.
    The authors labeled the onward route to glutaryl-CoA hypothetical. The identity
    and direct activity of a K172 lower dehydrogenase and thiolase remain open.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:CENTBENZCOA-PWY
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
  summary: The record places the K172 isotope evidence on 3-hydroxypimelyl-CoA accumulation
    and preserves the authors’ stated boundary at its onward oxidation and thiolysis.
- evidence_id: k172-nmr-timecourse
  kind: primary_source
  reference: PMID:8436125
  locator: Koch et al., Eur. J. Biochem. 211, pp. 649–650, K172 identity and extract;
    pp. 654–655, Table 1 and compound 7 configuration; pp. 656–657 and p. 659, Fig.
    7A filled circles.
  summary: Benzoate-grown K172 extracts yielded 3-hydroxypimelyl-CoA labeled at C2–C7.
    Compound 7 appeared after one minute in the radiotracer series. The authors explicitly
    left its absolute configuration unresolved.
  snapshot_sha256: 48d1f493d99714c1e3f74a34131ac7d68742fba8c727df2764a1ea9640e579b7
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: k172-onward-hypothesis
  kind: primary_source
  reference: PMID:8436125
  locator: Koch et al., p. 660, Fig. 8, compounds 7 and 12 and caption; p. 659 discussion
    adjacent to Fig. 7.
  summary: The authors identify the route from measured compound 7 to glutaryl-CoA
    (12) as hypothetical. Their comparator glutaryl-CoA dehydrogenase study starts
    downstream of both targeted reactions.
  snapshot_sha256: 48d1f493d99714c1e3f74a34131ac7d68742fba8c727df2764a1ea9640e579b7
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The record now includes the K172 carbon-tracer and NMR result at 3-hydroxypimelyl-CoA
    and qualifies its proposed onward conversion to glutaryl-CoA.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - native
  - k172-nmr-timecourse
  - k172-onward-hypothesis
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The record places the K172 isotope evidence on 3-hydroxypimelyl-CoA accumulation
    and preserves the authors’ stated boundary at its onward oxidation and thiolysis.
    Benzoate-grown K172 extracts yielded 3-hydroxypimelyl-CoA labeled at C2–C7. Compound
    7 appeared after one minute in the radiotracer series. The authors explicitly
    left its absolute configuration unresolved. The authors identify the route from
    measured compound 7 to glutaryl-CoA (12) as hypothetical. Their comparator glutaryl-CoA
    dehydrogenase study starts downstream of both targeted reactions.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - native
  - k172-nmr-timecourse
  - k172-onward-hypothesis
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: K172 extracts form the noncyclic 3-hydroxypimelyl-CoA tracer product. Table
    1 establishes carbon connectivity. The configuration of C3 remained unresolved.
    The authors labeled the onward route to glutaryl-CoA hypothetical. The identity
    and direct activity of a K172 lower dehydrogenase and thiolase remain open.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - native
  - k172-nmr-timecourse
  - k172-onward-hypothesis
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - projection
findings:
- finding_id: lower-catalyst-gap
  issue_key: centbenzcoa-20261212-lower-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: K172 tracer evidence reaches 3-hydroxypimelyl-CoA while its lower oxidation
    and thiolysis lack assigned catalysts
  description: K172 extracts form the noncyclic 3-hydroxypimelyl-CoA tracer product.
    Table 1 establishes carbon connectivity. The configuration of C3 remained unresolved.
    The authors labeled the onward route to glutaryl-CoA hypothetical. The identity
    and direct activity of a K172 lower dehydrogenase and thiolase remain open.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  field_paths:
  - reactions
  - mechanistic_edges
  evidence_ids:
  - native
  - predecessor
  - k172-nmr-timecourse
  - k172-onward-hypothesis
  normalization_reason: Retain the open action for native enzyme-specific oxidation
    of defined 3-hydroxypimelyl-CoA and thiolysis of 3-oxopimeloyl-CoA. The tracer
    product gives an experimentally supported boundary for the historical extract.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T053831Z-benzoyl-coa-anaerobic-ii-causal-graph
    finding_id: lower-catalyst-gap
actions:
- action_id: resolve-lower-catalysts
  description: Retain the open action for native enzyme-specific oxidation of defined
    3-hydroxypimelyl-CoA and thiolysis of 3-oxopimeloyl-CoA. The tracer product gives
    an experimentally supported boundary for the historical extract.
  finding_ids:
  - lower-catalyst-gap
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme identity, taxon or strain, construct, reaction substrates/products
    and direct biochemical or genetic evidence.
  - Preserve prediction versus measurement and cross-species distinctions; save supported
    changes through native history with a successor scientific review.
limitations:
- The review used the applied record. The regenerated pathway page and KGX export
  were checked, and the required repository checks passed.
- Historical K172 refers to the subject of the benzoate-extract experiment. The separated
  other-organism assays do not contribute a K172 enzyme identity.
- Oah net catalysis and possible individual co-purifying activities retain their predecessor
  qualifications. Evidence from strain LP-1 was excluded.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261213T053831Z-benzoyl-coa-anaerobic-ii-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
