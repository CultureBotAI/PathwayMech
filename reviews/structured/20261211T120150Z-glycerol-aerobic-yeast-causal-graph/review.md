# Scientific self-review of yeast aerobic glycerol degradation

- Review: 20261211T120150Z-glycerol-aerobic-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T11:15:42Z
- Finished UTC: 2026-12-11T12:01:50Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Twenty-one edges retain all sixteen native model facts and three protein annotations, refine nine balanced material roles and add two explicit pathway memberships. Original mutant/complementation evidence is scoped to the tested preparations; the ubiquinone-6 chemistry and compartment annotations remain source-specific.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 0ee0d412b4b55c0fc59d80da810dff79c1551178.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY | data/pathways/aerobic-glycerol-degradation.yaml | maintained | aerobic glycerol degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2633.46s (0:43:53) =========== |
| just lint | passed | True | gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch31/kgx | passed | True | gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY | All 21 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY.

Current reviewed Gut1 P32190 is709 residues, entry199/sequence1; Gut2 P32191 is649 residues, entry199/sequence2. Exact SGD S000001024/S000001417 joins were checked and mapping locators refreshed. Historical Gut2 cloning predicted615 residues; its proposed33-61 flavin-binding domain is not remapped to current69-97 prediction. Current Gut1 annotations do not justify exclusive cytosolic localization.

### Material chemistry and pathway direction

graph: supported. Targets: gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY.

All31 individuals and16 facts of the exact original GO-CAM archive member were read. Both native equations independently balance atoms and charge against ChEBI255; glycerol kinase also agrees with Rhea21644. Rhea18977 specifies generic quinone, not independent ubiquinone-6 specificity. The apparent cytosol suffix in a native mitochondrial location identifier does not override its explicit GO:0005739 type.

### Bounded primary causal evidence

evidence: supported. Targets: gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY.

All eight original PMID191434 pages1335-1342, Methods, Tables1-7 and Figures1-3 were visually read: A364A/S5/S22 crude extracts, coupled versus radiolabeled kinase assays, MTT/PMS artificial-acceptor dehydrogenase assay and genetic cosegregation. Complete PMID8256521 PDF text plus original Table1/Figures1-5 support B31 complementation and M1-2B disruption in specified diagnostic medium. PMID22984289 full JATS main text/Methods/TableI/captions discuss Gut2 as known IMS protein; it is not a newly validated TableI candidate.8358828 and11502169 primary abstracts were also read.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY.

Whole baseline and final draft were read. All19 baseline facts have dispositions; nine chemical roles gain unit coefficients and two source-pathway memberships are added. Sixteen participants and two reaction IDs are preserved. Ten primary quotation instances were checked. Two exact SGD/UniProt mapping locators were refreshed without changing mapped identities.

### Unresolved primary and preparation scope

evidence: unknown. Targets: gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY.

