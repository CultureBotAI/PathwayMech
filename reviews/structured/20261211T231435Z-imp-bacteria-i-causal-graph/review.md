# Scientific self-review of E. coli AIR-to-IMP biosynthesis

- Review: 20261211T231435Z-imp-bacteria-i-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T22:14:36Z
- Finished UTC: 2026-12-11T23:14:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

58 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ed50f21627c14c52154f94fa8ee0f3aa479ba498.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6123 | data/pathways/inosine-5-phosphate-biosynthesis-i.yaml | maintained | inosine-5'-phosphate biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-6123 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6123 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6123 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6123 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6123 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-6123 | ========== 8251 passed, 3 skipped, 12 warnings in 3320.47s (0:55:20) =========== |
| just lint | passed | True | MetaCyc:PWY-6123 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-6123 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-6123 | Four original mapping pairs retained with refreshed native locators; one exact PurH mapping added. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch50/kgx | passed | True | MetaCyc:PWY-6123 | All 58 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-6123 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-6123.

Five native protein objects explicitly unify with current reviewed K-12 PurK, PurE, PurC, PurB and PurH identities. W3110, XL1-Blue and historical K-12 donors, HMS174(DE3), BL21(DE3), CSR603 and Salmonella LT2-derived recipient strains retain separate roles. Native AICARTRANSIMPCYCLO-CPLX is explicitly a polypeptide despite its name.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY-6123.

Six directed net equations and 27 material roles independently balance against Rhea 142 and ChEBI 255. Five handoffs match exact intermediates. Each of six memberships cites the native reaction, original pathway and exact directed Rhea family. PurK/PurC two-proton terms, reverse IMP cyclohydrolase orientation and folate-polyglutamate versus monoglutamate scope are explicit.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY-6123.

Complete PurK structural, PurC kinetic and PurH genetic papers were inspected with separately bounded figure-reading scopes. PurK crystal dimers and two-Mg active sites do not demonstrate the modeled AIR/carboxyphosphate geometry. PurC IMP inhibition and Mg/Mn activation apply to N-terminal His6 protein and specified coupling controls. The approximately 87 kDa apparent solution mass was interpreted as a trimer, whereas original 2GQR/2GQS mmCIF assemblies are dimers. PurH complementation supports two activities on one polypeptide; its dimer interpretation partly uses earlier unpublished mass.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-6123.

All 44 baseline edges have dispositions. Five precedence edges become exact chemical handoffs; four protein activity assignments move to native assemblies. Six memberships, four assembly relations, three metal associations and IMP inhibition yield 58 edges. Four original protein mappings have refreshed unification locators and a fifth exact PurH polypeptide mapping is added. Unsupported reference-organism assay annotations are removed.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY-6123.

