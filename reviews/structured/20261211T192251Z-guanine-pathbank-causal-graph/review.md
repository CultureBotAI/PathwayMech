# Scientific self-review of E. coli guanine salvage (PathBank)

- Review: 20261211T192251Z-guanine-pathbank-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T18:20:17Z
- Finished UTC: 2026-12-11T19:22:51Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

31 edges preserve both guanosine salvage branches and add five supported cofactor/regulatory relations. Exact ionic chemistry, kinase inhibition, concentration-dependent assembly and recombinant construct scope are supported at their inspected evidence grades.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 69ab312e2c2e3a7540b92a760a5780adc25d6d03.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002086 | data/pathways/guanine-and-guanosine-salvage-escherichia-coli.yaml | maintained | Guanine and Guanosine Salvage |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0002086 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002086 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002086 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002086 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0002086 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0002086 | ========== 8251 passed, 3 skipped, 12 warnings in 3557.16s (0:59:17) =========== |
| just lint | passed | True | PathBank:SMP0002086 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0002086 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0002086 | Every source mapping and SSSOM export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch43/kgx | passed | True | PathBank:SMP0002086 | All 31 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0002086 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: PathBank:SMP0002086.

K12 reference protein identities remain separate from the unspecified genomic donor of the 2000 JM109-expressed Gsk preparation, the 2020 BL21(DE3) expression preparations and MG1655-derived cellular strains. The 2020 biochemical His6-SUMO tag is cleaved; the separate thrombin-cleaved crystallographic preparation retains a Gly-Ser-His scar. The 1997 Gpt structure is scoped to the UniProt-attributed C59A construct.

### Balanced chemistry and exact material handoff

graph: supported. Targets: PathBank:SMP0002086.

All thirteen material roles match the three exact Rhea directions and both native database representations, and balance independently against ChEBI formulas and charges. Guanine is the precise DeoD-to-Gpt handoff; pathway membership does not establish channeling or measured intracellular flux.

### Preparation-specific regulation and assembly

evidence: supported. Targets: PathBank:SMP0002086.

The original 2000 paper directly measures Gsk guanosine kinase activity and GTP, GMP and ADP inhibition. Its ATP Km is 0.49 mM, not the erroneous native XML micromolar value. The 2020 main text and all six main figures support ppGpp/GDP binding, concentration-dependent assembly and inhibition, with residual activity in ppGpp-bound dimers. GDP activity assays use inosine and GuaB coupling. The 1985 Gpt abstract directly reports GMP inhibition without supplying the conditions needed for a quantitative cellular claim.

### Bidirectional source coverage

completeness: supported. Targets: PathBank:SMP0002086.

All 26 baseline edges and every source mapping remain, with five supported additions: Gsk potassium association, Gsk GTP/GMP/ADP inhibition and Gpt GMP inhibition. DeoD and Gpt native component coefficients are six and four. The Gsk protein controller is not evidence of an active isolated monomer. All thirteen unsupported assay-taxon qualifiers are removed while original evidence codes are retained. The exact original BioPAX member hash is verified.

### Unresolved physiology and source access

evidence: unknown. Targets: PathBank:SMP0002086.

