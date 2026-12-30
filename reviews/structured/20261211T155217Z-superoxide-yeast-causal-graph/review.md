# Scientific self-review of superoxide radicals degradation

- Review: 20261211T155217Z-superoxide-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T14:54:27Z
- Finished UTC: 2026-12-11T15:52:17Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Thirty-six yeast superoxide-detoxification edges now include balanced SOD/catalase stoichiometry, one cytosolic peroxide handoff and condition-specific Cta1 targeting. Protein, strain, construct, occupancy and assay limitations remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 239e694c01207d4d69a62aeb278c3ebda333de06.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_DETOX1-PWY | data/pathways/superoxide-radicals-degradation.yaml | maintained | superoxide radicals degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_DETOX1-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_DETOX1-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_DETOX1-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_DETOX1-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_DETOX1-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_DETOX1-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2886.44s (0:48:06) =========== |
| just lint | passed | True | gomodel:YeastPathways_DETOX1-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_DETOX1-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_DETOX1-PWY | 7 exact source-element locator comments refreshed; all mapping identities and every other export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch38/kgx | passed | True | gomodel:YeastPathways_DETOX1-PWY | All 36 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_DETOX1-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Exact identity and experimental scope

identity: supported. Targets: gomodel:YeastPathways_DETOX1-PWY.

Four current reviewed S288C protein entries retain exact SGD bridges and verified current JSON mapping pointers. The original GO-CAM archive member was recovered. The Cta1 1A4E deposition contains the exact current sequence residues15–502, four heme copies and four azides in a tetramer; it is neither a full515-residue purified construct nor the V111A mutant.

### Material chemistry and source correspondence

graph: supported. Targets: gomodel:YeastPathways_DETOX1-PWY.

Four molecular equations balance against exact directional Rhea and independent ChEBI chemistry. Both SOD activities consume two superoxides and two protons; both catalases consume two peroxides. The only new peroxide handoff joins cytosolic Sod1 and Ctt1. A separate conditional Cta1 protein-matrix location is supported by tagged targeting experiments, without restoring the previously removed wrong cytosolic Sod2/Cta1 activity locations.

### Edge-specific experimental support

evidence: supported. Targets: gomodel:YeastPathways_DETOX1-PWY.

Yeast Sod1 controls in the CCS study are separated from human and fly proteins expressed in yeast. Purified overexpressed yeast Sod2 had its leader removed and0.6Mn per monomer; only k2 was directly determined by pulse radiolysis, with other constants fitted. Ctt1 protection and induction depend on medium and peroxide challenge. Cta1 mutant activity, tagged localization and exact wild-type crystal construct are separate experiments.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_DETOX1-PWY.

All26 original GO-CAM facts have explicit dispositions:24 retained with source scope and two historical wrong cytosolic activity assignments remain removed. The34-edge maintained baseline becomes36 edges through one chemical handoff and one conditional protein location. All19 participants and four activities retain identity. Four source mapping locators are updated to exact current SGD pointers; old bulk locators and the unrecovered historical bulk hash remain in the ledger.

### Unresolved biochemical and source scope

evidence: unknown. Targets: gomodel:YeastPathways_DETOX1-PWY.

