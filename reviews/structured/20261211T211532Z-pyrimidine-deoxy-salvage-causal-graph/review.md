# Scientific self-review of E. coli pyrimidine deoxyribonucleotide salvage

- Review: 20261211T211532Z-pyrimidine-deoxy-salvage-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T20:17:37Z
- Finished UTC: 2026-12-11T21:15:32Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

44 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base fb30eb7799b71edadd65603f7c71be3b1ff2aca2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0010139 | data/pathways/pyrimidine-deoxyribonucleotide-salvage.yaml | maintained | pyrimidine deoxyribonucleotide salvage |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | GO:0010139 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | GO:0010139 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | GO:0010139 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | GO:0010139 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | GO:0010139 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | GO:0010139 | ========== 8251 passed, 3 skipped, 12 warnings in 3443.89s (0:57:23) =========== |
| just lint | passed | True | GO:0010139 | All checks passed. |
| just render-pages | passed | True | GO:0010139 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | GO:0010139 | Every source mapping and SSSOM export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch45/kgx | passed | True | GO:0010139 | All 44 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | GO:0010139 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: GO:0010139.

Native Cdd, DeoA and Tdk reference identities are separated from Y-70-272 partial Cdd, KL16-derived salvage mutants and W3110 DNA or crude extracts. Tdk cloning and KY895 complementation do not establish universal native oligomerization. The indexed DeoA PDB DOI is retained separately from the exact-title Crossref article DOI.

### Balanced chemistry and material handoffs

graph: supported. Targets: GO:0010139.

Five equations and 23 material roles independently balance against Rhea 142 and ChEBI 255. Four handoffs connect the deoxyuridine/dUMP branch and sugar-phosphate-dependent thymine/thymidine/dTMP branch. The thymidine-synthesis direction is reverse to the Rhea master. Four incoming PathBank transports stay outside the selected biochemical boundary; differently composed MetaCyc PWY-7199 is not an exact pathway match.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: GO:0010139.

Complete Cdd experiments support conditional uridine and high-added-zinc inhibition, with substrate-label uncertainty retained. The 1992 abstract supports bound zinc separately from excess-zinc inhibition. Complete 1991 Tdk and 1967 kinase papers support bacterial function and host dTTP inhibition. Table II uninfected W3110 produces 46.8 versus 1.0 nmol nucleotide with 0.7 mM added dTTP; phage T4D-induced metal-omission rows do not establish bacterial Tdk metal requirements. Mutant salvage phenotypes remain distinct from wild-type flux.

### Source and graph coverage

completeness: supported. Targets: GO:0010139.

All 41 original edges, source mappings and participants are retained, with three inhibition edges added. Twelve unsupported assay-taxon annotations are removed. Native Cdd and DeoA two-copy components are preserved; the approximately 82 kDa Tdk extract species does not fix an oligomer count. Exact native pathway context and five source reaction directions were checked.

### Remaining source and physiological limits

evidence: unknown. Targets: GO:0010139.

Tdk remains multimeric without a forced tetramer or trimer assignment. Cdd 1973 Table V names cytidine tracer while Method 3 names deoxycytidine. Cdd and DeoA structural sources are abstract-only here, and exact donor/host constructs remain unresolved where not reported. Crude-extract dTTP inhibition establishes neither a purified binding constant nor intracellular feedback strength.

### Native and generated agreement