The 2020 supplement and complete model algebra were not inspected. The 1975 DeoD and 1985/1997/1998 Gpt papers are abstract-only; exact strains and full preparation methods remain unresolved. The 1995 Gsk paper supplies an inspected abstract only, so its potassium-stimulation attribution retains reviewed UniProt annotation grade. Cellular metal occupancy, dominant salvage flux and universal microbial regulation remain unresolved.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0002086.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Original PathBank PW002074.owl from the pinned 2019 archive; 136 RDF objects; reviewed UniProtKB:P0AEW6,P0ABP8,P0A9M5; Rhea 142 directions27711,13234,25426 and ChEBI255; PMID10879466,32857952,235429,9100006,3886014,9743633; Complete native scientific projections and reviewed protein annotations; all eight original2000 scanned pages; all218 nonreference2020 BioC passages and six original main figures; complete indexed1975/1985/1997/1998 abstracts. Selected-source SHA256 and exact locators are retained per edge. | supports | All thirteen material roles match the three exact Rhea directions and both native database representations, and balance independently against ChEBI formulas and charges. Guanine is the precise DeoD-to-Gpt handoff; pathway membership does not establish channeling or measured intracellular flux. |
| identity | Original PathBank PW002074.owl from the pinned 2019 archive; 136 RDF objects; reviewed UniProtKB:P0AEW6,P0ABP8,P0A9M5; Rhea 142 directions27711,13234,25426 and ChEBI255; PMID10879466,32857952,235429,9100006,3886014,9743633; Complete native scientific projections and reviewed protein annotations; all eight original2000 scanned pages; all218 nonreference2020 BioC passages and six original main figures; complete indexed1975/1985/1997/1998 abstracts. Selected-source SHA256 and exact locators are retained per edge. | supports | K12 reference protein identities remain separate from the unspecified genomic donor of the 2000 JM109-expressed Gsk preparation, the 2020 BL21(DE3) expression preparations and MG1655-derived cellular strains. The 2020 biochemical His6-SUMO tag is cleaved; the separate thrombin-cleaved crystallographic preparation retains a Gly-Ser-His scar. The 1997 Gpt structure is scoped to the UniProt-attributed C59A construct. |
| primary | Original PathBank PW002074.owl from the pinned 2019 archive; 136 RDF objects; reviewed UniProtKB:P0AEW6,P0ABP8,P0A9M5; Rhea 142 directions27711,13234,25426 and ChEBI255; PMID10879466,32857952,235429,9100006,3886014,9743633; Complete native scientific projections and reviewed protein annotations; all eight original2000 scanned pages; all218 nonreference2020 BioC passages and six original main figures; complete indexed1975/1985/1997/1998 abstracts. Selected-source SHA256 and exact locators are retained per edge. | supports | The original 2000 paper directly measures Gsk guanosine kinase activity and GTP, GMP and ADP inhibition. Its ATP Km is 0.49 mM, not the erroneous native XML micromolar value. The 2020 main text and all six main figures support ppGpp/GDP binding, concentration-dependent assembly and inhibition, with residual activity in ppGpp-bound dimers. GDP activity assays use inosine and GuaB coupling. The 1985 Gpt abstract directly reports GMP inhibition without supplying the conditions needed for a quantitative cellular claim. |
| boundaries | Original PathBank PW002074.owl from the pinned 2019 archive; 136 RDF objects; reviewed UniProtKB:P0AEW6,P0ABP8,P0A9M5; Rhea 142 directions27711,13234,25426 and ChEBI255; PMID10879466,32857952,235429,9100006,3886014,9743633; Complete native scientific projections and reviewed protein annotations; all eight original2000 scanned pages; all218 nonreference2020 BioC passages and six original main figures; complete indexed1975/1985/1997/1998 abstracts. Selected-source SHA256 and exact locators are retained per edge. | supports | The 2020 supplement and complete model algebra were not inspected. The 1975 DeoD and 1985/1997/1998 Gpt papers are abstract-only; exact strains and full preparation methods remain unresolved. The 1995 Gsk paper supplies an inspected abstract only, so its potassium-stimulation attribution retains reviewed UniProt annotation grade. Cellular metal occupancy, dominant salvage flux and universal microbial regulation remain unresolved. |
| projection | data/pathways/guanine-and-guanosine-salvage-escherichia-coli.yaml; pages/records/PathBank_SMP0002086.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 31 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/guanine-pathbank-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 2020 supplement and complete model algebra were not inspected. The 1975 DeoD and 1985/1997/1998 Gpt papers are abstract-only; exact strains and full preparation methods remain unresolved. The 1995 Gsk paper supplies an inspected abstract only, so its potassium-stimulation attribution retains reviewed UniProt annotation grade. Cellular metal occupancy, dominant salvage flux and universal microbial regulation remain unresolved.
- No intracellular channeling, universal tetrameric state, exact bound-magnesium stoichiometry or species-wide regulation is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Sixty-three edges preserve all fifty-three baseline edges and add ten cofactor or regulatory edges. Three reactions independently balance with thirteen exact material roles. Primary evidence distinguishes recombinant kinase preparations, conditional assembly, cellular strains and abstract-only phosphoribosyltransferase findings. Direct GTP inhibition is not contradicted by a later background statement lacking a matched negative experiment.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T192251Z-guanine-pathbank-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli guanine salvage (PathBank)
started_at: '2026-12-11T18:20:17Z'
finished_at: '2026-12-11T19:22:51Z'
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
summary: 31 edges preserve both guanosine salvage branches and add five supported
  cofactor/regulatory relations. Exact ionic chemistry, kinase inhibition, concentration-dependent
  assembly and recombinant construct scope are supported at their inspected evidence
  grades.
