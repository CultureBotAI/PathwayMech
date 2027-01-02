# Scientific self-review of mycobacterial CysM-CysO cysteine synthesis

- Review: 20261211T173012Z-cysteine-phospho-mycobacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T16:39:54Z
- Finished UTC: 2026-12-11T17:30:12Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Thirty-one qualified edges retain the CysM-CysO route and net Mec release step. Explicit proton roles and PLP evidence strengthen the graph, while primary experiments distinguish initial sulfur linkage, S-to-N rearrangement and subsequent Mec amide hydrolysis. Protein reactive-part balances and unresolved native preparation scope remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 5154c73470f2d287c22dedd78f4070ea05a44929.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| Reactome:R-MTU-936654 | data/pathways/mycobacterium-cysteine-synthesis-from-o-phosphoserine.yaml | maintained | Cysteine synthesis from O-phosphoserine |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | Reactome:R-MTU-936654 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | Reactome:R-MTU-936654 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | Reactome:R-MTU-936654 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | Reactome:R-MTU-936654 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | Reactome:R-MTU-936654 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | Reactome:R-MTU-936654 | ========== 8251 passed, 3 skipped, 12 warnings in 2628.00s (0:43:47) =========== |
| just lint | passed | True | Reactome:R-MTU-936654 | All checks passed. |
| just render-pages | passed | True | Reactome:R-MTU-936654 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | Reactome:R-MTU-936654 | Every source mapping and SSSOM export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch41/kgx | passed | True | Reactome:R-MTU-936654 | All 31 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | Reactome:R-MTU-936654 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: Reactome:R-MTU-936654.

Current H37Rv CysO, CysM, Mec and MoeZR identities are verified separately from expression constructs. Source Mec26-146 and CysO2-93 representations are not asserted as proven physiological processing. Recombinant CysO thiocarboxylation, tagged CysM and the Mec-MBP fusion retain their experimental context. The MoeZR study has an unresolved species inconsistency between its Methods and construct table.

### Ionic and protein reactive-part scope

graph: supported. Targets: Reactome:R-MTU-936654.

Both issued equations have explicit unit material coefficients and added proton input/output roles. Their Rhea balances describe protein reactive parts, not full native protein molecular formulas. The issued Mec reaction is a net release step that includes S-to-N rearrangement before amide hydrolysis; it is not asserted to be direct enzymatic cleavage of the sulfur-linked adduct.

### Bounded primary causal evidence

evidence: supported. Targets: Reactome:R-MTU-936654.

Transient-state experiments favor O-phosphoserine and CysO-COSH for recombinant CysM. Crystallography supports its dimer and Lys51-linked PLP, while modeled intermediates and solution CysO stoichiometry remain distinct. Mec cleaves recombinant CysO-cysteine amide; EDTA inhibition and zinc rescue support conditional metal involvement. These observations support the CysM-to-release handoff within the stated preparation scope.

### Bidirectional source coverage

completeness: supported. Targets: Reactome:R-MTU-936654.

All28 baseline edges and both issued reaction identifiers remain, with28 fresh BioPAX locator checks. Two proton material edges and one PLP association are added. The native sulfur-linked intermediate is retained with net-reaction scope instead of inventing an unverified N-linked state identifier. No upstream MoeZR charging edge is added without an established physiological sulfur donor.

### Unresolved native physiology and preparation

evidence: unknown. Targets: Reactome:R-MTU-936654.

Native Mec processing, exact tested fragment boundaries and cellular metal occupancy are unresolved; the linked detailed-preparation supplement was not acquired. A single CysO in the crystal does not fix solution stoichiometry. The physiological MoeZR sulfur donor remains unknown. Stress association and conditional clofazimine phenotypes are not converted into uninspected regulatory or antibiotic-mechanism edges.

### Native and generated agreement