PurC assembly is source- and preparation-dependent; its trimer coefficient is not an invariant physiological state. PurE and PurB primary sources remain abstract-only here; adenylosuccinate structural results do not establish identical SAICAR mutant effects. Proposed PurK intermediates, PurC ADP feedback, PurH channeling and universal physiological metal occupancy are not causal assertions.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6123.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-6123; RHEA:19317; RHEA:19318; RHEA:13193; RHEA:13194; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921; RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; UniProtKB:P09029; UniProtKB:P0A7D7; UniProtKB:P0AB89; UniProtKB:P0AG18; UniProtKB:P15639; MetaCyc:RXN0-742; MetaCyc:RXN0-743; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN; MetaCyc:SAICARSYN-RXN; MetaCyc:PURK-MONOMER; MetaCyc:PURE-MONOMER; MetaCyc:SAICARSYN-MONOMER; MetaCyc:ASL-MONOMER; MetaCyc:AICARTRANSIMPCYCLO-CPLX; MetaCyc:PURK-CPLX; PMID:19053251; PMID:8117684; MetaCyc:PURE-CPLX; PMID:10574791; PMID:10074353; MetaCyc:CPLX0-7959; PMID:8969519; PMID:17531264; MetaCyc:SAICARSYN-CPLX; PMID:15641804; DOI:10.2210/pdb2gqr/pdb; DOI:10.2210/pdb2gqs/pdb; PMID:2192230; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Six directed net equations and 27 material roles independently balance against Rhea 142 and ChEBI 255. Five handoffs match exact intermediates. Each of six memberships cites the native reaction, original pathway and exact directed Rhea family. PurK/PurC two-proton terms, reverse IMP cyclohydrolase orientation and folate-polyglutamate versus monoglutamate scope are explicit. |
| identity | MetaCyc:PWY-6123; RHEA:19317; RHEA:19318; RHEA:13193; RHEA:13194; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921; RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; UniProtKB:P09029; UniProtKB:P0A7D7; UniProtKB:P0AB89; UniProtKB:P0AG18; UniProtKB:P15639; MetaCyc:RXN0-742; MetaCyc:RXN0-743; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN; MetaCyc:SAICARSYN-RXN; MetaCyc:PURK-MONOMER; MetaCyc:PURE-MONOMER; MetaCyc:SAICARSYN-MONOMER; MetaCyc:ASL-MONOMER; MetaCyc:AICARTRANSIMPCYCLO-CPLX; MetaCyc:PURK-CPLX; PMID:19053251; PMID:8117684; MetaCyc:PURE-CPLX; PMID:10574791; PMID:10074353; MetaCyc:CPLX0-7959; PMID:8969519; PMID:17531264; MetaCyc:SAICARSYN-CPLX; PMID:15641804; DOI:10.2210/pdb2gqr/pdb; DOI:10.2210/pdb2gqs/pdb; PMID:2192230; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Five native protein objects explicitly unify with current reviewed K-12 PurK, PurE, PurC, PurB and PurH identities. W3110, XL1-Blue and historical K-12 donors, HMS174(DE3), BL21(DE3), CSR603 and Salmonella LT2-derived recipient strains retain separate roles. Native AICARTRANSIMPCYCLO-CPLX is explicitly a polypeptide despite its name. |
| primary | MetaCyc:PWY-6123; RHEA:19317; RHEA:19318; RHEA:13193; RHEA:13194; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921; RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; UniProtKB:P09029; UniProtKB:P0A7D7; UniProtKB:P0AB89; UniProtKB:P0AG18; UniProtKB:P15639; MetaCyc:RXN0-742; MetaCyc:RXN0-743; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN; MetaCyc:SAICARSYN-RXN; MetaCyc:PURK-MONOMER; MetaCyc:PURE-MONOMER; MetaCyc:SAICARSYN-MONOMER; MetaCyc:ASL-MONOMER; MetaCyc:AICARTRANSIMPCYCLO-CPLX; MetaCyc:PURK-CPLX; PMID:19053251; PMID:8117684; MetaCyc:PURE-CPLX; PMID:10574791; PMID:10074353; MetaCyc:CPLX0-7959; PMID:8969519; PMID:17531264; MetaCyc:SAICARSYN-CPLX; PMID:15641804; DOI:10.2210/pdb2gqr/pdb; DOI:10.2210/pdb2gqs/pdb; PMID:2192230; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete PurK structural, PurC kinetic and PurH genetic papers were inspected with separately bounded figure-reading scopes. PurK crystal dimers and two-Mg active sites do not demonstrate the modeled AIR/carboxyphosphate geometry. PurC IMP inhibition and Mg/Mn activation apply to N-terminal His6 protein and specified coupling controls. The approximately 87 kDa apparent solution mass was interpreted as a trimer, whereas original 2GQR/2GQS mmCIF assemblies are dimers. PurH complementation supports two activities on one polypeptide; its dimer interpretation partly uses earlier unpublished mass. |
| boundaries | MetaCyc:PWY-6123; RHEA:19317; RHEA:19318; RHEA:13193; RHEA:13194; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921; RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; UniProtKB:P09029; UniProtKB:P0A7D7; UniProtKB:P0AB89; UniProtKB:P0AG18; UniProtKB:P15639; MetaCyc:RXN0-742; MetaCyc:RXN0-743; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN; MetaCyc:SAICARSYN-RXN; MetaCyc:PURK-MONOMER; MetaCyc:PURE-MONOMER; MetaCyc:SAICARSYN-MONOMER; MetaCyc:ASL-MONOMER; MetaCyc:AICARTRANSIMPCYCLO-CPLX; MetaCyc:PURK-CPLX; PMID:19053251; PMID:8117684; MetaCyc:PURE-CPLX; PMID:10574791; PMID:10074353; MetaCyc:CPLX0-7959; PMID:8969519; PMID:17531264; MetaCyc:SAICARSYN-CPLX; PMID:15641804; DOI:10.2210/pdb2gqr/pdb; DOI:10.2210/pdb2gqs/pdb; PMID:2192230; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | PurC assembly is source- and preparation-dependent; its trimer coefficient is not an invariant physiological state. PurE and PurB primary sources remain abstract-only here; adenylosuccinate structural results do not establish identical SAICAR mutant effects. Proposed PurK intermediates, PurC ADP feedback, PurH channeling and universal physiological metal occupancy are not causal assertions. |
| projection | data/pathways/inosine-5-phosphate-biosynthesis-i.yaml; pages/records/MetaCyc_PWY-6123.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 58 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/imp-bacteria-i-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- PurC assembly is source- and preparation-dependent; its trimer coefficient is not an invariant physiological state. PurE and PurB primary sources remain abstract-only here; adenylosuccinate structural results do not establish identical SAICAR mutant effects. Proposed PurK intermediates, PurC ADP feedback, PurH channeling and universal physiological metal occupancy are not causal assertions.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 75 baseline edges have explicit dispositions, producing 94 scoped edges. Eleven net equation instances and 48 material roles independently balance; nine handoffs and four conditional assembly coefficients are source-supported. Five E. coli native protein unifications distinguish reference identities from experimental strains and constructs. PurC solution-trimer versus crystal-dimer interpretations remain distinct, as do measured IMP inhibition and proposed ADP feedback. TdPurE entry chemistry is directly supported, while downstream Treponema implementation remains evidence-limited and receives a needs-curation verdict.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T231435Z-imp-bacteria-i-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli AIR-to-IMP biosynthesis
started_at: '2026-12-11T22:14:36Z'
finished_at: '2026-12-11T23:14:35Z'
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
summary: 58 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit.
source:
  git_revision: ed50f21627c14c52154f94fa8ee0f3aa479ba498
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: e01250707b85f64a015b9c989402b9ecdb55ed455e6bdab12f2d6b6c4e263e20
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: f3b09fb142a33d42638d2a97af510a556e010f62f413058b107936f9cec9bafd
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 6c8314bb5fb9263d71aa712bcbdbf96938ddb853fdba3f90e6407670254158cc
    role: context
  - path: data/pathways/inosine-5-phosphate-biosynthesis-i.yaml
    sha256: b83eb7584737acca9cdafbe2336b54989ea8431c68c901a2c3bbcadc6917114c
    role: target
  - path: research/causal_graphs/2026-12-10/fiftieth-batch-authority-additions.json
    sha256: 4092bf9ade81e0baecce3ec111f8f170827c55a4cfa4f39d8ee837f0672d5329
    role: context
  - path: research/causal_graphs/2026-12-10/imp-bacteria-i-sources.json
    sha256: e944477f4852c1aa21e2c7d653068bd7215c0f0d6caeaaf1fe317d2375e646c9
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-6123
  path: data/pathways/inosine-5-phosphate-biosynthesis-i.yaml
  label: inosine-5'-phosphate biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inosine-5-phosphate-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6123
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6123
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6123
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6123
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6123
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6123
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3320.47s (0:55:20) ===========
  target_ids:
  - MetaCyc:PWY-6123
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-6123
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-6123
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Four original mapping pairs retained with refreshed native locators; one
    exact PurH mapping added. All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY-6123
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch50/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch50/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 58 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-6123
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6123
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-6123; RHEA:19317; RHEA:19318; RHEA:13193; RHEA:13194; RHEA:22628;
    RHEA:22629; RHEA:23920; RHEA:23921; RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447;
    UniProtKB:P09029; UniProtKB:P0A7D7; UniProtKB:P0AB89; UniProtKB:P0AG18; UniProtKB:P15639;
    MetaCyc:RXN0-742; MetaCyc:RXN0-743; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN;
    MetaCyc:AICARSYN-RXN; MetaCyc:SAICARSYN-RXN; MetaCyc:PURK-MONOMER; MetaCyc:PURE-MONOMER;
    MetaCyc:SAICARSYN-MONOMER; MetaCyc:ASL-MONOMER; MetaCyc:AICARTRANSIMPCYCLO-CPLX;
    MetaCyc:PURK-CPLX; PMID:19053251; PMID:8117684; MetaCyc:PURE-CPLX; PMID:10574791;
    PMID:10074353; MetaCyc:CPLX0-7959; PMID:8969519; PMID:17531264; MetaCyc:SAICARSYN-CPLX;
    PMID:15641804; DOI:10.2210/pdb2gqr/pdb; DOI:10.2210/pdb2gqs/pdb; PMID:2192230
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Six directed net equations and 27 material roles independently balance
    against Rhea 142 and ChEBI 255. Five handoffs match exact intermediates. Each
    of six memberships cites the native reaction, original pathway and exact directed
    Rhea family. PurK/PurC two-proton terms, reverse IMP cyclohydrolase orientation
    and folate-polyglutamate versus monoglutamate scope are explicit.
  accessed_at: '2026-12-11T23:14:35Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY-6123; RHEA:19317; RHEA:19318; RHEA:13193; RHEA:13194; RHEA:22628;
    RHEA:22629; RHEA:23920; RHEA:23921; RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447;
    UniProtKB:P09029; UniProtKB:P0A7D7; UniProtKB:P0AB89; UniProtKB:P0AG18; UniProtKB:P15639;
    MetaCyc:RXN0-742; MetaCyc:RXN0-743; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN;
    MetaCyc:AICARSYN-RXN; MetaCyc:SAICARSYN-RXN; MetaCyc:PURK-MONOMER; MetaCyc:PURE-MONOMER;
    MetaCyc:SAICARSYN-MONOMER; MetaCyc:ASL-MONOMER; MetaCyc:AICARTRANSIMPCYCLO-CPLX;
    MetaCyc:PURK-CPLX; PMID:19053251; PMID:8117684; MetaCyc:PURE-CPLX; PMID:10574791;
    PMID:10074353; MetaCyc:CPLX0-7959; PMID:8969519; PMID:17531264; MetaCyc:SAICARSYN-CPLX;
    PMID:15641804; DOI:10.2210/pdb2gqr/pdb; DOI:10.2210/pdb2gqs/pdb; PMID:2192230
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Five native protein objects explicitly unify with current reviewed K-12
    PurK, PurE, PurC, PurB and PurH identities. W3110, XL1-Blue and historical K-12
    donors, HMS174(DE3), BL21(DE3), CSR603 and Salmonella LT2-derived recipient strains
    retain separate roles. Native AICARTRANSIMPCYCLO-CPLX is explicitly a polypeptide
    despite its name.
  accessed_at: '2026-12-11T23:14:35Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY-6123; RHEA:19317; RHEA:19318; RHEA:13193; RHEA:13194; RHEA:22628;
    RHEA:22629; RHEA:23920; RHEA:23921; RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447;
    UniProtKB:P09029; UniProtKB:P0A7D7; UniProtKB:P0AB89; UniProtKB:P0AG18; UniProtKB:P15639;
    MetaCyc:RXN0-742; MetaCyc:RXN0-743; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN;
    MetaCyc:AICARSYN-RXN; MetaCyc:SAICARSYN-RXN; MetaCyc:PURK-MONOMER; MetaCyc:PURE-MONOMER;
    MetaCyc:SAICARSYN-MONOMER; MetaCyc:ASL-MONOMER; MetaCyc:AICARTRANSIMPCYCLO-CPLX;
    MetaCyc:PURK-CPLX; PMID:19053251; PMID:8117684; MetaCyc:PURE-CPLX; PMID:10574791;
    PMID:10074353; MetaCyc:CPLX0-7959; PMID:8969519; PMID:17531264; MetaCyc:SAICARSYN-CPLX;
    PMID:15641804; DOI:10.2210/pdb2gqr/pdb; DOI:10.2210/pdb2gqs/pdb; PMID:2192230
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete PurK structural, PurC kinetic and PurH genetic papers were inspected
    with separately bounded figure-reading scopes. PurK crystal dimers and two-Mg
    active sites do not demonstrate the modeled AIR/carboxyphosphate geometry. PurC
    IMP inhibition and Mg/Mn activation apply to N-terminal His6 protein and specified
    coupling controls. The approximately 87 kDa apparent solution mass was interpreted
    as a trimer, whereas original 2GQR/2GQS mmCIF assemblies are dimers. PurH complementation
    supports two activities on one polypeptide; its dimer interpretation partly uses
    earlier unpublished mass.
  accessed_at: '2026-12-11T23:14:35Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY-6123; RHEA:19317; RHEA:19318; RHEA:13193; RHEA:13194; RHEA:22628;
    RHEA:22629; RHEA:23920; RHEA:23921; RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447;
    UniProtKB:P09029; UniProtKB:P0A7D7; UniProtKB:P0AB89; UniProtKB:P0AG18; UniProtKB:P15639;
    MetaCyc:RXN0-742; MetaCyc:RXN0-743; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN;
    MetaCyc:AICARSYN-RXN; MetaCyc:SAICARSYN-RXN; MetaCyc:PURK-MONOMER; MetaCyc:PURE-MONOMER;
    MetaCyc:SAICARSYN-MONOMER; MetaCyc:ASL-MONOMER; MetaCyc:AICARTRANSIMPCYCLO-CPLX;
    MetaCyc:PURK-CPLX; PMID:19053251; PMID:8117684; MetaCyc:PURE-CPLX; PMID:10574791;
    PMID:10074353; MetaCyc:CPLX0-7959; PMID:8969519; PMID:17531264; MetaCyc:SAICARSYN-CPLX;
    PMID:15641804; DOI:10.2210/pdb2gqr/pdb; DOI:10.2210/pdb2gqs/pdb; PMID:2192230
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: PurC assembly is source- and preparation-dependent; its trimer coefficient
    is not an invariant physiological state. PurE and PurB primary sources remain
    abstract-only here; adenylosuccinate structural results do not establish identical
    SAICAR mutant effects. Proposed PurK intermediates, PurC ADP feedback, PurH channeling
    and universal physiological metal occupancy are not causal assertions.
  accessed_at: '2026-12-11T23:14:35Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/inosine-5-phosphate-biosynthesis-i.yaml; pages/records/MetaCyc_PWY-6123.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T23:14:35Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 58 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/imp-bacteria-i-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T23:14:35Z'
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
  summary: Five native protein objects explicitly unify with current reviewed K-12
    PurK, PurE, PurC, PurB and PurH identities. W3110, XL1-Blue and historical K-12
    donors, HMS174(DE3), BL21(DE3), CSR603 and Salmonella LT2-derived recipient strains
    retain separate roles. Native AICARTRANSIMPCYCLO-CPLX is explicitly a polypeptide
    despite its name.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-6123
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Six directed net equations and 27 material roles independently balance
    against Rhea 142 and ChEBI 255. Five handoffs match exact intermediates. Each
    of six memberships cites the native reaction, original pathway and exact directed
    Rhea family. PurK/PurC two-proton terms, reverse IMP cyclohydrolase orientation
    and folate-polyglutamate versus monoglutamate scope are explicit.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-6123
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Complete PurK structural, PurC kinetic and PurH genetic papers were inspected
    with separately bounded figure-reading scopes. PurK crystal dimers and two-Mg
    active sites do not demonstrate the modeled AIR/carboxyphosphate geometry. PurC
    IMP inhibition and Mg/Mn activation apply to N-terminal His6 protein and specified
    coupling controls. The approximately 87 kDa apparent solution mass was interpreted
    as a trimer, whereas original 2GQR/2GQS mmCIF assemblies are dimers. PurH complementation
    supports two activities on one polypeptide; its dimer interpretation partly uses
    earlier unpublished mass.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-6123
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 44 baseline edges have dispositions. Five precedence edges become exact
    chemical handoffs; four protein activity assignments move to native assemblies.
    Six memberships, four assembly relations, three metal associations and IMP inhibition
    yield 58 edges. Four original protein mappings have refreshed unification locators
    and a fifth exact PurH polypeptide mapping is added. Unsupported reference-organism
    assay annotations are removed.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Five native protein objects explicitly unify with current reviewed K-12
      PurK, PurE, PurC, PurB and PurH identities. W3110, XL1-Blue and historical K-12
      donors, HMS174(DE3), BL21(DE3), CSR603 and Salmonella LT2-derived recipient
      strains retain separate roles. Native AICARTRANSIMPCYCLO-CPLX is explicitly
      a polypeptide despite its name.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Six directed net equations and 27 material roles independently balance
      against Rhea 142 and ChEBI 255. Five handoffs match exact intermediates. Each
      of six memberships cites the native reaction, original pathway and exact directed
      Rhea family. PurK/PurC two-proton terms, reverse IMP cyclohydrolase orientation
      and folate-polyglutamate versus monoglutamate scope are explicit.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 44 baseline edges have dispositions. Five precedence edges become exact
      chemical handoffs; four protein activity assignments move to native assemblies.
      Six memberships, four assembly relations, three metal associations and IMP inhibition
      yield 58 edges. Four original protein mappings have refreshed unification locators
      and a fifth exact PurH polypeptide mapping is added. Unsupported reference-organism
      assay annotations are removed.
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
  - MetaCyc:PWY-6123
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: PurC assembly is source- and preparation-dependent; its trimer coefficient
    is not an invariant physiological state. PurE and PurB primary sources remain
    abstract-only here; adenylosuccinate structural results do not establish identical
    SAICAR mutant effects. Proposed PurK intermediates, PurC ADP feedback, PurH channeling
    and universal physiological metal occupancy are not causal assertions.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-6123
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-6123
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- PurC assembly is source- and preparation-dependent; its trimer coefficient is not
  an invariant physiological state. PurE and PurB primary sources remain abstract-only
  here; adenylosuccinate structural results do not establish identical SAICAR mutant
  effects. Proposed PurK intermediates, PurC ADP feedback, PurH channeling and universal
  physiological metal occupancy are not causal assertions.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 75 baseline
  edges have explicit dispositions, producing 94 scoped edges. Eleven net equation
  instances and 48 material roles independently balance; nine handoffs and four conditional
  assembly coefficients are source-supported. Five E. coli native protein unifications
  distinguish reference identities from experimental strains and constructs. PurC
  solution-trimer versus crystal-dimer interpretations remain distinct, as do measured
  IMP inhibition and proposed ADP feedback. TdPurE entry chemistry is directly supported,
  while downstream Treponema implementation remains evidence-limited and receives
  a needs-curation verdict.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
