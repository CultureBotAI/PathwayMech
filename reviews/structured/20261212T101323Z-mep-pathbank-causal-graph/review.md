# Scientific self-review of PathBank E. coli MEP pathway with an unresolved IspH donor representation

- Review: 20261212T101323Z-mep-pathbank-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T09:27:25Z
- Finished UTC: 2026-12-12T10:13:23Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

97 evidence-scoped edges improve the MEP pathway backbone and conditional IspF regulation. Two IspH donor projections remain incomplete and are not counted as a fully resolved graph.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 360e3121917390698bf60c4e4e1f37e21735f9e1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0000991 | data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml | maintained | Secondary Metabolites: Isoprenoid Biosynthesis (Nonmevalonate Pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0000991 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-identifiers | passed | True | PathBank:SMP0000991 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate-history | passed | True | PathBank:SMP0000991 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just check-pages | passed | True | PathBank:SMP0000991 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just validate | passed | True | PathBank:SMP0000991 | Repository-wide gate passed; scientific claims assessed separately. Executed at 729b5c801a36f71f13f95fa0ed4617d5baa486e3; applicable at 360e3121917390698bf60c4e4e1f37e21735f9e1 because only two corpus test files changed. Original gate inputs and logs are retained. |
| just test | passed | True | PathBank:SMP0000991 | ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) =========== |
| just lint | passed | True | PathBank:SMP0000991 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0000991 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0000991 | All nine original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch59/kgx | passed | True | PathBank:SMP0000991 | All 97 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0000991 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: PathBank:SMP0000991.

Eight exact reviewed E. coli K-12 proteins are distinguished from LJ110/W3110 Dxs, XL1-Blue IspE and N-His6 IspF, BL21(DE3) C-His6 IspF and MalE-IspG/IspH preparations. Reference organism fields are not assay taxa. Native Idi has a Bacteria taxon assertion; the exact UniProt example is K-12. Six PathBank component multiplicities remain source-specific; inferred IspE homodimer annotation does not establish a universal native assembly.

### Balanced chemistry and material handoffs

graph: supported. Targets: PathBank:SMP0000991.

Nine exact directed Rhea source equations formally balance against ChEBI 255. The graph contains 39 material-role edges and seven complete equations, including both whole-flavodoxin IspG states. Two IspH equations remain chemical-side projections: the four ferredoxin roles in the issued source families are omitted because inspected E. coli assays use FldA/Fpr/NADPH or deazaflavin. Eight shared-intermediate handoffs and nine explicit memberships are supported; no complete nine-reaction stoichiometric graph is claimed.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: PathBank:SMP0000991.

Full or focused primary Methods/Results support Dxs condensation, IspE phosphorylation, IspF cyclic diphosphate formation and both IspH products. Purified His-tag IspH in the 2002 feeding study was used for antibodies, not a direct enzyme assay. The 2003 MalE-IspH deazaflavin assay was anaerobic, while FldA/Fpr/NADPH Method B was explicitly aerobic. Five original IspF figures support MEP activation and FDP inhibition conditional on added MEP in the C-His6 preparation; no in-cell feedback or allosteric binding site is established.

### Source and graph coverage

completeness: unknown. Targets: PathBank:SMP0000991.

All 92 baseline edges have dispositions. Eight unsupported temporal edges are removed while eight handoffs remain. Two carrier roles, nine memberships and two conditional regulation edges yield 97 edges. Six component coefficients and seven modeled-complex catalytic edges retain their source scope; three cytosol wrappers and all eight original mappings remain. The native file has no nextStep relation.

### Remaining source and physiological limits

evidence: unknown. Targets: PathBank:SMP0000991.

The physiological IspH carrier and corresponding source-compatible complete graph equation remain unresolved. Direct flavodoxin-supported assays cannot be rewritten as physiological ferredoxin evidence. Six primary papers remain indexed-abstract only; full construct sequences and universal oligomeric states are not inferred. IspF commercial FDP stereochemistry, intracellular feedback strength and supplemental data remain unresolved. Formal source balance, selected direction and preparation-specific product ratios do not establish native flux or elementary intermediates.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0000991.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### isph-donor-representation: IspH donor identity and complete source-compatible equation remain unresolved