Protein cofactor annotations do not establish universal occupancy or a fixed copper redox state. Sod2 host/tag details are unresolved without the supplement. Ctt1 extract-assay temperature is unspecified and is not inferred from the30C cell challenge. Cta1 targeting and several older studies remain abstract-only. Original figure pixels, the image-only CCS sequence table and Sod2 supplements were unavailable. No independent crystal refinement was performed.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_DETOX1-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_DETOX1-PWY original archive; UniProtKB:P00445/P00447/P06115/P15202; Rhea142/ChEBI255; PMID:20726524 indexed primary text,24563848 and18948262 original JATS; abstract-only PMID:11500508,9931255,10026301,8652572,1986244,14998369; PDB1A4E original mmCIF; Exact registered source bytes and hash-bound complete baseline, annotation, primary and draft reading receipts; six Rhea families and eight independent molecular balances; original-to-curated GO-CAM fact ledger and exact current SGD mapping pointers. | supports | Four molecular equations balance against exact directional Rhea and independent ChEBI chemistry. Both SOD activities consume two superoxides and two protons; both catalases consume two peroxides. The only new peroxide handoff joins cytosolic Sod1 and Ctt1. A separate conditional Cta1 protein-matrix location is supported by tagged targeting experiments, without restoring the previously removed wrong cytosolic Sod2/Cta1 activity locations. |
| identity | gomodel:YeastPathways_DETOX1-PWY original archive; UniProtKB:P00445/P00447/P06115/P15202; Rhea142/ChEBI255; PMID:20726524 indexed primary text,24563848 and18948262 original JATS; abstract-only PMID:11500508,9931255,10026301,8652572,1986244,14998369; PDB1A4E original mmCIF; Exact registered source bytes and hash-bound complete baseline, annotation, primary and draft reading receipts; six Rhea families and eight independent molecular balances; original-to-curated GO-CAM fact ledger and exact current SGD mapping pointers. | supports | Four current reviewed S288C protein entries retain exact SGD bridges and verified current JSON mapping pointers. The original GO-CAM archive member was recovered. The Cta1 1A4E deposition contains the exact current sequence residues15–502, four heme copies and four azides in a tetramer; it is neither a full515-residue purified construct nor the V111A mutant. |
| primary | gomodel:YeastPathways_DETOX1-PWY original archive; UniProtKB:P00445/P00447/P06115/P15202; Rhea142/ChEBI255; PMID:20726524 indexed primary text,24563848 and18948262 original JATS; abstract-only PMID:11500508,9931255,10026301,8652572,1986244,14998369; PDB1A4E original mmCIF; Exact registered source bytes and hash-bound complete baseline, annotation, primary and draft reading receipts; six Rhea families and eight independent molecular balances; original-to-curated GO-CAM fact ledger and exact current SGD mapping pointers. | supports | Yeast Sod1 controls in the CCS study are separated from human and fly proteins expressed in yeast. Purified overexpressed yeast Sod2 had its leader removed and0.6Mn per monomer; only k2 was directly determined by pulse radiolysis, with other constants fitted. Ctt1 protection and induction depend on medium and peroxide challenge. Cta1 mutant activity, tagged localization and exact wild-type crystal construct are separate experiments. |
| boundaries | gomodel:YeastPathways_DETOX1-PWY original archive; UniProtKB:P00445/P00447/P06115/P15202; Rhea142/ChEBI255; PMID:20726524 indexed primary text,24563848 and18948262 original JATS; abstract-only PMID:11500508,9931255,10026301,8652572,1986244,14998369; PDB1A4E original mmCIF; Exact registered source bytes and hash-bound complete baseline, annotation, primary and draft reading receipts; six Rhea families and eight independent molecular balances; original-to-curated GO-CAM fact ledger and exact current SGD mapping pointers. | supports | Protein cofactor annotations do not establish universal occupancy or a fixed copper redox state. Sod2 host/tag details are unresolved without the supplement. Ctt1 extract-assay temperature is unspecified and is not inferred from the30C cell challenge. Cta1 targeting and several older studies remain abstract-only. Original figure pixels, the image-only CCS sequence table and Sod2 supplements were unavailable. No independent crystal refinement was performed. |
| projection | data/pathways/superoxide-radicals-degradation.yaml; pages/records/gomodel_YeastPathways_DETOX1-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 36 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/superoxide-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Mitochondrial Cta1 targeting, peroxisomal import and several metal/structure sources are primary-abstract only; exact tagged construct junctions remain unresolved.
- The MnSOD scientific body is an attributed indexed transcription; its supplement and original figure pixels were unavailable.
- The two original JATS papers were read completely, but original figure pixels and the SOD1 image-only comparative sequence table were unavailable. No claims depend on uninspected image details.
- Ctt1 heme occupancy, universal metal stoichiometry, whole-pathway flux and direct enzyme channeling are not established.
- The old location bulk was not recovered in the checked catalog/recovery indexes. Current exact entries replace its active reference hashes while history preserves the originals.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Seventy-three edges include two new chemical handoffs and one conditional Cta1 location. One unsupported formaldehyde catalyst is removed and two broad NAD(P) endpoints are narrowed to the directly assayed NAD branch. Eight molecular equations balance; all58 original GO-CAM facts have dispositions. Five exact Rhea masters and seven current source-element mapping locators are verified.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T155217Z-superoxide-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of superoxide radicals degradation
started_at: '2026-12-11T14:54:27Z'
finished_at: '2026-12-11T15:52:17Z'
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
summary: Thirty-six yeast superoxide-detoxification edges now include balanced SOD/catalase
  stoichiometry, one cytosolic peroxide handoff and condition-specific Cta1 targeting.
  Protein, strain, construct, occupancy and assay limitations remain explicit.
