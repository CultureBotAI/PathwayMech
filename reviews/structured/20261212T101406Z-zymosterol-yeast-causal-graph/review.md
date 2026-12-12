# Scientific self-review of Saccharomyces cerevisiae zymosterol synthesis and C4 demethylation complex

- Review: 20261212T101406Z-zymosterol-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:38Z
- Finished UTC: 2026-12-12T10:14:06Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

122 evidence-scoped edges refine sterol chemistry, C4 assembly membership and conditional inhibition. Erg25 NAD(P) preference and the yeast electron-transfer partner remain unresolved; formal balanced donor equivalents do not complete this mechanism.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-6074-1 | data/pathways/zymosterol-biosynthesis.yaml | maintained | zymosterol biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-6074-1 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-6074-1 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-6074-1 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-6074-1 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | gomodel:YeastPathways_PWY-6074-1 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | gomodel:YeastPathways_PWY-6074-1 | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-6074-1 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-6074-1 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-6074-1 | All ten original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch62/kgx | passed | True | gomodel:YeastPathways_PWY-6074-1 | All 122 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-6074-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY-6074-1.

All five original SGD-UniProt mapping pairs remain. A separately verified 148-residue S288c Erg28 identity and the exact MetaCyc C4 demethylation assembly are added without imposing subunit stoichiometry. The 349-residue Erg26 identity respects the original correction from 329 residues. Native, GFP, HA/Myc, high-copy antibody-localization and ScErg11-6xHis preparations remain distinguishable from modern reference proteins.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY-6074-1.

Twelve activities with 73 material roles and eleven shared-intermediate connections independently balance against ChEBI. Six Erg25 reactions retain generic NAD(P) equivalents, with each NAD and NADP branch checked separately. Rhea cytochrome-b5 and CPR classes are comparison equations, not exact native yeast donor identities. The first Erg26 alpha-methyl ketosterol has direct primary support and is not equated to the unspecified Rhea methyl class. Added hydrons describe formal net chemistry, not measured assay protonation.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: gomodel:YeastPathways_PWY-6074-1.

Complete genetic and biochemical sources support the C4 pathway assignments. Microsomal Erg26 assays measure alpha-methyl ketosterol and conditional FR171456 inhibition; I50 2.2 plus or minus 0.5 micromolar is preparation-specific and is not a binding constant. Copurification supports four demethylation complex members without proving every pairwise contact, fixed stoichiometry or catalytic sufficiency. Erg25 localization uses antibody immunofluorescence, while the separate GFP experiments test Erg26, Erg27 and Erg28. Erg11 crystals directly resolve heme and distinguish the bound preparation from catalytic turnover.

### Source and graph coverage

completeness: unknown. Targets: gomodel:YeastPathways_PWY-6074-1.

All 101 original edges retain explicit dispositions. Four hydron roles, eleven chemical connections, four assembly memberships, one Erg28 location and one conditional inhibition edge give 122 edges. All twelve historical cytosolic activity exclusions and the native self-loop exclusion remain. Original references, protein mappings, exact source-role locators and balanced chemistry were checked. The graph remains evidence-limited because Erg25 donor preference and the intervening yeast redox partner are unresolved.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY-6074-1.

The 2003 Erg25 enzymology full text could not be inspected; its abstract does not specify the measured donor conditions. Generic NAD(P) equivalents cannot identify a terminal protein partner. Some primary papers remain abstract-only or web-derived, with figure-reading scope recorded separately. Erg25 metal occupancy, ER lumen topology, fixed complex stoichiometry, compulsory channeling and whole-cell flux remain unestablished. Printed conflicting assay concentrations and residue labels in the inhibitor paper are retained as source limitations.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-6074-1.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### erg25-redox-donor: Yeast Erg25 donor specificity and terminal redox partner remain unresolved

major / open / confirmed; issue key: zymosterol-yeast-20261212-erg25-donor.

The native model uses generic NAD(P) reducing equivalents, while the compared Rhea reactions use cytochrome-b5 classes. Inspected yeast primary evidence establishes methyl oxidation but does not justify identifying a terminal donor protein or choosing NADH versus NADPH for all six modeled steps. PMID12880870 full experimental conditions remain unavailable.

## Recommended Actions And Acceptance Checks

