# Scientific successor review of L-proline degradation

- Review: 20261214T043718Z-proline-put2-evidence-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T03:46:40Z
- Finished UTC: 2026-12-14T04:37:18Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Two Put2 Methods paraphrases become exact short quotations and four Figure 1 assertions describe the actual reaction scheme. Kinetic parameters remain in the explanation. All 26 triples, fifteen material coefficients and two handoffs remain.

## Scope And Provenance

Complete maintained microbial pathway and generated projection, with exact-source reuse and the bounded follow-up changes.

Selection: One exact microbial pathway from the285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 5fbc7d2a5d5cd8da11e4b42148b1c54ce7411fd8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PROUT-PWY | data/pathways/l-proline-degradation.yaml | maintained | L-proline degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PROUT-PWY | Actual check exited0 at 2026-12-14T03:34:38.613892+00:00. Scientific support is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PROUT-PWY | Actual check exited0 at 2026-12-14T03:35:21.772709+00:00. Scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-evidence-six/kgx | passed | True | gomodel:YeastPathways_PROUT-PWY | Actual check exited0 at 2026-12-14T03:36:14.740530+00:00. Scientific support is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PROUT-PWY | Actual check exited0 at 2026-12-14T03:36:15.209621+00:00. Scientific support is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PROUT-PWY | Actual check exited0 at 2026-12-14T03:37:28.261447+00:00. Scientific support is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PROUT-PWY | Actual check exited0 at 2026-12-14T03:38:23.226904+00:00. Scientific support is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PROUT-PWY | Actual check exited0 at 2026-12-14T03:38:37.793925+00:00. Scientific support is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PROUT-PWY | Actual check exited0 at 2026-12-14T03:40:21.505948+00:00. Scientific support is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PROUT-PWY | Actual check exited0 at 2026-12-14T03:45:55.336269+00:00. Scientific support is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PROUT-PWY | ========== 8294 passed, 3 skipped, 12 warnings in 3065.41s (0:51:05) =========== |
| git diff --check | passed | True | gomodel:YeastPathways_PROUT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PROUT-PWY.

Both original SGD-UniProt protein mappings remain. Put1 delta18 N-terminal His6 kinetic preparations are distinguished from the C-terminal His6 preparations used for selected spectra and inhibition figures. Put2 full-length N-terminal His6 kinetic assays are distinguished from delta22 structural and tag-cleaved SAXS constructs. Native Sigma1278b MB1000 localization is kept separate from recombinant proteins, S288c reference sequences and PUT-lacZ fusions.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PROUT-PWY.

Three activities and fifteen material roles balance independently. Put1 reduces a quinone class; the inspected kinetic experiment uses CoQ1, without establishing exclusive native Q6 usage. Correct quinone/hydroquinone classes preserve their substituents. Spontaneous ring hydrolysis connects the imine to glutamate semialdehyde; Put2 oxidation includes both product protons. Two new material handoffs connect the three reactions, and the original nonsigned upstream relationship remains.

### Catalysis, genetic function and localization within experimental scope

evidence: supported. Targets: gomodel:YeastPathways_PROUT-PWY.

Complete Put1 and Put2 biochemical papers, their selected figure pixels and complete historical induction/localization studies support distinct claims. Put1 FAD occupancy is partial after supplemented purification and kinetics are normalized to flavin-bound protein. Put2 activity is measured on full-length recombinant enzyme; hexamer-disrupting variants were not assayed for activity. Native Put2 matrix localization has mitochondrial fractionation and detergent-latency evidence with a matrix marker; native protease resistance made that experiment inconclusive, while fusion-protein protection is separate.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_PROUT-PWY.

All twenty-five baseline edges have explicit dispositions. Twenty-four remain after correcting chemical roles and the Put2 location, one unsupported exclusive-cytosol assertion for spontaneous hydration is quarantined, and two handoffs yield twenty-six final edges. Twenty-one native GO-CAM facts remain represented with three explicit omissions. All original protein mappings remain. Native matrix evidence qualifies the discordant reviewed inner-membrane annotation rather than silently erasing its provenance.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PROUT-PWY.

