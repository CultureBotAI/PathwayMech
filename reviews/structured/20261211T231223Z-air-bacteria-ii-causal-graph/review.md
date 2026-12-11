# Scientific self-review of E. coli AIR biosynthesis through PurT

- Review: 20261211T231223Z-air-bacteria-ii-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T22:14:32Z
- Finished UTC: 2026-12-11T23:12:23Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

65 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ed50f21627c14c52154f94fa8ee0f3aa479ba498.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6122 | data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-ii.yaml | maintained | 5-aminoimidazole ribonucleotide biosynthesis II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-6122 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6122 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6122 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6122 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6122 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-6122 | ========== 8251 passed, 3 skipped, 12 warnings in 3320.47s (0:55:20) =========== |
| just lint | passed | True | MetaCyc:PWY-6122 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-6122 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-6122 | Ten original mapping pairs retained with refreshed locators; unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch49/kgx | passed | True | MetaCyc:PWY-6122 | All 65 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-6122 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-6122.

Five reviewed E. coli K12 reference proteins in each pathway have exact native MG1655 unifications. These identities do not identify every historical assay preparation. The current 429-residue PurD and 1295-residue PurL entries differ from the older indexed primary sequence counts; those discrepancies remain unresolved. Native PurF tetramers and PurM dimers are represented separately from their protein components.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY-6122.

Five directed net equations and 34 material roles independently balance against retained Rhea 142 and ChEBI 255. Four exact material handoffs connect PRPP through AIR. ATP/formate-dependent PurT chemistry differs from the folate-dependent PurN alternative; the native incomplete legacy EC annotation is distinguished from verified EC 6.3.1.21. Proposed formyl phosphate and acetate kinase lie outside the represented net-reaction boundary.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY-6122.

The complete 1998 PurF paper supports conditional crystal tetramers and partial AMP occupancy, while discussing solution dimers under different conditions; neither structure models a divalent metal. AMP/GMP feedback and synergy have separate primary abstract support. PurD metal annotation, PurL ATP-associated magnesium, and PurF inferred one-ion stoichiometry retain their evidence tiers. PurM crystallographic dimers and affinity-tag or SeMet constructs are separated from native untagged behavior. Complete 2002 PurT structural text and selected figures support dimers in an asymmetric unit and ligand-dependent magnesium sites, distinct from the earlier apparent solution monomer. MgATP/GAR, MgATP alone and MgADP complexes do not justify a fixed ion coefficient. Formyl-phosphate geometry and the Ser160 base role remain hypotheses; the source Asp268/Asp286 inconsistency is not propagated into a residue-specific edge.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-6122.

All 54 baseline edges are accounted for. Four precedence edges become material handoffs and PurF/PurM catalytic activities move to verified native assemblies. Five pathway memberships, two component coefficients, AMP and GMP inhibition, and qualified PurL/PurT magnesium relations yield 65 edges. Five original mapping pairs have exact native unification locators; unsupported reference-organism assay annotations are removed. The complete 1993 paper provides genetic and coupled-extract support without asserting direct glycine inhibition of PurT.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY-6122.