representation: supported. Targets: Reactome:R-MTU-936654.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Reactome:R-MTU-936654 original release97 BioPAX; UniProtKB:P9WP33,P9WP53,P9WHS1,P9WMN7; Rhea142 families48740,48732 and ChEBI255; PMID16104727,18842002,18771296,22140533,18799456,19101553,30948178; All148 current BioPAX objects and exact historical comparison; four complete protein scientific annotations; complete original CysM/CysO primary scientific bodies, selected six figure images, bounded MoeZR body/Methods reading and three complete indexed abstracts. | supports | Both issued equations have explicit unit material coefficients and added proton input/output roles. Their Rhea balances describe protein reactive parts, not full native protein molecular formulas. The issued Mec reaction is a net release step that includes S-to-N rearrangement before amide hydrolysis; it is not asserted to be direct enzymatic cleavage of the sulfur-linked adduct. |
| identity | Reactome:R-MTU-936654 original release97 BioPAX; UniProtKB:P9WP33,P9WP53,P9WHS1,P9WMN7; Rhea142 families48740,48732 and ChEBI255; PMID16104727,18842002,18771296,22140533,18799456,19101553,30948178; All148 current BioPAX objects and exact historical comparison; four complete protein scientific annotations; complete original CysM/CysO primary scientific bodies, selected six figure images, bounded MoeZR body/Methods reading and three complete indexed abstracts. | supports | Current H37Rv CysO, CysM, Mec and MoeZR identities are verified separately from expression constructs. Source Mec26-146 and CysO2-93 representations are not asserted as proven physiological processing. Recombinant CysO thiocarboxylation, tagged CysM and the Mec-MBP fusion retain their experimental context. The MoeZR study has an unresolved species inconsistency between its Methods and construct table. |
| primary | Reactome:R-MTU-936654 original release97 BioPAX; UniProtKB:P9WP33,P9WP53,P9WHS1,P9WMN7; Rhea142 families48740,48732 and ChEBI255; PMID16104727,18842002,18771296,22140533,18799456,19101553,30948178; All148 current BioPAX objects and exact historical comparison; four complete protein scientific annotations; complete original CysM/CysO primary scientific bodies, selected six figure images, bounded MoeZR body/Methods reading and three complete indexed abstracts. | supports | Transient-state experiments favor O-phosphoserine and CysO-COSH for recombinant CysM. Crystallography supports its dimer and Lys51-linked PLP, while modeled intermediates and solution CysO stoichiometry remain distinct. Mec cleaves recombinant CysO-cysteine amide; EDTA inhibition and zinc rescue support conditional metal involvement. These observations support the CysM-to-release handoff within the stated preparation scope. |
| boundaries | Reactome:R-MTU-936654 original release97 BioPAX; UniProtKB:P9WP33,P9WP53,P9WHS1,P9WMN7; Rhea142 families48740,48732 and ChEBI255; PMID16104727,18842002,18771296,22140533,18799456,19101553,30948178; All148 current BioPAX objects and exact historical comparison; four complete protein scientific annotations; complete original CysM/CysO primary scientific bodies, selected six figure images, bounded MoeZR body/Methods reading and three complete indexed abstracts. | supports | Native Mec processing, exact tested fragment boundaries and cellular metal occupancy are unresolved; the linked detailed-preparation supplement was not acquired. A single CysO in the crystal does not fix solution stoichiometry. The physiological MoeZR sulfur donor remains unknown. Stress association and conditional clofazimine phenotypes are not converted into uninspected regulatory or antibiotic-mechanism edges. |
| projection | data/pathways/mycobacterium-cysteine-synthesis-from-o-phosphoserine.yaml; pages/records/Reactome_R-MTU-936654.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 31 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/cysteine-phospho-mycobacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Native Mec processing, exact tested fragment boundaries and cellular metal occupancy are unresolved; the linked detailed-preparation supplement was not acquired. A single CysO in the crystal does not fix solution stoichiometry. The physiological MoeZR sulfur donor remains unknown. Stress association and conditional clofazimine phenotypes are not converted into uninspected regulatory or antibiotic-mechanism edges.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. One hundred two edges preserve the issued mycobacterial cysteine routes, correct four ionic endpoints, add explicit material coefficients and qualify exact native electron-donor, protein-state and construct limits. Two small-molecule equations balance exactly; four protein-containing equations retain reactive-part or carrier-class limits. The Mec reaction is net release after S-to-N rearrangement, not direct cleavage of the initial thioester.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T173012Z-cysteine-phospho-mycobacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of mycobacterial CysM-CysO cysteine synthesis
started_at: '2026-12-11T16:39:54Z'
finished_at: '2026-12-11T17:30:12Z'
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
summary: Thirty-one qualified edges retain the CysM-CysO route and net Mec release
  step. Explicit proton roles and PLP evidence strengthen the graph, while primary
  experiments distinguish initial sulfur linkage, S-to-N rearrangement and subsequent
  Mec amide hydrolysis. Protein reactive-part balances and unresolved native preparation
  scope remain explicit.