The 2001 paper underlying the reviewed Put2 inner-membrane annotation was read only as an abstract, which does not identify Put2; its full context remains unresolved. Native Put1 matrix localization remains a reviewed-source annotation: the inspected fusion paper establishes mitochondrial targeting, not matrix subcompartment or a precise cleavage site. Native respiratory quinone usage, catalytic necessity of Put2 hexamerization and exclusive subcellular localization of the spontaneous reaction are not established. Historical induction and put3 mutant results do not justify direct allostery or a uniquely resolved transcriptional mechanism.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PROUT-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

### Source representation and unchanged biological scope

evidence: supported. Targets: gomodel:YeastPathways_PROUT-PWY.

Two Put2 Methods paraphrases become exact short quotations and four Figure 1 assertions describe the actual reaction scheme. Kinetic parameters remain in the explanation. All 26 triples, fifteen material coefficients and two handoffs remain.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PROUT-PWY; UniProtKB:P09368; UniProtKB:P07275; RHEA:23784; RHEA:28234; RHEA:30235; PMID:20450881; PMID:24502590; PMID:387737; PMID:387738; PMID:3125423; PMID:3025596; PMID:11502169; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three activities and fifteen material roles balance independently. Put1 reduces a quinone class; the inspected kinetic experiment uses CoQ1, without establishing exclusive native Q6 usage. Correct quinone/hydroquinone classes preserve their substituents. Spontaneous ring hydrolysis connects the imine to glutamate semialdehyde; Put2 oxidation includes both product protons. Two new material handoffs connect the three reactions, and the original nonsigned upstream relationship remains. |
| identity | gomodel:YeastPathways_PROUT-PWY; UniProtKB:P09368; UniProtKB:P07275; RHEA:23784; RHEA:28234; RHEA:30235; PMID:20450881; PMID:24502590; PMID:387737; PMID:387738; PMID:3125423; PMID:3025596; PMID:11502169; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Both original SGD-UniProt protein mappings remain. Put1 delta18 N-terminal His6 kinetic preparations are distinguished from the C-terminal His6 preparations used for selected spectra and inhibition figures. Put2 full-length N-terminal His6 kinetic assays are distinguished from delta22 structural and tag-cleaved SAXS constructs. Native Sigma1278b MB1000 localization is kept separate from recombinant proteins, S288c reference sequences and PUT-lacZ fusions. |
| primary | gomodel:YeastPathways_PROUT-PWY; UniProtKB:P09368; UniProtKB:P07275; RHEA:23784; RHEA:28234; RHEA:30235; PMID:20450881; PMID:24502590; PMID:387737; PMID:387738; PMID:3125423; PMID:3025596; PMID:11502169; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete Put1 and Put2 biochemical papers, their selected figure pixels and complete historical induction/localization studies support distinct claims. Put1 FAD occupancy is partial after supplemented purification and kinetics are normalized to flavin-bound protein. Put2 activity is measured on full-length recombinant enzyme; hexamer-disrupting variants were not assayed for activity. Native Put2 matrix localization has mitochondrial fractionation and detergent-latency evidence with a matrix marker; native protease resistance made that experiment inconclusive, while fusion-protein protection is separate. |
| boundaries | gomodel:YeastPathways_PROUT-PWY; UniProtKB:P09368; UniProtKB:P07275; RHEA:23784; RHEA:28234; RHEA:30235; PMID:20450881; PMID:24502590; PMID:387737; PMID:387738; PMID:3125423; PMID:3025596; PMID:11502169; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The 2001 paper underlying the reviewed Put2 inner-membrane annotation was read only as an abstract, which does not identify Put2; its full context remains unresolved. Native Put1 matrix localization remains a reviewed-source annotation: the inspected fusion paper establishes mitochondrial targeting, not matrix subcompartment or a precise cleavage site. Native respiratory quinone usage, catalytic necessity of Put2 hexamerization and exclusive subcellular localization of the spontaneous reaction are not established. Historical induction and put3 mutant results do not justify direct allostery or a uniquely resolved transcriptional mechanism. |
| projection | data/pathways/l-proline-degradation.yaml; pages/records/gomodel_YeastPathways_PROUT-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 26 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/proline-degradation-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | PMID:24502590; Source-specific fields in research/causal_graphs/2026-12-10/evidence-six-followup-curation.json for gomodel:YeastPathways_PROUT-PWY; exact original/library-object/catalog hashes and candidate reading receipt retained. | supports | Two Put2 Methods paraphrases become exact short quotations and four Figure 1 assertions describe the actual reaction scheme. Kinetic parameters remain in the explanation. All 26 triples, fifteen material coefficients and two handoffs remain. Full-length His6 kinetics are distinct from delta22 structural preparations. Native respiratory quinone use, Put1 matrix assignment and catalytic necessity of Put2 hexamerization remain unresolved. The source diagram does not override the explicitly balanced Rhea ionic equation. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 2001 paper underlying the reviewed Put2 inner-membrane annotation was read only as an abstract, which does not identify Put2; its full context remains unresolved. Native Put1 matrix localization remains a reviewed-source annotation: the inspected fusion paper establishes mitochondrial targeting, not matrix subcompartment or a precise cleavage site. Native respiratory quinone usage, catalytic necessity of Put2 hexamerization and exclusive subcellular localization of the spontaneous reaction are not established. Historical induction and put3 mutant results do not justify direct allostery or a uniquely resolved transcriptional mechanism.
- No complete quantitative physiological flux, obligatory enzyme channeling, universal native assembly or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Full-length His6 kinetics are distinct from delta22 structural preparations. Native respiratory quinone use, Put1 matrix assignment and catalytic necessity of Put2 hexamerization remain unresolved. The source diagram does not override the explicitly balanced Rhea ionic equation.
- Unchanged scientific assessments reuse the exact previously read native/source baseline and immutable prior review. All bounded candidate changes and final rendered differences require explicit reading; no unavailable full Methods or new biological experiment is inferred.
- All285 native files and all frozen technical inputs remained unchanged throughout the full test run.
- Earlier complete source/record/projection readings are reused only through exact baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable primary experiments or imply whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T043718Z-proline-put2-evidence-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-proline degradation
started_at: '2026-12-14T03:46:40Z'
finished_at: '2026-12-14T04:37:18Z'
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
summary: Two Put2 Methods paraphrases become exact short quotations and four Figure
  1 assertions describe the actual reaction scheme. Kinetic parameters remain in the
  explanation. All 26 triples, fifteen material coefficients and two handoffs remain.
