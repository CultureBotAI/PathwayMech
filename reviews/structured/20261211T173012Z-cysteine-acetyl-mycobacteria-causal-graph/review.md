# Scientific self-review of mycobacterial O-acetylserine cysteine synthesis

- Review: 20261211T173012Z-cysteine-acetyl-mycobacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T16:39:51Z
- Finished UTC: 2026-12-11T17:30:12Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Seventy-one evidence-scoped edges retain four issued reaction activities, correct four ionic forms and strengthen three intermediate handoffs. CysE and CysK1 equations balance exactly; CysH thioredoxin and SirA ferredoxin representations retain explicit reactive-part and native-donor limits.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 5154c73470f2d287c22dedd78f4070ea05a44929.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| Reactome:R-MTU-936721 | data/pathways/mycobacterium-cysteine-synthesis-from-o-acetylserine.yaml | maintained | Cysteine synthesis from O-acetylserine |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | Reactome:R-MTU-936721 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | Reactome:R-MTU-936721 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | Reactome:R-MTU-936721 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | Reactome:R-MTU-936721 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | Reactome:R-MTU-936721 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | Reactome:R-MTU-936721 | ========== 8251 passed, 3 skipped, 12 warnings in 2628.00s (0:43:47) =========== |
| just lint | passed | True | Reactome:R-MTU-936721 | All checks passed. |
| just render-pages | passed | True | Reactome:R-MTU-936721 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | Reactome:R-MTU-936721 | Every source mapping and SSSOM export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch41/kgx | passed | True | Reactome:R-MTU-936721 | All 71 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | Reactome:R-MTU-936721 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: Reactome:R-MTU-936721.

Seven current reference proteins distinguish TrxC, CysH, SirA, FdxA, CysE, CysK1 and the excluded CysK2 alternative. H37Rv reference identity is separate from E. coli recombinant preparations and M. smegmatis genetic experiments. CysK2 uses phosphoserine and preferentially thiosulfate in the inspected assays, so it is not silently added as an O-acetylserine catalyst.

### Ionic and protein reactive-part scope

graph: supported. Targets: Reactome:R-MTU-936721.

Sulfurous acid, sulfide dianion, neutral O-acetylserine and acetic acid endpoints are corrected to sulfite, hydrosulfide, O-acetylserine zwitterion and acetate. Every material role has an explicit coefficient. Two exact small-molecule equations balance; CysH uses generic thioredoxin reactive parts. Rhea 2Fe-2S ferredoxin is distinct from native 7Fe FdxA, so SirA six-electron accounting is not an exact carrier mapping.

### Bounded primary causal evidence

evidence: supported. Targets: Reactome:R-MTU-936721.

CysH intermediate and structure experiments support APS reduction and its Fe4S4 cofactor, using commercial E. coli thioredoxin or an engineered recombinant preparation. SirA activity used artificial methyl viologen; H37Rv CysE activity used a tagged DTNB assay. CysK1 PLP and peptide-inhibition evidence is abstract-scoped. These experiments strengthen catalytic edges without claiming exact native electron-donor pairing or a complete CysE-CysK1 complex.

### Bidirectional source coverage

completeness: supported. Targets: Reactome:R-MTU-936721.

All69 baseline edges have explicit dispositions; all issued reaction identifiers and source mappings remain. Fresh BioPAX pointer checks cover62 native assertions after source-fragment remapping. Three intermediate supplies use sulfite, hydrosulfide and O-acetylserine, excluding incidental shared protons. Two cofactor edges are added. Source partial FdxA assemblies remain explicitly incomplete rather than acquiring a contradictory extra cluster.

### Unresolved native physiology and preparation

evidence: unknown. Targets: Reactome:R-MTU-936721.

The exact physiological CysH/SirA donor pairings and complete FdxA redox-state assembly remain unresolved. CysK1 detailed expression boundaries and several older full articles remain unavailable. Source cytosol and cofactor assembly annotations do not establish native localization, occupancy or flux. M. smegmatis growth findings and C. glutamicum feedback observations are not generalized to H37Rv.

### Native and generated agreement