Most PurD, PurL, PurM and PurN primary sources remain abstract-only here. Older PurD and PurL sequence counts conflict with current references. PurF solution oligomers depend on preparation, its AMP structure is inactive and partially occupied, and no modeled magnesium follows from crystallization magnesium. Native metal occupancy, universal assemblies, channeling and physiological flux remain unmeasured by the selected evidence. PurT primary structure uses BL21(DE3)pLysS expression and low-temperature crystals; solution and crystal stoichiometries are not interchangeable. Coupled crude-extract assays and PurR-associated expression changes do not establish intracellular PurT flux or direct catalytic inhibition.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6122.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-6122; RHEA:14905; RHEA:14907; RHEA:17453; RHEA:17454; RHEA:24829; RHEA:24830; RHEA:17129; RHEA:17130; RHEA:23032; RHEA:23033; UniProtKB:P08178; UniProtKB:P0AG16; UniProtKB:P15254; UniProtKB:P15640; UniProtKB:P33221; MetaCyc:AIRS-MONOMER; MetaCyc:PRPPAMIDOTRANS-MONOMER; MetaCyc:FGAMSYN-MONOMER; MetaCyc:GLYCRIBONUCSYN-MONOMER; MetaCyc:AIRS-CPLX; PMID:3530323; PMID:10508786; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039; PMID:372191; PMID:9514258; PMID:7683680; PMID:2182115; PMID:2659070; MetaCyc:GARTRANSFORMYL2-MONOMER; PMID:8117714; PMID:9184151; PMID:11953435; PMID:8501063; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Five directed net equations and 34 material roles independently balance against retained Rhea 142 and ChEBI 255. Four exact material handoffs connect PRPP through AIR. ATP/formate-dependent PurT chemistry differs from the folate-dependent PurN alternative; the native incomplete legacy EC annotation is distinguished from verified EC 6.3.1.21. Proposed formyl phosphate and acetate kinase lie outside the represented net-reaction boundary. |
| identity | MetaCyc:PWY-6122; RHEA:14905; RHEA:14907; RHEA:17453; RHEA:17454; RHEA:24829; RHEA:24830; RHEA:17129; RHEA:17130; RHEA:23032; RHEA:23033; UniProtKB:P08178; UniProtKB:P0AG16; UniProtKB:P15254; UniProtKB:P15640; UniProtKB:P33221; MetaCyc:AIRS-MONOMER; MetaCyc:PRPPAMIDOTRANS-MONOMER; MetaCyc:FGAMSYN-MONOMER; MetaCyc:GLYCRIBONUCSYN-MONOMER; MetaCyc:AIRS-CPLX; PMID:3530323; PMID:10508786; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039; PMID:372191; PMID:9514258; PMID:7683680; PMID:2182115; PMID:2659070; MetaCyc:GARTRANSFORMYL2-MONOMER; PMID:8117714; PMID:9184151; PMID:11953435; PMID:8501063; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Five reviewed E. coli K12 reference proteins in each pathway have exact native MG1655 unifications. These identities do not identify every historical assay preparation. The current 429-residue PurD and 1295-residue PurL entries differ from the older indexed primary sequence counts; those discrepancies remain unresolved. Native PurF tetramers and PurM dimers are represented separately from their protein components. |
| primary | MetaCyc:PWY-6122; RHEA:14905; RHEA:14907; RHEA:17453; RHEA:17454; RHEA:24829; RHEA:24830; RHEA:17129; RHEA:17130; RHEA:23032; RHEA:23033; UniProtKB:P08178; UniProtKB:P0AG16; UniProtKB:P15254; UniProtKB:P15640; UniProtKB:P33221; MetaCyc:AIRS-MONOMER; MetaCyc:PRPPAMIDOTRANS-MONOMER; MetaCyc:FGAMSYN-MONOMER; MetaCyc:GLYCRIBONUCSYN-MONOMER; MetaCyc:AIRS-CPLX; PMID:3530323; PMID:10508786; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039; PMID:372191; PMID:9514258; PMID:7683680; PMID:2182115; PMID:2659070; MetaCyc:GARTRANSFORMYL2-MONOMER; PMID:8117714; PMID:9184151; PMID:11953435; PMID:8501063; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The complete 1998 PurF paper supports conditional crystal tetramers and partial AMP occupancy, while discussing solution dimers under different conditions; neither structure models a divalent metal. AMP/GMP feedback and synergy have separate primary abstract support. PurD metal annotation, PurL ATP-associated magnesium, and PurF inferred one-ion stoichiometry retain their evidence tiers. PurM crystallographic dimers and affinity-tag or SeMet constructs are separated from native untagged behavior. Complete 2002 PurT structural text and selected figures support dimers in an asymmetric unit and ligand-dependent magnesium sites, distinct from the earlier apparent solution monomer. MgATP/GAR, MgATP alone and MgADP complexes do not justify a fixed ion coefficient. Formyl-phosphate geometry and the Ser160 base role remain hypotheses; the source Asp268/Asp286 inconsistency is not propagated into a residue-specific edge. |
| boundaries | MetaCyc:PWY-6122; RHEA:14905; RHEA:14907; RHEA:17453; RHEA:17454; RHEA:24829; RHEA:24830; RHEA:17129; RHEA:17130; RHEA:23032; RHEA:23033; UniProtKB:P08178; UniProtKB:P0AG16; UniProtKB:P15254; UniProtKB:P15640; UniProtKB:P33221; MetaCyc:AIRS-MONOMER; MetaCyc:PRPPAMIDOTRANS-MONOMER; MetaCyc:FGAMSYN-MONOMER; MetaCyc:GLYCRIBONUCSYN-MONOMER; MetaCyc:AIRS-CPLX; PMID:3530323; PMID:10508786; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039; PMID:372191; PMID:9514258; PMID:7683680; PMID:2182115; PMID:2659070; MetaCyc:GARTRANSFORMYL2-MONOMER; PMID:8117714; PMID:9184151; PMID:11953435; PMID:8501063; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Most PurD, PurL, PurM and PurN primary sources remain abstract-only here. Older PurD and PurL sequence counts conflict with current references. PurF solution oligomers depend on preparation, its AMP structure is inactive and partially occupied, and no modeled magnesium follows from crystallization magnesium. Native metal occupancy, universal assemblies, channeling and physiological flux remain unmeasured by the selected evidence. PurT primary structure uses BL21(DE3)pLysS expression and low-temperature crystals; solution and crystal stoichiometries are not interchangeable. Coupled crude-extract assays and PurR-associated expression changes do not establish intracellular PurT flux or direct catalytic inhibition. |
| projection | data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-ii.yaml; pages/records/MetaCyc_PWY-6122.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 65 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/air-bacteria-ii-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Most PurD, PurL, PurM and PurN primary sources remain abstract-only here. Older PurD and PurL sequence counts conflict with current references. PurF solution oligomers depend on preparation, its AMP structure is inactive and partially occupied, and no modeled magnesium follows from crystallization magnesium. Native metal occupancy, universal assemblies, channeling and physiological flux remain unmeasured by the selected evidence. PurT primary structure uses BL21(DE3)pLysS expression and low-temperature crystals; solution and crystal stoichiometries are not interchangeable. Coupled crude-extract assays and PurR-associated expression changes do not establish intracellular PurT flux or direct catalytic inhibition.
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
review_id: 20261211T231223Z-air-bacteria-ii-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli AIR biosynthesis through PurT
started_at: '2026-12-11T22:14:32Z'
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
summary: 65 evidence-scoped edges retain exact source chemistry and qualify catalysis,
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
  - path: data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-ii.yaml
    sha256: fc188b61e70f911dbac719f43e7f74d0ebc71088a28c25cbde361c4c4a3f5a9b
    role: target
  - path: research/causal_graphs/2026-12-10/air-bacteria-ii-sources.json
    sha256: ee47a0da2856b4453fd5af5aab661e54c74132b5bb46536979ec0696df939836
    role: context
  - path: research/causal_graphs/2026-12-10/forty-ninth-batch-authority-additions.json
    sha256: f74a8090091faee814c3fc258e35c705b5def87710f7f1fd7a2bc1a60355139e
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-6122
  path: data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-ii.yaml
  label: 5-aminoimidazole ribonucleotide biosynthesis II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-ii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6122
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6122
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6122
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6122
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6122
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6122
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3320.47s (0:55:20) ===========
  target_ids:
  - MetaCyc:PWY-6122
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-6122
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-6122
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Ten original mapping pairs retained with refreshed locators; unrelated
    parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY-6122
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch49/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch49/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 65 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-6122
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6122
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-6122; RHEA:14905; RHEA:14907; RHEA:17453; RHEA:17454; RHEA:24829;
    RHEA:24830; RHEA:17129; RHEA:17130; RHEA:23032; RHEA:23033; UniProtKB:P08178;
    UniProtKB:P0AG16; UniProtKB:P15254; UniProtKB:P15640; UniProtKB:P33221; MetaCyc:AIRS-MONOMER;
    MetaCyc:PRPPAMIDOTRANS-MONOMER; MetaCyc:FGAMSYN-MONOMER; MetaCyc:GLYCRIBONUCSYN-MONOMER;
    MetaCyc:AIRS-CPLX; PMID:3530323; PMID:10508786; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039;
    PMID:372191; PMID:9514258; PMID:7683680; PMID:2182115; PMID:2659070; MetaCyc:GARTRANSFORMYL2-MONOMER;
    PMID:8117714; PMID:9184151; PMID:11953435; PMID:8501063
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Five directed net equations and 34 material roles independently balance
    against retained Rhea 142 and ChEBI 255. Four exact material handoffs connect
    PRPP through AIR. ATP/formate-dependent PurT chemistry differs from the folate-dependent
    PurN alternative; the native incomplete legacy EC annotation is distinguished
    from verified EC 6.3.1.21. Proposed formyl phosphate and acetate kinase lie outside
    the represented net-reaction boundary.
  accessed_at: '2026-12-11T23:12:23Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY-6122; RHEA:14905; RHEA:14907; RHEA:17453; RHEA:17454; RHEA:24829;
    RHEA:24830; RHEA:17129; RHEA:17130; RHEA:23032; RHEA:23033; UniProtKB:P08178;
    UniProtKB:P0AG16; UniProtKB:P15254; UniProtKB:P15640; UniProtKB:P33221; MetaCyc:AIRS-MONOMER;
    MetaCyc:PRPPAMIDOTRANS-MONOMER; MetaCyc:FGAMSYN-MONOMER; MetaCyc:GLYCRIBONUCSYN-MONOMER;
    MetaCyc:AIRS-CPLX; PMID:3530323; PMID:10508786; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039;
    PMID:372191; PMID:9514258; PMID:7683680; PMID:2182115; PMID:2659070; MetaCyc:GARTRANSFORMYL2-MONOMER;
    PMID:8117714; PMID:9184151; PMID:11953435; PMID:8501063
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
  reference: MetaCyc:PWY-6122; RHEA:14905; RHEA:14907; RHEA:17453; RHEA:17454; RHEA:24829;
    RHEA:24830; RHEA:17129; RHEA:17130; RHEA:23032; RHEA:23033; UniProtKB:P08178;
    UniProtKB:P0AG16; UniProtKB:P15254; UniProtKB:P15640; UniProtKB:P33221; MetaCyc:AIRS-MONOMER;
    MetaCyc:PRPPAMIDOTRANS-MONOMER; MetaCyc:FGAMSYN-MONOMER; MetaCyc:GLYCRIBONUCSYN-MONOMER;
    MetaCyc:AIRS-CPLX; PMID:3530323; PMID:10508786; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039;
    PMID:372191; PMID:9514258; PMID:7683680; PMID:2182115; PMID:2659070; MetaCyc:GARTRANSFORMYL2-MONOMER;
    PMID:8117714; PMID:9184151; PMID:11953435; PMID:8501063
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The complete 1998 PurF paper supports conditional crystal tetramers and
    partial AMP occupancy, while discussing solution dimers under different conditions;
    neither structure models a divalent metal. AMP/GMP feedback and synergy have separate
    primary abstract support. PurD metal annotation, PurL ATP-associated magnesium,
    and PurF inferred one-ion stoichiometry retain their evidence tiers. PurM crystallographic
    dimers and affinity-tag or SeMet constructs are separated from native untagged
    behavior. Complete 2002 PurT structural text and selected figures support dimers
    in an asymmetric unit and ligand-dependent magnesium sites, distinct from the
    earlier apparent solution monomer. MgATP/GAR, MgATP alone and MgADP complexes
    do not justify a fixed ion coefficient. Formyl-phosphate geometry and the Ser160
    base role remain hypotheses; the source Asp268/Asp286 inconsistency is not propagated
    into a residue-specific edge.
  accessed_at: '2026-12-11T23:12:23Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY-6122; RHEA:14905; RHEA:14907; RHEA:17453; RHEA:17454; RHEA:24829;
    RHEA:24830; RHEA:17129; RHEA:17130; RHEA:23032; RHEA:23033; UniProtKB:P08178;
    UniProtKB:P0AG16; UniProtKB:P15254; UniProtKB:P15640; UniProtKB:P33221; MetaCyc:AIRS-MONOMER;
    MetaCyc:PRPPAMIDOTRANS-MONOMER; MetaCyc:FGAMSYN-MONOMER; MetaCyc:GLYCRIBONUCSYN-MONOMER;
    MetaCyc:AIRS-CPLX; PMID:3530323; PMID:10508786; MetaCyc:PRPPAMIDOTRANS-CPLX; PMID:8120039;
    PMID:372191; PMID:9514258; PMID:7683680; PMID:2182115; PMID:2659070; MetaCyc:GARTRANSFORMYL2-MONOMER;
    PMID:8117714; PMID:9184151; PMID:11953435; PMID:8501063
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Most PurD, PurL, PurM and PurN primary sources remain abstract-only here.
    Older PurD and PurL sequence counts conflict with current references. PurF solution
    oligomers depend on preparation, its AMP structure is inactive and partially occupied,
    and no modeled magnesium follows from crystallization magnesium. Native metal
    occupancy, universal assemblies, channeling and physiological flux remain unmeasured
    by the selected evidence. PurT primary structure uses BL21(DE3)pLysS expression
    and low-temperature crystals; solution and crystal stoichiometries are not interchangeable.
    Coupled crude-extract assays and PurR-associated expression changes do not establish
    intracellular PurT flux or direct catalytic inhibition.
  accessed_at: '2026-12-11T23:12:23Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-ii.yaml; pages/records/MetaCyc_PWY-6122.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T23:12:23Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 65 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/air-bacteria-ii-sources.json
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
  - MetaCyc:PWY-6122
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Five directed net equations and 34 material roles independently balance
    against retained Rhea 142 and ChEBI 255. Four exact material handoffs connect
    PRPP through AIR. ATP/formate-dependent PurT chemistry differs from the folate-dependent
    PurN alternative; the native incomplete legacy EC annotation is distinguished
    from verified EC 6.3.1.21. Proposed formyl phosphate and acetate kinase lie outside
    the represented net-reaction boundary.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-6122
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
    behavior. Complete 2002 PurT structural text and selected figures support dimers
    in an asymmetric unit and ligand-dependent magnesium sites, distinct from the
    earlier apparent solution monomer. MgATP/GAR, MgATP alone and MgADP complexes
    do not justify a fixed ion coefficient. Formyl-phosphate geometry and the Ser160
    base role remain hypotheses; the source Asp268/Asp286 inconsistency is not propagated
    into a residue-specific edge.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-6122
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 54 baseline edges are accounted for. Four precedence edges become material
    handoffs and PurF/PurM catalytic activities move to verified native assemblies.
    Five pathway memberships, two component coefficients, AMP and GMP inhibition,
    and qualified PurL/PurT magnesium relations yield 65 edges. Five original mapping
    pairs have exact native unification locators; unsupported reference-organism assay
    annotations are removed. The complete 1993 paper provides genetic and coupled-extract
    support without asserting direct glycine inhibition of PurT.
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
      PRPP through AIR. ATP/formate-dependent PurT chemistry differs from the folate-dependent
      PurN alternative; the native incomplete legacy EC annotation is distinguished
      from verified EC 6.3.1.21. Proposed formyl phosphate and acetate kinase lie
      outside the represented net-reaction boundary.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 54 baseline edges are accounted for. Four precedence edges become material
      handoffs and PurF/PurM catalytic activities move to verified native assemblies.
      Five pathway memberships, two component coefficients, AMP and GMP inhibition,
      and qualified PurL/PurT magnesium relations yield 65 edges. Five original mapping
      pairs have exact native unification locators; unsupported reference-organism
      assay annotations are removed. The complete 1993 paper provides genetic and
      coupled-extract support without asserting direct glycine inhibition of PurT.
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
  - MetaCyc:PWY-6122
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Most PurD, PurL, PurM and PurN primary sources remain abstract-only here.
    Older PurD and PurL sequence counts conflict with current references. PurF solution
    oligomers depend on preparation, its AMP structure is inactive and partially occupied,
    and no modeled magnesium follows from crystallization magnesium. Native metal
    occupancy, universal assemblies, channeling and physiological flux remain unmeasured
    by the selected evidence. PurT primary structure uses BL21(DE3)pLysS expression
    and low-temperature crystals; solution and crystal stoichiometries are not interchangeable.
    Coupled crude-extract assays and PurR-associated expression changes do not establish
    intracellular PurT flux or direct catalytic inhibition.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-6122
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-6122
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
  selected evidence. PurT primary structure uses BL21(DE3)pLysS expression and low-temperature
  crystals; solution and crystal stoichiometries are not interchangeable. Coupled
  crude-extract assays and PurR-associated expression changes do not establish intracellular
  PurT flux or direct catalytic inhibition.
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