### resolve-erg25-redox-donor

Inspect full yeast Erg25 enzymology and direct redox-partner reconstitution or genetic-biochemical evidence; refine donor identities and states only where exact primary support is available, preserving the current review history.

- Verify exact yeast catalyst, donor protein or coenzyme, redox states, substrate scope and assay conditions.
- Update through native curation/history, regenerate projections, pass required gates and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY-6074-1; UniProtKB:P53045; UniProtKB:P10614; UniProtKB:Q12452; UniProtKB:P32462; UniProtKB:P53199; RHEA:18561; RHEA:25286; RHEA:33459; RHEA:36379; RHEA:46472; RHEA:46476; RHEA:46480; RHEA:47060; RHEA:47064; RHEA:47068; RHEA:47160; RHEA:47164; PMID:8552601; PMID:8663358; PMID:12880870; PMID:12119386; PMID:10535978; PMID:12842197; PMID:9811880; PMID:26456460; PMID:11279045; PMID:1418625; PMID:8125337; PMID:24613931; MetaCyc:CPLX3O-272; MetaCyc:YGR060W-MONOMER; MetaCyc:YGL001C-MONOMER; MetaCyc:YLR100W-MONOMER; MetaCyc:MONOMER3O-271; UniProtKB:P40030; CHEBI:88298; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Twelve activities with 73 material roles and eleven shared-intermediate connections independently balance against ChEBI. Six Erg25 reactions retain generic NAD(P) equivalents, with each NAD and NADP branch checked separately. Rhea cytochrome-b5 and CPR classes are comparison equations, not exact native yeast donor identities. The first Erg26 alpha-methyl ketosterol has direct primary support and is not equated to the unspecified Rhea methyl class. Added hydrons describe formal net chemistry, not measured assay protonation. |
| identity | gomodel:YeastPathways_PWY-6074-1; UniProtKB:P53045; UniProtKB:P10614; UniProtKB:Q12452; UniProtKB:P32462; UniProtKB:P53199; RHEA:18561; RHEA:25286; RHEA:33459; RHEA:36379; RHEA:46472; RHEA:46476; RHEA:46480; RHEA:47060; RHEA:47064; RHEA:47068; RHEA:47160; RHEA:47164; PMID:8552601; PMID:8663358; PMID:12880870; PMID:12119386; PMID:10535978; PMID:12842197; PMID:9811880; PMID:26456460; PMID:11279045; PMID:1418625; PMID:8125337; PMID:24613931; MetaCyc:CPLX3O-272; MetaCyc:YGR060W-MONOMER; MetaCyc:YGL001C-MONOMER; MetaCyc:YLR100W-MONOMER; MetaCyc:MONOMER3O-271; UniProtKB:P40030; CHEBI:88298; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | All five original SGD-UniProt mapping pairs remain. A separately verified 148-residue S288c Erg28 identity and the exact MetaCyc C4 demethylation assembly are added without imposing subunit stoichiometry. The 349-residue Erg26 identity respects the original correction from 329 residues. Native, GFP, HA/Myc, high-copy antibody-localization and ScErg11-6xHis preparations remain distinguishable from modern reference proteins. |
| primary | gomodel:YeastPathways_PWY-6074-1; UniProtKB:P53045; UniProtKB:P10614; UniProtKB:Q12452; UniProtKB:P32462; UniProtKB:P53199; RHEA:18561; RHEA:25286; RHEA:33459; RHEA:36379; RHEA:46472; RHEA:46476; RHEA:46480; RHEA:47060; RHEA:47064; RHEA:47068; RHEA:47160; RHEA:47164; PMID:8552601; PMID:8663358; PMID:12880870; PMID:12119386; PMID:10535978; PMID:12842197; PMID:9811880; PMID:26456460; PMID:11279045; PMID:1418625; PMID:8125337; PMID:24613931; MetaCyc:CPLX3O-272; MetaCyc:YGR060W-MONOMER; MetaCyc:YGL001C-MONOMER; MetaCyc:YLR100W-MONOMER; MetaCyc:MONOMER3O-271; UniProtKB:P40030; CHEBI:88298; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete genetic and biochemical sources support the C4 pathway assignments. Microsomal Erg26 assays measure alpha-methyl ketosterol and conditional FR171456 inhibition; I50 2.2 plus or minus 0.5 micromolar is preparation-specific and is not a binding constant. Copurification supports four demethylation complex members without proving every pairwise contact, fixed stoichiometry or catalytic sufficiency. Erg25 localization uses antibody immunofluorescence, while the separate GFP experiments test Erg26, Erg27 and Erg28. Erg11 crystals directly resolve heme and distinguish the bound preparation from catalytic turnover. |
| boundaries | gomodel:YeastPathways_PWY-6074-1; UniProtKB:P53045; UniProtKB:P10614; UniProtKB:Q12452; UniProtKB:P32462; UniProtKB:P53199; RHEA:18561; RHEA:25286; RHEA:33459; RHEA:36379; RHEA:46472; RHEA:46476; RHEA:46480; RHEA:47060; RHEA:47064; RHEA:47068; RHEA:47160; RHEA:47164; PMID:8552601; PMID:8663358; PMID:12880870; PMID:12119386; PMID:10535978; PMID:12842197; PMID:9811880; PMID:26456460; PMID:11279045; PMID:1418625; PMID:8125337; PMID:24613931; MetaCyc:CPLX3O-272; MetaCyc:YGR060W-MONOMER; MetaCyc:YGL001C-MONOMER; MetaCyc:YLR100W-MONOMER; MetaCyc:MONOMER3O-271; UniProtKB:P40030; CHEBI:88298; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The 2003 Erg25 enzymology full text could not be inspected; its abstract does not specify the measured donor conditions. Generic NAD(P) equivalents cannot identify a terminal protein partner. Some primary papers remain abstract-only or web-derived, with figure-reading scope recorded separately. Erg25 metal occupancy, ER lumen topology, fixed complex stoichiometry, compulsory channeling and whole-cell flux remain unestablished. Printed conflicting assay concentrations and residue labels in the inhibitor paper are retained as source limitations. |
| projection | data/pathways/zymosterol-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY-6074-1.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 122 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/zymosterol-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 2003 Erg25 enzymology full text could not be inspected; its abstract does not specify the measured donor conditions. Generic NAD(P) equivalents cannot identify a terminal protein partner. Some primary papers remain abstract-only or web-derived, with figure-reading scope recorded separately. Erg25 metal occupancy, ER lumen topology, fixed complex stoichiometry, compulsory channeling and whole-cell flux remain unestablished. Printed conflicting assay concentrations and residue labels in the inhibitor paper are retained as source limitations.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 169 edges include 99 material roles and fifteen chemical handoffs. Seventeen activities balance independently, with separate NAD and NADP branches for six generic Erg25 equations. Four C4 assembly memberships, an Erg28 location and conditional FR171456 inhibition have scoped primary evidence. All ten original mappings and historical activity-location exclusions remain. Erg25 donor specificity and the yeast redox partner remain a needs-curation finding.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T101406Z-zymosterol-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae zymosterol synthesis and
  C4 demethylation complex
