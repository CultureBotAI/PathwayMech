# Scientific self-review of formaldehyde oxidation II (glutathione-dependent)

- Review: 20261211T155217Z-formaldehyde-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T14:54:30Z
- Finished UTC: 2026-12-11T15:52:17Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Thirty-seven yeast formaldehyde-pathway edges now describe a balanced NAD-dependent branch and glutathione recycling. The unsupported spontaneous-step catalyst is removed, and protein preparation, cofactor and FDH strain limits are preserved.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 239e694c01207d4d69a62aeb278c3ebda333de06.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-1801-1 | data/pathways/formaldehyde-oxidation-ii-glutathione-dependent.yaml | maintained | formaldehyde oxidation II (glutathione-dependent) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-1801-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-1801-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-1801-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-1801-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-1801-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-1801-1 | ========== 8251 passed, 3 skipped, 12 warnings in 2886.44s (0:48:06) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-1801-1 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-1801-1 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-1801-1 | 7 exact source-element locator comments refreshed; all mapping identities and every other export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch38/kgx | passed | True | gomodel:YeastPathways_PWY-1801-1 | All 37 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-1801-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Exact identity and experimental scope

identity: supported. Targets: gomodel:YeastPathways_PWY-1801-1.

Three reviewed S288C entries retain exact SGD bridges with current source-element pointers. Native S288C YJL068C hydrolase identity is supported by purification and its MKVVKEF N terminus. The Sfa1 purified commercial yeast protein and X2180 cloned gene differ at the reported mature307 position; neither is silently equated to the complete current P32771 precursor.

### Material chemistry and source correspondence

graph: supported. Targets: gomodel:YeastPathways_PWY-1801-1.

Four molecular equations balance with seventeen material roles. The imported generic NAD(P) branch is narrowed to directly assayed NAD/NADH while the issued broad source activity identifier and label are retained with explicit instance scope. The unsupported information-biomacromolecule catalyst for spontaneous glutathione/formaldehyde addition is removed. One new glutathione-recycling handoff complements three existing chemical handoffs.

### Edge-specific experimental support

evidence: supported. Targets: gomodel:YeastPathways_PWY-1801-1.

The original Sfa1 paper directly assays NAD at25C/pH8; it does not report NADP assays. The current UniProt NADP citation is therefore separated from the directly inspected primary result without claiming NADP inactivity. Native S-formylglutathione hydrolase was assayed at30C/pH7, distinct from its esterase temperature optimum. FDH experiments distinguish two functional genes in CEN.PK from truncated FDH2 in BY4741/W303 backgrounds.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY-1801-1.

All32 original GO-CAM facts have explicit dispositions:29 retained, two broad cofactor roles narrowed to NAD/NADH and one unsupported placeholder catalyst removed. Removing that edge and adding glutathione recycling leaves37 edges. Three unused broad/placeholder participants are removed, leaving18 participants and four activities. Original source facts and all three old mapping locators remain in the ledger; current pointers are verified.

### Unresolved biochemical and source scope

evidence: unknown. Targets: gomodel:YeastPathways_PWY-1801-1.

