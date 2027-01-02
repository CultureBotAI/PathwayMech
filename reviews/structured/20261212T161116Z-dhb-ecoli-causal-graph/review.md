# Scientific self-review of Escherichia coli K-12 dihydroxybenzoate synthesis

- Review: 20261212T161116Z-dhb-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T15:29:57Z
- Finished UTC: 2026-12-12T16:11:16Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

25 edges connect three balanced reactions, with revised EntC magnesium scope, directly measured apo-EntB inhibition and assay-scoped partial channeling.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base a97ab0a409b70158738cf700ae0423dea9a50514.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-5901 | data/pathways/2-3-dihydroxybenzoate-biosynthesis.yaml | maintained | 2,3-dihydroxybenzoate biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-5901 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-5901 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-5901 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-5901 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-5901 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-5901 | ========== 8251 passed, 3 skipped, 12 warnings in 2454.43s (0:40:54) =========== |
| just lint | passed | True | MetaCyc:PWY-5901 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-5901 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-5901 | Three original mapping pairs preserved and three reciprocal native-UniProt mappings added. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch75/kgx | passed | True | MetaCyc:PWY-5901 | All 25 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-5901 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-5901.

Three preserved native-UniProt mappings identify EntC, EntB and EntA. Added apo-EntB isochorismatase activity is scoped to ASKA N-terminal His6 protein expressed in AG1. The EntC2016 Methods identify a JM109-derived construct despite conflicting PDB strain metadata; tag cleavage is documented for crystallography, not assumed for every kinetic assay.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY-5901.

All three issued reactions and eleven material roles independently balance by exact ChEBI formula and charge. Isochorismate and the dihydroxy-dihydrobenzoate intermediate connect the steps through exact product/substrate identities. EntA oxidation/aromatization remains one net NAD-linked transformation.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY-5901.

The 2016 main JATS, tables and captions support one catalytic EntC magnesium and suppression of turnover/product release at excess magnesium; the older two-site annotation is explicitly disputed. The 2025 original Table1 and Figures2-5 support apo-EntB catalysis and competitive DHB inhibition, with binding Kd distinguished from inhibition Ki. The 2024 assays support partial condition-dependent EntC-EntB channeling, while docking geometry and intracellular flux remain unresolved. EntA tetramerization remains concentration-dependent and historically disputed.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-5901.

All 23 baseline edges have dispositions:22 retained and one whole-EntB magnesium assertion quarantined because its reviewed binding residues lie in the carrier domain, with three new edges yielding25. Complete baselines, native source objects, current scientific protein annotations and every draft change were inspected. All three original mapping objects are preserved.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY-5901.

