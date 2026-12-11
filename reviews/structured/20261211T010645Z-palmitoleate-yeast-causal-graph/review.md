# Scientific self-review of yeast palmitoleate biosynthesis causal graph

- Review: 20261211T010645Z-palmitoleate-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T00:23:48Z
- Finished UTC: 2026-12-11T01:06:45Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Two issued activities have 24 evidence-bearing edges and twelve balanced material roles. Ole1 genetic support, protein localization and Tes1 substrate evidence retain their experimental scope; native biosynthetic flux and organelle transfer remain unestablished.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base a376a8a74a97a5becc35fa3fd33c200cc5f0f573.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-1801 | data/pathways/palmitoleate-biosynthesis.yaml | maintained | palmitoleate biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-1801 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-1801 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-1801 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-1801 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-1801 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-1801 | ========== 8252 passed, 3 skipped, 12 warnings in 2535.54s (0:42:15) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-1801 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-1801 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-1801 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch18/kgx | passed | True | gomodel:YeastPathways_PWY3O-1801 | All 24 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-1801 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-1801.

Reviewed Ole1 and Tes1 identities map exactly to native SGD participants. Ole1 entry 220/sequence 2 and Tes1 entry 195/sequence 1 are distinguished from historical and tagged experimental preparations. Historical AAA34826 differs from modern Ole1 at residue 304. Generic cytochrome-b5 nodes are not assigned to the free Cyb5 protein or fused Ole1 domain.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_PWY3O-1801.

All 19 original facts are accounted for: 17 retained and two prior cytosolic reaction-location exclusions preserved. Both forward equations balance all twelve material roles, including two cytochrome-b5 redox equivalents. Generic protein skeletons cancel in reactive-iron accounting; free iron is not a material substitute. Two memberships connect the exact record. The native palmitoleoyl-CoA ordering is retained as an integrated assertion.

### Catalytic and cofactor evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-1801.

W303-derived AMY-2a/AMY-5alpha complementation supports Ole1 function, with fused-domain deletion expression and length limits. YRS1315 Ole1-GFP supports ER protein localization. FY86 GFP-Tes1 and BJ1991 NH-Tes1 imaging support peroxisomal protein localization. Temperature-sensitive Ole1 cells support palmitate desaturation by radiolabeling. Tes1 assignment to C16:1-CoA hydrolysis remains an integrated source claim: none of the inspected Tes1 substrate panels directly tested palmitoleoyl-CoA.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY3O-1801.

All 19 original facts, both source reactions and every reviewed cofactor/location field were checked in both directions. The graph has twelve balanced material roles, two exact memberships and qualified primary evidence. Prior cytosol exclusions remain; reaction compartmentation, donor identity, transport and native Tes1 biosynthetic flux are not supplied by protein-localization assays.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-1801.

