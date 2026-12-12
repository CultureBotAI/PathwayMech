# Scientific self-review of the E. coli MetaCyc tetrahydromonapterin mechanism

- Review: 20261212T050822Z-monapterin-metacyc-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T04:06:28Z
- Finished UTC: 2026-12-12T05:08:22Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

24 evidence-scoped edges retain balanced chemistry and preparation-specific catalysis, assembly and genetic support. The unassigned dephosphorylation step remains an explicit gap.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 774a12b4424f94193cef56a8c8a25c110f2f08fe.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-1433 | data/pathways/tetrahydromonapterin-biosynthesis.yaml | maintained | tetrahydromonapterin biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-1433 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-1433 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-1433 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-1433 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-1433 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-1433 | ========== 8251 passed, 3 skipped, 12 warnings in 3399.14s (0:56:39) =========== |
| just lint | passed | True | MetaCyc:PWY0-1433 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-1433 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-1433 | Five original mapping pairs preserved and one exact FolM mapping added. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch56/kgx | passed | True | MetaCyc:PWY0-1433 | All 24 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-1433 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY0-1433.

Reviewed FolE P0A6T5, FolX P0AC19 and FolM P0AFS3 reference identities are distinguished from experimental strains and constructs. FolE M15/pREPECHI without EDTA, DH5alpha pZCH assembly assays and the later synthetic tagged FolE are separate preparations. FolM uses N-terminal His-tagged pFolM in BL21-CodonPlus(DE3)-RIPL in the 2010 study; the 2003 purification host is different. FolX historical sequence conflicts and source-defined octamer assembly are retained without assuming every preparation is equivalent.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY0-1433.

Three net equations and twelve material roles independently balance with Rhea 142 and ChEBI 255. FolE-to-FolX is the sole exact material handoff. FolX produces a triphosphate while FolM consumes unphosphorylated dihydromonapterin; the graph deliberately remains disconnected at the unassigned dephosphorylation step. No phosphate-release stoichiometry, phosphatase identity or complete physiological flux is inferred. Tetrahydromonapterin C6 stereochemistry remains unspecified by the selected chemical identifier.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY0-1433.

Original FolE biochemical and crystallographic text supports preparation-specific activity and zinc occupancy. All six scientific PDF pages of the 2002 oligomerization study were visually read, distinguishing salt-dependent SEC and mutant complementation from a universal native assembly claim. Complete 2010 text supports tagged FolM reduction and substrate/coenzyme specificity, plus JP2255 heterologous PhhA/PhhB tyrosine rescue. The 2020 BW25113 knockout experiment eliminates colipterins 1-4; cognate pBAD complementation restores major products 3 and 4. These are distinct genetic endpoints. The 2024 FolQ3 study supplies a separate FolE substrate-preparation experiment but tests dihydroneopterin triphosphate, not the missing monapterin substrate.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY0-1433.

All 24 original edges, participants, reaction identifiers and taxon remain. Three native reaction orientations, one handoff and two assembly coefficients are replayed. The source hypothetical RXN0-6368 remains excluded. The two original protein mappings are preserved and the exact G6862-MONOMER to P0AFS3 unification is added. Native FolX oxidation wording and an erroneous GTP synonym are not promoted into the graph.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY0-1433.

