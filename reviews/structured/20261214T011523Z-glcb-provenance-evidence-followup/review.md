# Scientific self-review of bounded GlcB assertions in the glyoxylate cycle

- Review: 20261214T011523Z-glcb-provenance-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T00:30:54Z
- Finished UTC: 2026-12-14T01:15:23Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 50-edge graph retains six balanced reaction components,26 material roles and six chemical handoffs. Two optional GlcB assertions with unresolved original provenance are withheld; the Mg assertion is narrowed to its exact source row. Icl1, split ICL2, lysates and recombinant GlcB preparations retain separate scope.

## Scope And Provenance

Complete maintained microbial pathway and generated projection, with exact-source reuse and the bounded follow-up changes.

Selection: One exact microbial pathway from the285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base be723828a3713ce92dc732cd31bbccdcb9ef005b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:GLYOXYLATE-BYPASS | data/pathways/glyoxylate-cycle.yaml | maintained | glyoxylate cycle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:GLYOXYLATE-BYPASS | Actual check exited0 at 2026-12-14T00:15:06.514198+00:00. Scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:GLYOXYLATE-BYPASS | Actual check exited0 at 2026-12-14T00:16:10.414704+00:00. Scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-bna5-glcb/kgx | passed | True | MetaCyc:GLYOXYLATE-BYPASS | Actual check exited0 at 2026-12-14T00:17:07.163188+00:00. Scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:GLYOXYLATE-BYPASS | Actual check exited0 at 2026-12-14T00:17:07.604411+00:00. Scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:GLYOXYLATE-BYPASS | Actual check exited0 at 2026-12-14T00:18:31.103425+00:00. Scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:GLYOXYLATE-BYPASS | Actual check exited0 at 2026-12-14T00:19:36.791086+00:00. Scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:GLYOXYLATE-BYPASS | Actual check exited0 at 2026-12-14T00:19:50.672911+00:00. Scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:GLYOXYLATE-BYPASS | Actual check exited0 at 2026-12-14T00:21:50.530716+00:00. Scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:GLYOXYLATE-BYPASS | Actual check exited0 at 2026-12-14T00:28:24.166733+00:00. Scientific support is assessed separately. |
| just test | passed | True | MetaCyc:GLYOXYLATE-BYPASS | ========== 8294 passed, 3 skipped, 12 warnings in 2810.00s (0:46:49) =========== |
| git diff --check | passed | True | MetaCyc:GLYOXYLATE-BYPASS | No whitespace errors. |

## Scientific And Domain Assessments

### Native organisms and experimental preparations

identity: supported. Targets: MetaCyc:GLYOXYLATE-BYPASS.

Mycobacterial reference proteins, native source assemblies, CSU93 intact AceA and H37Rv split ICL2 remain distinct. GlcB shortened tag-cleaved crystal and WT/C619A activity preparations are not conflated.

### Retained material cycle

graph: supported. Targets: MetaCyc:GLYOXYLATE-BYPASS.

All six chemical equations,26 material roles and six exact intermediate handoffs remain; no catalyst or reaction essential to the represented cycle is removed. The two withheld edges were optional regulation/cofactor assertions.

### Scope of disputed optional assertions

evidence: supported. Targets: MetaCyc:GLYOXYLATE-BYPASS.

The maintained graph no longer asserts malate inhibition or Mn substitution without verified original measurements. Both source annotations and their uncertainty remain traceable. The Mg row is separately supported and does not imply the disputed Mn effect.

### Entire retained graph

completeness: supported. Targets: MetaCyc:GLYOXYLATE-BYPASS.

The complete prior 52-edge record and semantic projection plus every candidate/final change establish coverage of all 50 retained edges. Thirty-seven references and all three mappings are preserved. No missing core pathway chemistry is concealed by withholding optional effects.

### Unresolved primary observations

evidence: unknown. Targets: MetaCyc:GLYOXYLATE-BYPASS.