source:
  git_revision: 5154c73470f2d287c22dedd78f4070ea05a44929
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5ed4013830212cfe9516cdd686fed67bfbeeb436f540aac30dfe8979643b40e8
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d3aaaa928cd7af747a2ce3d5cfc3406127b614de0bab1a84db4bc2d207c58b20
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a63e58419486ce657b80345c694cc35c467095d1676ec007162df49323b33529
    role: context
  - path: data/pathways/mycobacterium-cysteine-synthesis-from-o-phosphoserine.yaml
    sha256: e5fbce8c8cb647b16cff2c9dffc7b73dd8a5e5862576b4f44b95eca4b4778966
    role: target
  - path: research/causal_graphs/2026-12-10/cysteine-acetyl-source-locator-correction.json
    sha256: e9603fd53c2f8fe50ea01b5afb33901a672fba38f9c9e2c35225dc81957ccdf9
    role: context
  - path: research/causal_graphs/2026-12-10/cysteine-phospho-mycobacteria-sources.json
    sha256: ac924c99ffb97d171f7f6657b77fff279dbf1efd7fcdffcfea9236d4b96baa61
    role: context
  - path: research/causal_graphs/2026-12-10/forty-first-batch-authority-additions.json
    sha256: 28f417942a6e6b4448adde6664da36b79d9751b09e5612c1e03fe558b2218c00
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: Reactome:R-MTU-936654
  path: data/pathways/mycobacterium-cysteine-synthesis-from-o-phosphoserine.yaml
  label: Cysteine synthesis from O-phosphoserine
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycobacterium-cysteine-synthesis-from-o-phosphoserine.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - Reactome:R-MTU-936654
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-936654
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-936654
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-936654
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-936654
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-936654
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2628.00s (0:43:47) ===========
  target_ids:
  - Reactome:R-MTU-936654
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - Reactome:R-MTU-936654
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - Reactome:R-MTU-936654
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Every source mapping and SSSOM export byte preserved.
  target_ids:
  - Reactome:R-MTU-936654
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch41/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch41/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 31 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - Reactome:R-MTU-936654
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - Reactome:R-MTU-936654
evidence:
- evidence_id: native
  kind: database
  reference: Reactome:R-MTU-936654 original release97 BioPAX; UniProtKB:P9WP33,P9WP53,P9WHS1,P9WMN7;
    Rhea142 families48740,48732 and ChEBI255; PMID16104727,18842002,18771296,22140533,18799456,19101553,30948178
  locator: All148 current BioPAX objects and exact historical comparison; four complete
    protein scientific annotations; complete original CysM/CysO primary scientific
    bodies, selected six figure images, bounded MoeZR body/Methods reading and three
    complete indexed abstracts.
  summary: Both issued equations have explicit unit material coefficients and added
    proton input/output roles. Their Rhea balances describe protein reactive parts,
    not full native protein molecular formulas. The issued Mec reaction is a net release
    step that includes S-to-N rearrangement before amide hydrolysis; it is not asserted
    to be direct enzymatic cleavage of the sulfur-linked adduct.
  accessed_at: '2026-12-11T17:30:12Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: Reactome:R-MTU-936654 original release97 BioPAX; UniProtKB:P9WP33,P9WP53,P9WHS1,P9WMN7;
    Rhea142 families48740,48732 and ChEBI255; PMID16104727,18842002,18771296,22140533,18799456,19101553,30948178
  locator: All148 current BioPAX objects and exact historical comparison; four complete
    protein scientific annotations; complete original CysM/CysO primary scientific
    bodies, selected six figure images, bounded MoeZR body/Methods reading and three
    complete indexed abstracts.
  summary: Current H37Rv CysO, CysM, Mec and MoeZR identities are verified separately
    from expression constructs. Source Mec26-146 and CysO2-93 representations are
    not asserted as proven physiological processing. Recombinant CysO thiocarboxylation,
    tagged CysM and the Mec-MBP fusion retain their experimental context. The MoeZR
    study has an unresolved species inconsistency between its Methods and construct
    table.
  accessed_at: '2026-12-11T17:30:12Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Reactome:R-MTU-936654 original release97 BioPAX; UniProtKB:P9WP33,P9WP53,P9WHS1,P9WMN7;
    Rhea142 families48740,48732 and ChEBI255; PMID16104727,18842002,18771296,22140533,18799456,19101553,30948178
  locator: All148 current BioPAX objects and exact historical comparison; four complete
    protein scientific annotations; complete original CysM/CysO primary scientific
    bodies, selected six figure images, bounded MoeZR body/Methods reading and three
    complete indexed abstracts.
  summary: Transient-state experiments favor O-phosphoserine and CysO-COSH for recombinant
    CysM. Crystallography supports its dimer and Lys51-linked PLP, while modeled intermediates
    and solution CysO stoichiometry remain distinct. Mec cleaves recombinant CysO-cysteine
    amide; EDTA inhibition and zinc rescue support conditional metal involvement.
    These observations support the CysM-to-release handoff within the stated preparation
    scope.
  accessed_at: '2026-12-11T17:30:12Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Reactome:R-MTU-936654 original release97 BioPAX; UniProtKB:P9WP33,P9WP53,P9WHS1,P9WMN7;
    Rhea142 families48740,48732 and ChEBI255; PMID16104727,18842002,18771296,22140533,18799456,19101553,30948178
  locator: All148 current BioPAX objects and exact historical comparison; four complete
    protein scientific annotations; complete original CysM/CysO primary scientific
    bodies, selected six figure images, bounded MoeZR body/Methods reading and three
    complete indexed abstracts.
  summary: Native Mec processing, exact tested fragment boundaries and cellular metal
    occupancy are unresolved; the linked detailed-preparation supplement was not acquired.
    A single CysO in the crystal does not fix solution stoichiometry. The physiological
    MoeZR sulfur donor remains unknown. Stress association and conditional clofazimine
    phenotypes are not converted into uninspected regulatory or antibiotic-mechanism
    edges.
  accessed_at: '2026-12-11T17:30:12Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/mycobacterium-cysteine-synthesis-from-o-phosphoserine.yaml;
    pages/records/Reactome_R-MTU-936654.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T17:30:12Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 31 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/cysteine-phospho-mycobacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T17:30:12Z'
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
  summary: Current H37Rv CysO, CysM, Mec and MoeZR identities are verified separately
    from expression constructs. Source Mec26-146 and CysO2-93 representations are
    not asserted as proven physiological processing. Recombinant CysO thiocarboxylation,
    tagged CysM and the Mec-MBP fusion retain their experimental context. The MoeZR
    study has an unresolved species inconsistency between its Methods and construct
    table.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - Reactome:R-MTU-936654
