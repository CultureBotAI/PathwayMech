# Scientific successor review of Adenine and Adenosine Salvage II

- Review: 20261215T214147Z-adenine-and-adenosine-salvage-ii-add-zinc
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

60 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit. The individual E. coli Add zinc assignment is marked as a prediction.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002083 | data/pathways/adenine-and-adenosine-salvage-ii.yaml | maintained | Adenine and Adenosine Salvage II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | PathBank:SMP0002083 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | PathBank:SMP0002083 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | PathBank:SMP0002083 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | PathBank:SMP0002083 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | PathBank:SMP0002083 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002083 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002083 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002083 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | PathBank:SMP0002083 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | PathBank:SMP0002083 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | PathBank:SMP0002083 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: PathBank:SMP0002083.

60 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit. The individual E. coli Add zinc assignment is marked as a prediction.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: PathBank:SMP0002083.

Direct enzyme preparations show adenosine deamination in E. coli. The organism-scoped functional studies and formal chemical assignments define the positive route. One study measured colorimetric interference and the other supplied zinc during recombinant expression. Neither study reports direct zinc-to-protein stoichiometry.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: PathBank:SMP0002083.

The predecessor had no formal findings. The zinc-cofactor assignment is retained as a prediction.

### Native and generated graph agreement

representation: supported. Targets: PathBank:SMP0002083.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/adenine-and-adenosine-salvage-ii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 60 top-level edges, 0 detailed contexts, and 29 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261211T212237Z-adenine-pathbank-ii-causal-graph-clarified/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The predecessor had no formal findings. The zinc-cofactor assignment is retained as a prediction. |
| projection | Final generated record page and KGX export for PathBank:SMP0002083; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Direct enzyme preparations show adenosine deamination in E. coli. |
| add-zinc-source-1 | PMID:25580842; Figure 1, expression and purification of ADA, and Table 2 including the absorbance normalization footnote. | supports | The Add gene came from E. coli 1655 and was expressed in BL21(DE3). Purified enzyme showed 15.5 U/mg. Adding 10 mM ZnCl₂ gave 124.5% of the complete color assay signal for 2 mM adenosine in water. The authors measured medium interference, without determining zinc occupancy or the activity of metal-depleted Add. |
| add-zinc-source-2 | PMID:42352227; Methods, purification of E. coli AdeC and Add; Figure 4B (Add preparation), Figure 5B (TLC) and Figure 6B (HPLC). | supports | A recombinant E. coli Add preparation obtained after zinc sulfate addition to the expression culture converted adenosine and N6-methyladenosine into inosine. TLC and HPLC distinguished these substrates from the dimethyl compound. The experiment did not compare zinc depletion and reconstitution of purified Add. |

## Limits And Additional Notes

- The 1995 Gsk abstract does not report K/Cu/Zn effects, which remain reviewed-source annotations. The 2000 GTP experiment uses guanosine and is not introduced as an inosine-specific edge. DeoD historical preparation equivalence, Add native assembly/zinc occupancy and transporter proton ratio remain unresolved. Only seven selected PurR supplemental pages were read; the 1983 transport study is abstract-only.
- The E. coli Add zinc cofactor and one-ion-per-subunit assignment are predicted by HAMAP MF_00540. Zinc affected a coupled color readout in one study and was supplied to the expression culture in another. These experiments establish adenosine deamination but leave the native metal and its occupancy unresolved.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-adenine-and-adenosine-salvage-ii-add-zinc
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Adenine and Adenosine Salvage II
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
verdict: pass_with_limitations
scientific_review: true
summary: 60 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit. The individual E. coli Add zinc assignment is marked as
  a prediction.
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
  - path: data/pathways/adenine-and-adenosine-salvage-ii.yaml
    sha256: bb1e0a50219eab34d361768b86ad8d26d9a9ba41fe1e1ce591d96d6e6257d802
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261211T212237Z-adenine-pathbank-ii-causal-graph-clarified/review.yaml
    sha256: 8a60f3767faaca44981f22e6b21bc614a56d5ec2e3462a19d7cf572e8195d2e1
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
- target_id: PathBank:SMP0002083
  path: data/pathways/adenine-and-adenosine-salvage-ii.yaml
  label: Adenine and Adenosine Salvage II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenine-and-adenosine-salvage-ii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002083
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
  - PathBank:SMP0002083
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002083
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0002083
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - PathBank:SMP0002083
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002083
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/adenine-and-adenosine-salvage-ii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: bb1e0a50219eab34d361768b86ad8d26d9a9ba41fe1e1ce591d96d6e6257d802
  summary: The current native record has 60 top-level edges, 0 detailed contexts,
    and 29 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261211T212237Z-adenine-pathbank-ii-causal-graph-clarified/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 8a60f3767faaca44981f22e6b21bc614a56d5ec2e3462a19d7cf572e8195d2e1
  summary: The predecessor had no formal findings. The zinc-cofactor assignment is
    retained as a prediction.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for PathBank:SMP0002083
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
  summary: Direct enzyme preparations show adenosine deamination in E. coli.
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
  summary: 60 evidence-scoped edges retain exact source chemistry and qualify catalysis,
    inhibition and assembly by experimental preparation; source-access and physiological
    limits remain explicit. The individual E. coli Add zinc assignment is marked as
    a prediction.
  target_ids:
  - PathBank:SMP0002083
  evidence_ids:
  - native
  - add-zinc-source-1
  - add-zinc-source-2
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Direct enzyme preparations show adenosine deamination in E. coli. The organism-scoped
    functional studies and formal chemical assignments define the positive route.
    One study measured colorimetric interference and the other supplied zinc during
    recombinant expression. Neither study reports direct zinc-to-protein stoichiometry.
  target_ids:
  - PathBank:SMP0002083
  evidence_ids:
  - native
  - add-zinc-source-1
  - add-zinc-source-2
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The predecessor had no formal findings. The zinc-cofactor assignment is
    retained as a prediction.
  target_ids:
  - PathBank:SMP0002083
  evidence_ids:
  - native
  - add-zinc-source-1
  - add-zinc-source-2
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - PathBank:SMP0002083
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- The 1995 Gsk abstract does not report K/Cu/Zn effects, which remain reviewed-source
  annotations. The 2000 GTP experiment uses guanosine and is not introduced as an
  inosine-specific edge. DeoD historical preparation equivalence, Add native assembly/zinc
  occupancy and transporter proton ratio remain unresolved. Only seven selected PurR
  supplemental pages were read; the 1983 transport study is abstract-only.
- The E. coli Add zinc cofactor and one-ion-per-subunit assignment are predicted by
  HAMAP MF_00540. Zinc affected a coupled color readout in one study and was supplied
  to the expression culture in another. These experiments establish adenosine deamination
  but leave the native metal and its occupancy unresolved.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261211T212237Z-adenine-pathbank-ii-causal-graph-clarified
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