Smith2003 full text, the exact malate/Mn measurements, positive ICL2 full Methods,2023 supplementary conditions and some earlier metal/localization experiments remain unavailable or not directly re-reviewed. No absence of the disputed biological effects is inferred.

### Native and generated agreement

representation: supported. Targets: MetaCyc:GLYOXYLATE-BYPASS.

The complete generated projection and every target KGX edge preserve the native assertions and their scope, including numeric coefficients where explicitly declared.

## Findings

### primary-provenance-gap: Unverified optional GlcB assertions are withheld from the maintained graph

major / resolved / confirmed; issue key: glyoxylate-20261211-glcb-inhibition-manganese-provenance.

The two causal assertions identified by the earlier finding are absent from the current graph. Their exact prior objects and source claims remain preserved, while the Mg assertion is separated from the unverified Mn note. Original primary provenance remains a research gap.

Disposition: Resolved at the representation level by removing the two optional unsupported assertions and their sole unused Mn participant, retaining all core pathway chemistry and the prior evidence trail. Neither malate inhibition nor Mn substitution is established or rejected biologically; reinstatement requires exact primary evidence.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:GLYOXYLATE-BYPASS and11 native frames; Rhea142; ChEBI255; UniProtKB:P9WKK7/P9WK17/P9WK13/O07717/O07718; 47 selected original files and matching library objects; prior complete graph/source reading and current candidate delta. | supports | Six equations,26 material roles, six handoffs, six memberships and three mappings remain unchanged. H37Rv split Rv1915/Rv1916 is distinct from CSU93 intact AceA. The full cycle is formal chemistry, not measured cellular flux. |
| prior-primary | PMID:10572116; PMID:16027371; PMID:16877713; PMID:23261599; PMID:37211532; Previously inspected original PDFs/figures and attributed scientific-body transcriptions; exact reading scopes retained in the prior review. | supports | CSU93 heterologous Icl/intact AceA, H37Rv lysate assays, shortened tag-cleaved GlcB Mg coordination and WT/C619A GlcB activity remain separately scoped. Malate dehydrogenase was assayed opposite the formal cycle direction. Negative 2023  Rv1916 assays do not settle conflicting positive 2019/2022 abstract reports. |
| provenance | UniProtKB:P9WK17; https://brenda-enzymes.de/literature.php?r=638507; PMID:12393860; Exact P9WK17 activity-regulation/cofactor rows and retained BRENDA source-provenance extraction; source hashes in the 47-object reuse receipt. | supports | UniProt annotates malate inhibition and Mn substitution, while the inspected cited 2012/2006 sources do not verify the exact observations. BRENDA points to Smith2003, whose full body remains unavailable. The source lead does not establish the original experiment, and Mg-bound structures do not establish Mn substitution. |
| curation | mechanistic_edges[edge-045/edge-047/edge-048]; bna5-glcb-trx-followup-curation.json; Complete delta, three changed rendered lines, original withheld edge objects and removed sole Mn participant; exact baseline reconstruction and final projection receipt. | supports | Edges 045 and 048 are withheld, leaving 50 edges. Their full prior assertions remain in the ledger and historical review; native prose states both unresolved annotations without asserting their effects. Edge 047 now cites only the exact CHEBI:18420 row and retains the inspected Mg-binding observation and shortened construct qualifier. |
| projection | MetaCyc:GLYOXYLATE-BYPASS native YAML and generated page/KGX exports; Final semantic projection and complete KGX comparison, including the corrected explicit coefficient column. | supports | Final endpoints, predicates, coefficients, descriptions, evidence, reference metadata and construct qualifiers equal native values. Unspecified coefficients remain blank; no values are invented. Final residual history/template changes are read before saving this review. |

## Limits And Additional Notes

