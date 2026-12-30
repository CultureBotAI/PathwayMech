# Scientific self-review of Saccharomyces cerevisiae proline degradation

- Review: 20261212T101501Z-proline-degradation-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:54Z
- Finished UTC: 2026-12-12T10:15:01Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

26 evidence-scoped edges connect proline oxidation, spontaneous hydrolysis and glutamate-semialdehyde oxidation, with exact recombinant constructs and native Put2 matrix evidence.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PROUT-PWY | data/pathways/l-proline-degradation.yaml | maintained | L-proline degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PROUT-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PROUT-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | gomodel:YeastPathways_PROUT-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | gomodel:YeastPathways_PROUT-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | gomodel:YeastPathways_PROUT-PWY | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | gomodel:YeastPathways_PROUT-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_PROUT-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PROUT-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PROUT-PWY | All five original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch65/kgx | passed | True | gomodel:YeastPathways_PROUT-PWY | All 26 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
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

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 2001 paper underlying the reviewed Put2 inner-membrane annotation was read only as an abstract, which does not identify Put2; its full context remains unresolved. Native Put1 matrix localization remains a reviewed-source annotation: the inspected fusion paper establishes mitochondrial targeting, not matrix subcompartment or a precise cleavage site. Native respiratory quinone usage, catalytic necessity of Put2 hexamerization and exclusive subcellular localization of the spontaneous reaction are not established. Historical induction and put3 mutant results do not justify direct allostery or a uniquely resolved transcriptional mechanism.
- No complete quantitative physiological flux, obligatory enzyme channeling, universal native assembly or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 55 edges include 30 material roles and five material handoffs. Six modeled activities balance independently, including unchanged carrier backbones and quinone substituents. All five original protein mappings remain. Every one of the 51 baseline edges has an explicit disposition; one spontaneous-reaction cytosol assertion is quarantined. Genetic and whole-cell glycine evidence is distinct from purified proline-enzyme measurements, reporter induction, structural constructs and source-only cofactor/location annotations.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T101501Z-proline-degradation-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae proline degradation
started_at: '2026-12-12T09:27:54Z'
finished_at: '2026-12-12T10:15:01Z'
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
summary: 26 evidence-scoped edges connect proline oxidation, spontaneous hydrolysis
  and glutamate-semialdehyde oxidation, with exact recombinant constructs and native
  Put2 matrix evidence.
source:
  git_revision: 360e3121917390698bf60c4e4e1f37e21735f9e1
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5c00b62b9c4690b73a3f4b678059fc6105e6735352a52ec39c830ecf843f8050
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: efb8f62fcb2576567c8aa38e05d65dab6e0617016e80d2993c00b4bcf6a3f2b2
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d24f3d52475ce70b2d1edcbc60e65b520cf4ff77c7bf0ed064cdaf1a61197359
    role: context
  - path: data/pathways/l-proline-degradation.yaml
    sha256: ae3c16cb20c997559603d44f889778714faa3a70fa2ef099e7fec42c5dcb9bdf
    role: target
  - path: research/causal_graphs/2026-12-10/proline-degradation-yeast-sources.json
    sha256: 732e06834143ee8d1b460cf5941f9ffd8d6ccf1c29b141406d9320fb9383efff
    role: context
  - path: research/causal_graphs/2026-12-10/sixty-fifth-batch-authority-additions.json
    sha256: 81f9412f8d65d4ad213be4c13d85476ac5e821ad59abb2cb70dd5a12bb993ad2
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
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PROUT-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate passed; scientific claims assessed separately. Executed
    at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1
    because only two corpus test files changed. Original gate inputs and logs are
    retained.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All five original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch65/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch65/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 26 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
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
  accessed_at: '2026-12-12T10:15:01Z'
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
  target_ids:
  - gomodel:YeastPathways_PROUT-PWY
  evidence_ids:
  - projection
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
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 55 edges include 30
  material roles and five material handoffs. Six modeled activities balance independently,
  including unchanged carrier backbones and quinone substituents. All five original
  protein mappings remain. Every one of the 51 baseline edges has an explicit disposition;
  one spontaneous-reaction cytosol assertion is quarantined. Genetic and whole-cell
  glycine evidence is distinct from purified proline-enzyme measurements, reporter
  induction, structural constructs and source-only cofactor/location annotations.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