The Sfa1 NAD-versus-current-NADP annotation discrepancy remains explicit. Zn support is similarity-based and mitochondrial proteomics does not establish a complete mitochondrial pathway. The hydrolase source is attributed indexed publisher text rather than original publisher bytes. Some engineering evidence is abstract-only. Commercial yeast and strain-specific genetic results do not establish universal S288C flux or universal FDH2 function.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-1801-1.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY-1801-1 original archive; UniProtKB:Q08911/P32771/P40363; Rhea142/ChEBI255; PMID:7649298 and11921099 original Wiley PDFs; PMID:10427036 attributed indexed publisher text; PMID:12144528 abstract only; Exact registered source bytes and hash-bound complete baseline, annotation, primary and draft reading receipts; six Rhea families and eight independent molecular balances; original-to-curated GO-CAM fact ledger and exact current SGD mapping pointers. | supports | Four molecular equations balance with seventeen material roles. The imported generic NAD(P) branch is narrowed to directly assayed NAD/NADH while the issued broad source activity identifier and label are retained with explicit instance scope. The unsupported information-biomacromolecule catalyst for spontaneous glutathione/formaldehyde addition is removed. One new glutathione-recycling handoff complements three existing chemical handoffs. |
| identity | gomodel:YeastPathways_PWY-1801-1 original archive; UniProtKB:Q08911/P32771/P40363; Rhea142/ChEBI255; PMID:7649298 and11921099 original Wiley PDFs; PMID:10427036 attributed indexed publisher text; PMID:12144528 abstract only; Exact registered source bytes and hash-bound complete baseline, annotation, primary and draft reading receipts; six Rhea families and eight independent molecular balances; original-to-curated GO-CAM fact ledger and exact current SGD mapping pointers. | supports | Three reviewed S288C entries retain exact SGD bridges with current source-element pointers. Native S288C YJL068C hydrolase identity is supported by purification and its MKVVKEF N terminus. The Sfa1 purified commercial yeast protein and X2180 cloned gene differ at the reported mature307 position; neither is silently equated to the complete current P32771 precursor. |
| primary | gomodel:YeastPathways_PWY-1801-1 original archive; UniProtKB:Q08911/P32771/P40363; Rhea142/ChEBI255; PMID:7649298 and11921099 original Wiley PDFs; PMID:10427036 attributed indexed publisher text; PMID:12144528 abstract only; Exact registered source bytes and hash-bound complete baseline, annotation, primary and draft reading receipts; six Rhea families and eight independent molecular balances; original-to-curated GO-CAM fact ledger and exact current SGD mapping pointers. | supports | The original Sfa1 paper directly assays NAD at25C/pH8; it does not report NADP assays. The current UniProt NADP citation is therefore separated from the directly inspected primary result without claiming NADP inactivity. Native S-formylglutathione hydrolase was assayed at30C/pH7, distinct from its esterase temperature optimum. FDH experiments distinguish two functional genes in CEN.PK from truncated FDH2 in BY4741/W303 backgrounds. |
| boundaries | gomodel:YeastPathways_PWY-1801-1 original archive; UniProtKB:Q08911/P32771/P40363; Rhea142/ChEBI255; PMID:7649298 and11921099 original Wiley PDFs; PMID:10427036 attributed indexed publisher text; PMID:12144528 abstract only; Exact registered source bytes and hash-bound complete baseline, annotation, primary and draft reading receipts; six Rhea families and eight independent molecular balances; original-to-curated GO-CAM fact ledger and exact current SGD mapping pointers. | supports | The Sfa1 NAD-versus-current-NADP annotation discrepancy remains explicit. Zn support is similarity-based and mitochondrial proteomics does not establish a complete mitochondrial pathway. The hydrolase source is attributed indexed publisher text rather than original publisher bytes. Some engineering evidence is abstract-only. Commercial yeast and strain-specific genetic results do not establish universal S288C flux or universal FDH2 function. |
| projection | data/pathways/formaldehyde-oxidation-ii-glutathione-dependent.yaml; pages/records/gomodel_YeastPathways_PWY-1801-1.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 37 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/formaldehyde-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The primary paper cited by current UniProt for NADP activity reports NAD assays; NADP specificity is unverified, not disproved.
- Purified Sfa1 came from commercial bakers yeast, with a reported protein/DNA residue 307 discrepancy; its kinetics are not assigned to an exact S288C construct.
- Fdh1 results are strain-specific; CEN.PK FDH2 function does not generalize to BY4741/W303 or the native S288C model.
- The YJL068C body is an attributed indexed transcription, not original publisher bytes. Fdh1 engineering is abstract-only.
- Historical location bulk was not recovered from the checked ignored-inclusive catalog/recovery indexes; original hashes remain in history and current exact entries are newly pinned.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Seventy-three edges include two new chemical handoffs and one conditional Cta1 location. One unsupported formaldehyde catalyst is removed and two broad NAD(P) endpoints are narrowed to the directly assayed NAD branch. Eight molecular equations balance; all58 original GO-CAM facts have dispositions. Five exact Rhea masters and seven current source-element mapping locators are verified.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T155217Z-formaldehyde-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of formaldehyde oxidation II (glutathione-dependent)
started_at: '2026-12-11T14:54:30Z'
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
summary: Thirty-seven yeast formaldehyde-pathway edges now describe a balanced NAD-dependent
  branch and glutathione recycling. The unsupported spontaneous-step catalyst is removed,
  and protein preparation, cofactor and FDH strain limits are preserved.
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
  - path: data/pathways/formaldehyde-oxidation-ii-glutathione-dependent.yaml
    sha256: faf19a6e652fb5903367fd204cff564dc5cf22d754bfc42a788f1264be620296
    role: target
  - path: research/causal_graphs/2026-12-10/formaldehyde-yeast-sources.json
    sha256: 3d010fe7942befe1d4b20d383d227273a56e5ddf5e2ca1566ffba895d77d7571
    role: context
  - path: research/causal_graphs/2026-12-10/thirty-eighth-batch-authority-additions.json
    sha256: 792b8f0bf74aa7c08345547d4f648cbcd50b74521d449991de7861422557bb12
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-1801-1
  path: data/pathways/formaldehyde-oxidation-ii-glutathione-dependent.yaml
  label: formaldehyde oxidation II (glutathione-dependent)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/formaldehyde-oxidation-ii-glutathione-dependent.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-1801-1
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-1801-1
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-1801-1
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-1801-1
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-1801-1
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-1801-1
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2886.44s (0:48:06) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-1801-1
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-1801-1
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-1801-1
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: 7 exact source-element locator comments refreshed; all mapping identities
    and every other export byte preserved.
  target_ids:
  - gomodel:YeastPathways_PWY-1801-1
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch38/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch38/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 37 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-1801-1
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-1801-1
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY-1801-1 original archive; UniProtKB:Q08911/P32771/P40363;
    Rhea142/ChEBI255; PMID:7649298 and11921099 original Wiley PDFs; PMID:10427036
    attributed indexed publisher text; PMID:12144528 abstract only
  locator: Exact registered source bytes and hash-bound complete baseline, annotation,
    primary and draft reading receipts; six Rhea families and eight independent molecular
    balances; original-to-curated GO-CAM fact ledger and exact current SGD mapping
    pointers.
  summary: Four molecular equations balance with seventeen material roles. The imported
    generic NAD(P) branch is narrowed to directly assayed NAD/NADH while the issued
    broad source activity identifier and label are retained with explicit instance
    scope. The unsupported information-biomacromolecule catalyst for spontaneous glutathione/formaldehyde
    addition is removed. One new glutathione-recycling handoff complements three existing
    chemical handoffs.
  accessed_at: '2026-12-11T15:52:17Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY-1801-1 original archive; UniProtKB:Q08911/P32771/P40363;
    Rhea142/ChEBI255; PMID:7649298 and11921099 original Wiley PDFs; PMID:10427036
    attributed indexed publisher text; PMID:12144528 abstract only
  locator: Exact registered source bytes and hash-bound complete baseline, annotation,
    primary and draft reading receipts; six Rhea families and eight independent molecular
    balances; original-to-curated GO-CAM fact ledger and exact current SGD mapping
    pointers.
  summary: Three reviewed S288C entries retain exact SGD bridges with current source-element
    pointers. Native S288C YJL068C hydrolase identity is supported by purification
    and its MKVVKEF N terminus. The Sfa1 purified commercial yeast protein and X2180
    cloned gene differ at the reported mature307 position; neither is silently equated
    to the complete current P32771 precursor.
  accessed_at: '2026-12-11T15:52:17Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-1801-1 original archive; UniProtKB:Q08911/P32771/P40363;
    Rhea142/ChEBI255; PMID:7649298 and11921099 original Wiley PDFs; PMID:10427036
    attributed indexed publisher text; PMID:12144528 abstract only
  locator: Exact registered source bytes and hash-bound complete baseline, annotation,
    primary and draft reading receipts; six Rhea families and eight independent molecular
    balances; original-to-curated GO-CAM fact ledger and exact current SGD mapping
    pointers.
  summary: The original Sfa1 paper directly assays NAD at25C/pH8; it does not report
    NADP assays. The current UniProt NADP citation is therefore separated from the
    directly inspected primary result without claiming NADP inactivity. Native S-formylglutathione
    hydrolase was assayed at30C/pH7, distinct from its esterase temperature optimum.
    FDH experiments distinguish two functional genes in CEN.PK from truncated FDH2
    in BY4741/W303 backgrounds.
  accessed_at: '2026-12-11T15:52:17Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-1801-1 original archive; UniProtKB:Q08911/P32771/P40363;
    Rhea142/ChEBI255; PMID:7649298 and11921099 original Wiley PDFs; PMID:10427036
    attributed indexed publisher text; PMID:12144528 abstract only
  locator: Exact registered source bytes and hash-bound complete baseline, annotation,
    primary and draft reading receipts; six Rhea families and eight independent molecular
    balances; original-to-curated GO-CAM fact ledger and exact current SGD mapping
    pointers.
  summary: The Sfa1 NAD-versus-current-NADP annotation discrepancy remains explicit.
    Zn support is similarity-based and mitochondrial proteomics does not establish
    a complete mitochondrial pathway. The hydrolase source is attributed indexed publisher
    text rather than original publisher bytes. Some engineering evidence is abstract-only.
    Commercial yeast and strain-specific genetic results do not establish universal
    S288C flux or universal FDH2 function.
  accessed_at: '2026-12-11T15:52:17Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/formaldehyde-oxidation-ii-glutathione-dependent.yaml; pages/records/gomodel_YeastPathways_PWY-1801-1.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T15:52:17Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 37 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/formaldehyde-yeast-sources.json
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
  summary: Three reviewed S288C entries retain exact SGD bridges with current source-element
    pointers. Native S288C YJL068C hydrolase identity is supported by purification
    and its MKVVKEF N terminus. The Sfa1 purified commercial yeast protein and X2180
    cloned gene differ at the reported mature307 position; neither is silently equated
    to the complete current P32771 precursor.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-1801-1