The source pairing does not prove physiological Tes1 biosynthetic flux or ER-to-peroxisome transfer. Reviewed Ole1 iron binding is transferred by homology from rat P13516. Fused-domain genetic evidence is not direct heme/electron-transfer evidence. Tes1 kinetic units, ambiguous printed substrate concentration, modern-sequence equivalence and octanoyl-specific inhibition are not generalized.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-1801.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Original gomodel:YeastPathways_PWY3O-1801; five exact YeastCyc22.5 frames; Rhea142; ChEBI255; Complete native facts and frame fields; all material roles and independent chemical balance. | supports | All 19 original facts are accounted for: 17 retained and two prior cytosolic reaction-location exclusions preserved. Both forward equations balance all twelve material roles, including two cytochrome-b5 redox equivalents. Generic protein skeletons cancel in reactive-iron accounting; free iron is not a material substitute. Two memberships connect the exact record. The native palmitoleoyl-CoA ordering is retained as an integrated assertion. |
| identity | UniProtKB:P21147 and P41903; exact SGD:S000003023 and SGD:S000003780 mappings; Exact accession, SGD cross-reference, source versions and experimental constructs. | supports | Reviewed Ole1 and Tes1 identities map exactly to native SGD participants. Ole1 entry 220/sequence 2 and Tes1 entry 195/sequence 1 are distinguished from historical and tagged experimental preparations. Historical AAA34826 differs from modern Ole1 at residue 304. Generic cytochrome-b5 nodes are not assigned to the free Cyb5 protein or fused Ole1 domain. |
| primary | PMID:8530368; PMID:12475963; PMID:10092594; PMID:16490786; PMID:11330035; Complete 1995,1999,2000,2002 and 2006 main texts; selected original figures/tables described in source-reading receipts; 1989/1990 reports abstract-only. | supports | W303-derived AMY-2a/AMY-5alpha complementation supports Ole1 function, with fused-domain deletion expression and length limits. YRS1315 Ole1-GFP supports ER protein localization. FY86 GFP-Tes1 and BJ1991 NH-Tes1 imaging support peroxisomal protein localization. Temperature-sensitive Ole1 cells support palmitate desaturation by radiolabeling. Tes1 assignment to C16:1-CoA hydrolysis remains an integrated source claim: none of the inspected Tes1 substrate panels directly tested palmitoleoyl-CoA. |
| boundaries | PMID:8530368; PMID:12475963; PMID:10092594; PMID:16490786; PMID:11330035; original source annotations; Original assay methods, figure/table limitations, conflicting evidence and evidence access. | supports | The source pairing does not prove physiological Tes1 biosynthetic flux or ER-to-peroxisome transfer. Reviewed Ole1 iron binding is transferred by homology from rat P13516. Fused-domain genetic evidence is not direct heme/electron-transfer evidence. Tes1 kinetic units, ambiguous printed substrate concentration, modern-sequence equivalence and octanoyl-specific inhibition are not generalized. |
| projection | data/pathways/palmitoleate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-1801.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 24 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/palmitoleate-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 1999 MBP-Tes1 assay used decanoyl-CoA only. It does not directly establish oleoyl-CoA or palmitoleoyl-CoA turnover. A Figure 5 caption/axis discrepancy prevents importing an exact rate.
- The 2006 N-terminal His-Pte1 preparation hydrolyzed oleoyl-CoA in the presence of BSA; its substrate panel did not include palmitoleoyl-CoA. CoASH inhibition was measured with octanoyl-CoA. Table 2 omits kinetic units, so exact constants are not imported.
- Kal 2000 Figure 3 tested C2, C8, C12, C16 and C18:1 substrates, not C16:1. These were NH-tagged BJ1991 crude-extract assays. The printed substrate concentration is 50 mM; it is not silently corrected. The complete tag sequence and equivalence to the modern reference allele remain unresolved.
- The 1995 Ole1 complementation experiments support fused-domain relevance, but deletion/truncation lengths and component counts conflict internally and mutant protein abundance was not verified. They do not directly establish heme binding, electron transfer or a residue-specific mechanism in the modern sequence.
- The modern Ole1 sequence differs from historical AAA34826 at residue 304. Rat histidine-mutagenesis results in PMID:7947684 are not direct evidence for yeast residues.
- Native cytochrome-b5 participants remain generic protein instances. Reactive iron is used only for formal balance; it is not a free-iron material input. No measured ER-to-peroxisome transfer or native Tes1 biosynthetic flux is established.
- Initial PMC challenge pages and metadata-only TDM responses were rejected as full text. Original PMC HTML and archived publisher PDFs were subsequently recovered.
- No new inferred inter-organelle handoff; protein location is separate from reaction location.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All four selected microbial records were held unchanged during the required full suite. Eight Rhea identities were added from independently inspected pinned ontology and matched to the balanced current Rhea source; the new Hsu1 identity was extracted from original reviewed UniProt JSON. All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T010645Z-palmitoleate-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast palmitoleate biosynthesis causal graph
started_at: '2026-12-11T00:23:48Z'
finished_at: '2026-12-11T01:06:45Z'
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
summary: Two issued activities have 24 evidence-bearing edges and twelve balanced
  material roles. Ole1 genetic support, protein localization and Tes1 substrate evidence
  retain their experimental scope; native biosynthetic flux and organelle transfer
  remain unestablished.
