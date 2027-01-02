# Scientific self-review of yeast aerobic heme b biosynthesis causal graph

- Review: 20261211T050804Z-heme-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T03:45:27Z
- Finished UTC: 2026-12-11T05:08:04Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Four issued reactions have 38 evidence-bearing edges and eighteen balanced material roles. Native Hem12 and Hem13 have preparation-specific catalytic support. Heme b(2-) supplies formal charge balance; duplicate Fe2+ facts encode one equivalent. Hem14 processing discordance and Hem15 mesoporphyrin-assay limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 4f87113d33a56757c2d422ef64d80597e66bd149.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_HEME-BIOSYNTHESIS-II | data/pathways/heme-biosynthesis-i-aerobic.yaml | maintained | heme b biosynthesis I (aerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_HEME-BIOSYNTHESIS-II | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_HEME-BIOSYNTHESIS-II | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_HEME-BIOSYNTHESIS-II | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_HEME-BIOSYNTHESIS-II | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_HEME-BIOSYNTHESIS-II | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_HEME-BIOSYNTHESIS-II | ========== 8252 passed, 3 skipped, 12 warnings in 3858.77s (1:04:18) =========== |
| just lint | passed | True | gomodel:YeastPathways_HEME-BIOSYNTHESIS-II | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_HEME-BIOSYNTHESIS-II | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_HEME-BIOSYNTHESIS-II | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch21/kgx | passed | True | gomodel:YeastPathways_HEME-BIOSYNTHESIS-II | All 38 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_HEME-BIOSYNTHESIS-II | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_HEME-BIOSYNTHESIS-II.

Hem12 P32347, Hem13 P11353, Hem14 P40012 and Hem15 P16622 map exactly to existing SGD nodes. Native Hem12 commercial yeast, Hem13 G204 purification versus FL200 localization, and Hem15 baculovirus/SF21 vector-extended precursor are separate preparations. Full Methods for Hem14 and native Hem15 remain unavailable.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_HEME-BIOSYNTHESIS-II.

All 45 native facts and nine original YeastCyc frames were read. Repeated CO2, proton, oxygen and peroxide instances resolve into exact balanced coefficients; duplicate native iron facts 28/29 mean one equivalent. Native neutral heme becomes CHEBI:60344 for formal balance. Biosynthetic iron insertion uses RHEA:22586, reverse relative to the master orientation.

### Catalytic and cofactor evidence

evidence: supported. Targets: gomodel:YeastPathways_HEME-BIOSYNTHESIS-II.

Felix1990 native Hem12 experiments resolve III/I isomer decarboxylation and condition-specific intermediates; Garey1992 mutants support impaired activity/affinity-ligand retention with folding limits. Camadro1986 native Hem13 directly supports oxygen-dependent catalysis and cytosolic fractionation. Hem14 primary abstracts report turnover, genetics and individually inactivating L422P/K424E. Native Hem15 abstract supports protoporphyrin iron insertion; the inspected 1992 recombinant paper assays mesoporphyrin.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_HEME-BIOSYNTHESIS-II.

All 45 native facts, four complete reactions, four reviewed proteins and native/generated components were checked. Eighteen balanced material roles and two scoped catalysis edges are covered. Native activity locations remain separate from physical protein location and substrate transport. Cofactor and assay scope gaps remain explicit.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_HEME-BIOSYNTHESIS-II.

Hem12 oxidized-porphyrin affinity binding is not direct substrate binding, and subtle folding changes were not excluded. Hem13-associated iron was not shown to be catalytic. Hem14 FAD occupancy is homology-based and 1994/1996 precursor-processing reports conflict. The 1992 Hem15 precursor is not mature native enzyme and mesoporphyrin is not protoporphyrin. High-throughput nuclear localization does not establish nuclear pathway flux; no transport, channeling or resolved atomistic chemistry is claimed.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_HEME-BIOSYNTHESIS-II.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_HEME-BIOSYNTHESIS-II; original YeastCyc22.5; Rhea142; ChEBI255; Complete exact source objects and evidence annotations. | supports | All 45 native facts and nine original YeastCyc frames were read. Repeated CO2, proton, oxygen and peroxide instances resolve into exact balanced coefficients; duplicate native iron facts 28/29 mean one equivalent. Native neutral heme becomes CHEBI:60344 for formal balance. Biosynthetic iron insertion uses RHEA:22586, reverse relative to the master orientation. |
| identity | UniProtKB:P11353; UniProtKB:P16622; UniProtKB:P32347; UniProtKB:P40012; Complete exact source objects and evidence annotations. | supports | Hem12 P32347, Hem13 P11353, Hem14 P40012 and Hem15 P16622 map exactly to existing SGD nodes. Native Hem12 commercial yeast, Hem13 G204 purification versus FL200 localization, and Hem15 baculovirus/SF21 vector-extended precursor are separate preparations. Full Methods for Hem14 and native Hem15 remain unavailable. |
| primary | PMID:7798202; PMID:8621563; PMID:3042776; PMID:2185242; PMID:7629135; PMID:15194705; PMID:8818224; PMID:2180703; PMID:3516695; PMID:1576986; PMID:1304908; Felix1990, Camadro1986, Garey1992 and Eldridge1992 complete scientific PDF text/tables/captions with original relevant figure/table pages inspected. Hem14, native Hem15, ferrochelatase mutants/targeting and Hem13 crystal publications were inspected at primary-abstract scope. | supports | Felix1990 native Hem12 experiments resolve III/I isomer decarboxylation and condition-specific intermediates; Garey1992 mutants support impaired activity/affinity-ligand retention with folding limits. Camadro1986 native Hem13 directly supports oxygen-dependent catalysis and cytosolic fractionation. Hem14 primary abstracts report turnover, genetics and individually inactivating L422P/K424E. Native Hem15 abstract supports protoporphyrin iron insertion; the inspected 1992 recombinant paper assays mesoporphyrin. |
| boundaries | PMID:7798202; PMID:8621563; PMID:3042776; PMID:2185242; PMID:7629135; PMID:15194705; PMID:8818224; PMID:2180703; PMID:3516695; PMID:1576986; PMID:1304908; Felix1990, Camadro1986, Garey1992 and Eldridge1992 complete scientific PDF text/tables/captions with original relevant figure/table pages inspected. Hem14, native Hem15, ferrochelatase mutants/targeting and Hem13 crystal publications were inspected at primary-abstract scope. | supports | Hem12 oxidized-porphyrin affinity binding is not direct substrate binding, and subtle folding changes were not excluded. Hem13-associated iron was not shown to be catalytic. Hem14 FAD occupancy is homology-based and 1994/1996 precursor-processing reports conflict. The 1992 Hem15 precursor is not mature native enzyme and mesoporphyrin is not protoporphyrin. High-throughput nuclear localization does not establish nuclear pathway flux; no transport, channeling or resolved atomistic chemistry is claimed. |
| projection | data/pathways/heme-biosynthesis-i-aerobic.yaml; pages/records/gomodel_YeastPathways_HEME-BIOSYNTHESIS-II.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 38 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/heme-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Hem14 FAD occupancy remains homology-based; the primary abstract establishes flavin rather than exact FAD stoichiometry.
- Hem14 historical processing interpretations conflict; no cleavage site is assigned.
- Hem15 recombinant 1992 assay used mesoporphyrin and unprocessed precursor, not an exact native protoporphyrin assay.
- Hem12 mutant affinity assays use oxidized porphyrin ligand and do not exclude subtle folding defects.
- No physiological iron cofactor for Hem13, substrate channeling, nuclear reaction flux or specific atomic mechanism is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All eight cohort records were held unchanged during the shared required full suite. Eight Rhea identities were added from an independent pinned ontology and matched to complete current equations; exact Mcx1 identity was extracted from original reviewed UniProt. Hem1 activation retains exact recombinant construct and PLP-exchange context; Hem14 processing discordance and Hem15 mesoporphyrin-assay scope are explicit. All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T050804Z-heme-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast aerobic heme b biosynthesis causal graph
started_at: '2026-12-11T03:45:27Z'
finished_at: '2026-12-11T05:08:04Z'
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
summary: Four issued reactions have 38 evidence-bearing edges and eighteen balanced
  material roles. Native Hem12 and Hem13 have preparation-specific catalytic support.
  Heme b(2-) supplies formal charge balance; duplicate Fe2+ facts encode one equivalent.
  Hem14 processing discordance and Hem15 mesoporphyrin-assay limits remain explicit.
source:
  git_revision: 4f87113d33a56757c2d422ef64d80597e66bd149
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: d1ce64aa12ed4105e2f63b5bec8f23ae56171f0a3fdeb24dff69c12bd4671f60
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: cfc56fea9648e6541f762dd8d909899c9988f51324fddd8265e847eac27980cb
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 813989937d0f4485c3203562591fcfc64758f81567630510c7d2ac8361cc3916
    role: context
  - path: data/pathways/heme-biosynthesis-i-aerobic.yaml
    sha256: aedaa722b38dd95cca1b617cea03d88ed0e6ed265facb5560d7d0c1d35ab10b4
    role: target
  - path: research/causal_graphs/2026-12-10/heme-yeast-sources.json
    sha256: 2089fcc8ec6e68cbadb7cdb045e1f51f6f3c19c88d9ac34d3639c269cbb1bff6
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-first-batch-authority-additions.json
    sha256: 76d522eee1a278ecb841e178717f143f0c7cdc2a96566acb83749576790a65b1
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
  path: data/pathways/heme-biosynthesis-i-aerobic.yaml
  label: heme b biosynthesis I (aerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/heme-biosynthesis-i-aerobic.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 3858.77s (1:04:18) ===========
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch21/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch21/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 38 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_HEME-BIOSYNTHESIS-II; original YeastCyc22.5; Rhea142;
    ChEBI255
  locator: Complete exact source objects and evidence annotations.
  summary: All 45 native facts and nine original YeastCyc frames were read. Repeated
    CO2, proton, oxygen and peroxide instances resolve into exact balanced coefficients;
    duplicate native iron facts 28/29 mean one equivalent. Native neutral heme becomes
    CHEBI:60344 for formal balance. Biosynthetic iron insertion uses RHEA:22586, reverse
    relative to the master orientation.
  accessed_at: '2026-12-11T05:08:04Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P11353; UniProtKB:P16622; UniProtKB:P32347; UniProtKB:P40012
  locator: Complete exact source objects and evidence annotations.
  summary: Hem12 P32347, Hem13 P11353, Hem14 P40012 and Hem15 P16622 map exactly to
    existing SGD nodes. Native Hem12 commercial yeast, Hem13 G204 purification versus
    FL200 localization, and Hem15 baculovirus/SF21 vector-extended precursor are separate
    preparations. Full Methods for Hem14 and native Hem15 remain unavailable.
  accessed_at: '2026-12-11T05:08:04Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:7798202; PMID:8621563; PMID:3042776; PMID:2185242; PMID:7629135;
    PMID:15194705; PMID:8818224; PMID:2180703; PMID:3516695; PMID:1576986; PMID:1304908
  locator: Felix1990, Camadro1986, Garey1992 and Eldridge1992 complete scientific
    PDF text/tables/captions with original relevant figure/table pages inspected.
    Hem14, native Hem15, ferrochelatase mutants/targeting and Hem13 crystal publications
    were inspected at primary-abstract scope.
  summary: Felix1990 native Hem12 experiments resolve III/I isomer decarboxylation
    and condition-specific intermediates; Garey1992 mutants support impaired activity/affinity-ligand
    retention with folding limits. Camadro1986 native Hem13 directly supports oxygen-dependent
    catalysis and cytosolic fractionation. Hem14 primary abstracts report turnover,
    genetics and individually inactivating L422P/K424E. Native Hem15 abstract supports
    protoporphyrin iron insertion; the inspected 1992 recombinant paper assays mesoporphyrin.
  accessed_at: '2026-12-11T05:08:04Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:7798202; PMID:8621563; PMID:3042776; PMID:2185242; PMID:7629135;
    PMID:15194705; PMID:8818224; PMID:2180703; PMID:3516695; PMID:1576986; PMID:1304908
  locator: Felix1990, Camadro1986, Garey1992 and Eldridge1992 complete scientific
    PDF text/tables/captions with original relevant figure/table pages inspected.
    Hem14, native Hem15, ferrochelatase mutants/targeting and Hem13 crystal publications
    were inspected at primary-abstract scope.
  summary: Hem12 oxidized-porphyrin affinity binding is not direct substrate binding,
    and subtle folding changes were not excluded. Hem13-associated iron was not shown
    to be catalytic. Hem14 FAD occupancy is homology-based and 1994/1996 precursor-processing
    reports conflict. The 1992 Hem15 precursor is not mature native enzyme and mesoporphyrin
    is not protoporphyrin. High-throughput nuclear localization does not establish
    nuclear pathway flux; no transport, channeling or resolved atomistic chemistry
    is claimed.
  accessed_at: '2026-12-11T05:08:04Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/heme-biosynthesis-i-aerobic.yaml; pages/records/gomodel_YeastPathways_HEME-BIOSYNTHESIS-II.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T05:08:04Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 38 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/heme-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T05:08:04Z'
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
  summary: Hem12 P32347, Hem13 P11353, Hem14 P40012 and Hem15 P16622 map exactly to
    existing SGD nodes. Native Hem12 commercial yeast, Hem13 G204 purification versus
    FL200 localization, and Hem15 baculovirus/SF21 vector-extended precursor are separate
    preparations. Full Methods for Hem14 and native Hem15 remain unavailable.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All 45 native facts and nine original YeastCyc frames were read. Repeated
    CO2, proton, oxygen and peroxide instances resolve into exact balanced coefficients;
    duplicate native iron facts 28/29 mean one equivalent. Native neutral heme becomes
    CHEBI:60344 for formal balance. Biosynthetic iron insertion uses RHEA:22586, reverse
    relative to the master orientation.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: Felix1990 native Hem12 experiments resolve III/I isomer decarboxylation
    and condition-specific intermediates; Garey1992 mutants support impaired activity/affinity-ligand
    retention with folding limits. Camadro1986 native Hem13 directly supports oxygen-dependent
    catalysis and cytosolic fractionation. Hem14 primary abstracts report turnover,
    genetics and individually inactivating L422P/K424E. Native Hem15 abstract supports
    protoporphyrin iron insertion; the inspected 1992 recombinant paper assays mesoporphyrin.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All 45 native facts, four complete reactions, four reviewed proteins and
    native/generated components were checked. Eighteen balanced material roles and
    two scoped catalysis edges are covered. Native activity locations remain separate
    from physical protein location and substrate transport. Cofactor and assay scope
    gaps remain explicit.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference proteins are distinguished from commercial Fould-Springer
      yeast, G204/FL200 preparations, recombinant E. coli assays and baculovirus-expressed
      protein in insect SF21 cells; no host taxon is misassigned as pathway organism.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 45 native facts and nine original YeastCyc frames were read. Repeated
      CO2, proton, oxygen and peroxide instances resolve into exact balanced coefficients;
      duplicate native iron facts 28/29 mean one equivalent. Native neutral heme becomes
      CHEBI:60344 for formal balance. Biosynthetic iron insertion uses RHEA:22586,
      reverse relative to the master orientation.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 45 native facts, four complete reactions, four reviewed proteins and
      native/generated components were checked. Eighteen balanced material roles and
      two scoped catalysis edges are covered. Native activity locations remain separate
      from physical protein location and substrate transport. Cofactor and assay scope
      gaps remain explicit.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Integrated assertions, reviewed homology, primary genetics/biochemistry
      and proposed mechanisms remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Hem12 oxidized-porphyrin affinity binding is not direct substrate binding,
    and subtle folding changes were not excluded. Hem13-associated iron was not shown
    to be catalytic. Hem14 FAD occupancy is homology-based and 1994/1996 precursor-processing
    reports conflict. The 1992 Hem15 precursor is not mature native enzyme and mesoporphyrin
    is not protoporphyrin. High-throughput nuclear localization does not establish
    nuclear pathway flux; no transport, channeling or resolved atomistic chemistry
    is claimed.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_HEME-BIOSYNTHESIS-II
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Hem14 FAD occupancy remains homology-based; the primary abstract establishes flavin
  rather than exact FAD stoichiometry.
- Hem14 historical processing interpretations conflict; no cleavage site is assigned.
- Hem15 recombinant 1992 assay used mesoporphyrin and unprocessed precursor, not an
  exact native protoporphyrin assay.
- Hem12 mutant affinity assays use oxidized porphyrin ligand and do not exclude subtle
  folding defects.
- No physiological iron cofactor for Hem13, substrate channeling, nuclear reaction
  flux or specific atomic mechanism is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All eight cohort records were held unchanged during the shared required full suite.
  Eight Rhea identities were added from an independent pinned ontology and matched
  to complete current equations; exact Mcx1 identity was extracted from original reviewed
  UniProt. Hem1 activation retains exact recombinant construct and PLP-exchange context;
  Hem14 processing discordance and Hem15 mesoporphyrin-assay scope are explicit. All
  previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