The 2016 and 2024 original figure pixels and supplements were inaccessible; claims are bounded to their complete main JATS and captions. The 2025 Figure6 and supplement were not visually inspected. Several older activity and oligomer studies remain abstract-only. Conditional metal occupancy, carrier-domain maturation, obligatory enzyme assembly and universal intracellular channeling fractions are not inferred.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-5901.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | RHEA:18986; RHEA:11113; RHEA:23825; UniProtKB:P0AEJ2; MetaCyc:ENTC-MONOMER; PMID:2139795; MetaCyc:ENTB-CPLX; UniProtKB:P0ADI4; PMID:2139796; MetaCyc:ENTA-CPLX; UniProtKB:P15047; PMID:2144454; MetaCyc:ENTA-MONOMER; PMID:21166461; PMID:2521622; MetaCyc:HOLO-ENTB; MetaCyc:ENTB-MONOMER; PMID:20079748; MetaCyc:PWY-5901; MetaCyc:ISOCHORSYN-RXN; MetaCyc:ISOCHORMAT-RXN; MetaCyc:DHBDEHYD-RXN; PMID:4928016; RHEA:11112; RHEA:18985; RHEA:23824; PMID:27373320; PMID:39031458; PMID:40400396; PMID:35952947; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | All three issued reactions and eleven material roles independently balance by exact ChEBI formula and charge. Isochorismate and the dihydroxy-dihydrobenzoate intermediate connect the steps through exact product/substrate identities. EntA oxidation/aromatization remains one net NAD-linked transformation. |
| identity | RHEA:18986; RHEA:11113; RHEA:23825; UniProtKB:P0AEJ2; MetaCyc:ENTC-MONOMER; PMID:2139795; MetaCyc:ENTB-CPLX; UniProtKB:P0ADI4; PMID:2139796; MetaCyc:ENTA-CPLX; UniProtKB:P15047; PMID:2144454; MetaCyc:ENTA-MONOMER; PMID:21166461; PMID:2521622; MetaCyc:HOLO-ENTB; MetaCyc:ENTB-MONOMER; PMID:20079748; MetaCyc:PWY-5901; MetaCyc:ISOCHORSYN-RXN; MetaCyc:ISOCHORMAT-RXN; MetaCyc:DHBDEHYD-RXN; PMID:4928016; RHEA:11112; RHEA:18985; RHEA:23824; PMID:27373320; PMID:39031458; PMID:40400396; PMID:35952947; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three preserved native-UniProt mappings identify EntC, EntB and EntA. Added apo-EntB isochorismatase activity is scoped to ASKA N-terminal His6 protein expressed in AG1. The EntC2016 Methods identify a JM109-derived construct despite conflicting PDB strain metadata; tag cleavage is documented for crystallography, not assumed for every kinetic assay. |
| primary | RHEA:18986; RHEA:11113; RHEA:23825; UniProtKB:P0AEJ2; MetaCyc:ENTC-MONOMER; PMID:2139795; MetaCyc:ENTB-CPLX; UniProtKB:P0ADI4; PMID:2139796; MetaCyc:ENTA-CPLX; UniProtKB:P15047; PMID:2144454; MetaCyc:ENTA-MONOMER; PMID:21166461; PMID:2521622; MetaCyc:HOLO-ENTB; MetaCyc:ENTB-MONOMER; PMID:20079748; MetaCyc:PWY-5901; MetaCyc:ISOCHORSYN-RXN; MetaCyc:ISOCHORMAT-RXN; MetaCyc:DHBDEHYD-RXN; PMID:4928016; RHEA:11112; RHEA:18985; RHEA:23824; PMID:27373320; PMID:39031458; PMID:40400396; PMID:35952947; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The 2016 main JATS, tables and captions support one catalytic EntC magnesium and suppression of turnover/product release at excess magnesium; the older two-site annotation is explicitly disputed. The 2025 original Table1 and Figures2-5 support apo-EntB catalysis and competitive DHB inhibition, with binding Kd distinguished from inhibition Ki. The 2024 assays support partial condition-dependent EntC-EntB channeling, while docking geometry and intracellular flux remain unresolved. EntA tetramerization remains concentration-dependent and historically disputed. |
| boundaries | RHEA:18986; RHEA:11113; RHEA:23825; UniProtKB:P0AEJ2; MetaCyc:ENTC-MONOMER; PMID:2139795; MetaCyc:ENTB-CPLX; UniProtKB:P0ADI4; PMID:2139796; MetaCyc:ENTA-CPLX; UniProtKB:P15047; PMID:2144454; MetaCyc:ENTA-MONOMER; PMID:21166461; PMID:2521622; MetaCyc:HOLO-ENTB; MetaCyc:ENTB-MONOMER; PMID:20079748; MetaCyc:PWY-5901; MetaCyc:ISOCHORSYN-RXN; MetaCyc:ISOCHORMAT-RXN; MetaCyc:DHBDEHYD-RXN; PMID:4928016; RHEA:11112; RHEA:18985; RHEA:23824; PMID:27373320; PMID:39031458; PMID:40400396; PMID:35952947; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The 2016 and 2024 original figure pixels and supplements were inaccessible; claims are bounded to their complete main JATS and captions. The 2025 Figure6 and supplement were not visually inspected. Several older activity and oligomer studies remain abstract-only. Conditional metal occupancy, carrier-domain maturation, obligatory enzyme assembly and universal intracellular channeling fractions are not inferred. |
| projection | data/pathways/2-3-dihydroxybenzoate-biosynthesis.yaml; pages/records/MetaCyc_PWY-5901.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 25 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/dhb-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 2016 and 2024 original figure pixels and supplements were inaccessible; claims are bounded to their complete main JATS and captions. The 2025 Figure6 and supplement were not visually inspected. Several older activity and oligomer studies remain abstract-only. Conditional metal occupancy, carrier-domain maturation, obligatory enzyme assembly and universal intracellular channeling fractions are not inferred.
- No universal physiological flux, fixed cellular oligomer, exact intracellular inhibition threshold or independent/human approval is claimed. Partial channeling is claimed only where supported by the specified coupled assays.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their53 edges contain five independently balanced reactions,19 material roles and three exact chemical connections. All45 baseline edges have dispositions; one unsupported whole-EntB magnesium annotation is quarantined. EntC metal stoichiometry and apo-EntB inhibition retain experimental scope. Oxoadipate regulation addresses verified genes with explicit operon, crude-extract and abstract-only evidence. Three original protein mappings are preserved and three reciprocal mappings added.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T161116Z-dhb-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Escherichia coli K-12 dihydroxybenzoate synthesis
started_at: '2026-12-12T15:29:57Z'
finished_at: '2026-12-12T16:11:16Z'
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
summary: 25 edges connect three balanced reactions, with revised EntC magnesium scope,
  directly measured apo-EntB inhibition and assay-scoped partial channeling.