major / open / confirmed; issue key: mep-pathbank-20261211-isph-donor.

The issued IspH Rhea families use two generic ferredoxin states, whereas inspected E. coli assays use flavodoxin/Fpr/NADPH or artificial deazaflavin. The four donor roles are omitted explicitly. This is an evidence/representation gap, not evidence that E. coli lacks IspH activity.

## Recommended Actions And Acceptance Checks

### resolve-isph-donor

Inspect direct E. coli IspH donor-state and stoichiometry evidence, then represent a complete supported source-compatible equation or a clearly distinct verified local reaction context while preserving issued Rhea identities. Do not equate flavodoxin with ferredoxin or infer in-cell donor use from artificial reduction.

- Verify exact electron donor states, coefficients, protein preparation and organism against inspected primary evidence.
- Record any supported refinement through native curation/history, regenerate projections, pass required gates and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | PathBank:SMP0000991; RHEA:12606; RHEA:13719; RHEA:13430; RHEA:18438; RHEA:23865; RHEA:43606; RHEA:24490; RHEA:24827; RHEA:23285; UniProtKB:P77488; UniProtKB:P45568; UniProtKB:Q46893; UniProtKB:P62615; UniProtKB:P62617; UniProtKB:P62620; UniProtKB:P62623; UniProtKB:Q46822; PMID:11818558; PMID:12571359; RHEA:12605; RHEA:13429; RHEA:13717; RHEA:18437; RHEA:23284; RHEA:23864; RHEA:24488; RHEA:24825; RHEA:43604; PMID:22839733; PMID:9707569; PMID:10518523; PMID:10655484; PMID:10694574; PMID:10419945; PMID:16268586; PMID:15978585; PMID:12706830; PMID:9371765; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Nine exact directed Rhea source equations formally balance against ChEBI 255. The graph contains 39 material-role edges and seven complete equations, including both whole-flavodoxin IspG states. Two IspH equations remain chemical-side projections: the four ferredoxin roles in the issued source families are omitted because inspected E. coli assays use FldA/Fpr/NADPH or deazaflavin. Eight shared-intermediate handoffs and nine explicit memberships are supported; no complete nine-reaction stoichiometric graph is claimed. |
| identity | PathBank:SMP0000991; RHEA:12606; RHEA:13719; RHEA:13430; RHEA:18438; RHEA:23865; RHEA:43606; RHEA:24490; RHEA:24827; RHEA:23285; UniProtKB:P77488; UniProtKB:P45568; UniProtKB:Q46893; UniProtKB:P62615; UniProtKB:P62617; UniProtKB:P62620; UniProtKB:P62623; UniProtKB:Q46822; PMID:11818558; PMID:12571359; RHEA:12605; RHEA:13429; RHEA:13717; RHEA:18437; RHEA:23284; RHEA:23864; RHEA:24488; RHEA:24825; RHEA:43604; PMID:22839733; PMID:9707569; PMID:10518523; PMID:10655484; PMID:10694574; PMID:10419945; PMID:16268586; PMID:15978585; PMID:12706830; PMID:9371765; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Eight exact reviewed E. coli K-12 proteins are distinguished from LJ110/W3110 Dxs, XL1-Blue IspE and N-His6 IspF, BL21(DE3) C-His6 IspF and MalE-IspG/IspH preparations. Reference organism fields are not assay taxa. Native Idi has a Bacteria taxon assertion; the exact UniProt example is K-12. Six PathBank component multiplicities remain source-specific; inferred IspE homodimer annotation does not establish a universal native assembly. |
| primary | PathBank:SMP0000991; RHEA:12606; RHEA:13719; RHEA:13430; RHEA:18438; RHEA:23865; RHEA:43606; RHEA:24490; RHEA:24827; RHEA:23285; UniProtKB:P77488; UniProtKB:P45568; UniProtKB:Q46893; UniProtKB:P62615; UniProtKB:P62617; UniProtKB:P62620; UniProtKB:P62623; UniProtKB:Q46822; PMID:11818558; PMID:12571359; RHEA:12605; RHEA:13429; RHEA:13717; RHEA:18437; RHEA:23284; RHEA:23864; RHEA:24488; RHEA:24825; RHEA:43604; PMID:22839733; PMID:9707569; PMID:10518523; PMID:10655484; PMID:10694574; PMID:10419945; PMID:16268586; PMID:15978585; PMID:12706830; PMID:9371765; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Full or focused primary Methods/Results support Dxs condensation, IspE phosphorylation, IspF cyclic diphosphate formation and both IspH products. Purified His-tag IspH in the 2002 feeding study was used for antibodies, not a direct enzyme assay. The 2003 MalE-IspH deazaflavin assay was anaerobic, while FldA/Fpr/NADPH Method B was explicitly aerobic. Five original IspF figures support MEP activation and FDP inhibition conditional on added MEP in the C-His6 preparation; no in-cell feedback or allosteric binding site is established. |
| boundaries | PathBank:SMP0000991; RHEA:12606; RHEA:13719; RHEA:13430; RHEA:18438; RHEA:23865; RHEA:43606; RHEA:24490; RHEA:24827; RHEA:23285; UniProtKB:P77488; UniProtKB:P45568; UniProtKB:Q46893; UniProtKB:P62615; UniProtKB:P62617; UniProtKB:P62620; UniProtKB:P62623; UniProtKB:Q46822; PMID:11818558; PMID:12571359; RHEA:12605; RHEA:13429; RHEA:13717; RHEA:18437; RHEA:23284; RHEA:23864; RHEA:24488; RHEA:24825; RHEA:43604; PMID:22839733; PMID:9707569; PMID:10518523; PMID:10655484; PMID:10694574; PMID:10419945; PMID:16268586; PMID:15978585; PMID:12706830; PMID:9371765; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The physiological IspH carrier and corresponding source-compatible complete graph equation remain unresolved. Direct flavodoxin-supported assays cannot be rewritten as physiological ferredoxin evidence. Six primary papers remain indexed-abstract only; full construct sequences and universal oligomeric states are not inferred. IspF commercial FDP stereochemistry, intracellular feedback strength and supplemental data remain unresolved. Formal source balance, selected direction and preparation-specific product ratios do not establish native flux or elementary intermediates. |
| projection | data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml; pages/records/PathBank_SMP0000991.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 97 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mep-pathbank-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The physiological IspH carrier and corresponding source-compatible complete graph equation remain unresolved. Direct flavodoxin-supported assays cannot be rewritten as physiological ferredoxin evidence. Six primary papers remain indexed-abstract only; full construct sequences and universal oligomeric states are not inferred. IspF commercial FDP stereochemistry, intracellular feedback strength and supplemental data remain unresolved. Formal source balance, selected direction and preparation-specific product ratios do not establish native flux or elementary intermediates.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 178 final edges include 78 material roles, 16 handoffs, 18 memberships and six source-specific assembly coefficients. Seven complete graph equations and two explicitly partial IspH equations per record are distinguished from nine balanced source comparison equations. Eight unsupported PathBank temporal assertions are removed; conditional MEP activation and FDP inhibition of IspF retain their assay scope. All nine mappings remain. The IspH donor representation remains an open finding in each record.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T101323Z-mep-pathbank-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of PathBank E. coli MEP pathway with an unresolved IspH
  donor representation