source:
  git_revision: 239e694c01207d4d69a62aeb278c3ebda333de06
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 88036715a12291b357d603b338ff84b71be4aa7a85f20b12116aeb27c605d157
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: dd3b900424421d56f34b8b2b32d2b0221ad3fc127faf6fdbef84774d6de80628
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4d0bd1cd6c31e02d1936472f1f82befcd93d09f8166463b7bda8161dfbf6f150
    role: context
  - path: data/pathways/superoxide-radicals-degradation.yaml
    sha256: 32706c659136fa56dbf3c1ea6112bcecea5af954c8c62074f2724bb3998ca9fc
    role: target
  - path: research/causal_graphs/2026-12-10/superoxide-yeast-sources.json
    sha256: 5f91e6649db525cbec7965364103976ae9f3f7c4a38c75c9b1f3c1069fb8e1f3
    role: context
  - path: research/causal_graphs/2026-12-10/thirty-eighth-batch-authority-additions.json
    sha256: 792b8f0bf74aa7c08345547d4f648cbcd50b74521d449991de7861422557bb12
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_DETOX1-PWY
  path: data/pathways/superoxide-radicals-degradation.yaml
  label: superoxide radicals degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/superoxide-radicals-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2886.44s (0:48:06) ===========
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: 7 exact source-element locator comments refreshed; all mapping identities
    and every other export byte preserved.
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch38/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch38/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 36 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_DETOX1-PWY original archive; UniProtKB:P00445/P00447/P06115/P15202;
    Rhea142/ChEBI255; PMID:20726524 indexed primary text,24563848 and18948262 original
    JATS; abstract-only PMID:11500508,9931255,10026301,8652572,1986244,14998369; PDB1A4E
    original mmCIF
  locator: Exact registered source bytes and hash-bound complete baseline, annotation,
    primary and draft reading receipts; six Rhea families and eight independent molecular
    balances; original-to-curated GO-CAM fact ledger and exact current SGD mapping
    pointers.
  summary: Four molecular equations balance against exact directional Rhea and independent
    ChEBI chemistry. Both SOD activities consume two superoxides and two protons;
    both catalases consume two peroxides. The only new peroxide handoff joins cytosolic
    Sod1 and Ctt1. A separate conditional Cta1 protein-matrix location is supported
    by tagged targeting experiments, without restoring the previously removed wrong
    cytosolic Sod2/Cta1 activity locations.
  accessed_at: '2026-12-11T15:52:17Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_DETOX1-PWY original archive; UniProtKB:P00445/P00447/P06115/P15202;
    Rhea142/ChEBI255; PMID:20726524 indexed primary text,24563848 and18948262 original
    JATS; abstract-only PMID:11500508,9931255,10026301,8652572,1986244,14998369; PDB1A4E
    original mmCIF
  locator: Exact registered source bytes and hash-bound complete baseline, annotation,
    primary and draft reading receipts; six Rhea families and eight independent molecular
    balances; original-to-curated GO-CAM fact ledger and exact current SGD mapping
    pointers.
  summary: Four current reviewed S288C protein entries retain exact SGD bridges and
    verified current JSON mapping pointers. The original GO-CAM archive member was
    recovered. The Cta1 1A4E deposition contains the exact current sequence residues15–502,
    four heme copies and four azides in a tetramer; it is neither a full515-residue
    purified construct nor the V111A mutant.
  accessed_at: '2026-12-11T15:52:17Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_DETOX1-PWY original archive; UniProtKB:P00445/P00447/P06115/P15202;
    Rhea142/ChEBI255; PMID:20726524 indexed primary text,24563848 and18948262 original
    JATS; abstract-only PMID:11500508,9931255,10026301,8652572,1986244,14998369; PDB1A4E
    original mmCIF
  locator: Exact registered source bytes and hash-bound complete baseline, annotation,
    primary and draft reading receipts; six Rhea families and eight independent molecular
    balances; original-to-curated GO-CAM fact ledger and exact current SGD mapping
    pointers.
  summary: Yeast Sod1 controls in the CCS study are separated from human and fly proteins
    expressed in yeast. Purified overexpressed yeast Sod2 had its leader removed and0.6Mn
    per monomer; only k2 was directly determined by pulse radiolysis, with other constants
    fitted. Ctt1 protection and induction depend on medium and peroxide challenge.
    Cta1 mutant activity, tagged localization and exact wild-type crystal construct
    are separate experiments.
  accessed_at: '2026-12-11T15:52:17Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_DETOX1-PWY original archive; UniProtKB:P00445/P00447/P06115/P15202;
    Rhea142/ChEBI255; PMID:20726524 indexed primary text,24563848 and18948262 original
    JATS; abstract-only PMID:11500508,9931255,10026301,8652572,1986244,14998369; PDB1A4E
    original mmCIF
  locator: Exact registered source bytes and hash-bound complete baseline, annotation,
    primary and draft reading receipts; six Rhea families and eight independent molecular
    balances; original-to-curated GO-CAM fact ledger and exact current SGD mapping
    pointers.
  summary: Protein cofactor annotations do not establish universal occupancy or a
    fixed copper redox state. Sod2 host/tag details are unresolved without the supplement.
    Ctt1 extract-assay temperature is unspecified and is not inferred from the30C
    cell challenge. Cta1 targeting and several older studies remain abstract-only.
    Original figure pixels, the image-only CCS sequence table and Sod2 supplements
    were unavailable. No independent crystal refinement was performed.
  accessed_at: '2026-12-11T15:52:17Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/superoxide-radicals-degradation.yaml; pages/records/gomodel_YeastPathways_DETOX1-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T15:52:17Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 36 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/superoxide-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T15:52:17Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Exact identity and experimental scope
  outcome: supported
  summary: Four current reviewed S288C protein entries retain exact SGD bridges and
    verified current JSON mapping pointers. The original GO-CAM archive member was
    recovered. The Cta1 1A4E deposition contains the exact current sequence residues15–502,
    four heme copies and four azides in a tetramer; it is neither a full515-residue
    purified construct nor the V111A mutant.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
