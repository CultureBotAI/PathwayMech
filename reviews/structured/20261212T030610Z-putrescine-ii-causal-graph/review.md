# Scientific self-review of E. coli glutamylated putrescine degradation

- Review: 20261212T030610Z-putrescine-ii-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T02:14:55Z
- Finished UTC: 2026-12-12T03:06:10Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

38 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 62ebe82d5944b1aafdb6098687657caaba3593be.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002067 | data/pathways/putrescine-degradation-ii.yaml | maintained | Putrescine Degradation II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0002067 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002067 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002067 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002067 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0002067 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0002067 | ========== 8251 passed, 3 skipped, 12 warnings in 2897.29s (0:48:17) =========== |
| just lint | passed | True | PathBank:SMP0002067 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0002067 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0002067 | Three original mapping pairs retained with refreshed native locators. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch52/kgx | passed | True | PathBank:SMP0002067 | All 38 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0002067 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: PathBank:SMP0002067.

All 225 objects in the exact historical PathBank BioPAX member were read. Four native protein identities match the current reviewed PuuA/PuuB/PuuC/PuuD entries; PuuA dodecamer and PuuD dimer coefficients are independently supported. Source organism taxonomy is distinct from the SH639 delta-ggt background and C114A cluster-complementation experiment.

### Balanced chemistry and material handoffs

graph: supported. Targets: PathBank:SMP0002067.

Four native directed equations and 23 material roles independently balance; three exact intermediate handoffs retain the selected NADP-dependent core. Native aldehyde and glutamyl-GABA structures and the PuuB water/proton role contain discrepancies resolved by independent ChEBI structures and Rhea chemistry. The alternative NAD-dependent PuuC reaction is independently balanced but remains outside native PathBank membership.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: PathBank:SMP0002067.

The complete 2006 PuuD publisher paper and all four original figures were inspected. Gamma-GpNA activity assays are distinct from physiological-substrate HPLC evidence. C114A cluster complementation causes gamma-glutamyl-GABA accumulation and loss of growth on the specified glucose/putrescine medium. Gel-filtration mass supports the dimer. Complete 2005, 2008 and 2012 abstracts and current reviewed annotations supply separately scoped pathway and enzyme evidence.

### Source and graph coverage

completeness: supported. Targets: PathBank:SMP0002067.

All 38 original edges are retained and rechecked. Chemistry, handoffs, four source-defined memberships, four catalytic assignments, two assemblies and alternative magnesium/manganese annotations retain their original source boundary. Individual publication provenance is refreshed, and unsupported organism-as-assay metadata is removed. NAD-dependent PuuC, import and downstream GABA transamination are not misrepresented as native core memberships.

### Remaining source and physiological limits

evidence: unknown. Targets: PathBank:SMP0002067.