source:
  git_revision: a376a8a74a97a5becc35fa3fd33c200cc5f0f573
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 653e31962b1999fccef220f90d87980486c99a0c44d0495b7486b0991611c6e1
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 12668de3e7f615b446cf9eb0ebe8d771e0b07737877d1b6a92a41bb89d5b7acf
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 556a0740b7e176840742838a64f1e68287610b682cbe7b9defd9f7aa271531c6
    role: context
  - path: data/pathways/palmitoleate-biosynthesis.yaml
    sha256: 07470d944d5365bf03325de80cac35037fec0ce3568285f1b6c9859d41483fbd
    role: target
  - path: research/causal_graphs/2026-12-10/eighteenth-batch-authority-additions.json
    sha256: 68f6a5229d7a1deaf7caeb6bbf5e23f281466eedb811d0818bb8e6287a35695d
    role: context
  - path: research/causal_graphs/2026-12-10/palmitoleate-yeast-sources.json
    sha256: a63f2afb2e1da5b14d139c9b0e8210bc81a04843ca468fa38e2a33545a1038f0
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-1801
  path: data/pathways/palmitoleate-biosynthesis.yaml
  label: palmitoleate biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/palmitoleate-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-1801
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2535.54s (0:42:15) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch18/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch18/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 24 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
evidence:
- evidence_id: native
  kind: database
  reference: Original gomodel:YeastPathways_PWY3O-1801; five exact YeastCyc22.5 frames;
    Rhea142; ChEBI255
  locator: Complete native facts and frame fields; all material roles and independent
    chemical balance.
  summary: 'All 19 original facts are accounted for: 17 retained and two prior cytosolic
    reaction-location exclusions preserved. Both forward equations balance all twelve
    material roles, including two cytochrome-b5 redox equivalents. Generic protein
    skeletons cancel in reactive-iron accounting; free iron is not a material substitute.
    Two memberships connect the exact record. The native palmitoleoyl-CoA ordering
    is retained as an integrated assertion.'
  accessed_at: '2026-12-11T01:06:45Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P21147 and P41903; exact SGD:S000003023 and SGD:S000003780
    mappings
  locator: Exact accession, SGD cross-reference, source versions and experimental
    constructs.
  summary: Reviewed Ole1 and Tes1 identities map exactly to native SGD participants.
    Ole1 entry 220/sequence 2 and Tes1 entry 195/sequence 1 are distinguished from
    historical and tagged experimental preparations. Historical AAA34826 differs from
    modern Ole1 at residue 304. Generic cytochrome-b5 nodes are not assigned to the
    free Cyb5 protein or fused Ole1 domain.
  accessed_at: '2026-12-11T01:06:45Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:8530368; PMID:12475963; PMID:10092594; PMID:16490786; PMID:11330035
  locator: Complete 1995,1999,2000,2002 and 2006 main texts; selected original figures/tables
    described in source-reading receipts; 1989/1990 reports abstract-only.
  summary: 'W303-derived AMY-2a/AMY-5alpha complementation supports Ole1 function,
    with fused-domain deletion expression and length limits. YRS1315 Ole1-GFP supports
    ER protein localization. FY86 GFP-Tes1 and BJ1991 NH-Tes1 imaging support peroxisomal
    protein localization. Temperature-sensitive Ole1 cells support palmitate desaturation
    by radiolabeling. Tes1 assignment to C16:1-CoA hydrolysis remains an integrated
    source claim: none of the inspected Tes1 substrate panels directly tested palmitoleoyl-CoA.'
  accessed_at: '2026-12-11T01:06:45Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:8530368; PMID:12475963; PMID:10092594; PMID:16490786; PMID:11330035;
    original source annotations
  locator: Original assay methods, figure/table limitations, conflicting evidence
    and evidence access.
  summary: The source pairing does not prove physiological Tes1 biosynthetic flux
    or ER-to-peroxisome transfer. Reviewed Ole1 iron binding is transferred by homology
    from rat P13516. Fused-domain genetic evidence is not direct heme/electron-transfer
    evidence. Tes1 kinetic units, ambiguous printed substrate concentration, modern-sequence
    equivalence and octanoyl-specific inhibition are not generalized.
  accessed_at: '2026-12-11T01:06:45Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/palmitoleate-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-1801.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T01:06:45Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 24 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/palmitoleate-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T01:06:45Z'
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
  summary: Reviewed Ole1 and Tes1 identities map exactly to native SGD participants.
    Ole1 entry 220/sequence 2 and Tes1 entry 195/sequence 1 are distinguished from
    historical and tagged experimental preparations. Historical AAA34826 differs from
    modern Ole1 at residue 304. Generic cytochrome-b5 nodes are not assigned to the
    free Cyb5 protein or fused Ole1 domain.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: 'All 19 original facts are accounted for: 17 retained and two prior cytosolic
    reaction-location exclusions preserved. Both forward equations balance all twelve
    material roles, including two cytochrome-b5 redox equivalents. Generic protein
    skeletons cancel in reactive-iron accounting; free iron is not a material substitute.
    Two memberships connect the exact record. The native palmitoleoyl-CoA ordering
    is retained as an integrated assertion.'
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: 'W303-derived AMY-2a/AMY-5alpha complementation supports Ole1 function,
    with fused-domain deletion expression and length limits. YRS1315 Ole1-GFP supports
    ER protein localization. FY86 GFP-Tes1 and BJ1991 NH-Tes1 imaging support peroxisomal
    protein localization. Temperature-sensitive Ole1 cells support palmitate desaturation
    by radiolabeling. Tes1 assignment to C16:1-CoA hydrolysis remains an integrated
    source claim: none of the inspected Tes1 substrate panels directly tested palmitoleoyl-CoA.'
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All 19 original facts, both source reactions and every reviewed cofactor/location
    field were checked in both directions. The graph has twelve balanced material
    roles, two exact memberships and qualified primary evidence. Prior cytosol exclusions
    remain; reaction compartmentation, donor identity, transport and native Tes1 biosynthetic
    flux are not supplied by protein-localization assays.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference identities are distinguished from W303-derived genetic
      complementation, YRS1315 Ole1-GFP, FY86 GFP-Tes1, BJ1991 NH-Tes1 and the BY4742
      insert expressed as an E. coli His fusion.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: 'All 19 original facts are accounted for: 17 retained and two prior cytosolic
      reaction-location exclusions preserved. Both forward equations balance all twelve
      material roles, including two cytochrome-b5 redox equivalents. Generic protein
      skeletons cancel in reactive-iron accounting; free iron is not a material substitute.
      Two memberships connect the exact record. The native palmitoleoyl-CoA ordering
      is retained as an integrated assertion.'
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 19 original facts, both source reactions and every reviewed cofactor/location
      field were checked in both directions. The graph has twelve balanced material
      roles, two exact memberships and qualified primary evidence. Prior cytosol exclusions
      remain; reaction compartmentation, donor identity, transport and native Tes1
      biosynthetic flux are not supplied by protein-localization assays.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Integrated source assertions, reviewed homology/high-throughput annotations
      and inspected primary experiments remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: The source pairing does not prove physiological Tes1 biosynthetic flux
    or ER-to-peroxisome transfer. Reviewed Ole1 iron binding is transferred by homology
    from rat P13516. Fused-domain genetic evidence is not direct heme/electron-transfer
    evidence. Tes1 kinetic units, ambiguous printed substrate concentration, modern-sequence
    equivalence and octanoyl-specific inhibition are not generalized.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1801
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 1999 MBP-Tes1 assay used decanoyl-CoA only. It does not directly establish oleoyl-CoA
  or palmitoleoyl-CoA turnover. A Figure 5 caption/axis discrepancy prevents importing
  an exact rate.