source:
  git_revision: 5fbc7d2a5d5cd8da11e4b42148b1c54ce7411fd8
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 002627dbcd699eb32e8fd4b0ac227f503173d48d824ab880a2353af6d95e6d48
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/l-proline-degradation.yaml
    sha256: 84c2e2ca1a4d945472b90ccd1b33fea8ecd28f31cbf009fc708e3d68d45a0995
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/evidence-six-followup-curation.json
    sha256: dd47a8efe271096a503aa138ae0ccd321e393c24a19c083e74e7637ed8a7e9e6
    role: context
  - path: reviews/structured/20261212T101501Z-proline-degradation-yeast-causal-graph/review.yaml
    sha256: 568c8cd7f8675f4312df248c49d1c1914796eb7aa0f267cc8b6ca3934dfd3be9
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PROUT-PWY
  path: data/pathways/l-proline-degradation.yaml
  label: L-proline degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-proline-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and generated projection, with
    exact-source reuse and the bounded follow-up changes.
  selection: One exact microbial pathway from the285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PROUT-PWY
checks:
- check_id: gate-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:34:38.613892+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:35:21.772709+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-evidence-six/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-evidence-six/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:36:14.740530+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:36:15.209621+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:37:28.261447+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:38:23.226904+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:38:37.793925+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:40:21.505948+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:45:55.336269+00:00. Scientific support
    is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 3065.41s (0:51:05) ===========
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PROUT-PWY; UniProtKB:P09368; UniProtKB:P07275;
    RHEA:23784; RHEA:28234; RHEA:30235; PMID:20450881; PMID:24502590; PMID:387737;
    PMID:387738; PMID:3125423; PMID:3025596; PMID:11502169
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three activities and fifteen material roles balance independently. Put1
    reduces a quinone class; the inspected kinetic experiment uses CoQ1, without establishing
    exclusive native Q6 usage. Correct quinone/hydroquinone classes preserve their
    substituents. Spontaneous ring hydrolysis connects the imine to glutamate semialdehyde;
    Put2 oxidation includes both product protons. Two new material handoffs connect
    the three reactions, and the original nonsigned upstream relationship remains.
  accessed_at: '2026-12-12T10:15:01Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PROUT-PWY; UniProtKB:P09368; UniProtKB:P07275;
    RHEA:23784; RHEA:28234; RHEA:30235; PMID:20450881; PMID:24502590; PMID:387737;
    PMID:387738; PMID:3125423; PMID:3025596; PMID:11502169
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Both original SGD-UniProt protein mappings remain. Put1 delta18 N-terminal
    His6 kinetic preparations are distinguished from the C-terminal His6 preparations
    used for selected spectra and inhibition figures. Put2 full-length N-terminal
    His6 kinetic assays are distinguished from delta22 structural and tag-cleaved
    SAXS constructs. Native Sigma1278b MB1000 localization is kept separate from recombinant
    proteins, S288c reference sequences and PUT-lacZ fusions.
  accessed_at: '2026-12-12T10:15:01Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PROUT-PWY; UniProtKB:P09368; UniProtKB:P07275;
    RHEA:23784; RHEA:28234; RHEA:30235; PMID:20450881; PMID:24502590; PMID:387737;
    PMID:387738; PMID:3125423; PMID:3025596; PMID:11502169
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete Put1 and Put2 biochemical papers, their selected figure pixels
    and complete historical induction/localization studies support distinct claims.
    Put1 FAD occupancy is partial after supplemented purification and kinetics are
    normalized to flavin-bound protein. Put2 activity is measured on full-length recombinant
    enzyme; hexamer-disrupting variants were not assayed for activity. Native Put2
    matrix localization has mitochondrial fractionation and detergent-latency evidence
    with a matrix marker; native protease resistance made that experiment inconclusive,
    while fusion-protein protection is separate.
  accessed_at: '2026-12-12T10:15:01Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PROUT-PWY; UniProtKB:P09368; UniProtKB:P07275;
    RHEA:23784; RHEA:28234; RHEA:30235; PMID:20450881; PMID:24502590; PMID:387737;
    PMID:387738; PMID:3125423; PMID:3025596; PMID:11502169
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: 'The 2001 paper underlying the reviewed Put2 inner-membrane annotation
    was read only as an abstract, which does not identify Put2; its full context remains
    unresolved. Native Put1 matrix localization remains a reviewed-source annotation:
    the inspected fusion paper establishes mitochondrial targeting, not matrix subcompartment
    or a precise cleavage site. Native respiratory quinone usage, catalytic necessity
    of Put2 hexamerization and exclusive subcellular localization of the spontaneous
    reaction are not established. Historical induction and put3 mutant results do
    not justify direct allostery or a uniquely resolved transcriptional mechanism.'
  accessed_at: '2026-12-12T10:15:01Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-proline-degradation.yaml; pages/records/gomodel_YeastPathways_PROUT-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T03:36:59Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 26 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/proline-degradation-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T10:15:01Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: followup
  kind: primary_source
  reference: PMID:24502590
  locator: Source-specific fields in research/causal_graphs/2026-12-10/evidence-six-followup-curation.json
    for gomodel:YeastPathways_PROUT-PWY; exact original/library-object/catalog hashes
    and candidate reading receipt retained.
  summary: Two Put2 Methods paraphrases become exact short quotations and four Figure
    1 assertions describe the actual reaction scheme. Kinetic parameters remain in
    the explanation. All 26 triples, fifteen material coefficients and two handoffs
    remain. Full-length His6 kinetics are distinct from delta22 structural preparations.
    Native respiratory quinone use, Put1 matrix assignment and catalytic necessity
    of Put2 hexamerization remain unresolved. The source diagram does not override
    the explicitly balanced Rhea ionic equation.
  support: supports
  accessed_at: '2026-12-14T02:10:53Z'