representation: supported. Targets: GO:0010139.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | RHEA:13434; RHEA:22825; RHEA:16039; RHEA:28207; RHEA:19130; MetaCyc:CYTIDEAM-CPLX; MetaCyc:CYTIDEAM-MONOMER; PMID:8289286; MetaCyc:DEOA-CPLX; MetaCyc:DEOA-MONOMER; PMID:2199449; MetaCyc:CPLX0-8261; MetaCyc:TDK-MONOMER; UniProtKB:P23331; PMID:2041474; MetaCyc:CYTIDEAM-RXN; PMID:4202859; MetaCyc:URA-PHOSPH-RXN; UniProtKB:P07650; MetaCyc:THYM-PHOSPH-RXN; MetaCyc:DURIDKI-RXN; MetaCyc:DURIDKI-ENZRXN; PMID:17827303; MetaCyc:THYKI-RXN; UniProtKB:P0ABF6; PathBank:SMP0002073; GO:0010139; RHEA:13433; RHEA:16037; RHEA:19129; RHEA:22824; RHEA:28206; PMID:1567863; PMID:4228236; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Five equations and 23 material roles independently balance against Rhea 142 and ChEBI 255. Four handoffs connect the deoxyuridine/dUMP branch and sugar-phosphate-dependent thymine/thymidine/dTMP branch. The thymidine-synthesis direction is reverse to the Rhea master. Four incoming PathBank transports stay outside the selected biochemical boundary; differently composed MetaCyc PWY-7199 is not an exact pathway match. |
| identity | RHEA:13434; RHEA:22825; RHEA:16039; RHEA:28207; RHEA:19130; MetaCyc:CYTIDEAM-CPLX; MetaCyc:CYTIDEAM-MONOMER; PMID:8289286; MetaCyc:DEOA-CPLX; MetaCyc:DEOA-MONOMER; PMID:2199449; MetaCyc:CPLX0-8261; MetaCyc:TDK-MONOMER; UniProtKB:P23331; PMID:2041474; MetaCyc:CYTIDEAM-RXN; PMID:4202859; MetaCyc:URA-PHOSPH-RXN; UniProtKB:P07650; MetaCyc:THYM-PHOSPH-RXN; MetaCyc:DURIDKI-RXN; MetaCyc:DURIDKI-ENZRXN; PMID:17827303; MetaCyc:THYKI-RXN; UniProtKB:P0ABF6; PathBank:SMP0002073; GO:0010139; RHEA:13433; RHEA:16037; RHEA:19129; RHEA:22824; RHEA:28206; PMID:1567863; PMID:4228236; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Native Cdd, DeoA and Tdk reference identities are separated from Y-70-272 partial Cdd, KL16-derived salvage mutants and W3110 DNA or crude extracts. Tdk cloning and KY895 complementation do not establish universal native oligomerization. The indexed DeoA PDB DOI is retained separately from the exact-title Crossref article DOI. |
| primary | RHEA:13434; RHEA:22825; RHEA:16039; RHEA:28207; RHEA:19130; MetaCyc:CYTIDEAM-CPLX; MetaCyc:CYTIDEAM-MONOMER; PMID:8289286; MetaCyc:DEOA-CPLX; MetaCyc:DEOA-MONOMER; PMID:2199449; MetaCyc:CPLX0-8261; MetaCyc:TDK-MONOMER; UniProtKB:P23331; PMID:2041474; MetaCyc:CYTIDEAM-RXN; PMID:4202859; MetaCyc:URA-PHOSPH-RXN; UniProtKB:P07650; MetaCyc:THYM-PHOSPH-RXN; MetaCyc:DURIDKI-RXN; MetaCyc:DURIDKI-ENZRXN; PMID:17827303; MetaCyc:THYKI-RXN; UniProtKB:P0ABF6; PathBank:SMP0002073; GO:0010139; RHEA:13433; RHEA:16037; RHEA:19129; RHEA:22824; RHEA:28206; PMID:1567863; PMID:4228236; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete Cdd experiments support conditional uridine and high-added-zinc inhibition, with substrate-label uncertainty retained. The 1992 abstract supports bound zinc separately from excess-zinc inhibition. Complete 1991 Tdk and 1967 kinase papers support bacterial function and host dTTP inhibition. Table II uninfected W3110 produces 46.8 versus 1.0 nmol nucleotide with 0.7 mM added dTTP; phage T4D-induced metal-omission rows do not establish bacterial Tdk metal requirements. Mutant salvage phenotypes remain distinct from wild-type flux. |
| boundaries | RHEA:13434; RHEA:22825; RHEA:16039; RHEA:28207; RHEA:19130; MetaCyc:CYTIDEAM-CPLX; MetaCyc:CYTIDEAM-MONOMER; PMID:8289286; MetaCyc:DEOA-CPLX; MetaCyc:DEOA-MONOMER; PMID:2199449; MetaCyc:CPLX0-8261; MetaCyc:TDK-MONOMER; UniProtKB:P23331; PMID:2041474; MetaCyc:CYTIDEAM-RXN; PMID:4202859; MetaCyc:URA-PHOSPH-RXN; UniProtKB:P07650; MetaCyc:THYM-PHOSPH-RXN; MetaCyc:DURIDKI-RXN; MetaCyc:DURIDKI-ENZRXN; PMID:17827303; MetaCyc:THYKI-RXN; UniProtKB:P0ABF6; PathBank:SMP0002073; GO:0010139; RHEA:13433; RHEA:16037; RHEA:19129; RHEA:22824; RHEA:28206; PMID:1567863; PMID:4228236; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Tdk remains multimeric without a forced tetramer or trimer assignment. Cdd 1973 Table V names cytidine tracer while Method 3 names deoxycytidine. Cdd and DeoA structural sources are abstract-only here, and exact donor/host constructs remain unresolved where not reported. Crude-extract dTTP inhibition establishes neither a purified binding constant nor intracellular feedback strength. |
| projection | data/pathways/pyrimidine-deoxyribonucleotide-salvage.yaml; pages/records/GO_0010139.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 44 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyrimidine-deoxy-salvage-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Tdk remains multimeric without a forced tetramer or trimer assignment. Cdd 1973 Table V names cytidine tracer while Method 3 names deoxycytidine. Cdd and DeoA structural sources are abstract-only here, and exact donor/host constructs remain unresolved where not reported. Crude-extract dTTP inhibition establishes neither a purified binding constant nor intracellular feedback strength.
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
review_id: 20261211T211532Z-pyrimidine-deoxy-salvage-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli pyrimidine deoxyribonucleotide salvage
started_at: '2026-12-11T20:17:37Z'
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
summary: 44 evidence-scoped edges retain exact source chemistry and qualify catalysis,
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
  - path: data/pathways/pyrimidine-deoxyribonucleotide-salvage.yaml
    sha256: f72c10aad43a326bb2c8403ec3f91296af8603a6a593cc0e68c2d49034979536
    role: target
  - path: research/causal_graphs/2026-12-10/forty-fifth-batch-authority-additions.json
    sha256: 63c7abfae8479065e4b2686c13b08a3914c5a54357728020ec4cd5eef03c0d05
    role: context
  - path: research/causal_graphs/2026-12-10/pyrimidine-deoxy-salvage-sources.json
    sha256: 7c1186ae1753a462d82806b0bed0784e961ec57e03f8c37124a1338ea4ccde88
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: GO:0010139
  path: data/pathways/pyrimidine-deoxyribonucleotide-salvage.yaml
  label: pyrimidine deoxyribonucleotide salvage
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyrimidine-deoxyribonucleotide-salvage.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:0010139
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0010139
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0010139
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0010139
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0010139
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0010139
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3443.89s (0:57:23) ===========
  target_ids:
  - GO:0010139
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - GO:0010139
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - GO:0010139
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Every source mapping and SSSOM export byte preserved.
  target_ids:
  - GO:0010139
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch45/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch45/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 44 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - GO:0010139
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - GO:0010139
evidence:
- evidence_id: native
  kind: database
  reference: RHEA:13434; RHEA:22825; RHEA:16039; RHEA:28207; RHEA:19130; MetaCyc:CYTIDEAM-CPLX;
    MetaCyc:CYTIDEAM-MONOMER; PMID:8289286; MetaCyc:DEOA-CPLX; MetaCyc:DEOA-MONOMER;
    PMID:2199449; MetaCyc:CPLX0-8261; MetaCyc:TDK-MONOMER; UniProtKB:P23331; PMID:2041474;
    MetaCyc:CYTIDEAM-RXN; PMID:4202859; MetaCyc:URA-PHOSPH-RXN; UniProtKB:P07650;
    MetaCyc:THYM-PHOSPH-RXN; MetaCyc:DURIDKI-RXN; MetaCyc:DURIDKI-ENZRXN; PMID:17827303;
    MetaCyc:THYKI-RXN; UniProtKB:P0ABF6; PathBank:SMP0002073; GO:0010139; RHEA:13433;
    RHEA:16037; RHEA:19129; RHEA:22824; RHEA:28206; PMID:1567863; PMID:4228236
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Five equations and 23 material roles independently balance against Rhea
    142 and ChEBI 255. Four handoffs connect the deoxyuridine/dUMP branch and sugar-phosphate-dependent
    thymine/thymidine/dTMP branch. The thymidine-synthesis direction is reverse to
    the Rhea master. Four incoming PathBank transports stay outside the selected biochemical
    boundary; differently composed MetaCyc PWY-7199 is not an exact pathway match.
  accessed_at: '2026-12-11T21:15:32Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: RHEA:13434; RHEA:22825; RHEA:16039; RHEA:28207; RHEA:19130; MetaCyc:CYTIDEAM-CPLX;
    MetaCyc:CYTIDEAM-MONOMER; PMID:8289286; MetaCyc:DEOA-CPLX; MetaCyc:DEOA-MONOMER;
    PMID:2199449; MetaCyc:CPLX0-8261; MetaCyc:TDK-MONOMER; UniProtKB:P23331; PMID:2041474;
    MetaCyc:CYTIDEAM-RXN; PMID:4202859; MetaCyc:URA-PHOSPH-RXN; UniProtKB:P07650;
    MetaCyc:THYM-PHOSPH-RXN; MetaCyc:DURIDKI-RXN; MetaCyc:DURIDKI-ENZRXN; PMID:17827303;
    MetaCyc:THYKI-RXN; UniProtKB:P0ABF6; PathBank:SMP0002073; GO:0010139; RHEA:13433;
    RHEA:16037; RHEA:19129; RHEA:22824; RHEA:28206; PMID:1567863; PMID:4228236
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Native Cdd, DeoA and Tdk reference identities are separated from Y-70-272
    partial Cdd, KL16-derived salvage mutants and W3110 DNA or crude extracts. Tdk
    cloning and KY895 complementation do not establish universal native oligomerization.
    The indexed DeoA PDB DOI is retained separately from the exact-title Crossref
    article DOI.
  accessed_at: '2026-12-11T21:15:32Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: RHEA:13434; RHEA:22825; RHEA:16039; RHEA:28207; RHEA:19130; MetaCyc:CYTIDEAM-CPLX;
    MetaCyc:CYTIDEAM-MONOMER; PMID:8289286; MetaCyc:DEOA-CPLX; MetaCyc:DEOA-MONOMER;
    PMID:2199449; MetaCyc:CPLX0-8261; MetaCyc:TDK-MONOMER; UniProtKB:P23331; PMID:2041474;
    MetaCyc:CYTIDEAM-RXN; PMID:4202859; MetaCyc:URA-PHOSPH-RXN; UniProtKB:P07650;
    MetaCyc:THYM-PHOSPH-RXN; MetaCyc:DURIDKI-RXN; MetaCyc:DURIDKI-ENZRXN; PMID:17827303;
    MetaCyc:THYKI-RXN; UniProtKB:P0ABF6; PathBank:SMP0002073; GO:0010139; RHEA:13433;
    RHEA:16037; RHEA:19129; RHEA:22824; RHEA:28206; PMID:1567863; PMID:4228236
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete Cdd experiments support conditional uridine and high-added-zinc
    inhibition, with substrate-label uncertainty retained. The 1992 abstract supports
    bound zinc separately from excess-zinc inhibition. Complete 1991 Tdk and 1967
    kinase papers support bacterial function and host dTTP inhibition. Table II uninfected
    W3110 produces 46.8 versus 1.0 nmol nucleotide with 0.7 mM added dTTP; phage T4D-induced
    metal-omission rows do not establish bacterial Tdk metal requirements. Mutant
    salvage phenotypes remain distinct from wild-type flux.
  accessed_at: '2026-12-11T21:15:32Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: RHEA:13434; RHEA:22825; RHEA:16039; RHEA:28207; RHEA:19130; MetaCyc:CYTIDEAM-CPLX;
    MetaCyc:CYTIDEAM-MONOMER; PMID:8289286; MetaCyc:DEOA-CPLX; MetaCyc:DEOA-MONOMER;
    PMID:2199449; MetaCyc:CPLX0-8261; MetaCyc:TDK-MONOMER; UniProtKB:P23331; PMID:2041474;
    MetaCyc:CYTIDEAM-RXN; PMID:4202859; MetaCyc:URA-PHOSPH-RXN; UniProtKB:P07650;
    MetaCyc:THYM-PHOSPH-RXN; MetaCyc:DURIDKI-RXN; MetaCyc:DURIDKI-ENZRXN; PMID:17827303;
    MetaCyc:THYKI-RXN; UniProtKB:P0ABF6; PathBank:SMP0002073; GO:0010139; RHEA:13433;
    RHEA:16037; RHEA:19129; RHEA:22824; RHEA:28206; PMID:1567863; PMID:4228236
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Tdk remains multimeric without a forced tetramer or trimer assignment.
    Cdd 1973 Table V names cytidine tracer while Method 3 names deoxycytidine. Cdd
    and DeoA structural sources are abstract-only here, and exact donor/host constructs
    remain unresolved where not reported. Crude-extract dTTP inhibition establishes
    neither a purified binding constant nor intracellular feedback strength.
  accessed_at: '2026-12-11T21:15:32Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/pyrimidine-deoxyribonucleotide-salvage.yaml; pages/records/GO_0010139.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T21:15:32Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 44 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyrimidine-deoxy-salvage-sources.json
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
  summary: Native Cdd, DeoA and Tdk reference identities are separated from Y-70-272
    partial Cdd, KL16-derived salvage mutants and W3110 DNA or crude extracts. Tdk
    cloning and KY895 complementation do not establish universal native oligomerization.
    The indexed DeoA PDB DOI is retained separately from the exact-title Crossref
    article DOI.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - GO:0010139
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Five equations and 23 material roles independently balance against Rhea
    142 and ChEBI 255. Four handoffs connect the deoxyuridine/dUMP branch and sugar-phosphate-dependent
    thymine/thymidine/dTMP branch. The thymidine-synthesis direction is reverse to
    the Rhea master. Four incoming PathBank transports stay outside the selected biochemical
    boundary; differently composed MetaCyc PWY-7199 is not an exact pathway match.
  evidence_ids:
  - native
  target_ids:
  - GO:0010139
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Complete Cdd experiments support conditional uridine and high-added-zinc
    inhibition, with substrate-label uncertainty retained. The 1992 abstract supports
    bound zinc separately from excess-zinc inhibition. Complete 1991 Tdk and 1967
    kinase papers support bacterial function and host dTTP inhibition. Table II uninfected
    W3110 produces 46.8 versus 1.0 nmol nucleotide with 0.7 mM added dTTP; phage T4D-induced
    metal-omission rows do not establish bacterial Tdk metal requirements. Mutant
    salvage phenotypes remain distinct from wild-type flux.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - GO:0010139
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 41 original edges, source mappings and participants are retained, with
    three inhibition edges added. Twelve unsupported assay-taxon annotations are removed.
    Native Cdd and DeoA two-copy components are preserved; the approximately 82 kDa
    Tdk extract species does not fix an oligomer count. Exact native pathway context
    and five source reaction directions were checked.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Native Cdd, DeoA and Tdk reference identities are separated from Y-70-272
      partial Cdd, KL16-derived salvage mutants and W3110 DNA or crude extracts. Tdk
      cloning and KY895 complementation do not establish universal native oligomerization.
      The indexed DeoA PDB DOI is retained separately from the exact-title Crossref
      article DOI.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Five equations and 23 material roles independently balance against Rhea
      142 and ChEBI 255. Four handoffs connect the deoxyuridine/dUMP branch and sugar-phosphate-dependent
      thymine/thymidine/dTMP branch. The thymidine-synthesis direction is reverse
      to the Rhea master. Four incoming PathBank transports stay outside the selected
      biochemical boundary; differently composed MetaCyc PWY-7199 is not an exact
      pathway match.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 41 original edges, source mappings and participants are retained, with
      three inhibition edges added. Twelve unsupported assay-taxon annotations are
      removed. Native Cdd and DeoA two-copy components are preserved; the approximately
      82 kDa Tdk extract species does not fix an oligomer count. Exact native pathway
      context and five source reaction directions were checked.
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
  - GO:0010139
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Tdk remains multimeric without a forced tetramer or trimer assignment.
    Cdd 1973 Table V names cytidine tracer while Method 3 names deoxycytidine. Cdd
    and DeoA structural sources are abstract-only here, and exact donor/host constructs
    remain unresolved where not reported. Crude-extract dTTP inhibition establishes
    neither a purified binding constant nor intracellular feedback strength.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - GO:0010139
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - GO:0010139
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Tdk remains multimeric without a forced tetramer or trimer assignment. Cdd 1973
  Table V names cytidine tracer while Method 3 names deoxycytidine. Cdd and DeoA structural
  sources are abstract-only here, and exact donor/host constructs remain unresolved
  where not reported. Crude-extract dTTP inhibition establishes neither a purified
  binding constant nor intracellular feedback strength.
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