- assessment_id: material
  area: graph
  topic: Material chemistry and source correspondence
  outcome: supported
  summary: Four molecular equations balance with seventeen material roles. The imported
    generic NAD(P) branch is narrowed to directly assayed NAD/NADH while the issued
    broad source activity identifier and label are retained with explicit instance
    scope. The unsupported information-biomacromolecule catalyst for spontaneous glutathione/formaldehyde
    addition is removed. One new glutathione-recycling handoff complements three existing
    chemical handoffs.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-1801-1
- assessment_id: causality
  area: evidence
  topic: Edge-specific experimental support
  outcome: supported
  summary: The original Sfa1 paper directly assays NAD at25C/pH8; it does not report
    NADP assays. The current UniProt NADP citation is therefore separated from the
    directly inspected primary result without claiming NADP inactivity. Native S-formylglutathione
    hydrolase was assayed at30C/pH7, distinct from its esterase temperature optimum.
    FDH experiments distinguish two functional genes in CEN.PK from truncated FDH2
    in BY4741/W303 backgrounds.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY-1801-1
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All32 original GO-CAM facts have explicit dispositions:29 retained, two
    broad cofactor roles narrowed to NAD/NADH and one unsupported placeholder catalyst
    removed. Removing that edge and adding glutathione recycling leaves37 edges. Three
    unused broad/placeholder participants are removed, leaving18 participants and
    four activities. Original source facts and all three old mapping locators remain
    in the ledger; current pointers are verified.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S. cerevisiae S288C reference scope is separated from commercial bakers-yeast
      protein, X2180 cloning, native S288C hydrolase purification and CEN.PK/BY4741/W303
      FDH genetics. Assay conditions and construct sequences remain source-specific.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four molecular equations balance with seventeen material roles. The imported
      generic NAD(P) branch is narrowed to directly assayed NAD/NADH while the issued
      broad source activity identifier and label are retained with explicit instance
      scope. The unsupported information-biomacromolecule catalyst for spontaneous
      glutathione/formaldehyde addition is removed. One new glutathione-recycling
      handoff complements three existing chemical handoffs.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All32 original GO-CAM facts have explicit dispositions:29 retained, two
      broad cofactor roles narrowed to NAD/NADH and one unsupported placeholder catalyst
      removed. Removing that edge and adding glutathione recycling leaves37 edges.
      Three unused broad/placeholder participants are removed, leaving18 participants
      and four activities. Original source facts and all three old mapping locators
      remain in the ledger; current pointers are verified.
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
  - gomodel:YeastPathways_PWY-1801-1
- assessment_id: limits
  area: evidence
  topic: Unresolved biochemical and source scope
  outcome: unknown
  summary: The Sfa1 NAD-versus-current-NADP annotation discrepancy remains explicit.
    Zn support is similarity-based and mitochondrial proteomics does not establish
    a complete mitochondrial pathway. The hydrolase source is attributed indexed publisher
    text rather than original publisher bytes. Some engineering evidence is abstract-only.
    Commercial yeast and strain-specific genetic results do not establish universal
    S288C flux or universal FDH2 function.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-1801-1
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-1801-1
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The primary paper cited by current UniProt for NADP activity reports NAD assays;
  NADP specificity is unverified, not disproved.
- Purified Sfa1 came from commercial bakers yeast, with a reported protein/DNA residue
  307 discrepancy; its kinetics are not assigned to an exact S288C construct.
- Fdh1 results are strain-specific; CEN.PK FDH2 function does not generalize to BY4741/W303
  or the native S288C model.
- The YJL068C body is an attributed indexed transcription, not original publisher
  bytes. Fdh1 engineering is abstract-only.
- Historical location bulk was not recovered from the checked ignored-inclusive catalog/recovery
  indexes; original hashes remain in history and current exact entries are newly pinned.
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