started_at: '2026-12-12T09:27:25Z'
finished_at: '2026-12-12T10:13:23Z'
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
summary: 97 evidence-scoped edges improve the MEP pathway backbone and conditional
  IspF regulation. Two IspH donor projections remain incomplete and are not counted
  as a fully resolved graph.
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
  - path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
    sha256: ccfd822556aab7fe1117032828e290ad8b1988c9ba8f1e37e193152b927b0a06
    role: target
  - path: research/causal_graphs/2026-12-10/fifty-ninth-batch-authority-additions.json
    sha256: 0975fa9d84fed88524666d33366f100aa3ad547895e100ce38f0d3e21e68a3f1
    role: context
  - path: research/causal_graphs/2026-12-10/mep-pathbank-sources.json
    sha256: b047a1381b95ecc0a9972c0b4dd0fc71f3c1acf6f68046841d7172148943a0e6
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: PathBank:SMP0000991
  path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
  label: 'Secondary Metabolites: Isoprenoid Biosynthesis (Nonmevalonate Pathway)'
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0000991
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
  - PathBank:SMP0000991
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
  - PathBank:SMP0000991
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
  - PathBank:SMP0000991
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
  - PathBank:SMP0000991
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
  - PathBank:SMP0000991
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2449.38s (0:40:49) ===========
  target_ids:
  - PathBank:SMP0000991
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0000991
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0000991
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All nine original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - PathBank:SMP0000991
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch59/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch59/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 97 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0000991
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0000991
evidence:
- evidence_id: native
  kind: database
  reference: PathBank:SMP0000991; RHEA:12606; RHEA:13719; RHEA:13430; RHEA:18438;
    RHEA:23865; RHEA:43606; RHEA:24490; RHEA:24827; RHEA:23285; UniProtKB:P77488;
    UniProtKB:P45568; UniProtKB:Q46893; UniProtKB:P62615; UniProtKB:P62617; UniProtKB:P62620;
    UniProtKB:P62623; UniProtKB:Q46822; PMID:11818558; PMID:12571359; RHEA:12605;
    RHEA:13429; RHEA:13717; RHEA:18437; RHEA:23284; RHEA:23864; RHEA:24488; RHEA:24825;
    RHEA:43604; PMID:22839733; PMID:9707569; PMID:10518523; PMID:10655484; PMID:10694574;
    PMID:10419945; PMID:16268586; PMID:15978585; PMID:12706830; PMID:9371765
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: 'Nine exact directed Rhea source equations formally balance against ChEBI
    255. The graph contains 39 material-role edges and seven complete equations, including
    both whole-flavodoxin IspG states. Two IspH equations remain chemical-side projections:
    the four ferredoxin roles in the issued source families are omitted because inspected
    E. coli assays use FldA/Fpr/NADPH or deazaflavin. Eight shared-intermediate handoffs
    and nine explicit memberships are supported; no complete nine-reaction stoichiometric
    graph is claimed.'
  accessed_at: '2026-12-12T10:13:23Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: PathBank:SMP0000991; RHEA:12606; RHEA:13719; RHEA:13430; RHEA:18438;
    RHEA:23865; RHEA:43606; RHEA:24490; RHEA:24827; RHEA:23285; UniProtKB:P77488;
    UniProtKB:P45568; UniProtKB:Q46893; UniProtKB:P62615; UniProtKB:P62617; UniProtKB:P62620;
    UniProtKB:P62623; UniProtKB:Q46822; PMID:11818558; PMID:12571359; RHEA:12605;
    RHEA:13429; RHEA:13717; RHEA:18437; RHEA:23284; RHEA:23864; RHEA:24488; RHEA:24825;
    RHEA:43604; PMID:22839733; PMID:9707569; PMID:10518523; PMID:10655484; PMID:10694574;
    PMID:10419945; PMID:16268586; PMID:15978585; PMID:12706830; PMID:9371765
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Eight exact reviewed E. coli K-12 proteins are distinguished from LJ110/W3110
    Dxs, XL1-Blue IspE and N-His6 IspF, BL21(DE3) C-His6 IspF and MalE-IspG/IspH preparations.
    Reference organism fields are not assay taxa. Native Idi has a Bacteria taxon
    assertion; the exact UniProt example is K-12. Six PathBank component multiplicities
    remain source-specific; inferred IspE homodimer annotation does not establish
    a universal native assembly.
  accessed_at: '2026-12-12T10:13:23Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PathBank:SMP0000991; RHEA:12606; RHEA:13719; RHEA:13430; RHEA:18438;
    RHEA:23865; RHEA:43606; RHEA:24490; RHEA:24827; RHEA:23285; UniProtKB:P77488;
    UniProtKB:P45568; UniProtKB:Q46893; UniProtKB:P62615; UniProtKB:P62617; UniProtKB:P62620;
    UniProtKB:P62623; UniProtKB:Q46822; PMID:11818558; PMID:12571359; RHEA:12605;
    RHEA:13429; RHEA:13717; RHEA:18437; RHEA:23284; RHEA:23864; RHEA:24488; RHEA:24825;
    RHEA:43604; PMID:22839733; PMID:9707569; PMID:10518523; PMID:10655484; PMID:10694574;
    PMID:10419945; PMID:16268586; PMID:15978585; PMID:12706830; PMID:9371765
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Full or focused primary Methods/Results support Dxs condensation, IspE
    phosphorylation, IspF cyclic diphosphate formation and both IspH products. Purified
    His-tag IspH in the 2002 feeding study was used for antibodies, not a direct enzyme
    assay. The 2003 MalE-IspH deazaflavin assay was anaerobic, while FldA/Fpr/NADPH
    Method B was explicitly aerobic. Five original IspF figures support MEP activation
    and FDP inhibition conditional on added MEP in the C-His6 preparation; no in-cell
    feedback or allosteric binding site is established.
  accessed_at: '2026-12-12T10:13:23Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PathBank:SMP0000991; RHEA:12606; RHEA:13719; RHEA:13430; RHEA:18438;
    RHEA:23865; RHEA:43606; RHEA:24490; RHEA:24827; RHEA:23285; UniProtKB:P77488;
    UniProtKB:P45568; UniProtKB:Q46893; UniProtKB:P62615; UniProtKB:P62617; UniProtKB:P62620;
    UniProtKB:P62623; UniProtKB:Q46822; PMID:11818558; PMID:12571359; RHEA:12605;
    RHEA:13429; RHEA:13717; RHEA:18437; RHEA:23284; RHEA:23864; RHEA:24488; RHEA:24825;
    RHEA:43604; PMID:22839733; PMID:9707569; PMID:10518523; PMID:10655484; PMID:10694574;
    PMID:10419945; PMID:16268586; PMID:15978585; PMID:12706830; PMID:9371765
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The physiological IspH carrier and corresponding source-compatible complete
    graph equation remain unresolved. Direct flavodoxin-supported assays cannot be
    rewritten as physiological ferredoxin evidence. Six primary papers remain indexed-abstract
    only; full construct sequences and universal oligomeric states are not inferred.
    IspF commercial FDP stereochemistry, intracellular feedback strength and supplemental
    data remain unresolved. Formal source balance, selected direction and preparation-specific
    product ratios do not establish native flux or elementary intermediates.
  accessed_at: '2026-12-12T10:13:23Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml;
    pages/records/PathBank_SMP0000991.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T10:13:23Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 97 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mep-pathbank-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T10:13:23Z'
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
  summary: Eight exact reviewed E. coli K-12 proteins are distinguished from LJ110/W3110
    Dxs, XL1-Blue IspE and N-His6 IspF, BL21(DE3) C-His6 IspF and MalE-IspG/IspH preparations.
    Reference organism fields are not assay taxa. Native Idi has a Bacteria taxon
    assertion; the exact UniProt example is K-12. Six PathBank component multiplicities
    remain source-specific; inferred IspE homodimer annotation does not establish
    a universal native assembly.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - PathBank:SMP0000991
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: 'Nine exact directed Rhea source equations formally balance against ChEBI
    255. The graph contains 39 material-role edges and seven complete equations, including
    both whole-flavodoxin IspG states. Two IspH equations remain chemical-side projections:
    the four ferredoxin roles in the issued source families are omitted because inspected
    E. coli assays use FldA/Fpr/NADPH or deazaflavin. Eight shared-intermediate handoffs
    and nine explicit memberships are supported; no complete nine-reaction stoichiometric
    graph is claimed.'
  evidence_ids:
  - native
  target_ids:
  - PathBank:SMP0000991
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Full or focused primary Methods/Results support Dxs condensation, IspE
    phosphorylation, IspF cyclic diphosphate formation and both IspH products. Purified
    His-tag IspH in the 2002 feeding study was used for antibodies, not a direct enzyme
    assay. The 2003 MalE-IspH deazaflavin assay was anaerobic, while FldA/Fpr/NADPH
    Method B was explicitly aerobic. Five original IspF figures support MEP activation
    and FDP inhibition conditional on added MEP in the C-His6 preparation; no in-cell
    feedback or allosteric binding site is established.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - PathBank:SMP0000991
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: All 92 baseline edges have dispositions. Eight unsupported temporal edges
    are removed while eight handoffs remain. Two carrier roles, nine memberships and
    two conditional regulation edges yield 97 edges. Six component coefficients and
    seven modeled-complex catalytic edges retain their source scope; three cytosol
    wrappers and all eight original mappings remain. The native file has no nextStep
    relation.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Eight exact reviewed E. coli K-12 proteins are distinguished from LJ110/W3110
      Dxs, XL1-Blue IspE and N-His6 IspF, BL21(DE3) C-His6 IspF and MalE-IspG/IspH
      preparations. Reference organism fields are not assay taxa. Native Idi has a
      Bacteria taxon assertion; the exact UniProt example is K-12. Six PathBank component
      multiplicities remain source-specific; inferred IspE homodimer annotation does
      not establish a universal native assembly.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: 'Nine exact directed Rhea source equations formally balance against ChEBI
      255. The graph contains 39 material-role edges and seven complete equations,
      including both whole-flavodoxin IspG states. Two IspH equations remain chemical-side
      projections: the four ferredoxin roles in the issued source families are omitted
      because inspected E. coli assays use FldA/Fpr/NADPH or deazaflavin. Eight shared-intermediate
      handoffs and nine explicit memberships are supported; no complete nine-reaction
      stoichiometric graph is claimed.'
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 92 baseline edges have dispositions. Eight unsupported temporal edges
      are removed while eight handoffs remain. Two carrier roles, nine memberships
      and two conditional regulation edges yield 97 edges. Six component coefficients
      and seven modeled-complex catalytic edges retain their source scope; three cytosol
      wrappers and all eight original mappings remain. The native file has no nextStep
      relation.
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
  - PathBank:SMP0000991
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The physiological IspH carrier and corresponding source-compatible complete
    graph equation remain unresolved. Direct flavodoxin-supported assays cannot be
    rewritten as physiological ferredoxin evidence. Six primary papers remain indexed-abstract
    only; full construct sequences and universal oligomeric states are not inferred.
    IspF commercial FDP stereochemistry, intracellular feedback strength and supplemental
    data remain unresolved. Formal source balance, selected direction and preparation-specific
    product ratios do not establish native flux or elementary intermediates.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - PathBank:SMP0000991
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0000991
  evidence_ids:
  - projection