The dephosphorylation mechanism remains scientifically unresolved in the inspected sources. FolX papers from 1997-1999 remain abstract-only; exact expression and assay contexts are incomplete. PDB author-defined and software-defined assemblies differ and are not universal solution populations. Most primary figure pixels and separate supplements were not inspected, except the complete 2002 scientific PDF pages. Proposed THM recycling and arbutin inhibition in an unreviewed 2026 preprint do not establish new catalytic edges. The 2017 resistance letter proposes an unmeasured flux interpretation. Local durable literature registration with exit 2 remains pending Drive publication.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-1433.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY0-1433; MetaCyc:FOLE-CPLX; MetaCyc:FOLXTET-CPLX; MetaCyc:GTP-CYCLOHYDRO-I-MONOMER; MetaCyc:H2NTPEPIM-MONOMER; MetaCyc:GTP-CYCLOHYDRO-I-RXN; MetaCyc:H2NTPEPIM-RXN; MetaCyc:RXN0-6367; RHEA:17473; RHEA:28346; RHEA:34847; UniProtKB:P0A6T5; UniProtKB:P0AC19; UniProtKB:P0AFS3; PMID:11087827; PMID:12297008; PMID:9651328; PMID:10378270; PMID:9182560; PMID:19897652; RHEA:17474; RHEA:28347; RHEA:34848; PMID:32719505; PMID:38888337; MetaCyc:G6862-MONOMER; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three net equations and twelve material roles independently balance with Rhea 142 and ChEBI 255. FolE-to-FolX is the sole exact material handoff. FolX produces a triphosphate while FolM consumes unphosphorylated dihydromonapterin; the graph deliberately remains disconnected at the unassigned dephosphorylation step. No phosphate-release stoichiometry, phosphatase identity or complete physiological flux is inferred. Tetrahydromonapterin C6 stereochemistry remains unspecified by the selected chemical identifier. |
| identity | MetaCyc:PWY0-1433; MetaCyc:FOLE-CPLX; MetaCyc:FOLXTET-CPLX; MetaCyc:GTP-CYCLOHYDRO-I-MONOMER; MetaCyc:H2NTPEPIM-MONOMER; MetaCyc:GTP-CYCLOHYDRO-I-RXN; MetaCyc:H2NTPEPIM-RXN; MetaCyc:RXN0-6367; RHEA:17473; RHEA:28346; RHEA:34847; UniProtKB:P0A6T5; UniProtKB:P0AC19; UniProtKB:P0AFS3; PMID:11087827; PMID:12297008; PMID:9651328; PMID:10378270; PMID:9182560; PMID:19897652; RHEA:17474; RHEA:28347; RHEA:34848; PMID:32719505; PMID:38888337; MetaCyc:G6862-MONOMER; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Reviewed FolE P0A6T5, FolX P0AC19 and FolM P0AFS3 reference identities are distinguished from experimental strains and constructs. FolE M15/pREPECHI without EDTA, DH5alpha pZCH assembly assays and the later synthetic tagged FolE are separate preparations. FolM uses N-terminal His-tagged pFolM in BL21-CodonPlus(DE3)-RIPL in the 2010 study; the 2003 purification host is different. FolX historical sequence conflicts and source-defined octamer assembly are retained without assuming every preparation is equivalent. |
| primary | MetaCyc:PWY0-1433; MetaCyc:FOLE-CPLX; MetaCyc:FOLXTET-CPLX; MetaCyc:GTP-CYCLOHYDRO-I-MONOMER; MetaCyc:H2NTPEPIM-MONOMER; MetaCyc:GTP-CYCLOHYDRO-I-RXN; MetaCyc:H2NTPEPIM-RXN; MetaCyc:RXN0-6367; RHEA:17473; RHEA:28346; RHEA:34847; UniProtKB:P0A6T5; UniProtKB:P0AC19; UniProtKB:P0AFS3; PMID:11087827; PMID:12297008; PMID:9651328; PMID:10378270; PMID:9182560; PMID:19897652; RHEA:17474; RHEA:28347; RHEA:34848; PMID:32719505; PMID:38888337; MetaCyc:G6862-MONOMER; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Original FolE biochemical and crystallographic text supports preparation-specific activity and zinc occupancy. All six scientific PDF pages of the 2002 oligomerization study were visually read, distinguishing salt-dependent SEC and mutant complementation from a universal native assembly claim. Complete 2010 text supports tagged FolM reduction and substrate/coenzyme specificity, plus JP2255 heterologous PhhA/PhhB tyrosine rescue. The 2020 BW25113 knockout experiment eliminates colipterins 1-4; cognate pBAD complementation restores major products 3 and 4. These are distinct genetic endpoints. The 2024 FolQ3 study supplies a separate FolE substrate-preparation experiment but tests dihydroneopterin triphosphate, not the missing monapterin substrate. |
| boundaries | MetaCyc:PWY0-1433; MetaCyc:FOLE-CPLX; MetaCyc:FOLXTET-CPLX; MetaCyc:GTP-CYCLOHYDRO-I-MONOMER; MetaCyc:H2NTPEPIM-MONOMER; MetaCyc:GTP-CYCLOHYDRO-I-RXN; MetaCyc:H2NTPEPIM-RXN; MetaCyc:RXN0-6367; RHEA:17473; RHEA:28346; RHEA:34847; UniProtKB:P0A6T5; UniProtKB:P0AC19; UniProtKB:P0AFS3; PMID:11087827; PMID:12297008; PMID:9651328; PMID:10378270; PMID:9182560; PMID:19897652; RHEA:17474; RHEA:28347; RHEA:34848; PMID:32719505; PMID:38888337; MetaCyc:G6862-MONOMER; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The dephosphorylation mechanism remains scientifically unresolved in the inspected sources. FolX papers from 1997-1999 remain abstract-only; exact expression and assay contexts are incomplete. PDB author-defined and software-defined assemblies differ and are not universal solution populations. Most primary figure pixels and separate supplements were not inspected, except the complete 2002 scientific PDF pages. Proposed THM recycling and arbutin inhibition in an unreviewed 2026 preprint do not establish new catalytic edges. The 2017 resistance letter proposes an unmeasured flux interpretation. Local durable literature registration with exit 2 remains pending Drive publication. |
| projection | data/pathways/tetrahydromonapterin-biosynthesis.yaml; pages/records/MetaCyc_PWY0-1433.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 24 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/monapterin-metacyc-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The dephosphorylation mechanism remains scientifically unresolved in the inspected sources. FolX papers from 1997-1999 remain abstract-only; exact expression and assay contexts are incomplete. PDB author-defined and software-defined assemblies differ and are not universal solution populations. Most primary figure pixels and separate supplements were not inspected, except the complete 2002 scientific PDF pages. Proposed THM recycling and arbutin inhibition in an unreviewed 2026 preprint do not establish new catalytic edges. The 2017 resistance letter proposes an unmeasured flux interpretation. Local durable literature registration with exit 2 remains pending Drive publication.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 48 original edges remain, with preparation-specific evidence added. Six reaction instances and 24 material roles independently balance; two handoffs and four assembly coefficients were checked. Five prior protein mappings remain and one verified FolM mapping is added. The unassigned dephosphorylation mechanism remains an explicit gap, without an invented connecting edge. FolE metal and assembly measurements, FolX historical preparations, FolM tagged assays and two genetic complementation contexts remain distinct.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T050822Z-monapterin-metacyc-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of the E. coli MetaCyc tetrahydromonapterin mechanism
started_at: '2026-12-12T04:06:28Z'
finished_at: '2026-12-12T05:08:22Z'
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
summary: 24 evidence-scoped edges retain balanced chemistry and preparation-specific
  catalysis, assembly and genetic support. The unassigned dephosphorylation step remains
  an explicit gap.