source:
  git_revision: 69ab312e2c2e3a7540b92a760a5780adc25d6d03
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5ed4013830212cfe9516cdd686fed67bfbeeb436f540aac30dfe8979643b40e8
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 41561c392d071fcce6e806366d14e2026bd990f920c35eb17a3aa636ddd1ef37
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a63e58419486ce657b80345c694cc35c467095d1676ec007162df49323b33529
    role: context
  - path: data/pathways/guanine-and-guanosine-salvage-escherichia-coli.yaml
    sha256: 260d3fa22b6f95f4495d6f6f94ac7370c2a3128896bbecbb0578db5f7e8eee17
    role: target
  - path: research/causal_graphs/2026-12-10/forty-third-batch-authority-additions.json
    sha256: 9ac9095d4ce98bdb4739a1589088ea4bf6fcef6aee941fe09196904c64d7dd1e
    role: context
  - path: research/causal_graphs/2026-12-10/guanine-pathbank-sources.json
    sha256: 0002eb50c5d98a87dd521e7ef1bde8cb6edc3b543216a7aec0adf86e785a4ec1
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: PathBank:SMP0002086
  path: data/pathways/guanine-and-guanosine-salvage-escherichia-coli.yaml
  label: Guanine and Guanosine Salvage
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/guanine-and-guanosine-salvage-escherichia-coli.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002086
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002086
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002086
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002086
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002086
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002086
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3557.16s (0:59:17) ===========
  target_ids:
  - PathBank:SMP0002086
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0002086
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0002086
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Every source mapping and SSSOM export byte preserved.
  target_ids:
  - PathBank:SMP0002086
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch43/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch43/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 31 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0002086
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002086
evidence:
- evidence_id: native
  kind: database
  reference: Original PathBank PW002074.owl from the pinned 2019 archive; 136 RDF
    objects; reviewed UniProtKB:P0AEW6,P0ABP8,P0A9M5; Rhea 142 directions27711,13234,25426
    and ChEBI255; PMID10879466,32857952,235429,9100006,3886014,9743633
  locator: Complete native scientific projections and reviewed protein annotations;
    all eight original2000 scanned pages; all218 nonreference2020 BioC passages and
    six original main figures; complete indexed1975/1985/1997/1998 abstracts. Selected-source
    SHA256 and exact locators are retained per edge.
  summary: All thirteen material roles match the three exact Rhea directions and both
    native database representations, and balance independently against ChEBI formulas
    and charges. Guanine is the precise DeoD-to-Gpt handoff; pathway membership does
    not establish channeling or measured intracellular flux.
  accessed_at: '2026-12-11T19:22:51Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: Original PathBank PW002074.owl from the pinned 2019 archive; 136 RDF
    objects; reviewed UniProtKB:P0AEW6,P0ABP8,P0A9M5; Rhea 142 directions27711,13234,25426
    and ChEBI255; PMID10879466,32857952,235429,9100006,3886014,9743633
  locator: Complete native scientific projections and reviewed protein annotations;
    all eight original2000 scanned pages; all218 nonreference2020 BioC passages and
    six original main figures; complete indexed1975/1985/1997/1998 abstracts. Selected-source
    SHA256 and exact locators are retained per edge.
  summary: K12 reference protein identities remain separate from the unspecified genomic
    donor of the 2000 JM109-expressed Gsk preparation, the 2020 BL21(DE3) expression
    preparations and MG1655-derived cellular strains. The 2020 biochemical His6-SUMO
    tag is cleaved; the separate thrombin-cleaved crystallographic preparation retains
    a Gly-Ser-His scar. The 1997 Gpt structure is scoped to the UniProt-attributed
    C59A construct.
  accessed_at: '2026-12-11T19:22:51Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Original PathBank PW002074.owl from the pinned 2019 archive; 136 RDF
    objects; reviewed UniProtKB:P0AEW6,P0ABP8,P0A9M5; Rhea 142 directions27711,13234,25426
    and ChEBI255; PMID10879466,32857952,235429,9100006,3886014,9743633
  locator: Complete native scientific projections and reviewed protein annotations;
    all eight original2000 scanned pages; all218 nonreference2020 BioC passages and
    six original main figures; complete indexed1975/1985/1997/1998 abstracts. Selected-source
    SHA256 and exact locators are retained per edge.
  summary: The original 2000 paper directly measures Gsk guanosine kinase activity
    and GTP, GMP and ADP inhibition. Its ATP Km is 0.49 mM, not the erroneous native
    XML micromolar value. The 2020 main text and all six main figures support ppGpp/GDP
    binding, concentration-dependent assembly and inhibition, with residual activity
    in ppGpp-bound dimers. GDP activity assays use inosine and GuaB coupling. The
    1985 Gpt abstract directly reports GMP inhibition without supplying the conditions
    needed for a quantitative cellular claim.
  accessed_at: '2026-12-11T19:22:51Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Original PathBank PW002074.owl from the pinned 2019 archive; 136 RDF
    objects; reviewed UniProtKB:P0AEW6,P0ABP8,P0A9M5; Rhea 142 directions27711,13234,25426
    and ChEBI255; PMID10879466,32857952,235429,9100006,3886014,9743633
  locator: Complete native scientific projections and reviewed protein annotations;
    all eight original2000 scanned pages; all218 nonreference2020 BioC passages and
    six original main figures; complete indexed1975/1985/1997/1998 abstracts. Selected-source
    SHA256 and exact locators are retained per edge.
  summary: The 2020 supplement and complete model algebra were not inspected. The
    1975 DeoD and 1985/1997/1998 Gpt papers are abstract-only; exact strains and full
    preparation methods remain unresolved. The 1995 Gsk paper supplies an inspected
    abstract only, so its potassium-stimulation attribution retains reviewed UniProt
    annotation grade. Cellular metal occupancy, dominant salvage flux and universal
    microbial regulation remain unresolved.
  accessed_at: '2026-12-11T19:22:51Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/guanine-and-guanosine-salvage-escherichia-coli.yaml; pages/records/PathBank_SMP0002086.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T19:22:51Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 31 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/guanine-pathbank-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T19:22:51Z'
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
  summary: K12 reference protein identities remain separate from the unspecified genomic
    donor of the 2000 JM109-expressed Gsk preparation, the 2020 BL21(DE3) expression
    preparations and MG1655-derived cellular strains. The 2020 biochemical His6-SUMO
    tag is cleaved; the separate thrombin-cleaved crystallographic preparation retains
    a Gly-Ser-His scar. The 1997 Gpt structure is scoped to the UniProt-attributed
    C59A construct.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - PathBank:SMP0002086