findings:
- finding_id: isph-donor-representation
  issue_key: mep-pathbank-20261211-isph-donor
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: IspH donor identity and complete source-compatible equation remain unresolved
  description: The issued IspH Rhea families use two generic ferredoxin states, whereas
    inspected E. coli assays use flavodoxin/Fpr/NADPH or artificial deazaflavin. The
    four donor roles are omitted explicitly. This is an evidence/representation gap,
    not evidence that E. coli lacks IspH activity.
  target_ids:
  - PathBank:SMP0000991
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  normalization_reason: Chemical product evidence and formal source balance cannot
    identify the physiological donor or justify transferring ferredoxin roles to the
    E. coli assay.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
    role: maintained pathway record
actions:
- action_id: resolve-isph-donor
  description: Inspect direct E. coli IspH donor-state and stoichiometry evidence,
    then represent a complete supported source-compatible equation or a clearly distinct
    verified local reaction context while preserving issued Rhea identities. Do not
    equate flavodoxin with ferredoxin or infer in-cell donor use from artificial reduction.
  finding_ids:
  - isph-donor-representation
  target_ids:
  - PathBank:SMP0000991
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact electron donor states, coefficients, protein preparation and organism
    against inspected primary evidence.
  - Record any supported refinement through native curation/history, regenerate projections,
    pass required gates and save a successor scientific review.
limitations:
- Agent self-review, not independent or human approval.
- The physiological IspH carrier and corresponding source-compatible complete graph
  equation remain unresolved. Direct flavodoxin-supported assays cannot be rewritten
  as physiological ferredoxin evidence. Six primary papers remain indexed-abstract
  only; full construct sequences and universal oligomeric states are not inferred.
  IspF commercial FDP stereochemistry, intracellular feedback strength and supplemental
  data remain unresolved. Formal source balance, selected direction and preparation-specific
  product ratios do not establish native flux or elementary intermediates.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 178 final edges include
  78 material roles, 16 handoffs, 18 memberships and six source-specific assembly
  coefficients. Seven complete graph equations and two explicitly partial IspH equations
  per record are distinguished from nine balanced source comparison equations. Eight
  unsupported PathBank temporal assertions are removed; conditional MEP activation
  and FDP inhibition of IspF retain their assay scope. All nine mappings remain. The
  IspH donor representation remains an open finding in each record.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