representation: supported. Targets: Reactome:R-MTU-936721.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Reactome:R-MTU-936721 original release97 BioPAX; seven original UniProt entries; Rhea142 families21976,23132,24560,14829,10252,52420 and ChEBI255; PMID16008502,17644602,34095667,23483228,25022854,12072441,15917234,17567578,16436075,19376862,17970225; All258 current BioPAX objects and historical comparison; complete protein scientific annotations; original claim-relevant primary bodies and Methods with explicit reading scopes, three selected figure images, and six complete indexed abstracts. | supports | Sulfurous acid, sulfide dianion, neutral O-acetylserine and acetic acid endpoints are corrected to sulfite, hydrosulfide, O-acetylserine zwitterion and acetate. Every material role has an explicit coefficient. Two exact small-molecule equations balance; CysH uses generic thioredoxin reactive parts. Rhea 2Fe-2S ferredoxin is distinct from native 7Fe FdxA, so SirA six-electron accounting is not an exact carrier mapping. |
| identity | Reactome:R-MTU-936721 original release97 BioPAX; seven original UniProt entries; Rhea142 families21976,23132,24560,14829,10252,52420 and ChEBI255; PMID16008502,17644602,34095667,23483228,25022854,12072441,15917234,17567578,16436075,19376862,17970225; All258 current BioPAX objects and historical comparison; complete protein scientific annotations; original claim-relevant primary bodies and Methods with explicit reading scopes, three selected figure images, and six complete indexed abstracts. | supports | Seven current reference proteins distinguish TrxC, CysH, SirA, FdxA, CysE, CysK1 and the excluded CysK2 alternative. H37Rv reference identity is separate from E. coli recombinant preparations and M. smegmatis genetic experiments. CysK2 uses phosphoserine and preferentially thiosulfate in the inspected assays, so it is not silently added as an O-acetylserine catalyst. |
| primary | Reactome:R-MTU-936721 original release97 BioPAX; seven original UniProt entries; Rhea142 families21976,23132,24560,14829,10252,52420 and ChEBI255; PMID16008502,17644602,34095667,23483228,25022854,12072441,15917234,17567578,16436075,19376862,17970225; All258 current BioPAX objects and historical comparison; complete protein scientific annotations; original claim-relevant primary bodies and Methods with explicit reading scopes, three selected figure images, and six complete indexed abstracts. | supports | CysH intermediate and structure experiments support APS reduction and its Fe4S4 cofactor, using commercial E. coli thioredoxin or an engineered recombinant preparation. SirA activity used artificial methyl viologen; H37Rv CysE activity used a tagged DTNB assay. CysK1 PLP and peptide-inhibition evidence is abstract-scoped. These experiments strengthen catalytic edges without claiming exact native electron-donor pairing or a complete CysE-CysK1 complex. |
| boundaries | Reactome:R-MTU-936721 original release97 BioPAX; seven original UniProt entries; Rhea142 families21976,23132,24560,14829,10252,52420 and ChEBI255; PMID16008502,17644602,34095667,23483228,25022854,12072441,15917234,17567578,16436075,19376862,17970225; All258 current BioPAX objects and historical comparison; complete protein scientific annotations; original claim-relevant primary bodies and Methods with explicit reading scopes, three selected figure images, and six complete indexed abstracts. | supports | The exact physiological CysH/SirA donor pairings and complete FdxA redox-state assembly remain unresolved. CysK1 detailed expression boundaries and several older full articles remain unavailable. Source cytosol and cofactor assembly annotations do not establish native localization, occupancy or flux. M. smegmatis growth findings and C. glutamicum feedback observations are not generalized to H37Rv. |
| projection | data/pathways/mycobacterium-cysteine-synthesis-from-o-acetylserine.yaml; pages/records/Reactome_R-MTU-936721.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 71 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/cysteine-acetyl-mycobacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The exact physiological CysH/SirA donor pairings and complete FdxA redox-state assembly remain unresolved. CysK1 detailed expression boundaries and several older full articles remain unavailable. Source cytosol and cofactor assembly annotations do not establish native localization, occupancy or flux. M. smegmatis growth findings and C. glutamicum feedback observations are not generalized to H37Rv.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. One hundred two edges preserve the issued mycobacterial cysteine routes, correct four ionic endpoints, add explicit material coefficients and qualify exact native electron-donor, protein-state and construct limits. Two small-molecule equations balance exactly; four protein-containing equations retain reactive-part or carrier-class limits. The Mec reaction is net release after S-to-N rearrangement, not direct cleavage of the initial thioester.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T173012Z-cysteine-acetyl-mycobacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of mycobacterial O-acetylserine cysteine synthesis
started_at: '2026-12-11T16:39:51Z'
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
summary: Seventy-one evidence-scoped edges retain four issued reaction activities,
  correct four ionic forms and strengthen three intermediate handoffs. CysE and CysK1
  equations balance exactly; CysH thioredoxin and SirA ferredoxin representations
  retain explicit reactive-part and native-donor limits.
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
  - path: data/pathways/mycobacterium-cysteine-synthesis-from-o-acetylserine.yaml
    sha256: c5449ea5164a93e64757e3050a721fc54a7387ea509817a20940f394b9e07389
    role: target
  - path: research/causal_graphs/2026-12-10/cysteine-acetyl-mycobacteria-sources.json
    sha256: e83d44b7e6d3331bc4dee29097a805e4c5dffc709d7eb8b5491974a6a0dd5276
    role: context
  - path: research/causal_graphs/2026-12-10/cysteine-acetyl-source-locator-correction.json
    sha256: e9603fd53c2f8fe50ea01b5afb33901a672fba38f9c9e2c35225dc81957ccdf9
    role: context
  - path: research/causal_graphs/2026-12-10/forty-first-batch-authority-additions.json
    sha256: 28f417942a6e6b4448adde6664da36b79d9751b09e5612c1e03fe558b2218c00
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: Reactome:R-MTU-936721
  path: data/pathways/mycobacterium-cysteine-synthesis-from-o-acetylserine.yaml
  label: Cysteine synthesis from O-acetylserine
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycobacterium-cysteine-synthesis-from-o-acetylserine.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - Reactome:R-MTU-936721
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-936721
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-936721
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-936721
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-936721
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-936721
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2628.00s (0:43:47) ===========
  target_ids:
  - Reactome:R-MTU-936721
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - Reactome:R-MTU-936721
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - Reactome:R-MTU-936721
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Every source mapping and SSSOM export byte preserved.
  target_ids:
  - Reactome:R-MTU-936721
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch41/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch41/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 71 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - Reactome:R-MTU-936721
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - Reactome:R-MTU-936721
evidence:
- evidence_id: native
  kind: database
  reference: Reactome:R-MTU-936721 original release97 BioPAX; seven original UniProt
    entries; Rhea142 families21976,23132,24560,14829,10252,52420 and ChEBI255; PMID16008502,17644602,34095667,23483228,25022854,12072441,15917234,17567578,16436075,19376862,17970225
  locator: All258 current BioPAX objects and historical comparison; complete protein
    scientific annotations; original claim-relevant primary bodies and Methods with
    explicit reading scopes, three selected figure images, and six complete indexed
    abstracts.
  summary: Sulfurous acid, sulfide dianion, neutral O-acetylserine and acetic acid
    endpoints are corrected to sulfite, hydrosulfide, O-acetylserine zwitterion and
    acetate. Every material role has an explicit coefficient. Two exact small-molecule
    equations balance; CysH uses generic thioredoxin reactive parts. Rhea 2Fe-2S ferredoxin
    is distinct from native 7Fe FdxA, so SirA six-electron accounting is not an exact
    carrier mapping.
  accessed_at: '2026-12-11T17:30:12Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: Reactome:R-MTU-936721 original release97 BioPAX; seven original UniProt
    entries; Rhea142 families21976,23132,24560,14829,10252,52420 and ChEBI255; PMID16008502,17644602,34095667,23483228,25022854,12072441,15917234,17567578,16436075,19376862,17970225
  locator: All258 current BioPAX objects and historical comparison; complete protein
    scientific annotations; original claim-relevant primary bodies and Methods with
    explicit reading scopes, three selected figure images, and six complete indexed
    abstracts.
  summary: Seven current reference proteins distinguish TrxC, CysH, SirA, FdxA, CysE,
    CysK1 and the excluded CysK2 alternative. H37Rv reference identity is separate
    from E. coli recombinant preparations and M. smegmatis genetic experiments. CysK2
    uses phosphoserine and preferentially thiosulfate in the inspected assays, so
    it is not silently added as an O-acetylserine catalyst.
  accessed_at: '2026-12-11T17:30:12Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Reactome:R-MTU-936721 original release97 BioPAX; seven original UniProt
    entries; Rhea142 families21976,23132,24560,14829,10252,52420 and ChEBI255; PMID16008502,17644602,34095667,23483228,25022854,12072441,15917234,17567578,16436075,19376862,17970225
  locator: All258 current BioPAX objects and historical comparison; complete protein
    scientific annotations; original claim-relevant primary bodies and Methods with
    explicit reading scopes, three selected figure images, and six complete indexed
    abstracts.
  summary: CysH intermediate and structure experiments support APS reduction and its
    Fe4S4 cofactor, using commercial E. coli thioredoxin or an engineered recombinant
    preparation. SirA activity used artificial methyl viologen; H37Rv CysE activity
    used a tagged DTNB assay. CysK1 PLP and peptide-inhibition evidence is abstract-scoped.
    These experiments strengthen catalytic edges without claiming exact native electron-donor
    pairing or a complete CysE-CysK1 complex.
  accessed_at: '2026-12-11T17:30:12Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Reactome:R-MTU-936721 original release97 BioPAX; seven original UniProt
    entries; Rhea142 families21976,23132,24560,14829,10252,52420 and ChEBI255; PMID16008502,17644602,34095667,23483228,25022854,12072441,15917234,17567578,16436075,19376862,17970225
  locator: All258 current BioPAX objects and historical comparison; complete protein
    scientific annotations; original claim-relevant primary bodies and Methods with
    explicit reading scopes, three selected figure images, and six complete indexed
    abstracts.
  summary: The exact physiological CysH/SirA donor pairings and complete FdxA redox-state
    assembly remain unresolved. CysK1 detailed expression boundaries and several older
    full articles remain unavailable. Source cytosol and cofactor assembly annotations
    do not establish native localization, occupancy or flux. M. smegmatis growth findings
    and C. glutamicum feedback observations are not generalized to H37Rv.
  accessed_at: '2026-12-11T17:30:12Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/mycobacterium-cysteine-synthesis-from-o-acetylserine.yaml;
    pages/records/Reactome_R-MTU-936721.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T17:30:12Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 71 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/cysteine-acetyl-mycobacteria-sources.json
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
  summary: Seven current reference proteins distinguish TrxC, CysH, SirA, FdxA, CysE,
    CysK1 and the excluded CysK2 alternative. H37Rv reference identity is separate
    from E. coli recombinant preparations and M. smegmatis genetic experiments. CysK2
    uses phosphoserine and preferentially thiosulfate in the inspected assays, so
    it is not silently added as an O-acetylserine catalyst.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - Reactome:R-MTU-936721