- assessment_id: material
  area: graph
  topic: Balanced chemistry and exact material handoff
  outcome: supported
  summary: All thirteen material roles match the three exact Rhea directions and both
    native database representations, and balance independently against ChEBI formulas
    and charges. Guanine is the precise DeoD-to-Gpt handoff; pathway membership does
    not establish channeling or measured intracellular flux.
  evidence_ids:
  - native
  target_ids:
  - PathBank:SMP0002086
- assessment_id: causality
  area: evidence
  topic: Preparation-specific regulation and assembly
  outcome: supported
  summary: The original 2000 paper directly measures Gsk guanosine kinase activity
    and GTP, GMP and ADP inhibition. Its ATP Km is 0.49 mM, not the erroneous native
    XML micromolar value. The 2020 main text and all six main figures support ppGpp/GDP
    binding, concentration-dependent assembly and inhibition, with residual activity
    in ppGpp-bound dimers. GDP activity assays use inosine and GuaB coupling. The
    1985 Gpt abstract directly reports GMP inhibition without supplying the conditions
    needed for a quantitative cellular claim.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - PathBank:SMP0002086
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: 'All 26 baseline edges and every source mapping remain, with five supported
    additions: Gsk potassium association, Gsk GTP/GMP/ADP inhibition and Gpt GMP inhibition.
    DeoD and Gpt native component coefficients are six and four. The Gsk protein controller
    is not evidence of an active isolated monomer. All thirteen unsupported assay-taxon
    qualifiers are removed while original evidence codes are retained. The exact original
    BioPAX member hash is verified.'
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K12 reference protein identities remain separate from the unspecified genomic
      donor of the 2000 JM109-expressed Gsk preparation, the 2020 BL21(DE3) expression
      preparations and MG1655-derived cellular strains. The 2020 biochemical His6-SUMO
      tag is cleaved; the separate thrombin-cleaved crystallographic preparation retains
      a Gly-Ser-His scar. The 1997 Gpt structure is scoped to the UniProt-attributed
      C59A construct.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All thirteen material roles match the three exact Rhea directions and both
      native database representations, and balance independently against ChEBI formulas
      and charges. Guanine is the precise DeoD-to-Gpt handoff; pathway membership
      does not establish channeling or measured intracellular flux.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: 'All 26 baseline edges and every source mapping remain, with five supported
      additions: Gsk potassium association, Gsk GTP/GMP/ADP inhibition and Gpt GMP
      inhibition. DeoD and Gpt native component coefficients are six and four. The
      Gsk protein controller is not evidence of an active isolated monomer. All thirteen
      unsupported assay-taxon qualifiers are removed while original evidence codes
      are retained. The exact original BioPAX member hash is verified.'
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Full original2000 article and2020 main text/figures, indexed abstracts
      and reviewed-source assertions retain distinct grades. A later background phrase
      is not a matched negative GTP inhibition experiment.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - PathBank:SMP0002086