- The 2006 N-terminal His-Pte1 preparation hydrolyzed oleoyl-CoA in the presence of
  BSA; its substrate panel did not include palmitoleoyl-CoA. CoASH inhibition was
  measured with octanoyl-CoA. Table 2 omits kinetic units, so exact constants are
  not imported.
- Kal 2000 Figure 3 tested C2, C8, C12, C16 and C18:1 substrates, not C16:1. These
  were NH-tagged BJ1991 crude-extract assays. The printed substrate concentration
  is 50 mM; it is not silently corrected. The complete tag sequence and equivalence
  to the modern reference allele remain unresolved.
- The 1995 Ole1 complementation experiments support fused-domain relevance, but deletion/truncation
  lengths and component counts conflict internally and mutant protein abundance was
  not verified. They do not directly establish heme binding, electron transfer or
  a residue-specific mechanism in the modern sequence.
- The modern Ole1 sequence differs from historical AAA34826 at residue 304. Rat histidine-mutagenesis
  results in PMID:7947684 are not direct evidence for yeast residues.
- Native cytochrome-b5 participants remain generic protein instances. Reactive iron
  is used only for formal balance; it is not a free-iron material input. No measured
  ER-to-peroxisome transfer or native Tes1 biosynthetic flux is established.
- Initial PMC challenge pages and metadata-only TDM responses were rejected as full
  text. Original PMC HTML and archived publisher PDFs were subsequently recovered.
- No new inferred inter-organelle handoff; protein location is separate from reaction
  location.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All four selected microbial records were held unchanged during the required full
  suite. Eight Rhea identities were added from independently inspected pinned ontology
  and matched to the balanced current Rhea source; the new Hsu1 identity was extracted
  from original reviewed UniProt JSON. All previous authority terms and sources were
  preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