- assessment_id: material
  area: graph
  topic: Ionic and protein reactive-part scope
  outcome: supported
  summary: Sulfurous acid, sulfide dianion, neutral O-acetylserine and acetic acid
    endpoints are corrected to sulfite, hydrosulfide, O-acetylserine zwitterion and
    acetate. Every material role has an explicit coefficient. Two exact small-molecule
    equations balance; CysH uses generic thioredoxin reactive parts. Rhea 2Fe-2S ferredoxin
    is distinct from native 7Fe FdxA, so SirA six-electron accounting is not an exact
    carrier mapping.
  evidence_ids:
  - native
  target_ids:
  - Reactome:R-MTU-936721
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: CysH intermediate and structure experiments support APS reduction and its
    Fe4S4 cofactor, using commercial E. coli thioredoxin or an engineered recombinant
    preparation. SirA activity used artificial methyl viologen; H37Rv CysE activity
    used a tagged DTNB assay. CysK1 PLP and peptide-inhibition evidence is abstract-scoped.
    These experiments strengthen catalytic edges without claiming exact native electron-donor
    pairing or a complete CysE-CysK1 complex.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - Reactome:R-MTU-936721
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All69 baseline edges have explicit dispositions; all issued reaction identifiers
    and source mappings remain. Fresh BioPAX pointer checks cover62 native assertions
    after source-fragment remapping. Three intermediate supplies use sulfite, hydrosulfide
    and O-acetylserine, excluding incidental shared protons. Two cofactor edges are
    added. Source partial FdxA assemblies remain explicitly incomplete rather than
    acquiring a contradictory extra cluster.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: M. tuberculosis source scope, H37Rv reference proteins, heterologous E.
      coli preparations and M. smegmatis genetic experiments remain distinct.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Sulfurous acid, sulfide dianion, neutral O-acetylserine and acetic acid
      endpoints are corrected to sulfite, hydrosulfide, O-acetylserine zwitterion
      and acetate. Every material role has an explicit coefficient. Two exact small-molecule
      equations balance; CysH uses generic thioredoxin reactive parts. Rhea 2Fe-2S
      ferredoxin is distinct from native 7Fe FdxA, so SirA six-electron accounting
      is not an exact carrier mapping.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All69 baseline edges have explicit dispositions; all issued reaction identifiers
      and source mappings remain. Fresh BioPAX pointer checks cover62 native assertions
      after source-fragment remapping. Three intermediate supplies use sulfite, hydrosulfide
      and O-acetylserine, excluding incidental shared protons. Two cofactor edges
      are added. Source partial FdxA assemblies remain explicitly incomplete rather
      than acquiring a contradictory extra cluster.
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
  - Reactome:R-MTU-936721
- assessment_id: limits
  area: evidence
  topic: Unresolved native physiology and preparation
  outcome: unknown
  summary: The exact physiological CysH/SirA donor pairings and complete FdxA redox-state
    assembly remain unresolved. CysK1 detailed expression boundaries and several older
    full articles remain unavailable. Source cytosol and cofactor assembly annotations
    do not establish native localization, occupancy or flux. M. smegmatis growth findings
    and C. glutamicum feedback observations are not generalized to H37Rv.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - Reactome:R-MTU-936721
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - Reactome:R-MTU-936721
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The exact physiological CysH/SirA donor pairings and complete FdxA redox-state assembly
  remain unresolved. CysK1 detailed expression boundaries and several older full articles
  remain unavailable. Source cytosol and cofactor assembly annotations do not establish
  native localization, occupancy or flux. M. smegmatis growth findings and C. glutamicum
  feedback observations are not generalized to H37Rv.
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