assessments:
- assessment_id: identity
  area: identity
  topic: Reference and experimental identity
  outcome: supported
  summary: Both original SGD-UniProt protein mappings remain. Put1 delta18 N-terminal
    His6 kinetic preparations are distinguished from the C-terminal His6 preparations
    used for selected spectra and inhibition figures. Put2 full-length N-terminal
    His6 kinetic assays are distinguished from delta22 structural and tag-cleaved
    SAXS constructs. Native Sigma1278b MB1000 localization is kept separate from recombinant
    proteins, S288c reference sequences and PUT-lacZ fusions.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Three activities and fifteen material roles balance independently. Put1
    reduces a quinone class; the inspected kinetic experiment uses CoQ1, without establishing
    exclusive native Q6 usage. Correct quinone/hydroquinone classes preserve their
    substituents. Spontaneous ring hydrolysis connects the imine to glutamate semialdehyde;
    Put2 oxidation includes both product protons. Two new material handoffs connect
    the three reactions, and the original nonsigned upstream relationship remains.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- assessment_id: causality
  area: evidence
  topic: Catalysis, genetic function and localization within experimental scope
  outcome: supported
  summary: Complete Put1 and Put2 biochemical papers, their selected figure pixels
    and complete historical induction/localization studies support distinct claims.
    Put1 FAD occupancy is partial after supplemented purification and kinetics are
    normalized to flavin-bound protein. Put2 activity is measured on full-length recombinant
    enzyme; hexamer-disrupting variants were not assayed for activity. Native Put2
    matrix localization has mitochondrial fractionation and detergent-latency evidence
    with a matrix marker; native protease resistance made that experiment inconclusive,
    while fusion-protein protection is separate.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All twenty-five baseline edges have explicit dispositions. Twenty-four
    remain after correcting chemical roles and the Put2 location, one unsupported
    exclusive-cytosol assertion for spontaneous hydration is quarantined, and two
    handoffs yield twenty-six final edges. Twenty-one native GO-CAM facts remain represented
    with three explicit omissions. All original protein mappings remain. Native matrix
    evidence qualifies the discordant reviewed inner-membrane annotation rather than
    silently erasing its provenance.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Both original SGD-UniProt protein mappings remain. Put1 delta18 N-terminal
      His6 kinetic preparations are distinguished from the C-terminal His6 preparations
      used for selected spectra and inhibition figures. Put2 full-length N-terminal
      His6 kinetic assays are distinguished from delta22 structural and tag-cleaved
      SAXS constructs. Native Sigma1278b MB1000 localization is kept separate from
      recombinant proteins, S288c reference sequences and PUT-lacZ fusions.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three activities and fifteen material roles balance independently. Put1
      reduces a quinone class; the inspected kinetic experiment uses CoQ1, without
      establishing exclusive native Q6 usage. Correct quinone/hydroquinone classes
      preserve their substituents. Spontaneous ring hydrolysis connects the imine
      to glutamate semialdehyde; Put2 oxidation includes both product protons. Two
      new material handoffs connect the three reactions, and the original nonsigned
      upstream relationship remains.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All twenty-five baseline edges have explicit dispositions. Twenty-four
      remain after correcting chemical roles and the Put2 location, one unsupported
      exclusive-cytosol assertion for spontaneous hydration is quarantined, and two
      handoffs yield twenty-six final edges. Twenty-one native GO-CAM facts remain
      represented with three explicit omissions. All original protein mappings remain.
      Native matrix evidence qualifies the discordant reviewed inner-membrane annotation
      rather than silently erasing its provenance.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Primary full texts, inspected figures/scans, abstracts, original database
      assertions and inferred annotations retain their distinct scopes.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: 'The 2001 paper underlying the reviewed Put2 inner-membrane annotation
    was read only as an abstract, which does not identify Put2; its full context remains
    unresolved. Native Put1 matrix localization remains a reviewed-source annotation:
    the inspected fusion paper establishes mitochondrial targeting, not matrix subcompartment
    or a precise cleavage site. Native respiratory quinone usage, catalytic necessity
    of Put2 hexamerization and exclusive subcellular localization of the spontaneous
    reaction are not established. Historical induction and put3 mutant results do
    not justify direct allostery or a uniquely resolved transcriptional mechanism.'
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  evidence_ids:
  - projection
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- assessment_id: evidence-followup
  area: evidence
  topic: Source representation and unchanged biological scope
  outcome: supported
  summary: Two Put2 Methods paraphrases become exact short quotations and four Figure
    1 assertions describe the actual reaction scheme. Kinetic parameters remain in
    the explanation. All 26 triples, fifteen material coefficients and two handoffs
    remain.
  evidence_ids:
  - followup
  dimensions:
  - name: evidence_tier
    value: Primary prose is quoted briefly; table, figure and deposited-structure
      observations remain traceable assertions. Interpretation and unresolved limits
      stay in descriptions.
    definition: Source representation checked separately from biological support.
    evidence_ids:
    - followup
  - name: taxon_condition
    value: Full-length His6 kinetics are distinct from delta22 structural preparations.
      Native respiratory quinone use, Put1 matrix assignment and catalytic necessity
      of Put2 hexamerization remain unresolved. The source diagram does not override
      the explicitly balanced Rhea ionic equation.
    definition: Exact experimental preparation and unresolved scope retained.
    evidence_ids:
    - followup
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- 'The 2001 paper underlying the reviewed Put2 inner-membrane annotation was read
  only as an abstract, which does not identify Put2; its full context remains unresolved.
  Native Put1 matrix localization remains a reviewed-source annotation: the inspected
  fusion paper establishes mitochondrial targeting, not matrix subcompartment or a
  precise cleavage site. Native respiratory quinone usage, catalytic necessity of
  Put2 hexamerization and exclusive subcellular localization of the spontaneous reaction
  are not established. Historical induction and put3 mutant results do not justify
  direct allostery or a uniquely resolved transcriptional mechanism.'
- No complete quantitative physiological flux, obligatory enzyme channeling, universal
  native assembly or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Full-length His6 kinetics are distinct from delta22 structural preparations. Native
  respiratory quinone use, Put1 matrix assignment and catalytic necessity of Put2
  hexamerization remain unresolved. The source diagram does not override the explicitly
  balanced Rhea ionic equation.
- Unchanged scientific assessments reuse the exact previously read native/source baseline
  and immutable prior review. All bounded candidate changes and final rendered differences
  require explicit reading; no unavailable full Methods or new biological experiment
  is inferred.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261212T101501Z-proline-degradation-yeast-causal-graph
  relationship: Successor observation of the updated complete target. The prior observation
    had no findings; its limitations are preserved. Immutable history is preserved.
notes:
- All285 native files and all frozen technical inputs remained unchanged throughout
  the full test run.
- Earlier complete source/record/projection readings are reused only through exact
  baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable
  primary experiments or imply whole-corpus completion.
```