started_at: '2026-12-12T09:27:38Z'
finished_at: '2026-12-12T10:14:06Z'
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
summary: 122 evidence-scoped edges refine sterol chemistry, C4 assembly membership
  and conditional inhibition. Erg25 NAD(P) preference and the yeast electron-transfer
  partner remain unresolved; formal balanced donor equivalents do not complete this
  mechanism.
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
  - path: data/pathways/zymosterol-biosynthesis.yaml
    sha256: 47d23c442ffb82fe5258cd62109da21ebcfc1c6d741f58e87925ae8ce97bf11c
    role: target
  - path: research/causal_graphs/2026-12-10/sixty-second-batch-authority-additions.json
    sha256: dabd5e0a01e7818744dfb703a0977723f14d4d081317016bb470b982fee26794
    role: context
  - path: research/causal_graphs/2026-12-10/zymosterol-yeast-sources.json
    sha256: 2d5d19315079dbe8be01e00bea9f1fdb88c817f8d5e3c497f96448af9c31615a
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-6074-1
  path: data/pathways/zymosterol-biosynthesis.yaml
  label: zymosterol biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/zymosterol-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-6074-1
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
  - gomodel:YeastPathways_PWY-6074-1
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
  - gomodel:YeastPathways_PWY-6074-1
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
  - gomodel:YeastPathways_PWY-6074-1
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
  - gomodel:YeastPathways_PWY-6074-1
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
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All ten original mapping pairs preserved; all unrelated parsed export rows
    preserved.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch62/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch62/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 122 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY-6074-1; UniProtKB:P53045; UniProtKB:P10614;
    UniProtKB:Q12452; UniProtKB:P32462; UniProtKB:P53199; RHEA:18561; RHEA:25286;
    RHEA:33459; RHEA:36379; RHEA:46472; RHEA:46476; RHEA:46480; RHEA:47060; RHEA:47064;
    RHEA:47068; RHEA:47160; RHEA:47164; PMID:8552601; PMID:8663358; PMID:12880870;
    PMID:12119386; PMID:10535978; PMID:12842197; PMID:9811880; PMID:26456460; PMID:11279045;
    PMID:1418625; PMID:8125337; PMID:24613931; MetaCyc:CPLX3O-272; MetaCyc:YGR060W-MONOMER;
    MetaCyc:YGL001C-MONOMER; MetaCyc:YLR100W-MONOMER; MetaCyc:MONOMER3O-271; UniProtKB:P40030;
    CHEBI:88298
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Twelve activities with 73 material roles and eleven shared-intermediate
    connections independently balance against ChEBI. Six Erg25 reactions retain generic
    NAD(P) equivalents, with each NAD and NADP branch checked separately. Rhea cytochrome-b5
    and CPR classes are comparison equations, not exact native yeast donor identities.
    The first Erg26 alpha-methyl ketosterol has direct primary support and is not
    equated to the unspecified Rhea methyl class. Added hydrons describe formal net
    chemistry, not measured assay protonation.
  accessed_at: '2026-12-12T10:14:06Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY-6074-1; UniProtKB:P53045; UniProtKB:P10614;
    UniProtKB:Q12452; UniProtKB:P32462; UniProtKB:P53199; RHEA:18561; RHEA:25286;
    RHEA:33459; RHEA:36379; RHEA:46472; RHEA:46476; RHEA:46480; RHEA:47060; RHEA:47064;
    RHEA:47068; RHEA:47160; RHEA:47164; PMID:8552601; PMID:8663358; PMID:12880870;
    PMID:12119386; PMID:10535978; PMID:12842197; PMID:9811880; PMID:26456460; PMID:11279045;
    PMID:1418625; PMID:8125337; PMID:24613931; MetaCyc:CPLX3O-272; MetaCyc:YGR060W-MONOMER;
    MetaCyc:YGL001C-MONOMER; MetaCyc:YLR100W-MONOMER; MetaCyc:MONOMER3O-271; UniProtKB:P40030;
    CHEBI:88298
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: All five original SGD-UniProt mapping pairs remain. A separately verified
    148-residue S288c Erg28 identity and the exact MetaCyc C4 demethylation assembly
    are added without imposing subunit stoichiometry. The 349-residue Erg26 identity
    respects the original correction from 329 residues. Native, GFP, HA/Myc, high-copy
    antibody-localization and ScErg11-6xHis preparations remain distinguishable from
    modern reference proteins.
  accessed_at: '2026-12-12T10:14:06Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-6074-1; UniProtKB:P53045; UniProtKB:P10614;
    UniProtKB:Q12452; UniProtKB:P32462; UniProtKB:P53199; RHEA:18561; RHEA:25286;
    RHEA:33459; RHEA:36379; RHEA:46472; RHEA:46476; RHEA:46480; RHEA:47060; RHEA:47064;
    RHEA:47068; RHEA:47160; RHEA:47164; PMID:8552601; PMID:8663358; PMID:12880870;
    PMID:12119386; PMID:10535978; PMID:12842197; PMID:9811880; PMID:26456460; PMID:11279045;
    PMID:1418625; PMID:8125337; PMID:24613931; MetaCyc:CPLX3O-272; MetaCyc:YGR060W-MONOMER;
    MetaCyc:YGL001C-MONOMER; MetaCyc:YLR100W-MONOMER; MetaCyc:MONOMER3O-271; UniProtKB:P40030;
    CHEBI:88298
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete genetic and biochemical sources support the C4 pathway assignments.
    Microsomal Erg26 assays measure alpha-methyl ketosterol and conditional FR171456
    inhibition; I50 2.2 plus or minus 0.5 micromolar is preparation-specific and is
    not a binding constant. Copurification supports four demethylation complex members
    without proving every pairwise contact, fixed stoichiometry or catalytic sufficiency.
    Erg25 localization uses antibody immunofluorescence, while the separate GFP experiments
    test Erg26, Erg27 and Erg28. Erg11 crystals directly resolve heme and distinguish
    the bound preparation from catalytic turnover.
  accessed_at: '2026-12-12T10:14:06Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-6074-1; UniProtKB:P53045; UniProtKB:P10614;
    UniProtKB:Q12452; UniProtKB:P32462; UniProtKB:P53199; RHEA:18561; RHEA:25286;
    RHEA:33459; RHEA:36379; RHEA:46472; RHEA:46476; RHEA:46480; RHEA:47060; RHEA:47064;
    RHEA:47068; RHEA:47160; RHEA:47164; PMID:8552601; PMID:8663358; PMID:12880870;
    PMID:12119386; PMID:10535978; PMID:12842197; PMID:9811880; PMID:26456460; PMID:11279045;
    PMID:1418625; PMID:8125337; PMID:24613931; MetaCyc:CPLX3O-272; MetaCyc:YGR060W-MONOMER;
    MetaCyc:YGL001C-MONOMER; MetaCyc:YLR100W-MONOMER; MetaCyc:MONOMER3O-271; UniProtKB:P40030;
    CHEBI:88298
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The 2003 Erg25 enzymology full text could not be inspected; its abstract
    does not specify the measured donor conditions. Generic NAD(P) equivalents cannot
    identify a terminal protein partner. Some primary papers remain abstract-only
    or web-derived, with figure-reading scope recorded separately. Erg25 metal occupancy,
    ER lumen topology, fixed complex stoichiometry, compulsory channeling and whole-cell
    flux remain unestablished. Printed conflicting assay concentrations and residue
    labels in the inhibitor paper are retained as source limitations.
  accessed_at: '2026-12-12T10:14:06Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/zymosterol-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY-6074-1.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:14:06Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 122 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/zymosterol-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T10:14:06Z'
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
  summary: All five original SGD-UniProt mapping pairs remain. A separately verified
    148-residue S288c Erg28 identity and the exact MetaCyc C4 demethylation assembly
    are added without imposing subunit stoichiometry. The 349-residue Erg26 identity
    respects the original correction from 329 residues. Native, GFP, HA/Myc, high-copy
    antibody-localization and ScErg11-6xHis preparations remain distinguishable from
    modern reference proteins.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Twelve activities with 73 material roles and eleven shared-intermediate
    connections independently balance against ChEBI. Six Erg25 reactions retain generic
    NAD(P) equivalents, with each NAD and NADP branch checked separately. Rhea cytochrome-b5
    and CPR classes are comparison equations, not exact native yeast donor identities.
    The first Erg26 alpha-methyl ketosterol has direct primary support and is not
    equated to the unspecified Rhea methyl class. Added hydrons describe formal net
    chemistry, not measured assay protonation.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Complete genetic and biochemical sources support the C4 pathway assignments.
    Microsomal Erg26 assays measure alpha-methyl ketosterol and conditional FR171456
    inhibition; I50 2.2 plus or minus 0.5 micromolar is preparation-specific and is
    not a binding constant. Copurification supports four demethylation complex members
    without proving every pairwise contact, fixed stoichiometry or catalytic sufficiency.
    Erg25 localization uses antibody immunofluorescence, while the separate GFP experiments
    test Erg26, Erg27 and Erg28. Erg11 crystals directly resolve heme and distinguish
    the bound preparation from catalytic turnover.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: All 101 original edges retain explicit dispositions. Four hydron roles,
    eleven chemical connections, four assembly memberships, one Erg28 location and
    one conditional inhibition edge give 122 edges. All twelve historical cytosolic
    activity exclusions and the native self-loop exclusion remain. Original references,
    protein mappings, exact source-role locators and balanced chemistry were checked.
    The graph remains evidence-limited because Erg25 donor preference and the intervening
    yeast redox partner are unresolved.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: All five original SGD-UniProt mapping pairs remain. A separately verified
      148-residue S288c Erg28 identity and the exact MetaCyc C4 demethylation assembly
      are added without imposing subunit stoichiometry. The 349-residue Erg26 identity
      respects the original correction from 329 residues. Native, GFP, HA/Myc, high-copy
      antibody-localization and ScErg11-6xHis preparations remain distinguishable
      from modern reference proteins.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Twelve activities with 73 material roles and eleven shared-intermediate
      connections independently balance against ChEBI. Six Erg25 reactions retain
      generic NAD(P) equivalents, with each NAD and NADP branch checked separately.
      Rhea cytochrome-b5 and CPR classes are comparison equations, not exact native
      yeast donor identities. The first Erg26 alpha-methyl ketosterol has direct primary
      support and is not equated to the unspecified Rhea methyl class. Added hydrons
      describe formal net chemistry, not measured assay protonation.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 101 original edges retain explicit dispositions. Four hydron roles,
      eleven chemical connections, four assembly memberships, one Erg28 location and
      one conditional inhibition edge give 122 edges. All twelve historical cytosolic
      activity exclusions and the native self-loop exclusion remain. Original references,
      protein mappings, exact source-role locators and balanced chemistry were checked.
      The graph remains evidence-limited because Erg25 donor preference and the intervening
      yeast redox partner are unresolved.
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
  - gomodel:YeastPathways_PWY-6074-1
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The 2003 Erg25 enzymology full text could not be inspected; its abstract
    does not specify the measured donor conditions. Generic NAD(P) equivalents cannot
    identify a terminal protein partner. Some primary papers remain abstract-only
    or web-derived, with figure-reading scope recorded separately. Erg25 metal occupancy,
    ER lumen topology, fixed complex stoichiometry, compulsory channeling and whole-cell
    flux remain unestablished. Printed conflicting assay concentrations and residue
    labels in the inhibitor paper are retained as source limitations.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
  evidence_ids:
  - projection