- assessment_id: material
  area: graph
  topic: Ionic and protein reactive-part scope
  outcome: supported
  summary: Both issued equations have explicit unit material coefficients and added
    proton input/output roles. Their Rhea balances describe protein reactive parts,
    not full native protein molecular formulas. The issued Mec reaction is a net release
    step that includes S-to-N rearrangement before amide hydrolysis; it is not asserted
    to be direct enzymatic cleavage of the sulfur-linked adduct.
  evidence_ids:
  - native
  target_ids:
  - Reactome:R-MTU-936654
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: Transient-state experiments favor O-phosphoserine and CysO-COSH for recombinant
    CysM. Crystallography supports its dimer and Lys51-linked PLP, while modeled intermediates
    and solution CysO stoichiometry remain distinct. Mec cleaves recombinant CysO-cysteine
    amide; EDTA inhibition and zinc rescue support conditional metal involvement.
    These observations support the CysM-to-release handoff within the stated preparation
    scope.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - Reactome:R-MTU-936654
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All28 baseline edges and both issued reaction identifiers remain, with28
    fresh BioPAX locator checks. Two proton material edges and one PLP association
    are added. The native sulfur-linked intermediate is retained with net-reaction
    scope instead of inventing an unverified N-linked state identifier. No upstream
    MoeZR charging edge is added without an established physiological sulfur donor.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: M. tuberculosis source and H37Rv reference identities remain distinct from
      E. coli recombinant production and the MoeZR paper’s M. bovis carrier constructs.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Both issued equations have explicit unit material coefficients and added
      proton input/output roles. Their Rhea balances describe protein reactive parts,
      not full native protein molecular formulas. The issued Mec reaction is a net
      release step that includes S-to-N rearrangement before amide hydrolysis; it
      is not asserted to be direct enzymatic cleavage of the sulfur-linked adduct.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All28 baseline edges and both issued reaction identifiers remain, with28
      fresh BioPAX locator checks. Two proton material edges and one PLP association
      are added. The native sulfur-linked intermediate is retained with net-reaction
      scope instead of inventing an unverified N-linked state identifier. No upstream
      MoeZR charging edge is added without an established physiological sulfur donor.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original primary bodies and selected figures, indexed abstracts, similarity
      annotations and source-model assertions retain distinct evidence scope.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - Reactome:R-MTU-936654
- assessment_id: limits
  area: evidence
  topic: Unresolved native physiology and preparation
  outcome: unknown
  summary: Native Mec processing, exact tested fragment boundaries and cellular metal
    occupancy are unresolved; the linked detailed-preparation supplement was not acquired.
    A single CysO in the crystal does not fix solution stoichiometry. The physiological
    MoeZR sulfur donor remains unknown. Stress association and conditional clofazimine
    phenotypes are not converted into uninspected regulatory or antibiotic-mechanism
    edges.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - Reactome:R-MTU-936654
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - Reactome:R-MTU-936654
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Native Mec processing, exact tested fragment boundaries and cellular metal occupancy
  are unresolved; the linked detailed-preparation supplement was not acquired. A single
  CysO in the crystal does not fix solution stoichiometry. The physiological MoeZR
  sulfur donor remains unknown. Stress association and conditional clofazimine phenotypes
  are not converted into uninspected regulatory or antibiotic-mechanism edges.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. One hundred two
  edges preserve the issued mycobacterial cysteine routes, correct four ionic endpoints,
  add explicit material coefficients and qualify exact native electron-donor, protein-state
  and construct limits. Two small-molecule equations balance exactly; four protein-containing
  equations retain reactive-part or carrier-class limits. The Mec reaction is net
  release after S-to-N rearrangement, not direct cleavage of the initial thioester.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