- assessment_id: limits
  area: evidence
  topic: Unresolved physiology and source access
  outcome: unknown
  summary: The 2020 supplement and complete model algebra were not inspected. The
    1975 DeoD and 1985/1997/1998 Gpt papers are abstract-only; exact strains and full
    preparation methods remain unresolved. The 1995 Gsk paper supplies an inspected
    abstract only, so its potassium-stimulation attribution retains reviewed UniProt
    annotation grade. Cellular metal occupancy, dominant salvage flux and universal
    microbial regulation remain unresolved.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - PathBank:SMP0002086
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0002086
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 2020 supplement and complete model algebra were not inspected. The 1975 DeoD
  and 1985/1997/1998 Gpt papers are abstract-only; exact strains and full preparation
  methods remain unresolved. The 1995 Gsk paper supplies an inspected abstract only,
  so its potassium-stimulation attribution retains reviewed UniProt annotation grade.
  Cellular metal occupancy, dominant salvage flux and universal microbial regulation
  remain unresolved.
- No intracellular channeling, universal tetrameric state, exact bound-magnesium stoichiometry
  or species-wide regulation is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Sixty-three edges
  preserve all fifty-three baseline edges and add ten cofactor or regulatory edges.
  Three reactions independently balance with thirteen exact material roles. Primary
  evidence distinguishes recombinant kinase preparations, conditional assembly, cellular
  strains and abstract-only phosphoribosyltransferase findings. Direct GTP inhibition
  is not contradicted by a later background statement lacking a matched negative experiment.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