- Same-agent scientific self-review; no independent or human approval.
- A terminal finding disposition concerns the corrected record assertion, not proof of a previously unavailable biological effect. Remaining experimental questions are stated separately.
- Only the declared source, text, figure and supplement reading scopes are claimed. Exact source-file reuse does not broaden the earlier inspection.
- Original local library objects are hash-verified. Historical publication receipts are retained; pending Drive publication is not reported as successful sharing.
- This assessment covers one maintained record. Other corpus records require their own completed assessment.
- Smith2003 was not recovered; the exact malate-inhibition and Mn-substitution observations remain unverified.
- Positive 2019/2022 split-ICL2 full Methods and2023 supplementary conditions remain unavailable. Negative assays do not prove universal inactivity.
- Some Icl1 metal and localization/cofactor claims retain source-annotation support rather than newly inspected primary experiments. No whole-cell or animal optimization claims are made.
- All285 native files and the three changed technical inputs remained unchanged throughout the full test run.
- Earlier complete source/record/projection readings are reused only through exact baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable primary experiments or imply whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T011523Z-glcb-provenance-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bounded GlcB assertions in the glyoxylate cycle
started_at: '2026-12-14T00:30:54Z'
finished_at: '2026-12-14T01:15:23Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same agent curated and reassessed the complete target; no independent
    or human approval.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The 50-edge graph retains six balanced reaction components,26 material roles
  and six chemical handoffs. Two optional GlcB assertions with unresolved original
  provenance are withheld; the Mg assertion is narrowed to its exact source row. Icl1,
  split ICL2, lysates and recombinant GlcB preparations retain separate scope.
source:
  git_revision: be723828a3713ce92dc732cd31bbccdcb9ef005b
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 0d358ac1e5569ccbcdb8276c1c58f8e1742558aafc8611d83696186c7c20c250
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/glyoxylate-cycle.yaml
    sha256: 718ed6d165226c3bace46c7ac3df35ea1ffcbc709b73f33b4b4c29d035052671
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/bna5-glcb-trx-followup-curation.json
    sha256: 1d99343588b9c25faabe462cc34258beb2c3f64aef1405441c696acf0a2105b8
    role: context
  - path: research/causal_graphs/2026-12-10/bna5-glcb-trx-followup-serialization.json
    sha256: 61be0f694e86f835834ea2609928b6eeac0696d49f6f993a49789c408194dd6e
    role: context
  - path: research/causal_graphs/2026-12-10/glyoxylate-mycobacteria-sources.json
    sha256: a0e418abe4fca53c72058c9d78b04ea192f6605fa4236785b5497b28e15fd188
    role: context
  - path: research/causal_graphs/2026-12-10/kgx-coefficient-export-check.json
    sha256: 9580f9d24fb8d325ca2a7a0818c1434adb2927c6481a14787f68e45cbab93cd8
    role: context
  - path: reviews/structured/20261211T120008Z-glyoxylate-mycobacteria-causal-graph/review.yaml
    sha256: 5923c8018526816a1d1fe786269aa6204f25d51e0255de1314e44b8789ae6ff2
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
  - path: tests/test_kgx_export.py
    sha256: 0e6d9623fc85adb6e34aa4160214dd9d09d7b130e00a5878e8dc5aab7a4d719f
    role: context
targets:
- target_id: MetaCyc:GLYOXYLATE-BYPASS
  path: data/pathways/glyoxylate-cycle.yaml
  label: glyoxylate cycle
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glyoxylate-cycle.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and generated projection, with
    exact-source reuse and the bounded follow-up changes.
  selection: One exact microbial pathway from the285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
checks:
- check_id: gate-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:15:06.514198+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:16:10.414704+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-bna5-glcb/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-bna5-glcb/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:17:07.163188+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:17:07.604411+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:18:31.103425+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:19:36.791086+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:19:50.672911+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:21:50.530716+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:28:24.166733+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 2810.00s (0:46:49) ===========
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:GLYOXYLATE-BYPASS and11 native frames; Rhea142; ChEBI255; UniProtKB:P9WKK7/P9WK17/P9WK13/O07717/O07718
  locator: 47 selected original files and matching library objects; prior complete
    graph/source reading and current candidate delta.
  summary: Six equations,26 material roles, six handoffs, six memberships and three
    mappings remain unchanged. H37Rv split Rv1915/Rv1916 is distinct from CSU93 intact
    AceA. The full cycle is formal chemistry, not measured cellular flux.
  support: supports
  accessed_at: '2026-12-13T21:38:53Z'