source:
  git_revision: a97ab0a409b70158738cf700ae0423dea9a50514
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1612398e6832a2af9bb791fc0c40ecd0d45fd659cb6b74023ddf6474a0d6b195
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: ab4e2206c5f9ec637c6e98f4a5d3493bcded175a21ac5622530f0669c357b82a
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 5f6770e292fb076656b16b75ba968a966c5488bee6aa0ae194abaad2009be630
    role: context
  - path: data/pathways/2-3-dihydroxybenzoate-biosynthesis.yaml
    sha256: e3ad5e3d79b7f1228d57e4c895bcd33095a1b94e46e4345d8039002f6abb7ca1
    role: target
  - path: research/causal_graphs/2026-12-10/dhb-ecoli-sources.json
    sha256: 63a671061a3e0d8d9b083a02773bdad9fde38b67b49590b9c1549fadf2d9da35
    role: context
  - path: research/causal_graphs/2026-12-10/seventy-fifth-batch-authority-additions.json
    sha256: b0977ca6f9a342061e41c65791510a5343c786afc199627ac736485fceb58a23
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-5901
  path: data/pathways/2-3-dihydroxybenzoate-biosynthesis.yaml
  label: 2,3-dihydroxybenzoate biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/2-3-dihydroxybenzoate-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-5901
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2454.43s (0:40:54) ===========
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Three original mapping pairs preserved and three reciprocal native-UniProt
    mappings added. All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch75/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch75/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 25 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-5901
