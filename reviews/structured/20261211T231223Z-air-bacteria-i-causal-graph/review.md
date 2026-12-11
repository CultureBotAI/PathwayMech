# Scientific self-review of E. coli AIR biosynthesis through PurN

- Review: 20261211T231223Z-air-bacteria-i-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T22:14:29Z
- Finished UTC: 2026-12-11T23:12:23Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

62 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ed50f21627c14c52154f94fa8ee0f3aa479ba498.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6121 | data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-i.yaml | maintained | 5-aminoimidazole ribonucleotide biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-6121 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6121 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6121 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6121 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6121 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-6121 | ========== 8251 passed, 3 skipped, 12 warnings in 3320.47s (0:55:20) =========== |
| just lint | passed | True | MetaCyc:PWY-6121 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-6121 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-6121 | Ten original mapping pairs retained with refreshed locators; unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch49/kgx | passed | True | MetaCyc:PWY-6121 | All 62 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-6121 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-6121.

Five reviewed E. coli K12 reference proteins in each pathway have exact native MG1655 unifications. These identities do not identify every historical assay preparation. The current 429-residue PurD and 1295-residue PurL entries differ from the older indexed primary sequence counts; those discrepancies remain unresolved. Native PurF tetramers and PurM dimers are represented separately from their protein components.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY-6121.

Five directed net equations and 34 material roles independently balance against retained Rhea 142 and ChEBI 255. Four exact material handoffs connect PRPP through AIR without asserting channeling. The native GART polyglutamate donor class is distinguished from the retained Rhea monoglutamate equation, and the direction of the PurF Rhea master is explicitly reversed.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY-6121.

The complete 1998 PurF paper supports conditional crystal tetramers and partial AMP occupancy, while discussing solution dimers under different conditions; neither structure models a divalent metal. AMP/GMP feedback and synergy have separate primary abstract support. PurD metal annotation, PurL ATP-associated magnesium, and PurF inferred one-ion stoichiometry retain their evidence tiers. PurM crystallographic dimers and affinity-tag or SeMet constructs are separated from native untagged behavior. PurN pH-dependent association is an annotation, not an all-condition assembly coefficient. The E. coli B donor study and K12 reference identity remain distinct. Complete 1993 genetic evidence shows purN and purT single-mutant growth without added purines and double-mutant dependence; restoring purN+ in TX680 gives the purT single mutant SO6616.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-6121.

All 52 baseline edges are accounted for. Four precedence edges become material handoffs and PurF/PurM catalytic activities move to verified native assemblies. Five pathway memberships, two component coefficients, AMP and GMP inhibition, and a qualified PurL magnesium relation yield 62 edges. Five original mapping pairs have exact native unification locators; unsupported reference-organism assay annotations are removed. The complete 1993 genetic paper distinguishes purN and purT single mutants from their double mutant.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY-6121.