source:
  git_revision: 774a12b4424f94193cef56a8c8a25c110f2f08fe
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 3358c270f3e889392b19c7e111a7846706f29d1bcfd772c4ff237814c763fab7
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: ed7493fba2da9e874a8d6d7565220d225e9474cd10b0a8880d45576ad3d81551
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 31f48390b00504b9ae64f7ffd22381430e8a302c305d05a5f5b0e19e226cccd3
    role: context
  - path: data/pathways/tetrahydromonapterin-biosynthesis.yaml
    sha256: 009ee218b03e420f34abeefa41b126337f9988299d5ec111c0244230ce40813e
    role: target
  - path: research/causal_graphs/2026-12-10/fifty-sixth-batch-authority-additions.json
    sha256: 09b89ea21f7ae3768b1300a63c7bed590452fdf08986d0e9cb369bb556289571
    role: context
  - path: research/causal_graphs/2026-12-10/monapterin-metacyc-sources.json
    sha256: bd3fbac55ff0e7c2b2402694066b1482cab0dc02949d28d0a746dac2208e7931
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY0-1433
  path: data/pathways/tetrahydromonapterin-biosynthesis.yaml
  label: tetrahydromonapterin biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tetrahydromonapterin-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-1433
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1433
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1433
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1433
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1433
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1433
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3399.14s (0:56:39) ===========
  target_ids:
  - MetaCyc:PWY0-1433
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-1433
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-1433
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Five original mapping pairs preserved and one exact FolM mapping added.
    All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY0-1433
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch56/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch56/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 24 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-1433
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-1433
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY0-1433; MetaCyc:FOLE-CPLX; MetaCyc:FOLXTET-CPLX; MetaCyc:GTP-CYCLOHYDRO-I-MONOMER;
    MetaCyc:H2NTPEPIM-MONOMER; MetaCyc:GTP-CYCLOHYDRO-I-RXN; MetaCyc:H2NTPEPIM-RXN;
    MetaCyc:RXN0-6367; RHEA:17473; RHEA:28346; RHEA:34847; UniProtKB:P0A6T5; UniProtKB:P0AC19;
    UniProtKB:P0AFS3; PMID:11087827; PMID:12297008; PMID:9651328; PMID:10378270; PMID:9182560;
    PMID:19897652; RHEA:17474; RHEA:28347; RHEA:34848; PMID:32719505; PMID:38888337;
    MetaCyc:G6862-MONOMER
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three net equations and twelve material roles independently balance with
    Rhea 142 and ChEBI 255. FolE-to-FolX is the sole exact material handoff. FolX
    produces a triphosphate while FolM consumes unphosphorylated dihydromonapterin;
    the graph deliberately remains disconnected at the unassigned dephosphorylation
    step. No phosphate-release stoichiometry, phosphatase identity or complete physiological
    flux is inferred. Tetrahydromonapterin C6 stereochemistry remains unspecified
    by the selected chemical identifier.
  accessed_at: '2026-12-12T05:08:22Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY0-1433; MetaCyc:FOLE-CPLX; MetaCyc:FOLXTET-CPLX; MetaCyc:GTP-CYCLOHYDRO-I-MONOMER;
    MetaCyc:H2NTPEPIM-MONOMER; MetaCyc:GTP-CYCLOHYDRO-I-RXN; MetaCyc:H2NTPEPIM-RXN;
    MetaCyc:RXN0-6367; RHEA:17473; RHEA:28346; RHEA:34847; UniProtKB:P0A6T5; UniProtKB:P0AC19;
    UniProtKB:P0AFS3; PMID:11087827; PMID:12297008; PMID:9651328; PMID:10378270; PMID:9182560;
    PMID:19897652; RHEA:17474; RHEA:28347; RHEA:34848; PMID:32719505; PMID:38888337;
    MetaCyc:G6862-MONOMER
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Reviewed FolE P0A6T5, FolX P0AC19 and FolM P0AFS3 reference identities
    are distinguished from experimental strains and constructs. FolE M15/pREPECHI
    without EDTA, DH5alpha pZCH assembly assays and the later synthetic tagged FolE
    are separate preparations. FolM uses N-terminal His-tagged pFolM in BL21-CodonPlus(DE3)-RIPL
    in the 2010 study; the 2003 purification host is different. FolX historical sequence
    conflicts and source-defined octamer assembly are retained without assuming every
    preparation is equivalent.
  accessed_at: '2026-12-12T05:08:22Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY0-1433; MetaCyc:FOLE-CPLX; MetaCyc:FOLXTET-CPLX; MetaCyc:GTP-CYCLOHYDRO-I-MONOMER;
    MetaCyc:H2NTPEPIM-MONOMER; MetaCyc:GTP-CYCLOHYDRO-I-RXN; MetaCyc:H2NTPEPIM-RXN;
    MetaCyc:RXN0-6367; RHEA:17473; RHEA:28346; RHEA:34847; UniProtKB:P0A6T5; UniProtKB:P0AC19;
    UniProtKB:P0AFS3; PMID:11087827; PMID:12297008; PMID:9651328; PMID:10378270; PMID:9182560;
    PMID:19897652; RHEA:17474; RHEA:28347; RHEA:34848; PMID:32719505; PMID:38888337;
    MetaCyc:G6862-MONOMER
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Original FolE biochemical and crystallographic text supports preparation-specific
    activity and zinc occupancy. All six scientific PDF pages of the 2002 oligomerization
    study were visually read, distinguishing salt-dependent SEC and mutant complementation
    from a universal native assembly claim. Complete 2010 text supports tagged FolM
    reduction and substrate/coenzyme specificity, plus JP2255 heterologous PhhA/PhhB
    tyrosine rescue. The 2020 BW25113 knockout experiment eliminates colipterins 1-4;
    cognate pBAD complementation restores major products 3 and 4. These are distinct
    genetic endpoints. The 2024 FolQ3 study supplies a separate FolE substrate-preparation
    experiment but tests dihydroneopterin triphosphate, not the missing monapterin
    substrate.
  accessed_at: '2026-12-12T05:08:22Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY0-1433; MetaCyc:FOLE-CPLX; MetaCyc:FOLXTET-CPLX; MetaCyc:GTP-CYCLOHYDRO-I-MONOMER;
    MetaCyc:H2NTPEPIM-MONOMER; MetaCyc:GTP-CYCLOHYDRO-I-RXN; MetaCyc:H2NTPEPIM-RXN;
    MetaCyc:RXN0-6367; RHEA:17473; RHEA:28346; RHEA:34847; UniProtKB:P0A6T5; UniProtKB:P0AC19;
    UniProtKB:P0AFS3; PMID:11087827; PMID:12297008; PMID:9651328; PMID:10378270; PMID:9182560;
    PMID:19897652; RHEA:17474; RHEA:28347; RHEA:34848; PMID:32719505; PMID:38888337;
    MetaCyc:G6862-MONOMER
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The dephosphorylation mechanism remains scientifically unresolved in the
    inspected sources. FolX papers from 1997-1999 remain abstract-only; exact expression
    and assay contexts are incomplete. PDB author-defined and software-defined assemblies
    differ and are not universal solution populations. Most primary figure pixels
    and separate supplements were not inspected, except the complete 2002 scientific
    PDF pages. Proposed THM recycling and arbutin inhibition in an unreviewed 2026
    preprint do not establish new catalytic edges. The 2017 resistance letter proposes
    an unmeasured flux interpretation. Local durable literature registration with
    exit 2 remains pending Drive publication.
  accessed_at: '2026-12-12T05:08:22Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/tetrahydromonapterin-biosynthesis.yaml; pages/records/MetaCyc_PWY0-1433.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T05:08:22Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 24 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/monapterin-metacyc-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T05:08:22Z'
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
  summary: Reviewed FolE P0A6T5, FolX P0AC19 and FolM P0AFS3 reference identities
    are distinguished from experimental strains and constructs. FolE M15/pREPECHI
    without EDTA, DH5alpha pZCH assembly assays and the later synthetic tagged FolE
    are separate preparations. FolM uses N-terminal His-tagged pFolM in BL21-CodonPlus(DE3)-RIPL
    in the 2010 study; the 2003 purification host is different. FolX historical sequence
    conflicts and source-defined octamer assembly are retained without assuming every
    preparation is equivalent.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY0-1433
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Three net equations and twelve material roles independently balance with
    Rhea 142 and ChEBI 255. FolE-to-FolX is the sole exact material handoff. FolX
    produces a triphosphate while FolM consumes unphosphorylated dihydromonapterin;
    the graph deliberately remains disconnected at the unassigned dephosphorylation
    step. No phosphate-release stoichiometry, phosphatase identity or complete physiological
    flux is inferred. Tetrahydromonapterin C6 stereochemistry remains unspecified
    by the selected chemical identifier.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY0-1433
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Original FolE biochemical and crystallographic text supports preparation-specific
    activity and zinc occupancy. All six scientific PDF pages of the 2002 oligomerization
    study were visually read, distinguishing salt-dependent SEC and mutant complementation
    from a universal native assembly claim. Complete 2010 text supports tagged FolM
    reduction and substrate/coenzyme specificity, plus JP2255 heterologous PhhA/PhhB
    tyrosine rescue. The 2020 BW25113 knockout experiment eliminates colipterins 1-4;
    cognate pBAD complementation restores major products 3 and 4. These are distinct
    genetic endpoints. The 2024 FolQ3 study supplies a separate FolE substrate-preparation
    experiment but tests dihydroneopterin triphosphate, not the missing monapterin
    substrate.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY0-1433
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 24 original edges, participants, reaction identifiers and taxon remain.
    Three native reaction orientations, one handoff and two assembly coefficients
    are replayed. The source hypothetical RXN0-6368 remains excluded. The two original
    protein mappings are preserved and the exact G6862-MONOMER to P0AFS3 unification
    is added. Native FolX oxidation wording and an erroneous GTP synonym are not promoted
    into the graph.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Reviewed FolE P0A6T5, FolX P0AC19 and FolM P0AFS3 reference identities
      are distinguished from experimental strains and constructs. FolE M15/pREPECHI
      without EDTA, DH5alpha pZCH assembly assays and the later synthetic tagged FolE
      are separate preparations. FolM uses N-terminal His-tagged pFolM in BL21-CodonPlus(DE3)-RIPL
      in the 2010 study; the 2003 purification host is different. FolX historical
      sequence conflicts and source-defined octamer assembly are retained without
      assuming every preparation is equivalent.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three net equations and twelve material roles independently balance with
      Rhea 142 and ChEBI 255. FolE-to-FolX is the sole exact material handoff. FolX
      produces a triphosphate while FolM consumes unphosphorylated dihydromonapterin;
      the graph deliberately remains disconnected at the unassigned dephosphorylation
      step. No phosphate-release stoichiometry, phosphatase identity or complete physiological
      flux is inferred. Tetrahydromonapterin C6 stereochemistry remains unspecified
      by the selected chemical identifier.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 24 original edges, participants, reaction identifiers and taxon remain.
      Three native reaction orientations, one handoff and two assembly coefficients
      are replayed. The source hypothetical RXN0-6368 remains excluded. The two original
      protein mappings are preserved and the exact G6862-MONOMER to P0AFS3 unification
      is added. Native FolX oxidation wording and an erroneous GTP synonym are not
      promoted into the graph.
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
  - MetaCyc:PWY0-1433
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The dephosphorylation mechanism remains scientifically unresolved in the
    inspected sources. FolX papers from 1997-1999 remain abstract-only; exact expression
    and assay contexts are incomplete. PDB author-defined and software-defined assemblies
    differ and are not universal solution populations. Most primary figure pixels
    and separate supplements were not inspected, except the complete 2002 scientific
    PDF pages. Proposed THM recycling and arbutin inhibition in an unreviewed 2026
    preprint do not establish new catalytic edges. The 2017 resistance letter proposes
    an unmeasured flux interpretation. Local durable literature registration with
    exit 2 remains pending Drive publication.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY0-1433
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-1433
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The dephosphorylation mechanism remains scientifically unresolved in the inspected
  sources. FolX papers from 1997-1999 remain abstract-only; exact expression and assay
  contexts are incomplete. PDB author-defined and software-defined assemblies differ
  and are not universal solution populations. Most primary figure pixels and separate
  supplements were not inspected, except the complete 2002 scientific PDF pages. Proposed
  THM recycling and arbutin inhibition in an unreviewed 2026 preprint do not establish
  new catalytic edges. The 2017 resistance letter proposes an unmeasured flux interpretation.
  Local durable literature registration with exit 2 remains pending Drive publication.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 48 original
  edges remain, with preparation-specific evidence added. Six reaction instances and
  24 material roles independently balance; two handoffs and four assembly coefficients
  were checked. Five prior protein mappings remain and one verified FolM mapping is
  added. The unassigned dephosphorylation mechanism remains an explicit gap, without
  an invented connecting edge. FolE metal and assembly measurements, FolX historical
  preparations, FolM tagged assays and two genetic complementation contexts remain
  distinct.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