The1977 assay does not directly test ubiquinone-6 turnover or purified FAD occupancy. Gut1 and2001 mitochondrial primary full Methods remain unavailable. Exact2012 Gut2 supplementary peptide rows were not recovered; challenge HTML was rejected. Inner-membrane/IMS assignments remain database-attributed and FAD annotation/prediction is not a new direct measurement. No fixed Gut2 oligomer, full-length isolated sufficiency, measured transport or channeling is asserted.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY; UniProtKB:P32190/P32191; Rhea21644/18977; ChEBI255; PMID:191434,8256521,8358828,11502169,22984289; Exact recovered original GO-CAM member and archive hash; current protein objects;191434 original scans;8256521 original PDF/rendered figures;22984289 original JATS;8358828/11502169 abstracts. | supports | All31 individuals and16 facts of the exact original GO-CAM archive member were read. Both native equations independently balance atoms and charge against ChEBI255; glycerol kinase also agrees with Rhea21644. Rhea18977 specifies generic quinone, not independent ubiquinone-6 specificity. The apparent cytosol suffix in a native mitochondrial location identifier does not override its explicit GO:0005739 type. |
| identity | gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY; UniProtKB:P32190/P32191; Rhea21644/18977; ChEBI255; PMID:191434,8256521,8358828,11502169,22984289; Exact recovered original GO-CAM member and archive hash; current protein objects;191434 original scans;8256521 original PDF/rendered figures;22984289 original JATS;8358828/11502169 abstracts. | supports | Current reviewed Gut1 P32190 is709 residues, entry199/sequence1; Gut2 P32191 is649 residues, entry199/sequence2. Exact SGD S000001024/S000001417 joins were checked and mapping locators refreshed. Historical Gut2 cloning predicted615 residues; its proposed33-61 flavin-binding domain is not remapped to current69-97 prediction. Current Gut1 annotations do not justify exclusive cytosolic localization. |
| primary | gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY; UniProtKB:P32190/P32191; Rhea21644/18977; ChEBI255; PMID:191434,8256521,8358828,11502169,22984289; Exact recovered original GO-CAM member and archive hash; current protein objects;191434 original scans;8256521 original PDF/rendered figures;22984289 original JATS;8358828/11502169 abstracts. | supports | All eight original PMID191434 pages1335-1342, Methods, Tables1-7 and Figures1-3 were visually read: A364A/S5/S22 crude extracts, coupled versus radiolabeled kinase assays, MTT/PMS artificial-acceptor dehydrogenase assay and genetic cosegregation. Complete PMID8256521 PDF text plus original Table1/Figures1-5 support B31 complementation and M1-2B disruption in specified diagnostic medium. PMID22984289 full JATS main text/Methods/TableI/captions discuss Gut2 as known IMS protein; it is not a newly validated TableI candidate.8358828 and11502169 primary abstracts were also read. |
| boundaries | gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY; UniProtKB:P32190/P32191; Rhea21644/18977; ChEBI255; PMID:191434,8256521,8358828,11502169,22984289; Exact recovered original GO-CAM member and archive hash; current protein objects;191434 original scans;8256521 original PDF/rendered figures;22984289 original JATS;8358828/11502169 abstracts. | supports | The1977 assay does not directly test ubiquinone-6 turnover or purified FAD occupancy. Gut1 and2001 mitochondrial primary full Methods remain unavailable. Exact2012 Gut2 supplementary peptide rows were not recovered; challenge HTML was rejected. Inner-membrane/IMS assignments remain database-attributed and FAD annotation/prediction is not a new direct measurement. No fixed Gut2 oligomer, full-length isolated sufficiency, measured transport or channeling is asserted. |
| projection | data/pathways/aerobic-glycerol-degradation.yaml; pages/records/gomodel_YeastPathways_AERO-GLYCEROL-CAT-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 21 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glycerol-aerobic-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The1977 assay does not directly test ubiquinone-6 turnover or purified FAD occupancy. Gut1 and2001 mitochondrial primary full Methods remain unavailable. Exact2012 Gut2 supplementary peptide rows were not recovered; challenge HTML was rejected. Inner-membrane/IMS assignments remain database-attributed and FAD annotation/prediction is not a new direct measurement. No fixed Gut2 oligomer, full-length isolated sufficiency, measured transport or channeling is asserted.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Forty-seven edges include twenty-two balanced material roles across five reactions. Four exact Rhea master authorities were added while all prior terms were preserved. Two yeast source-element mapping locators were refreshed. Primary constructs, indirect cofactor evidence and inaccessible localization supplements remain explicitly scoped.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T120150Z-glycerol-aerobic-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast aerobic glycerol degradation
started_at: '2026-12-11T11:15:42Z'
finished_at: '2026-12-11T12:01:50Z'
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
summary: Twenty-one edges retain all sixteen native model facts and three protein
  annotations, refine nine balanced material roles and add two explicit pathway memberships.
  Original mutant/complementation evidence is scoped to the tested preparations; the
  ubiquinone-6 chemistry and compartment annotations remain source-specific.
