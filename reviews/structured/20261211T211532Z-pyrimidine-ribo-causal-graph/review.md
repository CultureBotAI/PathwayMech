# Scientific self-review of E. coli pyrimidine ribonucleoside degradation

- Review: 20261211T211532Z-pyrimidine-ribo-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T20:17:32Z
- Finished UTC: 2026-12-11T21:15:32Z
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
Source: working_tree at Git base fb30eb7799b71edadd65603f7c71be3b1ff2aca2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002038 | data/pathways/pyrimidine-ribonucleosides-degradation.yaml | maintained | Pyrimidine Ribonucleosides Degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0002038 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002038 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002038 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002038 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0002038 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0002038 | ========== 8251 passed, 3 skipped, 12 warnings in 3443.89s (0:57:23) =========== |
| just lint | passed | True | PathBank:SMP0002038 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0002038 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0002038 | Every source mapping and SSSOM export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch45/kgx | passed | True | PathBank:SMP0002038 | All 65 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0002038 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: PathBank:SMP0002038.

Reviewed K-12 CpdB, NupG, Cdd, Udp and DeoB identities are distinct from BL21 mature CpdB constructs, AB1157-1 cpdB mutants, Sphi101 Udp, Y-70-272 partial Cdd and strain 103 DeoB. CpdB residues 20-647 with GPLGS, the deposited Q428R variant and BL21/K-12 sequence differences retain explicit construct scope.

### Balanced chemistry and material handoffs

graph: supported. Targets: PathBank:SMP0002038.

Seven directed equations and 27 material roles independently balance against Rhea 142 and ChEBI 255. The five biochemical reactions and two imports retain compartment-specific chemical wrappers. Six handoffs match actual material roles; seven source pathway memberships are added. The two-reaction MetaCyc core is not equated to the full PathBank route.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: PathBank:SMP0002038.

Complete CpdB biochemical and genetic sources support bounded substrate hydrolysis and mutant growth evidence. The 2021 phosphate inhibition constants apply to artificial bis4NPP substrate and distinguish mature CpdB from its N-domain. Complete 1977 Udp measurements support a preparation-specific octamer estimate, distinct from later crystal hexamers. Cdd uridine and added-zinc inhibition are conditional on a partial preparation and a retained substrate-label conflict. NupG binding and apo structures do not directly measure transport flux.

### Source and graph coverage

completeness: supported. Targets: PathBank:SMP0002038.

All 55 original edges, source mappings and participants are retained, with seven memberships and three inhibition edges added. Fourteen unsupported reference-organism assay-taxon annotations are removed. Two source component coefficients, native transport roles, localization annotations and model-derived metal assignments remain evidence-scoped.

### Remaining source and physiological limits

evidence: unknown. Targets: PathBank:SMP0002038.