findings:
- finding_id: erg25-redox-donor
  issue_key: zymosterol-yeast-20261212-erg25-donor
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Yeast Erg25 donor specificity and terminal redox partner remain unresolved
  description: The native model uses generic NAD(P) reducing equivalents, while the
    compared Rhea reactions use cytochrome-b5 classes. Inspected yeast primary evidence
    establishes methyl oxidation but does not justify identifying a terminal donor
    protein or choosing NADH versus NADPH for all six modeled steps. PMID12880870
    full experimental conditions remain unavailable.
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  normalization_reason: A balanced formal net equation and a carrier-class comparison
    cannot establish organism-specific donor identity or preference.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/zymosterol-biosynthesis.yaml
    role: maintained pathway record
actions:
- action_id: resolve-erg25-redox-donor
  description: Inspect full yeast Erg25 enzymology and direct redox-partner reconstitution
    or genetic-biochemical evidence; refine donor identities and states only where
    exact primary support is available, preserving the current review history.
  finding_ids:
  - erg25-redox-donor
  target_ids:
  - gomodel:YeastPathways_PWY-6074-1
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/zymosterol-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast catalyst, donor protein or coenzyme, redox states, substrate
    scope and assay conditions.
  - Update through native curation/history, regenerate projections, pass required
    gates and save a successor scientific assessment.
limitations:
- Agent self-review, not independent or human approval.
- The 2003 Erg25 enzymology full text could not be inspected; its abstract does not
  specify the measured donor conditions. Generic NAD(P) equivalents cannot identify
  a terminal protein partner. Some primary papers remain abstract-only or web-derived,
  with figure-reading scope recorded separately. Erg25 metal occupancy, ER lumen topology,
  fixed complex stoichiometry, compulsory channeling and whole-cell flux remain unestablished.
  Printed conflicting assay concentrations and residue labels in the inhibitor paper
  are retained as source limitations.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 169 edges include 99
  material roles and fifteen chemical handoffs. Seventeen activities balance independently,
  with separate NAD and NADP branches for six generic Erg25 equations. Four C4 assembly
  memberships, an Erg28 location and conditional FR171456 inhibition have scoped primary
  evidence. All ten original mappings and historical activity-location exclusions
  remain. Erg25 donor specificity and the yeast redox partner remain a needs-curation
  finding.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