Most PurD, PurL, PurM and PurN primary sources remain abstract-only here. Older PurD and PurL sequence counts conflict with current references. PurF solution oligomers depend on preparation, its AMP structure is inactive and partially occupied, and no modeled magnesium follows from crystallization magnesium. Native metal occupancy, universal assemblies, channeling and physiological flux remain unmeasured by the selected evidence.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6121.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-6121; RHEA:14905; RHEA:14907; RHEA:17453; RHEA:17454; RHEA:15053; RHEA:15054; RHEA:17129; RHEA:17130; RHEA:23032; RHEA:23033; UniProtKB:P08178; UniProtKB:P08179; UniProtKB:P0AG16; UniProtKB:P15254; UniProtKB:P15640; MetaCyc:AIRS-MONOMER; MetaCyc:PRPPAMIDOTRANS-MONOMER; MetaCyc:FGAMSYN-MONOMER; MetaCyc:GLYCRIBONUCSYN-MONOMER; MetaCyc:AIRS-CPLX; PMID:3530323; PMID:10508786; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039; PMID:372191; PMID:9514258; PMID:7683680; PMID:2182115; PMID:2659070; MetaCyc:GART-MONOMER; PMID:2185839; PMID:350869; PMID:8501063; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Five directed net equations and 34 material roles independently balance against retained Rhea 142 and ChEBI 255. Four exact material handoffs connect PRPP through AIR without asserting channeling. The native GART polyglutamate donor class is distinguished from the retained Rhea monoglutamate equation, and the direction of the PurF Rhea master is explicitly reversed. |
| identity | MetaCyc:PWY-6121; RHEA:14905; RHEA:14907; RHEA:17453; RHEA:17454; RHEA:15053; RHEA:15054; RHEA:17129; RHEA:17130; RHEA:23032; RHEA:23033; UniProtKB:P08178; UniProtKB:P08179; UniProtKB:P0AG16; UniProtKB:P15254; UniProtKB:P15640; MetaCyc:AIRS-MONOMER; MetaCyc:PRPPAMIDOTRANS-MONOMER; MetaCyc:FGAMSYN-MONOMER; MetaCyc:GLYCRIBONUCSYN-MONOMER; MetaCyc:AIRS-CPLX; PMID:3530323; PMID:10508786; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039; PMID:372191; PMID:9514258; PMID:7683680; PMID:2182115; PMID:2659070; MetaCyc:GART-MONOMER; PMID:2185839; PMID:350869; PMID:8501063; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Five reviewed E. coli K12 reference proteins in each pathway have exact native MG1655 unifications. These identities do not identify every historical assay preparation. The current 429-residue PurD and 1295-residue PurL entries differ from the older indexed primary sequence counts; those discrepancies remain unresolved. Native PurF tetramers and PurM dimers are represented separately from their protein components. |
| primary | MetaCyc:PWY-6121; RHEA:14905; RHEA:14907; RHEA:17453; RHEA:17454; RHEA:15053; RHEA:15054; RHEA:17129; RHEA:17130; RHEA:23032; RHEA:23033; UniProtKB:P08178; UniProtKB:P08179; UniProtKB:P0AG16; UniProtKB:P15254; UniProtKB:P15640; MetaCyc:AIRS-MONOMER; MetaCyc:PRPPAMIDOTRANS-MONOMER; MetaCyc:FGAMSYN-MONOMER; MetaCyc:GLYCRIBONUCSYN-MONOMER; MetaCyc:AIRS-CPLX; PMID:3530323; PMID:10508786; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039; PMID:372191; PMID:9514258; PMID:7683680; PMID:2182115; PMID:2659070; MetaCyc:GART-MONOMER; PMID:2185839; PMID:350869; PMID:8501063; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The complete 1998 PurF paper supports conditional crystal tetramers and partial AMP occupancy, while discussing solution dimers under different conditions; neither structure models a divalent metal. AMP/GMP feedback and synergy have separate primary abstract support. PurD metal annotation, PurL ATP-associated magnesium, and PurF inferred one-ion stoichiometry retain their evidence tiers. PurM crystallographic dimers and affinity-tag or SeMet constructs are separated from native untagged behavior. PurN pH-dependent association is an annotation, not an all-condition assembly coefficient. The E. coli B donor study and K12 reference identity remain distinct. Complete 1993 genetic evidence shows purN and purT single-mutant growth without added purines and double-mutant dependence; restoring purN+ in TX680 gives the purT single mutant SO6616. |
| boundaries | MetaCyc:PWY-6121; RHEA:14905; RHEA:14907; RHEA:17453; RHEA:17454; RHEA:15053; RHEA:15054; RHEA:17129; RHEA:17130; RHEA:23032; RHEA:23033; UniProtKB:P08178; UniProtKB:P08179; UniProtKB:P0AG16; UniProtKB:P15254; UniProtKB:P15640; MetaCyc:AIRS-MONOMER; MetaCyc:PRPPAMIDOTRANS-MONOMER; MetaCyc:FGAMSYN-MONOMER; MetaCyc:GLYCRIBONUCSYN-MONOMER; MetaCyc:AIRS-CPLX; PMID:3530323; PMID:10508786; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039; PMID:372191; PMID:9514258; PMID:7683680; PMID:2182115; PMID:2659070; MetaCyc:GART-MONOMER; PMID:2185839; PMID:350869; PMID:8501063; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Most PurD, PurL, PurM and PurN primary sources remain abstract-only here. Older PurD and PurL sequence counts conflict with current references. PurF solution oligomers depend on preparation, its AMP structure is inactive and partially occupied, and no modeled magnesium follows from crystallization magnesium. Native metal occupancy, universal assemblies, channeling and physiological flux remain unmeasured by the selected evidence. |
| projection | data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-i.yaml; pages/records/MetaCyc_PWY-6121.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 62 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/air-bacteria-i-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Most PurD, PurL, PurM and PurN primary sources remain abstract-only here. Older PurD and PurL sequence counts conflict with current references. PurF solution oligomers depend on preparation, its AMP structure is inactive and partially occupied, and no modeled magnesium follows from crystallization magnesium. Native metal occupancy, universal assemblies, channeling and physiological flux remain unmeasured by the selected evidence.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All106 original edges are retained or explicitly refined, producing127 scoped edges. Ten net equation instances and68material roles independently balance; eight handoffs and four assembly coefficients have exact source support. Ten native protein unifications distinguish MG1655 source records, K12 reference proteins and historical assay preparations. PurF feedback, conditional PurF/PurM assembly, PurN donor scope and PurT ATP/formate chemistry remain separate. PurF no-metal crystal models and PurT ligand-dependent metal sites limit cofactor interpretations. Primary full texts, selected figure pixels, original scans, abstracts and reviewed annotations retain their evidence tiers.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T231223Z-air-bacteria-i-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli AIR biosynthesis through PurN
started_at: '2026-12-11T22:14:29Z'
finished_at: '2026-12-11T23:12:23Z'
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
summary: 62 evidence-scoped edges retain exact source chemistry and qualify catalysis,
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
  - path: data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-i.yaml
    sha256: d62c9290af99bbb95334d9572eb114be531a5f8732438774824c953ad8cc95b2
    role: target
  - path: research/causal_graphs/2026-12-10/air-bacteria-i-sources.json
    sha256: b26ea77809f29bca73f0d965305e84f5ec22d6e72c958e0f6cf5c79de17b9868
    role: context
  - path: research/causal_graphs/2026-12-10/forty-ninth-batch-authority-additions.json
    sha256: f74a8090091faee814c3fc258e35c705b5def87710f7f1fd7a2bc1a60355139e
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-6121
  path: data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-i.yaml
  label: 5-aminoimidazole ribonucleotide biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6121
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6121
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6121
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6121
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6121
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6121
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3320.47s (0:55:20) ===========
  target_ids:
  - MetaCyc:PWY-6121
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-6121
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-6121
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Ten original mapping pairs retained with refreshed locators; unrelated
    parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY-6121
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch49/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch49/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 62 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-6121
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6121
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-6121; RHEA:14905; RHEA:14907; RHEA:17453; RHEA:17454; RHEA:15053;
    RHEA:15054; RHEA:17129; RHEA:17130; RHEA:23032; RHEA:23033; UniProtKB:P08178;
    UniProtKB:P08179; UniProtKB:P0AG16; UniProtKB:P15254; UniProtKB:P15640; MetaCyc:AIRS-MONOMER;
    MetaCyc:PRPPAMIDOTRANS-MONOMER; MetaCyc:FGAMSYN-MONOMER; MetaCyc:GLYCRIBONUCSYN-MONOMER;
    MetaCyc:AIRS-CPLX; PMID:3530323; PMID:10508786; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039;
    PMID:372191; PMID:9514258; PMID:7683680; PMID:2182115; PMID:2659070; MetaCyc:GART-MONOMER;
    PMID:2185839; PMID:350869; PMID:8501063
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Five directed net equations and 34 material roles independently balance
    against retained Rhea 142 and ChEBI 255. Four exact material handoffs connect
    PRPP through AIR without asserting channeling. The native GART polyglutamate donor
    class is distinguished from the retained Rhea monoglutamate equation, and the
    direction of the PurF Rhea master is explicitly reversed.
  accessed_at: '2026-12-11T23:12:23Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY-6121; RHEA:14905; RHEA:14907; RHEA:17453; RHEA:17454; RHEA:15053;
    RHEA:15054; RHEA:17129; RHEA:17130; RHEA:23032; RHEA:23033; UniProtKB:P08178;
    UniProtKB:P08179; UniProtKB:P0AG16; UniProtKB:P15254; UniProtKB:P15640; MetaCyc:AIRS-MONOMER;
    MetaCyc:PRPPAMIDOTRANS-MONOMER; MetaCyc:FGAMSYN-MONOMER; MetaCyc:GLYCRIBONUCSYN-MONOMER;
    MetaCyc:AIRS-CPLX; PMID:3530323; PMID:10508786; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039;
    PMID:372191; PMID:9514258; PMID:7683680; PMID:2182115; PMID:2659070; MetaCyc:GART-MONOMER;
    PMID:2185839; PMID:350869; PMID:8501063
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Five reviewed E. coli K12 reference proteins in each pathway have exact
    native MG1655 unifications. These identities do not identify every historical
    assay preparation. The current 429-residue PurD and 1295-residue PurL entries
    differ from the older indexed primary sequence counts; those discrepancies remain
    unresolved. Native PurF tetramers and PurM dimers are represented separately from
    their protein components.
  accessed_at: '2026-12-11T23:12:23Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY-6121; RHEA:14905; RHEA:14907; RHEA:17453; RHEA:17454; RHEA:15053;
    RHEA:15054; RHEA:17129; RHEA:17130; RHEA:23032; RHEA:23033; UniProtKB:P08178;
    UniProtKB:P08179; UniProtKB:P0AG16; UniProtKB:P15254; UniProtKB:P15640; MetaCyc:AIRS-MONOMER;
    MetaCyc:PRPPAMIDOTRANS-MONOMER; MetaCyc:FGAMSYN-MONOMER; MetaCyc:GLYCRIBONUCSYN-MONOMER;
    MetaCyc:AIRS-CPLX; PMID:3530323; PMID:10508786; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039;
    PMID:372191; PMID:9514258; PMID:7683680; PMID:2182115; PMID:2659070; MetaCyc:GART-MONOMER;
    PMID:2185839; PMID:350869; PMID:8501063
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The complete 1998 PurF paper supports conditional crystal tetramers and
    partial AMP occupancy, while discussing solution dimers under different conditions;
    neither structure models a divalent metal. AMP/GMP feedback and synergy have separate
    primary abstract support. PurD metal annotation, PurL ATP-associated magnesium,
    and PurF inferred one-ion stoichiometry retain their evidence tiers. PurM crystallographic
    dimers and affinity-tag or SeMet constructs are separated from native untagged
    behavior. PurN pH-dependent association is an annotation, not an all-condition
    assembly coefficient. The E. coli B donor study and K12 reference identity remain
    distinct. Complete 1993 genetic evidence shows purN and purT single-mutant growth
    without added purines and double-mutant dependence; restoring purN+ in TX680 gives
    the purT single mutant SO6616.
  accessed_at: '2026-12-11T23:12:23Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY-6121; RHEA:14905; RHEA:14907; RHEA:17453; RHEA:17454; RHEA:15053;
    RHEA:15054; RHEA:17129; RHEA:17130; RHEA:23032; RHEA:23033; UniProtKB:P08178;
    UniProtKB:P08179; UniProtKB:P0AG16; UniProtKB:P15254; UniProtKB:P15640; MetaCyc:AIRS-MONOMER;
    MetaCyc:PRPPAMIDOTRANS-MONOMER; MetaCyc:FGAMSYN-MONOMER; MetaCyc:GLYCRIBONUCSYN-MONOMER;
    MetaCyc:AIRS-CPLX; PMID:3530323; PMID:10508786; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039;
    PMID:372191; PMID:9514258; PMID:7683680; PMID:2182115; PMID:2659070; MetaCyc:GART-MONOMER;
    PMID:2185839; PMID:350869; PMID:8501063
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Most PurD, PurL, PurM and PurN primary sources remain abstract-only here.
    Older PurD and PurL sequence counts conflict with current references. PurF solution
    oligomers depend on preparation, its AMP structure is inactive and partially occupied,
    and no modeled magnesium follows from crystallization magnesium. Native metal
    occupancy, universal assemblies, channeling and physiological flux remain unmeasured
    by the selected evidence.
  accessed_at: '2026-12-11T23:12:23Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-i.yaml; pages/records/MetaCyc_PWY-6121.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T23:12:23Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 62 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/air-bacteria-i-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T23:12:23Z'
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
  summary: Five reviewed E. coli K12 reference proteins in each pathway have exact
    native MG1655 unifications. These identities do not identify every historical
    assay preparation. The current 429-residue PurD and 1295-residue PurL entries
    differ from the older indexed primary sequence counts; those discrepancies remain
    unresolved. Native PurF tetramers and PurM dimers are represented separately from
    their protein components.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-6121
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Five directed net equations and 34 material roles independently balance
    against retained Rhea 142 and ChEBI 255. Four exact material handoffs connect
    PRPP through AIR without asserting channeling. The native GART polyglutamate donor
    class is distinguished from the retained Rhea monoglutamate equation, and the
    direction of the PurF Rhea master is explicitly reversed.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-6121
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: The complete 1998 PurF paper supports conditional crystal tetramers and
    partial AMP occupancy, while discussing solution dimers under different conditions;
    neither structure models a divalent metal. AMP/GMP feedback and synergy have separate
    primary abstract support. PurD metal annotation, PurL ATP-associated magnesium,
    and PurF inferred one-ion stoichiometry retain their evidence tiers. PurM crystallographic
    dimers and affinity-tag or SeMet constructs are separated from native untagged
    behavior. PurN pH-dependent association is an annotation, not an all-condition
    assembly coefficient. The E. coli B donor study and K12 reference identity remain
    distinct. Complete 1993 genetic evidence shows purN and purT single-mutant growth
    without added purines and double-mutant dependence; restoring purN+ in TX680 gives
    the purT single mutant SO6616.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-6121
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 52 baseline edges are accounted for. Four precedence edges become material
    handoffs and PurF/PurM catalytic activities move to verified native assemblies.
    Five pathway memberships, two component coefficients, AMP and GMP inhibition,
    and a qualified PurL magnesium relation yield 62 edges. Five original mapping
    pairs have exact native unification locators; unsupported reference-organism assay
    annotations are removed. The complete 1993 genetic paper distinguishes purN and
    purT single mutants from their double mutant.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Five reviewed E. coli K12 reference proteins in each pathway have exact
      native MG1655 unifications. These identities do not identify every historical
      assay preparation. The current 429-residue PurD and 1295-residue PurL entries
      differ from the older indexed primary sequence counts; those discrepancies remain
      unresolved. Native PurF tetramers and PurM dimers are represented separately
      from their protein components.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Five directed net equations and 34 material roles independently balance
      against retained Rhea 142 and ChEBI 255. Four exact material handoffs connect
      PRPP through AIR without asserting channeling. The native GART polyglutamate
      donor class is distinguished from the retained Rhea monoglutamate equation,
      and the direction of the PurF Rhea master is explicitly reversed.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 52 baseline edges are accounted for. Four precedence edges become material
      handoffs and PurF/PurM catalytic activities move to verified native assemblies.
      Five pathway memberships, two component coefficients, AMP and GMP inhibition,
      and a qualified PurL magnesium relation yield 62 edges. Five original mapping
      pairs have exact native unification locators; unsupported reference-organism
      assay annotations are removed. The complete 1993 genetic paper distinguishes
      purN and purT single mutants from their double mutant.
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
  - MetaCyc:PWY-6121
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Most PurD, PurL, PurM and PurN primary sources remain abstract-only here.
    Older PurD and PurL sequence counts conflict with current references. PurF solution
    oligomers depend on preparation, its AMP structure is inactive and partially occupied,
    and no modeled magnesium follows from crystallization magnesium. Native metal
    occupancy, universal assemblies, channeling and physiological flux remain unmeasured
    by the selected evidence.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-6121
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-6121
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Most PurD, PurL, PurM and PurN primary sources remain abstract-only here. Older
  PurD and PurL sequence counts conflict with current references. PurF solution oligomers
  depend on preparation, its AMP structure is inactive and partially occupied, and
  no modeled magnesium follows from crystallization magnesium. Native metal occupancy,
  universal assemblies, channeling and physiological flux remain unmeasured by the
  selected evidence.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All106 original
  edges are retained or explicitly refined, producing127 scoped edges. Ten net equation
  instances and68material roles independently balance; eight handoffs and four assembly
  coefficients have exact source support. Ten native protein unifications distinguish
  MG1655 source records, K12 reference proteins and historical assay preparations.
  PurF feedback, conditional PurF/PurM assembly, PurN donor scope and PurT ATP/formate
  chemistry remain separate. PurF no-metal crystal models and PurT ligand-dependent
  metal sites limit cofactor interpretations. Primary full texts, selected figure
  pixels, original scans, abstracts and reviewed annotations retain their evidence
  tiers.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