CpdB 2016 does not directly assay 3-prime-UMP in its displayed substrate table. Modeled dimetal sites and assay manganese do not establish native occupancy. CpdB 2021 and NupG 2021 figure pixels and supplements were not inspected. Some other publications remain abstract-only. The Cdd Table V tracer wording conflicts with Method 3; no unqualified physiological inhibition constant follows.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0002038.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | PathBank:SMP0002038; MetaCyc:CPDB-MONOMER; MetaCyc:RXN-14091; MetaCyc:RXN-14115; MetaCyc:URPHOS-CPLX; MetaCyc:URPHOS-MONOMER; MetaCyc:URPHOS-RXN; MetaCyc:CYTIDEAM2-RXN; MetaCyc:PPENTOMUT-MONOMER; MetaCyc:NUPG-MONOMER; MetaCyc:PWY0-1295; UniProtKB:P08331; UniProtKB:P0ABF6; UniProtKB:P12758; UniProtKB:P0A6K6; UniProtKB:P0AFF4; RHEA:27879; RHEA:27891; RHEA:16070; RHEA:24389; RHEA:18794; RHEA:29953; RHEA:29985; GO:0042597; PMID:6251162; PMID:12499542; PMID:27294396; PMID:33640454; PMID:1089430; PMID:16751; PMID:15513740; PMID:374403; PMID:4202859; RHEA:16069; RHEA:18793; RHEA:24388; RHEA:27878; RHEA:27890; RHEA:29951; RHEA:29983; PMID:8289286; PMID:1567863; PMID:4992818; PMID:3005231; PMID:33671286; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Seven directed equations and 27 material roles independently balance against Rhea 142 and ChEBI 255. The five biochemical reactions and two imports retain compartment-specific chemical wrappers. Six handoffs match actual material roles; seven source pathway memberships are added. The two-reaction MetaCyc core is not equated to the full PathBank route. |
| identity | PathBank:SMP0002038; MetaCyc:CPDB-MONOMER; MetaCyc:RXN-14091; MetaCyc:RXN-14115; MetaCyc:URPHOS-CPLX; MetaCyc:URPHOS-MONOMER; MetaCyc:URPHOS-RXN; MetaCyc:CYTIDEAM2-RXN; MetaCyc:PPENTOMUT-MONOMER; MetaCyc:NUPG-MONOMER; MetaCyc:PWY0-1295; UniProtKB:P08331; UniProtKB:P0ABF6; UniProtKB:P12758; UniProtKB:P0A6K6; UniProtKB:P0AFF4; RHEA:27879; RHEA:27891; RHEA:16070; RHEA:24389; RHEA:18794; RHEA:29953; RHEA:29985; GO:0042597; PMID:6251162; PMID:12499542; PMID:27294396; PMID:33640454; PMID:1089430; PMID:16751; PMID:15513740; PMID:374403; PMID:4202859; RHEA:16069; RHEA:18793; RHEA:24388; RHEA:27878; RHEA:27890; RHEA:29951; RHEA:29983; PMID:8289286; PMID:1567863; PMID:4992818; PMID:3005231; PMID:33671286; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Reviewed K-12 CpdB, NupG, Cdd, Udp and DeoB identities are distinct from BL21 mature CpdB constructs, AB1157-1 cpdB mutants, Sphi101 Udp, Y-70-272 partial Cdd and strain 103 DeoB. CpdB residues 20-647 with GPLGS, the deposited Q428R variant and BL21/K-12 sequence differences retain explicit construct scope. |
| primary | PathBank:SMP0002038; MetaCyc:CPDB-MONOMER; MetaCyc:RXN-14091; MetaCyc:RXN-14115; MetaCyc:URPHOS-CPLX; MetaCyc:URPHOS-MONOMER; MetaCyc:URPHOS-RXN; MetaCyc:CYTIDEAM2-RXN; MetaCyc:PPENTOMUT-MONOMER; MetaCyc:NUPG-MONOMER; MetaCyc:PWY0-1295; UniProtKB:P08331; UniProtKB:P0ABF6; UniProtKB:P12758; UniProtKB:P0A6K6; UniProtKB:P0AFF4; RHEA:27879; RHEA:27891; RHEA:16070; RHEA:24389; RHEA:18794; RHEA:29953; RHEA:29985; GO:0042597; PMID:6251162; PMID:12499542; PMID:27294396; PMID:33640454; PMID:1089430; PMID:16751; PMID:15513740; PMID:374403; PMID:4202859; RHEA:16069; RHEA:18793; RHEA:24388; RHEA:27878; RHEA:27890; RHEA:29951; RHEA:29983; PMID:8289286; PMID:1567863; PMID:4992818; PMID:3005231; PMID:33671286; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete CpdB biochemical and genetic sources support bounded substrate hydrolysis and mutant growth evidence. The 2021 phosphate inhibition constants apply to artificial bis4NPP substrate and distinguish mature CpdB from its N-domain. Complete 1977 Udp measurements support a preparation-specific octamer estimate, distinct from later crystal hexamers. Cdd uridine and added-zinc inhibition are conditional on a partial preparation and a retained substrate-label conflict. NupG binding and apo structures do not directly measure transport flux. |
| boundaries | PathBank:SMP0002038; MetaCyc:CPDB-MONOMER; MetaCyc:RXN-14091; MetaCyc:RXN-14115; MetaCyc:URPHOS-CPLX; MetaCyc:URPHOS-MONOMER; MetaCyc:URPHOS-RXN; MetaCyc:CYTIDEAM2-RXN; MetaCyc:PPENTOMUT-MONOMER; MetaCyc:NUPG-MONOMER; MetaCyc:PWY0-1295; UniProtKB:P08331; UniProtKB:P0ABF6; UniProtKB:P12758; UniProtKB:P0A6K6; UniProtKB:P0AFF4; RHEA:27879; RHEA:27891; RHEA:16070; RHEA:24389; RHEA:18794; RHEA:29953; RHEA:29985; GO:0042597; PMID:6251162; PMID:12499542; PMID:27294396; PMID:33640454; PMID:1089430; PMID:16751; PMID:15513740; PMID:374403; PMID:4202859; RHEA:16069; RHEA:18793; RHEA:24388; RHEA:27878; RHEA:27890; RHEA:29951; RHEA:29983; PMID:8289286; PMID:1567863; PMID:4992818; PMID:3005231; PMID:33671286; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | CpdB 2016 does not directly assay 3-prime-UMP in its displayed substrate table. Modeled dimetal sites and assay manganese do not establish native occupancy. CpdB 2021 and NupG 2021 figure pixels and supplements were not inspected. Some other publications remain abstract-only. The Cdd Table V tracer wording conflicts with Method 3; no unqualified physiological inhibition constant follows. |
| projection | data/pathways/pyrimidine-ribonucleosides-degradation.yaml; pages/records/PathBank_SMP0002038.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 65 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyrimidine-ribo-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- CpdB 2016 does not directly assay 3-prime-UMP in its displayed substrate table. Modeled dimetal sites and assay manganese do not establish native occupancy. CpdB 2021 and NupG 2021 figure pixels and supplements were not inspected. Some other publications remain abstract-only. The Cdd Table V tracer wording conflicts with Method 3; no unqualified physiological inhibition constant follows.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All ninety-six original edges are retained, with seven source memberships and six conditional inhibition edges added. Twelve reactions and fifty formal material roles independently balance. Ten chemical handoffs and four assembly coefficients preserve exact source roles. CpdB construct-specific phosphatase and artificial-substrate inhibition evidence, Udp preparation-dependent assembly, and Tdk bacterial versus phage assay rows remain distinct. Binding data and mutant salvage phenotypes do not establish wild-type pathway flux.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T211532Z-pyrimidine-ribo-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli pyrimidine ribonucleoside degradation
started_at: '2026-12-11T20:17:32Z'
finished_at: '2026-12-11T21:15:32Z'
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
  git_revision: fb30eb7799b71edadd65603f7c71be3b1ff2aca2
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5ed4013830212cfe9516cdd686fed67bfbeeb436f540aac30dfe8979643b40e8
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 562995f653c7f3eb947f59963d4846bc108a3a34f7759d185e842f5c8abee3fb
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a63e58419486ce657b80345c694cc35c467095d1676ec007162df49323b33529
    role: context
  - path: data/pathways/pyrimidine-ribonucleosides-degradation.yaml
    sha256: 8994fbeaa271905d82de17d242f82c0d91022b60a88a5f9277ee06dd91eb8665
    role: target
  - path: research/causal_graphs/2026-12-10/forty-fifth-batch-authority-additions.json
    sha256: 63c7abfae8479065e4b2686c13b08a3914c5a54357728020ec4cd5eef03c0d05
    role: context
  - path: research/causal_graphs/2026-12-10/pyrimidine-ribo-sources.json
    sha256: 8e7933029fd39cac17a5e11a4c749287e91376446e86a47388e7511ea2828590
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: PathBank:SMP0002038
  path: data/pathways/pyrimidine-ribonucleosides-degradation.yaml
  label: Pyrimidine Ribonucleosides Degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyrimidine-ribonucleosides-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002038
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002038
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002038
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002038
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002038
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002038
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3443.89s (0:57:23) ===========
  target_ids:
  - PathBank:SMP0002038
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0002038
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0002038
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Every source mapping and SSSOM export byte preserved.
  target_ids:
  - PathBank:SMP0002038
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch45/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch45/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 65 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0002038
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002038
evidence:
- evidence_id: native
  kind: database
  reference: PathBank:SMP0002038; MetaCyc:CPDB-MONOMER; MetaCyc:RXN-14091; MetaCyc:RXN-14115;
    MetaCyc:URPHOS-CPLX; MetaCyc:URPHOS-MONOMER; MetaCyc:URPHOS-RXN; MetaCyc:CYTIDEAM2-RXN;
    MetaCyc:PPENTOMUT-MONOMER; MetaCyc:NUPG-MONOMER; MetaCyc:PWY0-1295; UniProtKB:P08331;
    UniProtKB:P0ABF6; UniProtKB:P12758; UniProtKB:P0A6K6; UniProtKB:P0AFF4; RHEA:27879;
    RHEA:27891; RHEA:16070; RHEA:24389; RHEA:18794; RHEA:29953; RHEA:29985; GO:0042597;
    PMID:6251162; PMID:12499542; PMID:27294396; PMID:33640454; PMID:1089430; PMID:16751;
    PMID:15513740; PMID:374403; PMID:4202859; RHEA:16069; RHEA:18793; RHEA:24388;
    RHEA:27878; RHEA:27890; RHEA:29951; RHEA:29983; PMID:8289286; PMID:1567863; PMID:4992818;
    PMID:3005231; PMID:33671286
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Seven directed equations and 27 material roles independently balance against
    Rhea 142 and ChEBI 255. The five biochemical reactions and two imports retain
    compartment-specific chemical wrappers. Six handoffs match actual material roles;
    seven source pathway memberships are added. The two-reaction MetaCyc core is not
    equated to the full PathBank route.
  accessed_at: '2026-12-11T21:15:32Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: PathBank:SMP0002038; MetaCyc:CPDB-MONOMER; MetaCyc:RXN-14091; MetaCyc:RXN-14115;
    MetaCyc:URPHOS-CPLX; MetaCyc:URPHOS-MONOMER; MetaCyc:URPHOS-RXN; MetaCyc:CYTIDEAM2-RXN;
    MetaCyc:PPENTOMUT-MONOMER; MetaCyc:NUPG-MONOMER; MetaCyc:PWY0-1295; UniProtKB:P08331;
    UniProtKB:P0ABF6; UniProtKB:P12758; UniProtKB:P0A6K6; UniProtKB:P0AFF4; RHEA:27879;
    RHEA:27891; RHEA:16070; RHEA:24389; RHEA:18794; RHEA:29953; RHEA:29985; GO:0042597;
    PMID:6251162; PMID:12499542; PMID:27294396; PMID:33640454; PMID:1089430; PMID:16751;
    PMID:15513740; PMID:374403; PMID:4202859; RHEA:16069; RHEA:18793; RHEA:24388;
    RHEA:27878; RHEA:27890; RHEA:29951; RHEA:29983; PMID:8289286; PMID:1567863; PMID:4992818;
    PMID:3005231; PMID:33671286
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Reviewed K-12 CpdB, NupG, Cdd, Udp and DeoB identities are distinct from
    BL21 mature CpdB constructs, AB1157-1 cpdB mutants, Sphi101 Udp, Y-70-272 partial
    Cdd and strain 103 DeoB. CpdB residues 20-647 with GPLGS, the deposited Q428R
    variant and BL21/K-12 sequence differences retain explicit construct scope.
  accessed_at: '2026-12-11T21:15:32Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PathBank:SMP0002038; MetaCyc:CPDB-MONOMER; MetaCyc:RXN-14091; MetaCyc:RXN-14115;
    MetaCyc:URPHOS-CPLX; MetaCyc:URPHOS-MONOMER; MetaCyc:URPHOS-RXN; MetaCyc:CYTIDEAM2-RXN;
    MetaCyc:PPENTOMUT-MONOMER; MetaCyc:NUPG-MONOMER; MetaCyc:PWY0-1295; UniProtKB:P08331;
    UniProtKB:P0ABF6; UniProtKB:P12758; UniProtKB:P0A6K6; UniProtKB:P0AFF4; RHEA:27879;
    RHEA:27891; RHEA:16070; RHEA:24389; RHEA:18794; RHEA:29953; RHEA:29985; GO:0042597;
    PMID:6251162; PMID:12499542; PMID:27294396; PMID:33640454; PMID:1089430; PMID:16751;
    PMID:15513740; PMID:374403; PMID:4202859; RHEA:16069; RHEA:18793; RHEA:24388;
    RHEA:27878; RHEA:27890; RHEA:29951; RHEA:29983; PMID:8289286; PMID:1567863; PMID:4992818;
    PMID:3005231; PMID:33671286
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete CpdB biochemical and genetic sources support bounded substrate
    hydrolysis and mutant growth evidence. The 2021 phosphate inhibition constants
    apply to artificial bis4NPP substrate and distinguish mature CpdB from its N-domain.
    Complete 1977 Udp measurements support a preparation-specific octamer estimate,
    distinct from later crystal hexamers. Cdd uridine and added-zinc inhibition are
    conditional on a partial preparation and a retained substrate-label conflict.
    NupG binding and apo structures do not directly measure transport flux.
  accessed_at: '2026-12-11T21:15:32Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PathBank:SMP0002038; MetaCyc:CPDB-MONOMER; MetaCyc:RXN-14091; MetaCyc:RXN-14115;
    MetaCyc:URPHOS-CPLX; MetaCyc:URPHOS-MONOMER; MetaCyc:URPHOS-RXN; MetaCyc:CYTIDEAM2-RXN;
    MetaCyc:PPENTOMUT-MONOMER; MetaCyc:NUPG-MONOMER; MetaCyc:PWY0-1295; UniProtKB:P08331;
    UniProtKB:P0ABF6; UniProtKB:P12758; UniProtKB:P0A6K6; UniProtKB:P0AFF4; RHEA:27879;
    RHEA:27891; RHEA:16070; RHEA:24389; RHEA:18794; RHEA:29953; RHEA:29985; GO:0042597;
    PMID:6251162; PMID:12499542; PMID:27294396; PMID:33640454; PMID:1089430; PMID:16751;
    PMID:15513740; PMID:374403; PMID:4202859; RHEA:16069; RHEA:18793; RHEA:24388;
    RHEA:27878; RHEA:27890; RHEA:29951; RHEA:29983; PMID:8289286; PMID:1567863; PMID:4992818;
    PMID:3005231; PMID:33671286
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: CpdB 2016 does not directly assay 3-prime-UMP in its displayed substrate
    table. Modeled dimetal sites and assay manganese do not establish native occupancy.
    CpdB 2021 and NupG 2021 figure pixels and supplements were not inspected. Some
    other publications remain abstract-only. The Cdd Table V tracer wording conflicts
    with Method 3; no unqualified physiological inhibition constant follows.
  accessed_at: '2026-12-11T21:15:32Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/pyrimidine-ribonucleosides-degradation.yaml; pages/records/PathBank_SMP0002038.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T21:15:32Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 65 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyrimidine-ribo-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T21:15:32Z'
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
  summary: Reviewed K-12 CpdB, NupG, Cdd, Udp and DeoB identities are distinct from
    BL21 mature CpdB constructs, AB1157-1 cpdB mutants, Sphi101 Udp, Y-70-272 partial
    Cdd and strain 103 DeoB. CpdB residues 20-647 with GPLGS, the deposited Q428R
    variant and BL21/K-12 sequence differences retain explicit construct scope.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - PathBank:SMP0002038
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Seven directed equations and 27 material roles independently balance against
    Rhea 142 and ChEBI 255. The five biochemical reactions and two imports retain
    compartment-specific chemical wrappers. Six handoffs match actual material roles;
    seven source pathway memberships are added. The two-reaction MetaCyc core is not
    equated to the full PathBank route.
  evidence_ids:
  - native
  target_ids:
  - PathBank:SMP0002038
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Complete CpdB biochemical and genetic sources support bounded substrate
    hydrolysis and mutant growth evidence. The 2021 phosphate inhibition constants
    apply to artificial bis4NPP substrate and distinguish mature CpdB from its N-domain.
    Complete 1977 Udp measurements support a preparation-specific octamer estimate,
    distinct from later crystal hexamers. Cdd uridine and added-zinc inhibition are
    conditional on a partial preparation and a retained substrate-label conflict.
    NupG binding and apo structures do not directly measure transport flux.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - PathBank:SMP0002038
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 55 original edges, source mappings and participants are retained, with
    seven memberships and three inhibition edges added. Fourteen unsupported reference-organism
    assay-taxon annotations are removed. Two source component coefficients, native
    transport roles, localization annotations and model-derived metal assignments
    remain evidence-scoped.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Reviewed K-12 CpdB, NupG, Cdd, Udp and DeoB identities are distinct from
      BL21 mature CpdB constructs, AB1157-1 cpdB mutants, Sphi101 Udp, Y-70-272 partial
      Cdd and strain 103 DeoB. CpdB residues 20-647 with GPLGS, the deposited Q428R
      variant and BL21/K-12 sequence differences retain explicit construct scope.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Seven directed equations and 27 material roles independently balance against
      Rhea 142 and ChEBI 255. The five biochemical reactions and two imports retain
      compartment-specific chemical wrappers. Six handoffs match actual material roles;
      seven source pathway memberships are added. The two-reaction MetaCyc core is
      not equated to the full PathBank route.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 55 original edges, source mappings and participants are retained, with
      seven memberships and three inhibition edges added. Fourteen unsupported reference-organism
      assay-taxon annotations are removed. Two source component coefficients, native
      transport roles, localization annotations and model-derived metal assignments
      remain evidence-scoped.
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
  - PathBank:SMP0002038
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: CpdB 2016 does not directly assay 3-prime-UMP in its displayed substrate
    table. Modeled dimetal sites and assay manganese do not establish native occupancy.
    CpdB 2021 and NupG 2021 figure pixels and supplements were not inspected. Some
    other publications remain abstract-only. The Cdd Table V tracer wording conflicts
    with Method 3; no unqualified physiological inhibition constant follows.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - PathBank:SMP0002038
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0002038
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- CpdB 2016 does not directly assay 3-prime-UMP in its displayed substrate table.
  Modeled dimetal sites and assay manganese do not establish native occupancy. CpdB
  2021 and NupG 2021 figure pixels and supplements were not inspected. Some other
  publications remain abstract-only. The Cdd Table V tracer wording conflicts with
  Method 3; no unqualified physiological inhibition constant follows.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All ninety-six
  original edges are retained, with seven source memberships and six conditional inhibition
  edges added. Twelve reactions and fifty formal material roles independently balance.
  Ten chemical handoffs and four assembly coefficients preserve exact source roles.
  CpdB construct-specific phosphatase and artificial-substrate inhibition evidence,
  Udp preparation-dependent assembly, and Tdk bacterial versus phage assay rows remain
  distinct. Binding data and mutant salvage phenotypes do not establish wild-type
  pathway flux.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