source:
  git_revision: 0ee0d412b4b55c0fc59d80da810dff79c1551178
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 88036715a12291b357d603b338ff84b71be4aa7a85f20b12116aeb27c605d157
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: a48b1ce36419ea8efc813d6ea3f7393bf01da6292f30070e8de0362a1c5bc5d4
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4d0bd1cd6c31e02d1936472f1f82befcd93d09f8166463b7bda8161dfbf6f150
    role: context
  - path: data/pathways/aerobic-glycerol-degradation.yaml
    sha256: 24d95ab735452187edcb40cfa2ba5500d129b632cfe741a8b47f31bd726e52ef
    role: target
  - path: research/causal_graphs/2026-12-10/glycerol-aerobic-yeast-sources.json
    sha256: c783581b80ca638351c2802fbab5bf73a70e7543571033b4aa5a8e3daac6a6ab
    role: context
  - path: research/causal_graphs/2026-12-10/thirty-first-batch-authority-additions.json
    sha256: af6062c5e6906d6cf95fd9479706fa8d4303f84dddc6508f8c66e3879a160b60
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
  path: data/pathways/aerobic-glycerol-degradation.yaml
  label: aerobic glycerol degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/aerobic-glycerol-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2633.46s (0:43:53) ===========
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch31/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch31/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 21 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY; UniProtKB:P32190/P32191;
    Rhea21644/18977; ChEBI255; PMID:191434,8256521,8358828,11502169,22984289
  locator: Exact recovered original GO-CAM member and archive hash; current protein
    objects;191434 original scans;8256521 original PDF/rendered figures;22984289 original
    JATS;8358828/11502169 abstracts.
  summary: All31 individuals and16 facts of the exact original GO-CAM archive member
    were read. Both native equations independently balance atoms and charge against
    ChEBI255; glycerol kinase also agrees with Rhea21644. Rhea18977 specifies generic
    quinone, not independent ubiquinone-6 specificity. The apparent cytosol suffix
    in a native mitochondrial location identifier does not override its explicit GO:0005739
    type.
  accessed_at: '2026-12-11T12:01:50Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY; UniProtKB:P32190/P32191;
    Rhea21644/18977; ChEBI255; PMID:191434,8256521,8358828,11502169,22984289
  locator: Exact recovered original GO-CAM member and archive hash; current protein
    objects;191434 original scans;8256521 original PDF/rendered figures;22984289 original
    JATS;8358828/11502169 abstracts.
  summary: Current reviewed Gut1 P32190 is709 residues, entry199/sequence1; Gut2 P32191
    is649 residues, entry199/sequence2. Exact SGD S000001024/S000001417 joins were
    checked and mapping locators refreshed. Historical Gut2 cloning predicted615 residues;
    its proposed33-61 flavin-binding domain is not remapped to current69-97 prediction.
    Current Gut1 annotations do not justify exclusive cytosolic localization.
  accessed_at: '2026-12-11T12:01:50Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY; UniProtKB:P32190/P32191;
    Rhea21644/18977; ChEBI255; PMID:191434,8256521,8358828,11502169,22984289
  locator: Exact recovered original GO-CAM member and archive hash; current protein
    objects;191434 original scans;8256521 original PDF/rendered figures;22984289 original
    JATS;8358828/11502169 abstracts.
  summary: 'All eight original PMID191434 pages1335-1342, Methods, Tables1-7 and Figures1-3
    were visually read: A364A/S5/S22 crude extracts, coupled versus radiolabeled kinase
    assays, MTT/PMS artificial-acceptor dehydrogenase assay and genetic cosegregation.
    Complete PMID8256521 PDF text plus original Table1/Figures1-5 support B31 complementation
    and M1-2B disruption in specified diagnostic medium. PMID22984289 full JATS main
    text/Methods/TableI/captions discuss Gut2 as known IMS protein; it is not a newly
    validated TableI candidate.8358828 and11502169 primary abstracts were also read.'
  accessed_at: '2026-12-11T12:01:50Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY; UniProtKB:P32190/P32191;
    Rhea21644/18977; ChEBI255; PMID:191434,8256521,8358828,11502169,22984289
  locator: Exact recovered original GO-CAM member and archive hash; current protein
    objects;191434 original scans;8256521 original PDF/rendered figures;22984289 original
    JATS;8358828/11502169 abstracts.
  summary: The1977 assay does not directly test ubiquinone-6 turnover or purified
    FAD occupancy. Gut1 and2001 mitochondrial primary full Methods remain unavailable.
    Exact2012 Gut2 supplementary peptide rows were not recovered; challenge HTML was
    rejected. Inner-membrane/IMS assignments remain database-attributed and FAD annotation/prediction
    is not a new direct measurement. No fixed Gut2 oligomer, full-length isolated
    sufficiency, measured transport or channeling is asserted.
  accessed_at: '2026-12-11T12:01:50Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/aerobic-glycerol-degradation.yaml; pages/records/gomodel_YeastPathways_AERO-GLYCEROL-CAT-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T12:01:50Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 21 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glycerol-aerobic-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T12:01:50Z'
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
  summary: Current reviewed Gut1 P32190 is709 residues, entry199/sequence1; Gut2 P32191
    is649 residues, entry199/sequence2. Exact SGD S000001024/S000001417 joins were
    checked and mapping locators refreshed. Historical Gut2 cloning predicted615 residues;
    its proposed33-61 flavin-binding domain is not remapped to current69-97 prediction.
    Current Gut1 annotations do not justify exclusive cytosolic localization.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