evidence:
- evidence_id: native
  kind: database
  reference: RHEA:18986; RHEA:11113; RHEA:23825; UniProtKB:P0AEJ2; MetaCyc:ENTC-MONOMER;
    PMID:2139795; MetaCyc:ENTB-CPLX; UniProtKB:P0ADI4; PMID:2139796; MetaCyc:ENTA-CPLX;
    UniProtKB:P15047; PMID:2144454; MetaCyc:ENTA-MONOMER; PMID:21166461; PMID:2521622;
    MetaCyc:HOLO-ENTB; MetaCyc:ENTB-MONOMER; PMID:20079748; MetaCyc:PWY-5901; MetaCyc:ISOCHORSYN-RXN;
    MetaCyc:ISOCHORMAT-RXN; MetaCyc:DHBDEHYD-RXN; PMID:4928016; RHEA:11112; RHEA:18985;
    RHEA:23824; PMID:27373320; PMID:39031458; PMID:40400396; PMID:35952947
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: All three issued reactions and eleven material roles independently balance
    by exact ChEBI formula and charge. Isochorismate and the dihydroxy-dihydrobenzoate
    intermediate connect the steps through exact product/substrate identities. EntA
    oxidation/aromatization remains one net NAD-linked transformation.
  accessed_at: '2026-12-12T16:11:16Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: RHEA:18986; RHEA:11113; RHEA:23825; UniProtKB:P0AEJ2; MetaCyc:ENTC-MONOMER;
    PMID:2139795; MetaCyc:ENTB-CPLX; UniProtKB:P0ADI4; PMID:2139796; MetaCyc:ENTA-CPLX;
    UniProtKB:P15047; PMID:2144454; MetaCyc:ENTA-MONOMER; PMID:21166461; PMID:2521622;
    MetaCyc:HOLO-ENTB; MetaCyc:ENTB-MONOMER; PMID:20079748; MetaCyc:PWY-5901; MetaCyc:ISOCHORSYN-RXN;
    MetaCyc:ISOCHORMAT-RXN; MetaCyc:DHBDEHYD-RXN; PMID:4928016; RHEA:11112; RHEA:18985;
    RHEA:23824; PMID:27373320; PMID:39031458; PMID:40400396; PMID:35952947
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three preserved native-UniProt mappings identify EntC, EntB and EntA. Added
    apo-EntB isochorismatase activity is scoped to ASKA N-terminal His6 protein expressed
    in AG1. The EntC2016 Methods identify a JM109-derived construct despite conflicting
    PDB strain metadata; tag cleavage is documented for crystallography, not assumed
    for every kinetic assay.
  accessed_at: '2026-12-12T16:11:16Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: RHEA:18986; RHEA:11113; RHEA:23825; UniProtKB:P0AEJ2; MetaCyc:ENTC-MONOMER;
    PMID:2139795; MetaCyc:ENTB-CPLX; UniProtKB:P0ADI4; PMID:2139796; MetaCyc:ENTA-CPLX;
    UniProtKB:P15047; PMID:2144454; MetaCyc:ENTA-MONOMER; PMID:21166461; PMID:2521622;
    MetaCyc:HOLO-ENTB; MetaCyc:ENTB-MONOMER; PMID:20079748; MetaCyc:PWY-5901; MetaCyc:ISOCHORSYN-RXN;
    MetaCyc:ISOCHORMAT-RXN; MetaCyc:DHBDEHYD-RXN; PMID:4928016; RHEA:11112; RHEA:18985;
    RHEA:23824; PMID:27373320; PMID:39031458; PMID:40400396; PMID:35952947
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The 2016 main JATS, tables and captions support one catalytic EntC magnesium
    and suppression of turnover/product release at excess magnesium; the older two-site
    annotation is explicitly disputed. The 2025 original Table1 and Figures2-5 support
    apo-EntB catalysis and competitive DHB inhibition, with binding Kd distinguished
    from inhibition Ki. The 2024 assays support partial condition-dependent EntC-EntB
    channeling, while docking geometry and intracellular flux remain unresolved. EntA
    tetramerization remains concentration-dependent and historically disputed.
  accessed_at: '2026-12-12T16:11:16Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: RHEA:18986; RHEA:11113; RHEA:23825; UniProtKB:P0AEJ2; MetaCyc:ENTC-MONOMER;
    PMID:2139795; MetaCyc:ENTB-CPLX; UniProtKB:P0ADI4; PMID:2139796; MetaCyc:ENTA-CPLX;
    UniProtKB:P15047; PMID:2144454; MetaCyc:ENTA-MONOMER; PMID:21166461; PMID:2521622;
    MetaCyc:HOLO-ENTB; MetaCyc:ENTB-MONOMER; PMID:20079748; MetaCyc:PWY-5901; MetaCyc:ISOCHORSYN-RXN;
    MetaCyc:ISOCHORMAT-RXN; MetaCyc:DHBDEHYD-RXN; PMID:4928016; RHEA:11112; RHEA:18985;
    RHEA:23824; PMID:27373320; PMID:39031458; PMID:40400396; PMID:35952947
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The 2016 and 2024 original figure pixels and supplements were inaccessible;
    claims are bounded to their complete main JATS and captions. The 2025 Figure6
    and supplement were not visually inspected. Several older activity and oligomer
    studies remain abstract-only. Conditional metal occupancy, carrier-domain maturation,
    obligatory enzyme assembly and universal intracellular channeling fractions are
    not inferred.
  accessed_at: '2026-12-12T16:11:16Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/2-3-dihydroxybenzoate-biosynthesis.yaml; pages/records/MetaCyc_PWY-5901.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T16:11:16Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 25 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/dhb-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T16:11:16Z'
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
  summary: Three preserved native-UniProt mappings identify EntC, EntB and EntA. Added
    apo-EntB isochorismatase activity is scoped to ASKA N-terminal His6 protein expressed
    in AG1. The EntC2016 Methods identify a JM109-derived construct despite conflicting
    PDB strain metadata; tag cleavage is documented for crystallography, not assumed
    for every kinetic assay.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-5901
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: All three issued reactions and eleven material roles independently balance
    by exact ChEBI formula and charge. Isochorismate and the dihydroxy-dihydrobenzoate
    intermediate connect the steps through exact product/substrate identities. EntA
    oxidation/aromatization remains one net NAD-linked transformation.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-5901
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: The 2016 main JATS, tables and captions support one catalytic EntC magnesium
    and suppression of turnover/product release at excess magnesium; the older two-site
    annotation is explicitly disputed. The 2025 original Table1 and Figures2-5 support
    apo-EntB catalysis and competitive DHB inhibition, with binding Kd distinguished
    from inhibition Ki. The 2024 assays support partial condition-dependent EntC-EntB
    channeling, while docking geometry and intracellular flux remain unresolved. EntA
    tetramerization remains concentration-dependent and historically disputed.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-5901
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 23 baseline edges have dispositions:22 retained and one whole-EntB
    magnesium assertion quarantined because its reviewed binding residues lie in the
    carrier domain, with three new edges yielding25. Complete baselines, native source
    objects, current scientific protein annotations and every draft change were inspected.
    All three original mapping objects are preserved.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Three preserved native-UniProt mappings identify EntC, EntB and EntA. Added
      apo-EntB isochorismatase activity is scoped to ASKA N-terminal His6 protein
      expressed in AG1. The EntC2016 Methods identify a JM109-derived construct despite
      conflicting PDB strain metadata; tag cleavage is documented for crystallography,
      not assumed for every kinetic assay.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All three issued reactions and eleven material roles independently balance
      by exact ChEBI formula and charge. Isochorismate and the dihydroxy-dihydrobenzoate
      intermediate connect the steps through exact product/substrate identities. EntA
      oxidation/aromatization remains one net NAD-linked transformation.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 23 baseline edges have dispositions:22 retained and one whole-EntB
      magnesium assertion quarantined because its reviewed binding residues lie in
      the carrier domain, with three new edges yielding25. Complete baselines, native
      source objects, current scientific protein annotations and every draft change
      were inspected. All three original mapping objects are preserved.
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
  - MetaCyc:PWY-5901
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The 2016 and 2024 original figure pixels and supplements were inaccessible;
    claims are bounded to their complete main JATS and captions. The 2025 Figure6
    and supplement were not visually inspected. Several older activity and oligomer
    studies remain abstract-only. Conditional metal occupancy, carrier-domain maturation,
    obligatory enzyme assembly and universal intracellular channeling fractions are
    not inferred.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-5901
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-5901
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 2016 and 2024 original figure pixels and supplements were inaccessible; claims
  are bounded to their complete main JATS and captions. The 2025 Figure6 and supplement
  were not visually inspected. Several older activity and oligomer studies remain
  abstract-only. Conditional metal occupancy, carrier-domain maturation, obligatory
  enzyme assembly and universal intracellular channeling fractions are not inferred.
- No universal physiological flux, fixed cellular oligomer, exact intracellular inhibition
  threshold or independent/human approval is claimed. Partial channeling is claimed
  only where supported by the specified coupled assays.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their53 edges contain five
  independently balanced reactions,19 material roles and three exact chemical connections.
  All45 baseline edges have dispositions; one unsupported whole-EntB magnesium annotation
  is quarantined. EntC metal stoichiometry and apo-EntB inhibition retain experimental
  scope. Oxoadipate regulation addresses verified genes with explicit operon, crude-extract
  and abstract-only evidence. Three original protein mappings are preserved and three
  reciprocal mappings added.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
