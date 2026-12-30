# Scientific self-review of Halobacterium arginine deiminase fermentation

- Review: 20261212T030337Z-arginine-degradation-v-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T02:14:49Z
- Finished UTC: 2026-12-12T03:03:37Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

34 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 62ebe82d5944b1aafdb6098687657caaba3593be.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:ARGDEGRAD-PWY | data/pathways/l-arginine-degradation-v.yaml | maintained | L-arginine degradation V (arginine deiminase pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:ARGDEGRAD-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:ARGDEGRAD-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:ARGDEGRAD-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:ARGDEGRAD-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:ARGDEGRAD-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:ARGDEGRAD-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2897.29s (0:48:17) =========== |
| just lint | passed | True | MetaCyc:ARGDEGRAD-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:ARGDEGRAD-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:ARGDEGRAD-PWY | Four original mapping pairs retained with refreshed native locators; one exact AguB mapping added. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch51/kgx | passed | True | MetaCyc:ARGDEGRAD-PWY | All 34 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:ARGDEGRAD-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:ARGDEGRAD-PWY.

Current NRC-1 ArcC/cOTCase identities and canonical R1 ArcA B0R9X5 are distinct from historical L33/DSM670 preparations and Haloferax volcanii WR340 expression host. Q48294 resolves as a secondary accession of B0R9X5. Three published ArcA peptides exactly match the canonical sequence, without proving complete historical sequence equivalence. MONOMER-661/G-145 provide no exact UniProt bridge, so no mapping is invented.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:ARGDEGRAD-PWY.

Four directed native equations and 17 material roles independently balance. Three exact handoffs resolve through parent ARGDEGRAD-PWY and nested CITRULLINE-DEG-PWY. Four memberships are explicit. Rhea 30757 is the enzymatic phosphate-transfer component; Rhea 15650 is spontaneous carbamate breakdown to CO2. Overall Rhea 10152 carries EC 2.7.2.2 and produces bicarbonate, so equality without a hydration bridge is not asserted.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:ARGDEGRAD-PWY.

The complete 1996 scientific body was read through preserved publisher-PDF web projections; no original figure pixels were inspected. ArcC expression is supported by an indirect carbamoyl-phosphate-depletion assay, not direct ATP measurement. The 1995 primary abstract and initial Methods support cOTCase hexamer interpretation and synthetic-direction assay, distinct from catabolic flux. The 1991 ArcA abstract supports purified activity and a dimer preparation without resolved strain/sequence equivalence.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:ARGDEGRAD-PWY.

All 28 baseline edges have dispositions, yielding 34 scoped edges. Three precedence relations become chemical handoffs, four memberships are added, cOTCase activity moves to a source-defined hexamer with one assembly relation, and canonical ArcA fills the missing protein activity. Two exact native mappings receive current locators. Localization and arginine activation remain bounded source annotations; unsupported assay taxonomy is removed.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:ARGDEGRAD-PWY.

The 1995 full regulation section and 1991 full Methods remain unavailable. ArcA dimer stoichiometry is not assigned to the exact current R1 entry, and no new ornithine-inhibition edge is inferred. Twentyfold induction in 1996 is transcript-level, not enzyme activity. ArcR is putative. Overall bicarbonate chemistry, native CO2 breakdown, reference taxonomy and experimental strain identity remain distinct.

### Native and generated agreement

representation: supported. Targets: MetaCyc:ARGDEGRAD-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:ARGDEGRAD-PWY; RHEA:19598; RHEA:19515; PMID:8759859; RHEA:30757; RHEA:15650; RHEA:19597; RHEA:19513; UniProtKB:Q48295; UniProtKB:Q48296; RHEA:15649; RHEA:30755; MetaCyc:CITRULLINE-DEG-PWY; MetaCyc:ARGININE-DEIMINASE-RXN; MetaCyc:ORNCARBAMTRANSFER-RXN; MetaCyc:RXN-14196; MetaCyc:RXN0-5222; MetaCyc:MONOMER-663; MetaCyc:MONOMER-662; PMID:7868583; PMID:1847623; MetaCyc:ENZRXN-2981; MetaCyc:ENZRXN-2982; MetaCyc:ENZRXN-2983; RHEA:10152; MetaCyc:CPLX-2042; UniProtKB:B0R9X5; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four directed native equations and 17 material roles independently balance. Three exact handoffs resolve through parent ARGDEGRAD-PWY and nested CITRULLINE-DEG-PWY. Four memberships are explicit. Rhea 30757 is the enzymatic phosphate-transfer component; Rhea 15650 is spontaneous carbamate breakdown to CO2. Overall Rhea 10152 carries EC 2.7.2.2 and produces bicarbonate, so equality without a hydration bridge is not asserted. |
| identity | MetaCyc:ARGDEGRAD-PWY; RHEA:19598; RHEA:19515; PMID:8759859; RHEA:30757; RHEA:15650; RHEA:19597; RHEA:19513; UniProtKB:Q48295; UniProtKB:Q48296; RHEA:15649; RHEA:30755; MetaCyc:CITRULLINE-DEG-PWY; MetaCyc:ARGININE-DEIMINASE-RXN; MetaCyc:ORNCARBAMTRANSFER-RXN; MetaCyc:RXN-14196; MetaCyc:RXN0-5222; MetaCyc:MONOMER-663; MetaCyc:MONOMER-662; PMID:7868583; PMID:1847623; MetaCyc:ENZRXN-2981; MetaCyc:ENZRXN-2982; MetaCyc:ENZRXN-2983; RHEA:10152; MetaCyc:CPLX-2042; UniProtKB:B0R9X5; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Current NRC-1 ArcC/cOTCase identities and canonical R1 ArcA B0R9X5 are distinct from historical L33/DSM670 preparations and Haloferax volcanii WR340 expression host. Q48294 resolves as a secondary accession of B0R9X5. Three published ArcA peptides exactly match the canonical sequence, without proving complete historical sequence equivalence. MONOMER-661/G-145 provide no exact UniProt bridge, so no mapping is invented. |
| primary | MetaCyc:ARGDEGRAD-PWY; RHEA:19598; RHEA:19515; PMID:8759859; RHEA:30757; RHEA:15650; RHEA:19597; RHEA:19513; UniProtKB:Q48295; UniProtKB:Q48296; RHEA:15649; RHEA:30755; MetaCyc:CITRULLINE-DEG-PWY; MetaCyc:ARGININE-DEIMINASE-RXN; MetaCyc:ORNCARBAMTRANSFER-RXN; MetaCyc:RXN-14196; MetaCyc:RXN0-5222; MetaCyc:MONOMER-663; MetaCyc:MONOMER-662; PMID:7868583; PMID:1847623; MetaCyc:ENZRXN-2981; MetaCyc:ENZRXN-2982; MetaCyc:ENZRXN-2983; RHEA:10152; MetaCyc:CPLX-2042; UniProtKB:B0R9X5; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The complete 1996 scientific body was read through preserved publisher-PDF web projections; no original figure pixels were inspected. ArcC expression is supported by an indirect carbamoyl-phosphate-depletion assay, not direct ATP measurement. The 1995 primary abstract and initial Methods support cOTCase hexamer interpretation and synthetic-direction assay, distinct from catabolic flux. The 1991 ArcA abstract supports purified activity and a dimer preparation without resolved strain/sequence equivalence. |
| boundaries | MetaCyc:ARGDEGRAD-PWY; RHEA:19598; RHEA:19515; PMID:8759859; RHEA:30757; RHEA:15650; RHEA:19597; RHEA:19513; UniProtKB:Q48295; UniProtKB:Q48296; RHEA:15649; RHEA:30755; MetaCyc:CITRULLINE-DEG-PWY; MetaCyc:ARGININE-DEIMINASE-RXN; MetaCyc:ORNCARBAMTRANSFER-RXN; MetaCyc:RXN-14196; MetaCyc:RXN0-5222; MetaCyc:MONOMER-663; MetaCyc:MONOMER-662; PMID:7868583; PMID:1847623; MetaCyc:ENZRXN-2981; MetaCyc:ENZRXN-2982; MetaCyc:ENZRXN-2983; RHEA:10152; MetaCyc:CPLX-2042; UniProtKB:B0R9X5; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The 1995 full regulation section and 1991 full Methods remain unavailable. ArcA dimer stoichiometry is not assigned to the exact current R1 entry, and no new ornithine-inhibition edge is inferred. Twentyfold induction in 1996 is transcript-level, not enzyme activity. ArcR is putative. Overall bicarbonate chemistry, native CO2 breakdown, reference taxonomy and experimental strain identity remain distinct. |
| projection | data/pathways/l-arginine-degradation-v.yaml; pages/records/MetaCyc_ARGDEGRAD-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 34 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/arginine-degradation-v-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 1995 full regulation section and 1991 full Methods remain unavailable. ArcA dimer stoichiometry is not assigned to the exact current R1 entry, and no new ornithine-inhibition edge is inferred. Twentyfold induction in 1996 is transcript-level, not enzyme activity. ArcR is putative. Overall bicarbonate chemistry, native CO2 breakdown, reference taxonomy and experimental strain identity remain distinct.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 51 baseline edges have explicit dispositions, producing 64 scoped edges. Seven net equations and 31 material roles independently balance; five handoffs and three source-defined assembly coefficients are supported. Five native protein unifications distinguish reference identities from experimental preparations. Unreviewed AguB function uses primary evidence; canonical R1 ArcA matches three published peptides without an invented native mapping. Carbamate phosphate transfer, spontaneous CO2 breakdown and overall bicarbonate chemistry remain distinct.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T030337Z-arginine-degradation-v-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Halobacterium arginine deiminase fermentation
started_at: '2026-12-12T02:14:49Z'
finished_at: '2026-12-12T03:03:37Z'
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
summary: 34 evidence-scoped edges retain exact source chemistry and qualify catalysis,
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
  - path: data/pathways/l-arginine-degradation-v.yaml
    sha256: 645dd39607d17e33bdd29a9f8429ba6328527ba3847400afad53b974a93dc6d8
    role: target
  - path: research/causal_graphs/2026-12-10/arginine-degradation-v-sources.json
    sha256: 539c1dd807e694cd96cf3b46659e5bc45947c2fca2afd9ad0f131247bc384e51
    role: context
  - path: research/causal_graphs/2026-12-10/fifty-first-batch-authority-additions.json
    sha256: 2f6a5d7e105839986703063c2500b5210ff17de74136aa0414593b59ef9d988d
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:ARGDEGRAD-PWY
  path: data/pathways/l-arginine-degradation-v.yaml
  label: L-arginine degradation V (arginine deiminase pathway)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-arginine-degradation-v.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:ARGDEGRAD-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARGDEGRAD-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARGDEGRAD-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARGDEGRAD-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARGDEGRAD-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARGDEGRAD-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2897.29s (0:48:17) ===========
  target_ids:
  - MetaCyc:ARGDEGRAD-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:ARGDEGRAD-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:ARGDEGRAD-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Four original mapping pairs retained with refreshed native locators; one
    exact AguB mapping added. All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:ARGDEGRAD-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch51/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch51/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 34 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:ARGDEGRAD-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:ARGDEGRAD-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:ARGDEGRAD-PWY; RHEA:19598; RHEA:19515; PMID:8759859; RHEA:30757;
    RHEA:15650; RHEA:19597; RHEA:19513; UniProtKB:Q48295; UniProtKB:Q48296; RHEA:15649;
    RHEA:30755; MetaCyc:CITRULLINE-DEG-PWY; MetaCyc:ARGININE-DEIMINASE-RXN; MetaCyc:ORNCARBAMTRANSFER-RXN;
    MetaCyc:RXN-14196; MetaCyc:RXN0-5222; MetaCyc:MONOMER-663; MetaCyc:MONOMER-662;
    PMID:7868583; PMID:1847623; MetaCyc:ENZRXN-2981; MetaCyc:ENZRXN-2982; MetaCyc:ENZRXN-2983;
    RHEA:10152; MetaCyc:CPLX-2042; UniProtKB:B0R9X5
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four directed native equations and 17 material roles independently balance.
    Three exact handoffs resolve through parent ARGDEGRAD-PWY and nested CITRULLINE-DEG-PWY.
    Four memberships are explicit. Rhea 30757 is the enzymatic phosphate-transfer
    component; Rhea 15650 is spontaneous carbamate breakdown to CO2. Overall Rhea
    10152 carries EC 2.7.2.2 and produces bicarbonate, so equality without a hydration
    bridge is not asserted.
  accessed_at: '2026-12-12T03:03:37Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:ARGDEGRAD-PWY; RHEA:19598; RHEA:19515; PMID:8759859; RHEA:30757;
    RHEA:15650; RHEA:19597; RHEA:19513; UniProtKB:Q48295; UniProtKB:Q48296; RHEA:15649;
    RHEA:30755; MetaCyc:CITRULLINE-DEG-PWY; MetaCyc:ARGININE-DEIMINASE-RXN; MetaCyc:ORNCARBAMTRANSFER-RXN;
    MetaCyc:RXN-14196; MetaCyc:RXN0-5222; MetaCyc:MONOMER-663; MetaCyc:MONOMER-662;
    PMID:7868583; PMID:1847623; MetaCyc:ENZRXN-2981; MetaCyc:ENZRXN-2982; MetaCyc:ENZRXN-2983;
    RHEA:10152; MetaCyc:CPLX-2042; UniProtKB:B0R9X5
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Current NRC-1 ArcC/cOTCase identities and canonical R1 ArcA B0R9X5 are
    distinct from historical L33/DSM670 preparations and Haloferax volcanii WR340
    expression host. Q48294 resolves as a secondary accession of B0R9X5. Three published
    ArcA peptides exactly match the canonical sequence, without proving complete historical
    sequence equivalence. MONOMER-661/G-145 provide no exact UniProt bridge, so no
    mapping is invented.
  accessed_at: '2026-12-12T03:03:37Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:ARGDEGRAD-PWY; RHEA:19598; RHEA:19515; PMID:8759859; RHEA:30757;
    RHEA:15650; RHEA:19597; RHEA:19513; UniProtKB:Q48295; UniProtKB:Q48296; RHEA:15649;
    RHEA:30755; MetaCyc:CITRULLINE-DEG-PWY; MetaCyc:ARGININE-DEIMINASE-RXN; MetaCyc:ORNCARBAMTRANSFER-RXN;
    MetaCyc:RXN-14196; MetaCyc:RXN0-5222; MetaCyc:MONOMER-663; MetaCyc:MONOMER-662;
    PMID:7868583; PMID:1847623; MetaCyc:ENZRXN-2981; MetaCyc:ENZRXN-2982; MetaCyc:ENZRXN-2983;
    RHEA:10152; MetaCyc:CPLX-2042; UniProtKB:B0R9X5
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The complete 1996 scientific body was read through preserved publisher-PDF
    web projections; no original figure pixels were inspected. ArcC expression is
    supported by an indirect carbamoyl-phosphate-depletion assay, not direct ATP measurement.
    The 1995 primary abstract and initial Methods support cOTCase hexamer interpretation
    and synthetic-direction assay, distinct from catabolic flux. The 1991 ArcA abstract
    supports purified activity and a dimer preparation without resolved strain/sequence
    equivalence.
  accessed_at: '2026-12-12T03:03:37Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:ARGDEGRAD-PWY; RHEA:19598; RHEA:19515; PMID:8759859; RHEA:30757;
    RHEA:15650; RHEA:19597; RHEA:19513; UniProtKB:Q48295; UniProtKB:Q48296; RHEA:15649;
    RHEA:30755; MetaCyc:CITRULLINE-DEG-PWY; MetaCyc:ARGININE-DEIMINASE-RXN; MetaCyc:ORNCARBAMTRANSFER-RXN;
    MetaCyc:RXN-14196; MetaCyc:RXN0-5222; MetaCyc:MONOMER-663; MetaCyc:MONOMER-662;
    PMID:7868583; PMID:1847623; MetaCyc:ENZRXN-2981; MetaCyc:ENZRXN-2982; MetaCyc:ENZRXN-2983;
    RHEA:10152; MetaCyc:CPLX-2042; UniProtKB:B0R9X5
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The 1995 full regulation section and 1991 full Methods remain unavailable.
    ArcA dimer stoichiometry is not assigned to the exact current R1 entry, and no
    new ornithine-inhibition edge is inferred. Twentyfold induction in 1996 is transcript-level,
    not enzyme activity. ArcR is putative. Overall bicarbonate chemistry, native CO2
    breakdown, reference taxonomy and experimental strain identity remain distinct.
  accessed_at: '2026-12-12T03:03:37Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-arginine-degradation-v.yaml; pages/records/MetaCyc_ARGDEGRAD-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T03:03:37Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 34 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/arginine-degradation-v-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T03:03:37Z'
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
  summary: Current NRC-1 ArcC/cOTCase identities and canonical R1 ArcA B0R9X5 are
    distinct from historical L33/DSM670 preparations and Haloferax volcanii WR340
    expression host. Q48294 resolves as a secondary accession of B0R9X5. Three published
    ArcA peptides exactly match the canonical sequence, without proving complete historical
    sequence equivalence. MONOMER-661/G-145 provide no exact UniProt bridge, so no
    mapping is invented.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:ARGDEGRAD-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Four directed native equations and 17 material roles independently balance.
    Three exact handoffs resolve through parent ARGDEGRAD-PWY and nested CITRULLINE-DEG-PWY.
    Four memberships are explicit. Rhea 30757 is the enzymatic phosphate-transfer
    component; Rhea 15650 is spontaneous carbamate breakdown to CO2. Overall Rhea
    10152 carries EC 2.7.2.2 and produces bicarbonate, so equality without a hydration
    bridge is not asserted.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:ARGDEGRAD-PWY
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: The complete 1996 scientific body was read through preserved publisher-PDF
    web projections; no original figure pixels were inspected. ArcC expression is
    supported by an indirect carbamoyl-phosphate-depletion assay, not direct ATP measurement.
    The 1995 primary abstract and initial Methods support cOTCase hexamer interpretation
    and synthetic-direction assay, distinct from catabolic flux. The 1991 ArcA abstract
    supports purified activity and a dimer preparation without resolved strain/sequence
    equivalence.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:ARGDEGRAD-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 28 baseline edges have dispositions, yielding 34 scoped edges. Three
    precedence relations become chemical handoffs, four memberships are added, cOTCase
    activity moves to a source-defined hexamer with one assembly relation, and canonical
    ArcA fills the missing protein activity. Two exact native mappings receive current
    locators. Localization and arginine activation remain bounded source annotations;
    unsupported assay taxonomy is removed.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Current NRC-1 ArcC/cOTCase identities and canonical R1 ArcA B0R9X5 are
      distinct from historical L33/DSM670 preparations and Haloferax volcanii WR340
      expression host. Q48294 resolves as a secondary accession of B0R9X5. Three published
      ArcA peptides exactly match the canonical sequence, without proving complete
      historical sequence equivalence. MONOMER-661/G-145 provide no exact UniProt
      bridge, so no mapping is invented.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four directed native equations and 17 material roles independently balance.
      Three exact handoffs resolve through parent ARGDEGRAD-PWY and nested CITRULLINE-DEG-PWY.
      Four memberships are explicit. Rhea 30757 is the enzymatic phosphate-transfer
      component; Rhea 15650 is spontaneous carbamate breakdown to CO2. Overall Rhea
      10152 carries EC 2.7.2.2 and produces bicarbonate, so equality without a hydration
      bridge is not asserted.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 28 baseline edges have dispositions, yielding 34 scoped edges. Three
      precedence relations become chemical handoffs, four memberships are added, cOTCase
      activity moves to a source-defined hexamer with one assembly relation, and canonical
      ArcA fills the missing protein activity. Two exact native mappings receive current
      locators. Localization and arginine activation remain bounded source annotations;
      unsupported assay taxonomy is removed.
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
  - MetaCyc:ARGDEGRAD-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The 1995 full regulation section and 1991 full Methods remain unavailable.
    ArcA dimer stoichiometry is not assigned to the exact current R1 entry, and no
    new ornithine-inhibition edge is inferred. Twentyfold induction in 1996 is transcript-level,
    not enzyme activity. ArcR is putative. Overall bicarbonate chemistry, native CO2
    breakdown, reference taxonomy and experimental strain identity remain distinct.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:ARGDEGRAD-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:ARGDEGRAD-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 1995 full regulation section and 1991 full Methods remain unavailable. ArcA
  dimer stoichiometry is not assigned to the exact current R1 entry, and no new ornithine-inhibition
  edge is inferred. Twentyfold induction in 1996 is transcript-level, not enzyme activity.
  ArcR is putative. Overall bicarbonate chemistry, native CO2 breakdown, reference
  taxonomy and experimental strain identity remain distinct.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 51 baseline
  edges have explicit dispositions, producing 64 scoped edges. Seven net equations
  and 31 material roles independently balance; five handoffs and three source-defined
  assembly coefficients are supported. Five native protein unifications distinguish
  reference identities from experimental preparations. Unreviewed AguB function uses
  primary evidence; canonical R1 ArcA matches three published peptides without an
  invented native mapping. Carbamate phosphate transfer, spontaneous CO2 breakdown
  and overall bicarbonate chemistry remain distinct.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