- assessment_id: material
  area: graph
  topic: Material chemistry and pathway direction
  outcome: supported
  summary: All31 individuals and16 facts of the exact original GO-CAM archive member
    were read. Both native equations independently balance atoms and charge against
    ChEBI255; glycerol kinase also agrees with Rhea21644. Rhea18977 specifies generic
    quinone, not independent ubiquinone-6 specificity. The apparent cytosol suffix
    in a native mitochondrial location identifier does not override its explicit GO:0005739
    type.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: 'All eight original PMID191434 pages1335-1342, Methods, Tables1-7 and Figures1-3
    were visually read: A364A/S5/S22 crude extracts, coupled versus radiolabeled kinase
    assays, MTT/PMS artificial-acceptor dehydrogenase assay and genetic cosegregation.
    Complete PMID8256521 PDF text plus original Table1/Figures1-5 support B31 complementation
    and M1-2B disruption in specified diagnostic medium. PMID22984289 full JATS main
    text/Methods/TableI/captions discuss Gut2 as known IMS protein; it is not a newly
    validated TableI candidate.8358828 and11502169 primary abstracts were also read.'
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Whole baseline and final draft were read. All19 baseline facts have dispositions;
    nine chemical roles gain unit coefficients and two source-pathway memberships
    are added. Sixteen participants and two reaction IDs are preserved. Ten primary
    quotation instances were checked. Two exact SGD/UniProt mapping locators were
    refreshed without changing mapped identities.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288C source model/current reference proteins, A364A-derived1977 mutants,
      B31/M1-2B1993 experiments and YPH499-derived2012 proteomics are separate scopes.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All31 individuals and16 facts of the exact original GO-CAM archive member
      were read. Both native equations independently balance atoms and charge against
      ChEBI255; glycerol kinase also agrees with Rhea21644. Rhea18977 specifies generic
      quinone, not independent ubiquinone-6 specificity. The apparent cytosol suffix
      in a native mitochondrial location identifier does not override its explicit
      GO:0005739 type.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Whole baseline and final draft were read. All19 baseline facts have dispositions;
      nine chemical roles gain unit coefficients and two source-pathway memberships
      are added. Sixteen participants and two reaction IDs are preserved. Ten primary
      quotation instances were checked. Two exact SGD/UniProt mapping locators were
      refreshed without changing mapped identities.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Primary experiments, formal chemistry, source-model assertions and reviewed
      annotations retain distinct evidence strength.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved primary and preparation scope
  outcome: unknown
  summary: The1977 assay does not directly test ubiquinone-6 turnover or purified
    FAD occupancy. Gut1 and2001 mitochondrial primary full Methods remain unavailable.
    Exact2012 Gut2 supplementary peptide rows were not recovered; challenge HTML was
    rejected. Inner-membrane/IMS assignments remain database-attributed and FAD annotation/prediction
    is not a new direct measurement. No fixed Gut2 oligomer, full-length isolated
    sufficiency, measured transport or channeling is asserted.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_AERO-GLYCEROL-CAT-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The1977 assay does not directly test ubiquinone-6 turnover or purified FAD occupancy.
  Gut1 and2001 mitochondrial primary full Methods remain unavailable. Exact2012 Gut2
  supplementary peptide rows were not recovered; challenge HTML was rejected. Inner-membrane/IMS
  assignments remain database-attributed and FAD annotation/prediction is not a new
  direct measurement. No fixed Gut2 oligomer, full-length isolated sufficiency, measured
  transport or channeling is asserted.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Forty-seven edges
  include twenty-two balanced material roles across five reactions. Four exact Rhea
  master authorities were added while all prior terms were preserved. Two yeast source-element
  mapping locators were refreshed. Primary constructs, indirect cofactor evidence
  and inaccessible localization supplements remain explicitly scoped.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