- evidence_id: prior-primary
  kind: primary_source
  reference: PMID:10572116; PMID:16027371; PMID:16877713; PMID:23261599; PMID:37211532
  locator: Previously inspected original PDFs/figures and attributed scientific-body
    transcriptions; exact reading scopes retained in the prior review.
  summary: CSU93 heterologous Icl/intact AceA, H37Rv lysate assays, shortened tag-cleaved
    GlcB Mg coordination and WT/C619A GlcB activity remain separately scoped. Malate
    dehydrogenase was assayed opposite the formal cycle direction. Negative 2023  Rv1916
    assays do not settle conflicting positive 2019/2022 abstract reports.
  support: supports
  accessed_at: '2026-12-13T21:38:53Z'
- evidence_id: provenance
  kind: database
  reference: UniProtKB:P9WK17; https://brenda-enzymes.de/literature.php?r=638507;
    PMID:12393860
  locator: Exact P9WK17 activity-regulation/cofactor rows and retained BRENDA source-provenance
    extraction; source hashes in the 47-object reuse receipt.
  summary: UniProt annotates malate inhibition and Mn substitution, while the inspected
    cited 2012/2006 sources do not verify the exact observations. BRENDA points to
    Smith2003, whose full body remains unavailable. The source lead does not establish
    the original experiment, and Mg-bound structures do not establish Mn substitution.
  support: supports
  accessed_at: '2026-12-13T21:38:53Z'
- evidence_id: curation
  kind: record_content
  reference: mechanistic_edges[edge-045/edge-047/edge-048]; bna5-glcb-trx-followup-curation.json
  locator: Complete delta, three changed rendered lines, original withheld edge objects
    and removed sole Mn participant; exact baseline reconstruction and final projection
    receipt.
  summary: Edges 045 and 048 are withheld, leaving 50 edges. Their full prior assertions
    remain in the ledger and historical review; native prose states both unresolved
    annotations without asserting their effects. Edge 047 now cites only the exact
    CHEBI:18420 row and retains the inspected Mg-binding observation and shortened
    construct qualifier.
  support: supports
  accessed_at: '2026-12-13T21:38:53Z'
- evidence_id: projection
  kind: record_content
  reference: MetaCyc:GLYOXYLATE-BYPASS native YAML and generated page/KGX exports
  locator: Final semantic projection and complete KGX comparison, including the corrected
    explicit coefficient column.
  summary: Final endpoints, predicates, coefficients, descriptions, evidence, reference
    metadata and construct qualifiers equal native values. Unspecified coefficients
    remain blank; no values are invented. Final residual history/template changes
    are read before saving this review.
  support: supports
  accessed_at: '2026-12-14T00:19:46Z'
