# Scientific self-review of Bacterial aerobic benzoate degradation I

- Review: 20261212T193542Z-benzoate-aerobic-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T18:56:07Z
- Finished UTC: 2026-12-12T19:35:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

62 evidence-scoped edges preserve exact chemistry, source identities and preparation-specific support; downstream catalyst and historical source limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d34fa5bb4a13a7fdf6b6729c135116ec3c7ae677.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-2503 | data/pathways/benzoate-degradation-i-aerobic.yaml | maintained | benzoate degradation I (aerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-2503 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-2503 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-2503 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-2503 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-2503 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-2503 | ========== 8251 passed, 3 skipped, 12 warnings in 2358.09s (0:39:18) =========== |
| just lint | passed | True | MetaCyc:PWY-2503 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-2503 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-2503 | All four original Box protein mappings preserved; four reciprocal Xyl mappings added. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch81/kgx | passed | True | MetaCyc:PWY-2503 | All 62 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-2503 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-2503.

Eight native gene/product assignments are reciprocal. Four pWW0 Xyl proteins additionally have reciprocal reviewed UniProt mappings; their protein evidence remains homology-level. The historical XylX 454-residue and modern 450-residue sequences retain their N-terminal discrepancy. The JMP222 source lineage is not equated with C1, strain 335 or ADP1, and an orthologous BenD accession is not made an exact mapping.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY-2503.

Two record reactions retain eleven material roles and exact ionic element/charge balance. The exact cis-dihydrodiol intermediate connects benzoate dioxygenation to NAD-dependent catechol formation. Formal oxidation and decarboxylation do not establish a separately observed beta-ketoacid intermediate or whether its decarboxylation is spontaneous.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY-2503.

Original 1971 extract experiments support cis-dihydrodiol conversion to catechol with NAD. The transformed 1972 primary text describes a strain-335 tetrameric dehydrogenase, which is not assigned to pWW0 XylL. Original 1991 XylL/BenD sequence work and bounded publisher methods for xylXYZ establish their specific cloning contexts. BenR, A1501 expression and RW1 helper-protein complementation evidence retain strain, construct and polar-insertion limitations.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-2503.

All 54 baseline edges and original reference objects retain reviewed dispositions. Eight encoding edges yield 62 edges, and four exact Xyl source mappings are added. Complete baseline, source scientific fields, all draft changes, primary reading scopes and nine-reaction chemistry across the pair were inspected. No native gene identity is inferred solely from shared pathway membership.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY-2503.

Some older publications remain abstract-only; the 1972 full text is a transformed web representation, and the xylXYZ publisher extraction was read only through the early Results. UniProt homology-level assembly or active-site inference is not promoted to direct pWW0 experimentation. Taxonomic lineage, the XylX initiation discrepancy and possible alternative electron-transfer partners remain explicit.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-2503.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | KEGG:psa:PST_1667; MetaCyc:1.3.1.25-RXN; MetaCyc:BENZOATE; MetaCyc:BENZOATE-12-DIOXYGENASE-RXN; MetaCyc:CCO-CYTOSOL; MetaCyc:CPD-290; MetaCyc:CPD-6; MetaCyc:CPLX-2541; MetaCyc:CPLX-7698; MetaCyc:CPLX-7699; MetaCyc:CPLX-7700; MetaCyc:CPLX-7701; MetaCyc:ENZRXN-12384; MetaCyc:ENZRXN-15650; MetaCyc:ENZRXN-15651; MetaCyc:ENZRXN-3124; MetaCyc:ENZRXN-3125; MetaCyc:FAD; MetaCyc:G-10983; MetaCyc:G-10984; MetaCyc:G-10985; MetaCyc:G-10986; MetaCyc:G-2081; MetaCyc:G-2082; MetaCyc:G-2083; MetaCyc:G-2084; MetaCyc:MONOMER-14397; MetaCyc:MONOMER-14398; MetaCyc:MONOMER-14399; MetaCyc:MONOMER-14400; MetaCyc:MONOMER-2961; MetaCyc:MONOMER-2962; MetaCyc:MONOMER-2963; MetaCyc:MONOMER-2964; MetaCyc:ORG-5948; MetaCyc:ORG-5960; MetaCyc:ORG-5973; MetaCyc:ORG-6075; MetaCyc:PWY-2503; MetaCyc:TAX-106590; MetaCyc:TAX-1224; MetaCyc:TAX-196627; MetaCyc:TAX-201174; MetaCyc:TAX-248026; MetaCyc:TAX-264198; MetaCyc:TAX-303; MetaCyc:TAX-354; MetaCyc:TAX-471; NCBIProtein:AAN68769.1; NCBIProtein:AAN68770.1; NCBIProtein:AAN68771.1; NCBIProtein:ABM79785.1; NCBIProtein:ABM79786.1; NCBIProtein:ABP79350.1; NCBIProtein:ABQ66426.1; NCBIProtein:ABQ66656.1; NCBIProtein:ABQ66734.1; NCBIProtein:ABQ67365.1; NCBIProtein:ABQ68203.1; NCBIProtein:ABQ68414.1; NCBIProtein:ABQ68992.1; NCBIProtein:ABQ68993.1; NCBIProtein:ABQ68994.1; NCBIProtein:ABQ71515.1; NCBIProtein:ABQ71540.1; NCBIProtein:ABQ71698.1; NCBITaxon:106590; NCBITaxon:160488; NCBITaxon:196627; NCBITaxon:303; NCBITaxon:354; NCBITaxon:379731; NCBITaxon:392499; NCBITaxon:471; PMID:11222587; PMID:11306574; PMID:12399500; PMID:16466637; PMID:18505728; PMID:20137101; PMID:214433; PMID:2183008; PMID:3025183; PMID:40405529; PMID:4326771; PMID:4341530; PMID:4399343; PMID:4418209; PMID:7130163; PMID:7372624; PMID:8245826; PMID:8335640; PMID:8357257; PMID:9555884; PMID:961528; RHEA:11561; RHEA:12634; UniProtKB:P23099; UniProtKB:P23100; UniProtKB:P23101; UniProtKB:P23102; PMID:1740120; PMID:1938949; Exact retained source hashes, original and transformed primary-text reading receipts, reciprocal gene/product links, Rhea-family chemistry and complete draft-change projections. | supports | Two record reactions retain eleven material roles and exact ionic element/charge balance. The exact cis-dihydrodiol intermediate connects benzoate dioxygenation to NAD-dependent catechol formation. Formal oxidation and decarboxylation do not establish a separately observed beta-ketoacid intermediate or whether its decarboxylation is spontaneous. |
| identity | KEGG:psa:PST_1667; MetaCyc:1.3.1.25-RXN; MetaCyc:BENZOATE; MetaCyc:BENZOATE-12-DIOXYGENASE-RXN; MetaCyc:CCO-CYTOSOL; MetaCyc:CPD-290; MetaCyc:CPD-6; MetaCyc:CPLX-2541; MetaCyc:CPLX-7698; MetaCyc:CPLX-7699; MetaCyc:CPLX-7700; MetaCyc:CPLX-7701; MetaCyc:ENZRXN-12384; MetaCyc:ENZRXN-15650; MetaCyc:ENZRXN-15651; MetaCyc:ENZRXN-3124; MetaCyc:ENZRXN-3125; MetaCyc:FAD; MetaCyc:G-10983; MetaCyc:G-10984; MetaCyc:G-10985; MetaCyc:G-10986; MetaCyc:G-2081; MetaCyc:G-2082; MetaCyc:G-2083; MetaCyc:G-2084; MetaCyc:MONOMER-14397; MetaCyc:MONOMER-14398; MetaCyc:MONOMER-14399; MetaCyc:MONOMER-14400; MetaCyc:MONOMER-2961; MetaCyc:MONOMER-2962; MetaCyc:MONOMER-2963; MetaCyc:MONOMER-2964; MetaCyc:ORG-5948; MetaCyc:ORG-5960; MetaCyc:ORG-5973; MetaCyc:ORG-6075; MetaCyc:PWY-2503; MetaCyc:TAX-106590; MetaCyc:TAX-1224; MetaCyc:TAX-196627; MetaCyc:TAX-201174; MetaCyc:TAX-248026; MetaCyc:TAX-264198; MetaCyc:TAX-303; MetaCyc:TAX-354; MetaCyc:TAX-471; NCBIProtein:AAN68769.1; NCBIProtein:AAN68770.1; NCBIProtein:AAN68771.1; NCBIProtein:ABM79785.1; NCBIProtein:ABM79786.1; NCBIProtein:ABP79350.1; NCBIProtein:ABQ66426.1; NCBIProtein:ABQ66656.1; NCBIProtein:ABQ66734.1; NCBIProtein:ABQ67365.1; NCBIProtein:ABQ68203.1; NCBIProtein:ABQ68414.1; NCBIProtein:ABQ68992.1; NCBIProtein:ABQ68993.1; NCBIProtein:ABQ68994.1; NCBIProtein:ABQ71515.1; NCBIProtein:ABQ71540.1; NCBIProtein:ABQ71698.1; NCBITaxon:106590; NCBITaxon:160488; NCBITaxon:196627; NCBITaxon:303; NCBITaxon:354; NCBITaxon:379731; NCBITaxon:392499; NCBITaxon:471; PMID:11222587; PMID:11306574; PMID:12399500; PMID:16466637; PMID:18505728; PMID:20137101; PMID:214433; PMID:2183008; PMID:3025183; PMID:40405529; PMID:4326771; PMID:4341530; PMID:4399343; PMID:4418209; PMID:7130163; PMID:7372624; PMID:8245826; PMID:8335640; PMID:8357257; PMID:9555884; PMID:961528; RHEA:11561; RHEA:12634; UniProtKB:P23099; UniProtKB:P23100; UniProtKB:P23101; UniProtKB:P23102; PMID:1740120; PMID:1938949; Exact retained source hashes, original and transformed primary-text reading receipts, reciprocal gene/product links, Rhea-family chemistry and complete draft-change projections. | supports | Eight native gene/product assignments are reciprocal. Four pWW0 Xyl proteins additionally have reciprocal reviewed UniProt mappings; their protein evidence remains homology-level. The historical XylX 454-residue and modern 450-residue sequences retain their N-terminal discrepancy. The JMP222 source lineage is not equated with C1, strain 335 or ADP1, and an orthologous BenD accession is not made an exact mapping. |
| primary | KEGG:psa:PST_1667; MetaCyc:1.3.1.25-RXN; MetaCyc:BENZOATE; MetaCyc:BENZOATE-12-DIOXYGENASE-RXN; MetaCyc:CCO-CYTOSOL; MetaCyc:CPD-290; MetaCyc:CPD-6; MetaCyc:CPLX-2541; MetaCyc:CPLX-7698; MetaCyc:CPLX-7699; MetaCyc:CPLX-7700; MetaCyc:CPLX-7701; MetaCyc:ENZRXN-12384; MetaCyc:ENZRXN-15650; MetaCyc:ENZRXN-15651; MetaCyc:ENZRXN-3124; MetaCyc:ENZRXN-3125; MetaCyc:FAD; MetaCyc:G-10983; MetaCyc:G-10984; MetaCyc:G-10985; MetaCyc:G-10986; MetaCyc:G-2081; MetaCyc:G-2082; MetaCyc:G-2083; MetaCyc:G-2084; MetaCyc:MONOMER-14397; MetaCyc:MONOMER-14398; MetaCyc:MONOMER-14399; MetaCyc:MONOMER-14400; MetaCyc:MONOMER-2961; MetaCyc:MONOMER-2962; MetaCyc:MONOMER-2963; MetaCyc:MONOMER-2964; MetaCyc:ORG-5948; MetaCyc:ORG-5960; MetaCyc:ORG-5973; MetaCyc:ORG-6075; MetaCyc:PWY-2503; MetaCyc:TAX-106590; MetaCyc:TAX-1224; MetaCyc:TAX-196627; MetaCyc:TAX-201174; MetaCyc:TAX-248026; MetaCyc:TAX-264198; MetaCyc:TAX-303; MetaCyc:TAX-354; MetaCyc:TAX-471; NCBIProtein:AAN68769.1; NCBIProtein:AAN68770.1; NCBIProtein:AAN68771.1; NCBIProtein:ABM79785.1; NCBIProtein:ABM79786.1; NCBIProtein:ABP79350.1; NCBIProtein:ABQ66426.1; NCBIProtein:ABQ66656.1; NCBIProtein:ABQ66734.1; NCBIProtein:ABQ67365.1; NCBIProtein:ABQ68203.1; NCBIProtein:ABQ68414.1; NCBIProtein:ABQ68992.1; NCBIProtein:ABQ68993.1; NCBIProtein:ABQ68994.1; NCBIProtein:ABQ71515.1; NCBIProtein:ABQ71540.1; NCBIProtein:ABQ71698.1; NCBITaxon:106590; NCBITaxon:160488; NCBITaxon:196627; NCBITaxon:303; NCBITaxon:354; NCBITaxon:379731; NCBITaxon:392499; NCBITaxon:471; PMID:11222587; PMID:11306574; PMID:12399500; PMID:16466637; PMID:18505728; PMID:20137101; PMID:214433; PMID:2183008; PMID:3025183; PMID:40405529; PMID:4326771; PMID:4341530; PMID:4399343; PMID:4418209; PMID:7130163; PMID:7372624; PMID:8245826; PMID:8335640; PMID:8357257; PMID:9555884; PMID:961528; RHEA:11561; RHEA:12634; UniProtKB:P23099; UniProtKB:P23100; UniProtKB:P23101; UniProtKB:P23102; PMID:1740120; PMID:1938949; Exact retained source hashes, original and transformed primary-text reading receipts, reciprocal gene/product links, Rhea-family chemistry and complete draft-change projections. | supports | Original 1971 extract experiments support cis-dihydrodiol conversion to catechol with NAD. The transformed 1972 primary text describes a strain-335 tetrameric dehydrogenase, which is not assigned to pWW0 XylL. Original 1991 XylL/BenD sequence work and bounded publisher methods for xylXYZ establish their specific cloning contexts. BenR, A1501 expression and RW1 helper-protein complementation evidence retain strain, construct and polar-insertion limitations. |
| boundaries | KEGG:psa:PST_1667; MetaCyc:1.3.1.25-RXN; MetaCyc:BENZOATE; MetaCyc:BENZOATE-12-DIOXYGENASE-RXN; MetaCyc:CCO-CYTOSOL; MetaCyc:CPD-290; MetaCyc:CPD-6; MetaCyc:CPLX-2541; MetaCyc:CPLX-7698; MetaCyc:CPLX-7699; MetaCyc:CPLX-7700; MetaCyc:CPLX-7701; MetaCyc:ENZRXN-12384; MetaCyc:ENZRXN-15650; MetaCyc:ENZRXN-15651; MetaCyc:ENZRXN-3124; MetaCyc:ENZRXN-3125; MetaCyc:FAD; MetaCyc:G-10983; MetaCyc:G-10984; MetaCyc:G-10985; MetaCyc:G-10986; MetaCyc:G-2081; MetaCyc:G-2082; MetaCyc:G-2083; MetaCyc:G-2084; MetaCyc:MONOMER-14397; MetaCyc:MONOMER-14398; MetaCyc:MONOMER-14399; MetaCyc:MONOMER-14400; MetaCyc:MONOMER-2961; MetaCyc:MONOMER-2962; MetaCyc:MONOMER-2963; MetaCyc:MONOMER-2964; MetaCyc:ORG-5948; MetaCyc:ORG-5960; MetaCyc:ORG-5973; MetaCyc:ORG-6075; MetaCyc:PWY-2503; MetaCyc:TAX-106590; MetaCyc:TAX-1224; MetaCyc:TAX-196627; MetaCyc:TAX-201174; MetaCyc:TAX-248026; MetaCyc:TAX-264198; MetaCyc:TAX-303; MetaCyc:TAX-354; MetaCyc:TAX-471; NCBIProtein:AAN68769.1; NCBIProtein:AAN68770.1; NCBIProtein:AAN68771.1; NCBIProtein:ABM79785.1; NCBIProtein:ABM79786.1; NCBIProtein:ABP79350.1; NCBIProtein:ABQ66426.1; NCBIProtein:ABQ66656.1; NCBIProtein:ABQ66734.1; NCBIProtein:ABQ67365.1; NCBIProtein:ABQ68203.1; NCBIProtein:ABQ68414.1; NCBIProtein:ABQ68992.1; NCBIProtein:ABQ68993.1; NCBIProtein:ABQ68994.1; NCBIProtein:ABQ71515.1; NCBIProtein:ABQ71540.1; NCBIProtein:ABQ71698.1; NCBITaxon:106590; NCBITaxon:160488; NCBITaxon:196627; NCBITaxon:303; NCBITaxon:354; NCBITaxon:379731; NCBITaxon:392499; NCBITaxon:471; PMID:11222587; PMID:11306574; PMID:12399500; PMID:16466637; PMID:18505728; PMID:20137101; PMID:214433; PMID:2183008; PMID:3025183; PMID:40405529; PMID:4326771; PMID:4341530; PMID:4399343; PMID:4418209; PMID:7130163; PMID:7372624; PMID:8245826; PMID:8335640; PMID:8357257; PMID:9555884; PMID:961528; RHEA:11561; RHEA:12634; UniProtKB:P23099; UniProtKB:P23100; UniProtKB:P23101; UniProtKB:P23102; PMID:1740120; PMID:1938949; Exact retained source hashes, original and transformed primary-text reading receipts, reciprocal gene/product links, Rhea-family chemistry and complete draft-change projections. | supports | Some older publications remain abstract-only; the 1972 full text is a transformed web representation, and the xylXYZ publisher extraction was read only through the early Results. UniProt homology-level assembly or active-site inference is not promoted to direct pWW0 experimentation. Taxonomic lineage, the XylX initiation discrepancy and possible alternative electron-transfer partners remain explicit. |
| projection | data/pathways/benzoate-degradation-i-aerobic.yaml; pages/records/MetaCyc_PWY-2503.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 62 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/benzoate-aerobic-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Some older publications remain abstract-only; the 1972 full text is a transformed web representation, and the xylXYZ publisher extraction was read only through the early Results. UniProt homology-level assembly or active-site inference is not promoted to direct pWW0 experimentation. Taxonomic lineage, the XylX initiation discrepancy and possible alternative electron-transfer partners remain explicit.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 129 edges include 43 explicit material roles and seven exact handoffs across nine balanced reactions. Eight encoding edges and four reciprocal Xyl mappings are added; four original Box mappings are preserved. Original BoxAB and BoxC preparations support bounded functional and assembly claims. Lower KB740 catalysts remain evidence-limited, and source taxa, constructs and protein evidence tiers stay explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T193542Z-benzoate-aerobic-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Bacterial aerobic benzoate degradation I
started_at: '2026-12-12T18:56:07Z'
finished_at: '2026-12-12T19:35:42Z'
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
summary: 62 evidence-scoped edges preserve exact chemistry, source identities and
  preparation-specific support; downstream catalyst and historical source limits remain
  explicit.
source:
  git_revision: d34fa5bb4a13a7fdf6b6729c135116ec3c7ae677
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: f5768d7285998a6d3a4c7028cfbbd6f73f30493f9263d43cae41da82b7085eee
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: bef28fc772b6bd5958722b1db7271d45949957a7e45d1a9667da70480e110ac9
    role: context
  - path: data/pathways/benzoate-degradation-i-aerobic.yaml
    sha256: 9629a4032292350c7315cba3a9e5e8b608777eb5328185180addf94a923cd921
    role: target
  - path: research/causal_graphs/2026-12-10/benzoate-aerobic-sources.json
    sha256: 18a3ffe3df9ba30188389fee2e14852ca979f3c11cb8111745e68f1e09460c6b
    role: context
  - path: research/causal_graphs/2026-12-10/eighty-first-batch-authority-additions.json
    sha256: 5bd1d3797ff3ab13c3aa7b6cb9754a0ad99490476ccd409457a5e63e4d68462d
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-2503
  path: data/pathways/benzoate-degradation-i-aerobic.yaml
  label: benzoate degradation I (aerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoate-degradation-i-aerobic.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-2503
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-2503
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-2503
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-2503
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-2503
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-2503
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2358.09s (0:39:18) ===========
  target_ids:
  - MetaCyc:PWY-2503
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-2503
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-2503
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All four original Box protein mappings preserved; four reciprocal Xyl mappings
    added. All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY-2503
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch81/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch81/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 62 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-2503
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-2503
evidence:
- evidence_id: native
  kind: database
  reference: KEGG:psa:PST_1667; MetaCyc:1.3.1.25-RXN; MetaCyc:BENZOATE; MetaCyc:BENZOATE-12-DIOXYGENASE-RXN;
    MetaCyc:CCO-CYTOSOL; MetaCyc:CPD-290; MetaCyc:CPD-6; MetaCyc:CPLX-2541; MetaCyc:CPLX-7698;
    MetaCyc:CPLX-7699; MetaCyc:CPLX-7700; MetaCyc:CPLX-7701; MetaCyc:ENZRXN-12384;
    MetaCyc:ENZRXN-15650; MetaCyc:ENZRXN-15651; MetaCyc:ENZRXN-3124; MetaCyc:ENZRXN-3125;
    MetaCyc:FAD; MetaCyc:G-10983; MetaCyc:G-10984; MetaCyc:G-10985; MetaCyc:G-10986;
    MetaCyc:G-2081; MetaCyc:G-2082; MetaCyc:G-2083; MetaCyc:G-2084; MetaCyc:MONOMER-14397;
    MetaCyc:MONOMER-14398; MetaCyc:MONOMER-14399; MetaCyc:MONOMER-14400; MetaCyc:MONOMER-2961;
    MetaCyc:MONOMER-2962; MetaCyc:MONOMER-2963; MetaCyc:MONOMER-2964; MetaCyc:ORG-5948;
    MetaCyc:ORG-5960; MetaCyc:ORG-5973; MetaCyc:ORG-6075; MetaCyc:PWY-2503; MetaCyc:TAX-106590;
    MetaCyc:TAX-1224; MetaCyc:TAX-196627; MetaCyc:TAX-201174; MetaCyc:TAX-248026;
    MetaCyc:TAX-264198; MetaCyc:TAX-303; MetaCyc:TAX-354; MetaCyc:TAX-471; NCBIProtein:AAN68769.1;
    NCBIProtein:AAN68770.1; NCBIProtein:AAN68771.1; NCBIProtein:ABM79785.1; NCBIProtein:ABM79786.1;
    NCBIProtein:ABP79350.1; NCBIProtein:ABQ66426.1; NCBIProtein:ABQ66656.1; NCBIProtein:ABQ66734.1;
    NCBIProtein:ABQ67365.1; NCBIProtein:ABQ68203.1; NCBIProtein:ABQ68414.1; NCBIProtein:ABQ68992.1;
    NCBIProtein:ABQ68993.1; NCBIProtein:ABQ68994.1; NCBIProtein:ABQ71515.1; NCBIProtein:ABQ71540.1;
    NCBIProtein:ABQ71698.1; NCBITaxon:106590; NCBITaxon:160488; NCBITaxon:196627;
    NCBITaxon:303; NCBITaxon:354; NCBITaxon:379731; NCBITaxon:392499; NCBITaxon:471;
    PMID:11222587; PMID:11306574; PMID:12399500; PMID:16466637; PMID:18505728; PMID:20137101;
    PMID:214433; PMID:2183008; PMID:3025183; PMID:40405529; PMID:4326771; PMID:4341530;
    PMID:4399343; PMID:4418209; PMID:7130163; PMID:7372624; PMID:8245826; PMID:8335640;
    PMID:8357257; PMID:9555884; PMID:961528; RHEA:11561; RHEA:12634; UniProtKB:P23099;
    UniProtKB:P23100; UniProtKB:P23101; UniProtKB:P23102; PMID:1740120; PMID:1938949
  locator: Exact retained source hashes, original and transformed primary-text reading
    receipts, reciprocal gene/product links, Rhea-family chemistry and complete draft-change
    projections.
  summary: Two record reactions retain eleven material roles and exact ionic element/charge
    balance. The exact cis-dihydrodiol intermediate connects benzoate dioxygenation
    to NAD-dependent catechol formation. Formal oxidation and decarboxylation do not
    establish a separately observed beta-ketoacid intermediate or whether its decarboxylation
    is spontaneous.
  accessed_at: '2026-12-12T19:35:42Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: KEGG:psa:PST_1667; MetaCyc:1.3.1.25-RXN; MetaCyc:BENZOATE; MetaCyc:BENZOATE-12-DIOXYGENASE-RXN;
    MetaCyc:CCO-CYTOSOL; MetaCyc:CPD-290; MetaCyc:CPD-6; MetaCyc:CPLX-2541; MetaCyc:CPLX-7698;
    MetaCyc:CPLX-7699; MetaCyc:CPLX-7700; MetaCyc:CPLX-7701; MetaCyc:ENZRXN-12384;
    MetaCyc:ENZRXN-15650; MetaCyc:ENZRXN-15651; MetaCyc:ENZRXN-3124; MetaCyc:ENZRXN-3125;
    MetaCyc:FAD; MetaCyc:G-10983; MetaCyc:G-10984; MetaCyc:G-10985; MetaCyc:G-10986;
    MetaCyc:G-2081; MetaCyc:G-2082; MetaCyc:G-2083; MetaCyc:G-2084; MetaCyc:MONOMER-14397;
    MetaCyc:MONOMER-14398; MetaCyc:MONOMER-14399; MetaCyc:MONOMER-14400; MetaCyc:MONOMER-2961;
    MetaCyc:MONOMER-2962; MetaCyc:MONOMER-2963; MetaCyc:MONOMER-2964; MetaCyc:ORG-5948;
    MetaCyc:ORG-5960; MetaCyc:ORG-5973; MetaCyc:ORG-6075; MetaCyc:PWY-2503; MetaCyc:TAX-106590;
    MetaCyc:TAX-1224; MetaCyc:TAX-196627; MetaCyc:TAX-201174; MetaCyc:TAX-248026;
    MetaCyc:TAX-264198; MetaCyc:TAX-303; MetaCyc:TAX-354; MetaCyc:TAX-471; NCBIProtein:AAN68769.1;
    NCBIProtein:AAN68770.1; NCBIProtein:AAN68771.1; NCBIProtein:ABM79785.1; NCBIProtein:ABM79786.1;
    NCBIProtein:ABP79350.1; NCBIProtein:ABQ66426.1; NCBIProtein:ABQ66656.1; NCBIProtein:ABQ66734.1;
    NCBIProtein:ABQ67365.1; NCBIProtein:ABQ68203.1; NCBIProtein:ABQ68414.1; NCBIProtein:ABQ68992.1;
    NCBIProtein:ABQ68993.1; NCBIProtein:ABQ68994.1; NCBIProtein:ABQ71515.1; NCBIProtein:ABQ71540.1;
    NCBIProtein:ABQ71698.1; NCBITaxon:106590; NCBITaxon:160488; NCBITaxon:196627;
    NCBITaxon:303; NCBITaxon:354; NCBITaxon:379731; NCBITaxon:392499; NCBITaxon:471;
    PMID:11222587; PMID:11306574; PMID:12399500; PMID:16466637; PMID:18505728; PMID:20137101;
    PMID:214433; PMID:2183008; PMID:3025183; PMID:40405529; PMID:4326771; PMID:4341530;
    PMID:4399343; PMID:4418209; PMID:7130163; PMID:7372624; PMID:8245826; PMID:8335640;
    PMID:8357257; PMID:9555884; PMID:961528; RHEA:11561; RHEA:12634; UniProtKB:P23099;
    UniProtKB:P23100; UniProtKB:P23101; UniProtKB:P23102; PMID:1740120; PMID:1938949
  locator: Exact retained source hashes, original and transformed primary-text reading
    receipts, reciprocal gene/product links, Rhea-family chemistry and complete draft-change
    projections.
  summary: Eight native gene/product assignments are reciprocal. Four pWW0 Xyl proteins
    additionally have reciprocal reviewed UniProt mappings; their protein evidence
    remains homology-level. The historical XylX 454-residue and modern 450-residue
    sequences retain their N-terminal discrepancy. The JMP222 source lineage is not
    equated with C1, strain 335 or ADP1, and an orthologous BenD accession is not
    made an exact mapping.
  accessed_at: '2026-12-12T19:35:42Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: KEGG:psa:PST_1667; MetaCyc:1.3.1.25-RXN; MetaCyc:BENZOATE; MetaCyc:BENZOATE-12-DIOXYGENASE-RXN;
    MetaCyc:CCO-CYTOSOL; MetaCyc:CPD-290; MetaCyc:CPD-6; MetaCyc:CPLX-2541; MetaCyc:CPLX-7698;
    MetaCyc:CPLX-7699; MetaCyc:CPLX-7700; MetaCyc:CPLX-7701; MetaCyc:ENZRXN-12384;
    MetaCyc:ENZRXN-15650; MetaCyc:ENZRXN-15651; MetaCyc:ENZRXN-3124; MetaCyc:ENZRXN-3125;
    MetaCyc:FAD; MetaCyc:G-10983; MetaCyc:G-10984; MetaCyc:G-10985; MetaCyc:G-10986;
    MetaCyc:G-2081; MetaCyc:G-2082; MetaCyc:G-2083; MetaCyc:G-2084; MetaCyc:MONOMER-14397;
    MetaCyc:MONOMER-14398; MetaCyc:MONOMER-14399; MetaCyc:MONOMER-14400; MetaCyc:MONOMER-2961;
    MetaCyc:MONOMER-2962; MetaCyc:MONOMER-2963; MetaCyc:MONOMER-2964; MetaCyc:ORG-5948;
    MetaCyc:ORG-5960; MetaCyc:ORG-5973; MetaCyc:ORG-6075; MetaCyc:PWY-2503; MetaCyc:TAX-106590;
    MetaCyc:TAX-1224; MetaCyc:TAX-196627; MetaCyc:TAX-201174; MetaCyc:TAX-248026;
    MetaCyc:TAX-264198; MetaCyc:TAX-303; MetaCyc:TAX-354; MetaCyc:TAX-471; NCBIProtein:AAN68769.1;
    NCBIProtein:AAN68770.1; NCBIProtein:AAN68771.1; NCBIProtein:ABM79785.1; NCBIProtein:ABM79786.1;
    NCBIProtein:ABP79350.1; NCBIProtein:ABQ66426.1; NCBIProtein:ABQ66656.1; NCBIProtein:ABQ66734.1;
    NCBIProtein:ABQ67365.1; NCBIProtein:ABQ68203.1; NCBIProtein:ABQ68414.1; NCBIProtein:ABQ68992.1;
    NCBIProtein:ABQ68993.1; NCBIProtein:ABQ68994.1; NCBIProtein:ABQ71515.1; NCBIProtein:ABQ71540.1;
    NCBIProtein:ABQ71698.1; NCBITaxon:106590; NCBITaxon:160488; NCBITaxon:196627;
    NCBITaxon:303; NCBITaxon:354; NCBITaxon:379731; NCBITaxon:392499; NCBITaxon:471;
    PMID:11222587; PMID:11306574; PMID:12399500; PMID:16466637; PMID:18505728; PMID:20137101;
    PMID:214433; PMID:2183008; PMID:3025183; PMID:40405529; PMID:4326771; PMID:4341530;
    PMID:4399343; PMID:4418209; PMID:7130163; PMID:7372624; PMID:8245826; PMID:8335640;
    PMID:8357257; PMID:9555884; PMID:961528; RHEA:11561; RHEA:12634; UniProtKB:P23099;
    UniProtKB:P23100; UniProtKB:P23101; UniProtKB:P23102; PMID:1740120; PMID:1938949
  locator: Exact retained source hashes, original and transformed primary-text reading
    receipts, reciprocal gene/product links, Rhea-family chemistry and complete draft-change
    projections.
  summary: Original 1971 extract experiments support cis-dihydrodiol conversion to
    catechol with NAD. The transformed 1972 primary text describes a strain-335 tetrameric
    dehydrogenase, which is not assigned to pWW0 XylL. Original 1991 XylL/BenD sequence
    work and bounded publisher methods for xylXYZ establish their specific cloning
    contexts. BenR, A1501 expression and RW1 helper-protein complementation evidence
    retain strain, construct and polar-insertion limitations.
  accessed_at: '2026-12-12T19:35:42Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: KEGG:psa:PST_1667; MetaCyc:1.3.1.25-RXN; MetaCyc:BENZOATE; MetaCyc:BENZOATE-12-DIOXYGENASE-RXN;
    MetaCyc:CCO-CYTOSOL; MetaCyc:CPD-290; MetaCyc:CPD-6; MetaCyc:CPLX-2541; MetaCyc:CPLX-7698;
    MetaCyc:CPLX-7699; MetaCyc:CPLX-7700; MetaCyc:CPLX-7701; MetaCyc:ENZRXN-12384;
    MetaCyc:ENZRXN-15650; MetaCyc:ENZRXN-15651; MetaCyc:ENZRXN-3124; MetaCyc:ENZRXN-3125;
    MetaCyc:FAD; MetaCyc:G-10983; MetaCyc:G-10984; MetaCyc:G-10985; MetaCyc:G-10986;
    MetaCyc:G-2081; MetaCyc:G-2082; MetaCyc:G-2083; MetaCyc:G-2084; MetaCyc:MONOMER-14397;
    MetaCyc:MONOMER-14398; MetaCyc:MONOMER-14399; MetaCyc:MONOMER-14400; MetaCyc:MONOMER-2961;
    MetaCyc:MONOMER-2962; MetaCyc:MONOMER-2963; MetaCyc:MONOMER-2964; MetaCyc:ORG-5948;
    MetaCyc:ORG-5960; MetaCyc:ORG-5973; MetaCyc:ORG-6075; MetaCyc:PWY-2503; MetaCyc:TAX-106590;
    MetaCyc:TAX-1224; MetaCyc:TAX-196627; MetaCyc:TAX-201174; MetaCyc:TAX-248026;
    MetaCyc:TAX-264198; MetaCyc:TAX-303; MetaCyc:TAX-354; MetaCyc:TAX-471; NCBIProtein:AAN68769.1;
    NCBIProtein:AAN68770.1; NCBIProtein:AAN68771.1; NCBIProtein:ABM79785.1; NCBIProtein:ABM79786.1;
    NCBIProtein:ABP79350.1; NCBIProtein:ABQ66426.1; NCBIProtein:ABQ66656.1; NCBIProtein:ABQ66734.1;
    NCBIProtein:ABQ67365.1; NCBIProtein:ABQ68203.1; NCBIProtein:ABQ68414.1; NCBIProtein:ABQ68992.1;
    NCBIProtein:ABQ68993.1; NCBIProtein:ABQ68994.1; NCBIProtein:ABQ71515.1; NCBIProtein:ABQ71540.1;
    NCBIProtein:ABQ71698.1; NCBITaxon:106590; NCBITaxon:160488; NCBITaxon:196627;
    NCBITaxon:303; NCBITaxon:354; NCBITaxon:379731; NCBITaxon:392499; NCBITaxon:471;
    PMID:11222587; PMID:11306574; PMID:12399500; PMID:16466637; PMID:18505728; PMID:20137101;
    PMID:214433; PMID:2183008; PMID:3025183; PMID:40405529; PMID:4326771; PMID:4341530;
    PMID:4399343; PMID:4418209; PMID:7130163; PMID:7372624; PMID:8245826; PMID:8335640;
    PMID:8357257; PMID:9555884; PMID:961528; RHEA:11561; RHEA:12634; UniProtKB:P23099;
    UniProtKB:P23100; UniProtKB:P23101; UniProtKB:P23102; PMID:1740120; PMID:1938949
  locator: Exact retained source hashes, original and transformed primary-text reading
    receipts, reciprocal gene/product links, Rhea-family chemistry and complete draft-change
    projections.
  summary: Some older publications remain abstract-only; the 1972 full text is a transformed
    web representation, and the xylXYZ publisher extraction was read only through
    the early Results. UniProt homology-level assembly or active-site inference is
    not promoted to direct pWW0 experimentation. Taxonomic lineage, the XylX initiation
    discrepancy and possible alternative electron-transfer partners remain explicit.
  accessed_at: '2026-12-12T19:35:42Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/benzoate-degradation-i-aerobic.yaml; pages/records/MetaCyc_PWY-2503.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T19:35:42Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 62 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/benzoate-aerobic-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T19:35:42Z'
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
  summary: Eight native gene/product assignments are reciprocal. Four pWW0 Xyl proteins
    additionally have reciprocal reviewed UniProt mappings; their protein evidence
    remains homology-level. The historical XylX 454-residue and modern 450-residue
    sequences retain their N-terminal discrepancy. The JMP222 source lineage is not
    equated with C1, strain 335 or ADP1, and an orthologous BenD accession is not
    made an exact mapping.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-2503
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Two record reactions retain eleven material roles and exact ionic element/charge
    balance. The exact cis-dihydrodiol intermediate connects benzoate dioxygenation
    to NAD-dependent catechol formation. Formal oxidation and decarboxylation do not
    establish a separately observed beta-ketoacid intermediate or whether its decarboxylation
    is spontaneous.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-2503
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Original 1971 extract experiments support cis-dihydrodiol conversion to
    catechol with NAD. The transformed 1972 primary text describes a strain-335 tetrameric
    dehydrogenase, which is not assigned to pWW0 XylL. Original 1991 XylL/BenD sequence
    work and bounded publisher methods for xylXYZ establish their specific cloning
    contexts. BenR, A1501 expression and RW1 helper-protein complementation evidence
    retain strain, construct and polar-insertion limitations.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-2503
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 54 baseline edges and original reference objects retain reviewed dispositions.
    Eight encoding edges yield 62 edges, and four exact Xyl source mappings are added.
    Complete baseline, source scientific fields, all draft changes, primary reading
    scopes and nine-reaction chemistry across the pair were inspected. No native gene
    identity is inferred solely from shared pathway membership.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Eight native gene/product assignments are reciprocal. Four pWW0 Xyl proteins
      additionally have reciprocal reviewed UniProt mappings; their protein evidence
      remains homology-level. The historical XylX 454-residue and modern 450-residue
      sequences retain their N-terminal discrepancy. The JMP222 source lineage is
      not equated with C1, strain 335 or ADP1, and an orthologous BenD accession is
      not made an exact mapping.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two record reactions retain eleven material roles and exact ionic element/charge
      balance. The exact cis-dihydrodiol intermediate connects benzoate dioxygenation
      to NAD-dependent catechol formation. Formal oxidation and decarboxylation do
      not establish a separately observed beta-ketoacid intermediate or whether its
      decarboxylation is spontaneous.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 54 baseline edges and original reference objects retain reviewed dispositions.
      Eight encoding edges yield 62 edges, and four exact Xyl source mappings are
      added. Complete baseline, source scientific fields, all draft changes, primary
      reading scopes and nine-reaction chemistry across the pair were inspected. No
      native gene identity is inferred solely from shared pathway membership.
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
  - MetaCyc:PWY-2503
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Some older publications remain abstract-only; the 1972 full text is a transformed
    web representation, and the xylXYZ publisher extraction was read only through
    the early Results. UniProt homology-level assembly or active-site inference is
    not promoted to direct pWW0 experimentation. Taxonomic lineage, the XylX initiation
    discrepancy and possible alternative electron-transfer partners remain explicit.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-2503
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-2503
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Some older publications remain abstract-only; the 1972 full text is a transformed
  web representation, and the xylXYZ publisher extraction was read only through the
  early Results. UniProt homology-level assembly or active-site inference is not promoted
  to direct pWW0 experimentation. Taxonomic lineage, the XylX initiation discrepancy
  and possible alternative electron-transfer partners remain explicit.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 129 edges include 43
  explicit material roles and seven exact handoffs across nine balanced reactions.
  Eight encoding edges and four reciprocal Xyl mappings are added; four original Box
  mappings are preserved. Original BoxAB and BoxC preparations support bounded functional
  and assembly claims. Lower KB740 catalysts remain evidence-limited, and source taxa,
  constructs and protein evidence tiers stay explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