Full 2005 and 2008 Methods remain unavailable; the 2006 purification protocol refers back to 2005. Exact full constructs for PuuA/PuuB/PuuC and independent metal occupancy remain unresolved. PuuD evidence uses a delta-ggt background and cluster complementation; it does not prove universal gene essentiality. Alternative coenzymes/metals, other aldehyde substrates and expression responses are not treated as simultaneous requirements or direct ligand effects.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0002067.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | PathBank:SMP0002067; RHEA:13633; RHEA:28414; RHEA:28410; RHEA:19737; UniProtKB:P78061; UniProtKB:P37906; UniProtKB:P23883; UniProtKB:P76038; PMID:15590624; PMID:18495664; PMID:16499623; PMID:22636776; CHEBI:58800; CHEBI:61508; RHEA:13634; RHEA:19738; RHEA:28411; RHEA:28415; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four native directed equations and 23 material roles independently balance; three exact intermediate handoffs retain the selected NADP-dependent core. Native aldehyde and glutamyl-GABA structures and the PuuB water/proton role contain discrepancies resolved by independent ChEBI structures and Rhea chemistry. The alternative NAD-dependent PuuC reaction is independently balanced but remains outside native PathBank membership. |
| identity | PathBank:SMP0002067; RHEA:13633; RHEA:28414; RHEA:28410; RHEA:19737; UniProtKB:P78061; UniProtKB:P37906; UniProtKB:P23883; UniProtKB:P76038; PMID:15590624; PMID:18495664; PMID:16499623; PMID:22636776; CHEBI:58800; CHEBI:61508; RHEA:13634; RHEA:19738; RHEA:28411; RHEA:28415; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | All 225 objects in the exact historical PathBank BioPAX member were read. Four native protein identities match the current reviewed PuuA/PuuB/PuuC/PuuD entries; PuuA dodecamer and PuuD dimer coefficients are independently supported. Source organism taxonomy is distinct from the SH639 delta-ggt background and C114A cluster-complementation experiment. |
| primary | PathBank:SMP0002067; RHEA:13633; RHEA:28414; RHEA:28410; RHEA:19737; UniProtKB:P78061; UniProtKB:P37906; UniProtKB:P23883; UniProtKB:P76038; PMID:15590624; PMID:18495664; PMID:16499623; PMID:22636776; CHEBI:58800; CHEBI:61508; RHEA:13634; RHEA:19738; RHEA:28411; RHEA:28415; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The complete 2006 PuuD publisher paper and all four original figures were inspected. Gamma-GpNA activity assays are distinct from physiological-substrate HPLC evidence. C114A cluster complementation causes gamma-glutamyl-GABA accumulation and loss of growth on the specified glucose/putrescine medium. Gel-filtration mass supports the dimer. Complete 2005, 2008 and 2012 abstracts and current reviewed annotations supply separately scoped pathway and enzyme evidence. |
| boundaries | PathBank:SMP0002067; RHEA:13633; RHEA:28414; RHEA:28410; RHEA:19737; UniProtKB:P78061; UniProtKB:P37906; UniProtKB:P23883; UniProtKB:P76038; PMID:15590624; PMID:18495664; PMID:16499623; PMID:22636776; CHEBI:58800; CHEBI:61508; RHEA:13634; RHEA:19738; RHEA:28411; RHEA:28415; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Full 2005 and 2008 Methods remain unavailable; the 2006 purification protocol refers back to 2005. Exact full constructs for PuuA/PuuB/PuuC and independent metal occupancy remain unresolved. PuuD evidence uses a delta-ggt background and cluster complementation; it does not prove universal gene essentiality. Alternative coenzymes/metals, other aldehyde substrates and expression responses are not treated as simultaneous requirements or direct ligand effects. |
| projection | data/pathways/putrescine-degradation-ii.yaml; pages/records/PathBank_SMP0002067.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 38 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/putrescine-ii-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Full 2005 and 2008 Methods remain unavailable; the 2006 purification protocol refers back to 2005. Exact full constructs for PuuA/PuuB/PuuC and independent metal occupancy remain unresolved. PuuD evidence uses a delta-ggt background and cluster complementation; it does not prove universal gene essentiality. Alternative coenzymes/metals, other aldehyde substrates and expression responses are not treated as simultaneous requirements or direct ligand effects.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 81 baseline edges have explicit dispositions, producing 94 scoped edges. Nine native equations and 48 material roles independently balance; seven handoffs, five assembly coefficients and six arginine-specific inhibitor measurements are supported. Full primary purification, PLP reactivation and PuuD complementation evidence retain exact preparation boundaries. Native PathBank structure discrepancies and the alternative PuuC coenzyme remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T030610Z-putrescine-ii-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli glutamylated putrescine degradation
started_at: '2026-12-12T02:14:55Z'
finished_at: '2026-12-12T03:06:10Z'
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
summary: 38 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit.
source:
  git_revision: 62ebe82d5944b1aafdb6098687657caaba3593be
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: f26c2f7bc2e258a64b2b6f84c5b4993e941ce029853649de7bb52298ba9966c6
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 660ae82fc62445fb6cca93a861913b13f03294617146da36b6ed7c41bc718182
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c39a98e5e9f758db217c64b34ba6ba25f21366616f3e3c352f1142be0ab72967
    role: context
  - path: data/pathways/putrescine-degradation-ii.yaml
    sha256: e86d9730cbd64146056fe446bd86188709740041ab9f2df0280ddd7513f1b15d
    role: target
  - path: research/causal_graphs/2026-12-10/fifty-second-batch-authority-additions.json
    sha256: c53cf7e9a759156eceb58d5cd8681961d62261bca86a39695197c3ba8180b5f7
    role: context
  - path: research/causal_graphs/2026-12-10/putrescine-ii-sources.json
    sha256: 6c00a89ba98fb564180bc6225a78058c5711bbe23c7228b003b413e89f7947f8
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: PathBank:SMP0002067
  path: data/pathways/putrescine-degradation-ii.yaml
  label: Putrescine Degradation II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/putrescine-degradation-ii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002067
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002067
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002067
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002067
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002067
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002067
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2897.29s (0:48:17) ===========
  target_ids:
  - PathBank:SMP0002067
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0002067
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0002067
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Three original mapping pairs retained with refreshed native locators. All
    unrelated parsed export rows preserved.
  target_ids:
  - PathBank:SMP0002067
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch52/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch52/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 38 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0002067
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002067
evidence:
- evidence_id: native
  kind: database
  reference: PathBank:SMP0002067; RHEA:13633; RHEA:28414; RHEA:28410; RHEA:19737;
    UniProtKB:P78061; UniProtKB:P37906; UniProtKB:P23883; UniProtKB:P76038; PMID:15590624;
    PMID:18495664; PMID:16499623; PMID:22636776; CHEBI:58800; CHEBI:61508; RHEA:13634;
    RHEA:19738; RHEA:28411; RHEA:28415
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four native directed equations and 23 material roles independently balance;
    three exact intermediate handoffs retain the selected NADP-dependent core. Native
    aldehyde and glutamyl-GABA structures and the PuuB water/proton role contain discrepancies
    resolved by independent ChEBI structures and Rhea chemistry. The alternative NAD-dependent
    PuuC reaction is independently balanced but remains outside native PathBank membership.
  accessed_at: '2026-12-12T03:06:10Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: PathBank:SMP0002067; RHEA:13633; RHEA:28414; RHEA:28410; RHEA:19737;
    UniProtKB:P78061; UniProtKB:P37906; UniProtKB:P23883; UniProtKB:P76038; PMID:15590624;
    PMID:18495664; PMID:16499623; PMID:22636776; CHEBI:58800; CHEBI:61508; RHEA:13634;
    RHEA:19738; RHEA:28411; RHEA:28415
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: All 225 objects in the exact historical PathBank BioPAX member were read.
    Four native protein identities match the current reviewed PuuA/PuuB/PuuC/PuuD
    entries; PuuA dodecamer and PuuD dimer coefficients are independently supported.
    Source organism taxonomy is distinct from the SH639 delta-ggt background and C114A
    cluster-complementation experiment.
  accessed_at: '2026-12-12T03:06:10Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PathBank:SMP0002067; RHEA:13633; RHEA:28414; RHEA:28410; RHEA:19737;
    UniProtKB:P78061; UniProtKB:P37906; UniProtKB:P23883; UniProtKB:P76038; PMID:15590624;
    PMID:18495664; PMID:16499623; PMID:22636776; CHEBI:58800; CHEBI:61508; RHEA:13634;
    RHEA:19738; RHEA:28411; RHEA:28415
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The complete 2006 PuuD publisher paper and all four original figures were
    inspected. Gamma-GpNA activity assays are distinct from physiological-substrate
    HPLC evidence. C114A cluster complementation causes gamma-glutamyl-GABA accumulation
    and loss of growth on the specified glucose/putrescine medium. Gel-filtration
    mass supports the dimer. Complete 2005, 2008 and 2012 abstracts and current reviewed
    annotations supply separately scoped pathway and enzyme evidence.
  accessed_at: '2026-12-12T03:06:10Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PathBank:SMP0002067; RHEA:13633; RHEA:28414; RHEA:28410; RHEA:19737;
    UniProtKB:P78061; UniProtKB:P37906; UniProtKB:P23883; UniProtKB:P76038; PMID:15590624;
    PMID:18495664; PMID:16499623; PMID:22636776; CHEBI:58800; CHEBI:61508; RHEA:13634;
    RHEA:19738; RHEA:28411; RHEA:28415
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Full 2005 and 2008 Methods remain unavailable; the 2006 purification protocol
    refers back to 2005. Exact full constructs for PuuA/PuuB/PuuC and independent
    metal occupancy remain unresolved. PuuD evidence uses a delta-ggt background and
    cluster complementation; it does not prove universal gene essentiality. Alternative
    coenzymes/metals, other aldehyde substrates and expression responses are not treated
    as simultaneous requirements or direct ligand effects.
  accessed_at: '2026-12-12T03:06:10Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/putrescine-degradation-ii.yaml; pages/records/PathBank_SMP0002067.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T03:06:10Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 38 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/putrescine-ii-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T03:06:10Z'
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
  summary: All 225 objects in the exact historical PathBank BioPAX member were read.
    Four native protein identities match the current reviewed PuuA/PuuB/PuuC/PuuD
    entries; PuuA dodecamer and PuuD dimer coefficients are independently supported.
    Source organism taxonomy is distinct from the SH639 delta-ggt background and C114A
    cluster-complementation experiment.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - PathBank:SMP0002067
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Four native directed equations and 23 material roles independently balance;
    three exact intermediate handoffs retain the selected NADP-dependent core. Native
    aldehyde and glutamyl-GABA structures and the PuuB water/proton role contain discrepancies
    resolved by independent ChEBI structures and Rhea chemistry. The alternative NAD-dependent
    PuuC reaction is independently balanced but remains outside native PathBank membership.
  evidence_ids:
  - native
  target_ids:
  - PathBank:SMP0002067
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: The complete 2006 PuuD publisher paper and all four original figures were
    inspected. Gamma-GpNA activity assays are distinct from physiological-substrate
    HPLC evidence. C114A cluster complementation causes gamma-glutamyl-GABA accumulation
    and loss of growth on the specified glucose/putrescine medium. Gel-filtration
    mass supports the dimer. Complete 2005, 2008 and 2012 abstracts and current reviewed
    annotations supply separately scoped pathway and enzyme evidence.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - PathBank:SMP0002067
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 38 original edges are retained and rechecked. Chemistry, handoffs,
    four source-defined memberships, four catalytic assignments, two assemblies and
    alternative magnesium/manganese annotations retain their original source boundary.
    Individual publication provenance is refreshed, and unsupported organism-as-assay
    metadata is removed. NAD-dependent PuuC, import and downstream GABA transamination
    are not misrepresented as native core memberships.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: All 225 objects in the exact historical PathBank BioPAX member were read.
      Four native protein identities match the current reviewed PuuA/PuuB/PuuC/PuuD
      entries; PuuA dodecamer and PuuD dimer coefficients are independently supported.
      Source organism taxonomy is distinct from the SH639 delta-ggt background and
      C114A cluster-complementation experiment.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four native directed equations and 23 material roles independently balance;
      three exact intermediate handoffs retain the selected NADP-dependent core. Native
      aldehyde and glutamyl-GABA structures and the PuuB water/proton role contain
      discrepancies resolved by independent ChEBI structures and Rhea chemistry. The
      alternative NAD-dependent PuuC reaction is independently balanced but remains
      outside native PathBank membership.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 38 original edges are retained and rechecked. Chemistry, handoffs,
      four source-defined memberships, four catalytic assignments, two assemblies
      and alternative magnesium/manganese annotations retain their original source
      boundary. Individual publication provenance is refreshed, and unsupported organism-as-assay
      metadata is removed. NAD-dependent PuuC, import and downstream GABA transamination
      are not misrepresented as native core memberships.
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
  - PathBank:SMP0002067
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Full 2005 and 2008 Methods remain unavailable; the 2006 purification protocol
    refers back to 2005. Exact full constructs for PuuA/PuuB/PuuC and independent
    metal occupancy remain unresolved. PuuD evidence uses a delta-ggt background and
    cluster complementation; it does not prove universal gene essentiality. Alternative
    coenzymes/metals, other aldehyde substrates and expression responses are not treated
    as simultaneous requirements or direct ligand effects.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - PathBank:SMP0002067
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0002067
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Full 2005 and 2008 Methods remain unavailable; the 2006 purification protocol refers
  back to 2005. Exact full constructs for PuuA/PuuB/PuuC and independent metal occupancy
  remain unresolved. PuuD evidence uses a delta-ggt background and cluster complementation;
  it does not prove universal gene essentiality. Alternative coenzymes/metals, other
  aldehyde substrates and expression responses are not treated as simultaneous requirements
  or direct ligand effects.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 81 baseline
  edges have explicit dispositions, producing 94 scoped edges. Nine native equations
  and 48 material roles independently balance; seven handoffs, five assembly coefficients
  and six arginine-specific inhibitor measurements are supported. Full primary purification,
  PLP reactivation and PuuD complementation evidence retain exact preparation boundaries.
  Native PathBank structure discrepancies and the alternative PuuC coenzyme remain
  explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