assessments:
- assessment_id: identity
  area: identity
  topic: Native organisms and experimental preparations
  outcome: supported
  summary: Mycobacterial reference proteins, native source assemblies, CSU93 intact
    AceA and H37Rv split ICL2 remain distinct. GlcB shortened tag-cleaved crystal
    and WT/C619A activity preparations are not conflated.
  evidence_ids:
  - native
  - prior-primary
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- assessment_id: chemistry
  area: graph
  topic: Retained material cycle
  outcome: supported
  summary: All six chemical equations,26 material roles and six exact intermediate
    handoffs remain; no catalyst or reaction essential to the represented cycle is
    removed. The two withheld edges were optional regulation/cofactor assertions.
  evidence_ids:
  - native
  - curation
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- assessment_id: provenance-resolution
  area: evidence
  topic: Scope of disputed optional assertions
  outcome: supported
  summary: The maintained graph no longer asserts malate inhibition or Mn substitution
    without verified original measurements. Both source annotations and their uncertainty
    remain traceable. The Mg row is separately supported and does not imply the disputed
    Mn effect.
  evidence_ids:
  - provenance
  - curation
  - prior-primary
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- assessment_id: coverage
  area: completeness
  topic: Entire retained graph
  outcome: supported
  summary: The complete prior 52-edge record and semantic projection plus every candidate/final
    change establish coverage of all 50 retained edges. Thirty-seven references and
    all three mappings are preserved. No missing core pathway chemistry is concealed
    by withholding optional effects.
  evidence_ids:
  - native
  - curation
  - prior-primary
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- assessment_id: boundaries
  area: evidence
  topic: Unresolved primary observations
  outcome: unknown
  summary: Smith2003 full text, the exact malate/Mn measurements, positive ICL2 full
    Methods,2023 supplementary conditions and some earlier metal/localization experiments
    remain unavailable or not directly re-reviewed. No absence of the disputed biological
    effects is inferred.
  evidence_ids:
  - provenance
  - prior-primary
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The complete generated projection and every target KGX edge preserve the
    native assertions and their scope, including numeric coefficients where explicitly
    declared.
  evidence_ids:
  - projection
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
findings:
- finding_id: primary-provenance-gap
  issue_key: glyoxylate-20261211-glcb-inhibition-manganese-provenance
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Unverified optional GlcB assertions are withheld from the maintained graph
  description: The two causal assertions identified by the earlier finding are absent
    from the current graph. Their exact prior objects and source claims remain preserved,
    while the Mg assertion is separated from the unverified Mn note. Original primary
    provenance remains a research gap.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
  field_paths:
  - mechanistic_edges[id=edge-045]
  - mechanistic_edges[id=edge-048]
  evidence_ids:
  - provenance
  - curation
  - prior-primary
  normalization_reason: The unresolved observations directly support two retained
    causal edges and prevent the requested fully supported whole-graph assessment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glyoxylate-cycle.yaml
    role: maintained pathway record
  disposition_reason: Resolved at the representation level by removing the two optional
    unsupported assertions and their sole unused Mn participant, retaining all core
    pathway chemistry and the prior evidence trail. Neither malate inhibition nor
    Mn substitution is established or rejected biologically; reinstatement requires
    exact primary evidence.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261211T120008Z-glyoxylate-mycobacteria-causal-graph
    finding_id: primary-provenance-gap
actions: []
limitations:
- Same-agent scientific self-review; no independent or human approval.
- A terminal finding disposition concerns the corrected record assertion, not proof
  of a previously unavailable biological effect. Remaining experimental questions
  are stated separately.
- Only the declared source, text, figure and supplement reading scopes are claimed.
  Exact source-file reuse does not broaden the earlier inspection.
- Original local library objects are hash-verified. Historical publication receipts
  are retained; pending Drive publication is not reported as successful sharing.
- This assessment covers one maintained record. Other corpus records require their
  own completed assessment.
- Smith2003 was not recovered; the exact malate-inhibition and Mn-substitution observations
  remain unverified.
- Positive 2019/2022 split-ICL2 full Methods and2023 supplementary conditions remain
  unavailable. Negative assays do not prove universal inactivity.
- Some Icl1 metal and localization/cofactor claims retain source-annotation support
  rather than newly inspected primary experiments. No whole-cell or animal optimization
  claims are made.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261211T120008Z-glyoxylate-mycobacteria-causal-graph
  relationship: Successor observation of the updated complete target. Every prior
    finding is explicitly continued or disposed with stable issue key and exact predecessor
    identity; immutable history is preserved.
notes:
- All285 native files and the three changed technical inputs remained unchanged throughout
  the full test run.
- Earlier complete source/record/projection readings are reused only through exact
  baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable
  primary experiments or imply whole-corpus completion.
```