- assessment_id: material
  area: graph
  topic: Material chemistry and source correspondence
  outcome: supported
  summary: Four molecular equations balance against exact directional Rhea and independent
    ChEBI chemistry. Both SOD activities consume two superoxides and two protons;
    both catalases consume two peroxides. The only new peroxide handoff joins cytosolic
    Sod1 and Ctt1. A separate conditional Cta1 protein-matrix location is supported
    by tagged targeting experiments, without restoring the previously removed wrong
    cytosolic Sod2/Cta1 activity locations.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
- assessment_id: causality
  area: evidence
  topic: Edge-specific experimental support
  outcome: supported
  summary: Yeast Sod1 controls in the CCS study are separated from human and fly proteins
    expressed in yeast. Purified overexpressed yeast Sod2 had its leader removed and0.6Mn
    per monomer; only k2 was directly determined by pulse radiolysis, with other constants
    fitted. Ctt1 protection and induction depend on medium and peroxide challenge.
    Cta1 mutant activity, tagged localization and exact wild-type crystal construct
    are separate experiments.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All26 original GO-CAM facts have explicit dispositions:24 retained with
    source scope and two historical wrong cytosolic activity assignments remain removed.
    The34-edge maintained baseline becomes36 edges through one chemical handoff and
    one conditional protein location. All19 participants and four activities retain
    identity. Four source mapping locators are updated to exact current SGD pointers;
    old bulk locators and the unrecovered historical bulk hash remain in the ledger.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S. cerevisiae S288C reference entries are distinct from EG103-derived Sod1
      strains, YPH250/BY4741 catalase experiments, tagged cta1-null constructs and
      the incompletely identified Sod2 overexpression host. Human and fly enzymes
      expressed in yeast are not native yeast enzymes.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four molecular equations balance against exact directional Rhea and independent
      ChEBI chemistry. Both SOD activities consume two superoxides and two protons;
      both catalases consume two peroxides. The only new peroxide handoff joins cytosolic
      Sod1 and Ctt1. A separate conditional Cta1 protein-matrix location is supported
      by tagged targeting experiments, without restoring the previously removed wrong
      cytosolic Sod2/Cta1 activity locations.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All26 original GO-CAM facts have explicit dispositions:24 retained with
      source scope and two historical wrong cytosolic activity assignments remain
      removed. The34-edge maintained baseline becomes36 edges through one chemical
      handoff and one conditional protein location. All19 participants and four activities
      retain identity. Four source mapping locators are updated to exact current SGD
      pointers; old bulk locators and the unrecovered historical bulk hash remain
      in the ledger.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original model statements, exact biochemical equations, primary assays,
      structures, tagged targeting, similarity annotations and abstract-only evidence
      retain distinct scope.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved biochemical and source scope
  outcome: unknown
  summary: Protein cofactor annotations do not establish universal occupancy or a
    fixed copper redox state. Sod2 host/tag details are unresolved without the supplement.
    Ctt1 extract-assay temperature is unspecified and is not inferred from the30C
    cell challenge. Cta1 targeting and several older studies remain abstract-only.
    Original figure pixels, the image-only CCS sequence table and Sod2 supplements
    were unavailable. No independent crystal refinement was performed.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_DETOX1-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Mitochondrial Cta1 targeting, peroxisomal import and several metal/structure sources
  are primary-abstract only; exact tagged construct junctions remain unresolved.
- The MnSOD scientific body is an attributed indexed transcription; its supplement
  and original figure pixels were unavailable.
- The two original JATS papers were read completely, but original figure pixels and
  the SOD1 image-only comparative sequence table were unavailable. No claims depend
  on uninspected image details.
- Ctt1 heme occupancy, universal metal stoichiometry, whole-pathway flux and direct
  enzyme channeling are not established.
- The old location bulk was not recovered in the checked catalog/recovery indexes.
  Current exact entries replace its active reference hashes while history preserves
  the originals.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Seventy-three edges
  include two new chemical handoffs and one conditional Cta1 location. One unsupported
  formaldehyde catalyst is removed and two broad NAD(P) endpoints are narrowed to
  the directly assayed NAD branch. Eight molecular equations balance; all58 original
  GO-CAM facts have dispositions. Five exact Rhea masters and seven current source-element
  mapping locators are verified.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
