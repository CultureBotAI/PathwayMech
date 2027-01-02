# Scientific self-review of Saccharomyces cerevisiae pyrimidine ribonucleotide salvage

- Review: 20261214T120535Z-pyrimidine-salvage-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

All 96 edges retain their triples while recombinant CMP assay evidence gains exact reported core/tag context and the source pH discrepancy. The Ura6 CMP-specificity dispute and unidentified GTP-dependent cytidine catalyst remain open.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_YEAST-RNT-SALV | data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml | maintained | salvage pathways of pyrimidine ribonucleotides |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
| git diff --check | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

Seven exact SGD-UniProt mappings identify S288c references. FL100-derived Urk1/Urh1/Cdd1 genetics and crude extracts, thrombin-cleaved pET28a Cdd1 in BL21(DE3) CodonPlus, historical Fur1 initiation and competing Ura6 preparations retain distinct scope. Tetrameric Cdd1 is separated from engineered dimers and human comparative models.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

Ten formal activities and 45 material roles independently balance; Fur1 uses the reverse Rhea synthesis direction and diphosphate(3-). Seven chemical connections express exact intermediates. The new ATP-dependent Urk1 activity has a separate Rhea identity; the original GTP-labelled activity and its chemical assertions remain auditable without an unqualified Urk1 catalyst edge.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

Original 1999 and 2002 papers support ATP-dependent Urk1 phosphorylation, alternative cytidine routes, Urh1 hydrolysis and substrate competition in specified extracts. The Cdd1 structural paper directly supports zinc-containing tetrameric recombinant protein and separate cytidine deaminase activity. The Fur1 abstract supports gene-specific extract activity with historical initiation limits. Ura6 CMP activity has conflicting reports, explicitly retained as a scientific gap.

### Source and graph coverage

completeness: unknown. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

All 82 baseline edges have dispositions: 81 retained and one unsupported GTP-specific catalyst assignment quarantined, with 15 additions yielding 96 edges. All 67 native facts and biological individuals, current protein projections, complete baseline and final draft changes were inspected. Seven mapping identities retain exact refreshed source locators. Chemical balance does not close the two catalyst-specific evidence gaps.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

The original GTP-dependent cytidine kinase lacks a validated yeast catalyst in inspected evidence; ATP assay support does not establish GTP usage. Ura6 CMP specificity remains disputed and full competing Methods were unavailable. Cdd1 original figure pixels and Fur1 full Methods were unavailable. Similarity-derived Fur1 magnesium and GTP annotations are not direct experiments; assay inhibition is not a physiological concentration threshold.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

The final maintained page and KGX export preserve all 96 target edges, all 45 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### Preparation and evidence scope

evidence: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

The 2026 main article, selected original supplement pages and deposited metadata support recombinant ScURA6 in an EcAcK-coupled GTP/CMP-to-CTP assay. The reported His6-tagged protein core exactly matches P15700; full vector-junction reconstruction and native donor-culture provenance remain unverified. Main text and Figure S3 give pH 8.0, whereas deposited reaction metadata gives 8.5. The coupled CTP readout does not directly establish isolated ATP-dependent CMP-to-CDP turnover or settle historical preparation-dependent disagreement.

## Findings

### gtp-cytidine-catalyst: GTP-dependent cytidine kinase has no validated catalyst

major / open / confirmed; issue key: pyrimidine-salvage-20261212-gtp-cytidine-catalyst.

The issued native CYTIDINEKIN-RXN explicitly consumes GTP. Current Urk1 annotation and inspected primary assays support ATP; the original catalyst edge is quarantined and a separate ATP activity added. No GTP-specific turnover experiment or alternative yeast catalyst has been inspected.

### ura6-cmp-specificity: Ura6 CMP substrate specificity remains disputed

major / open / confirmed; issue key: pyrimidine-salvage-20261212-ura6-cmp-specificity.

The 1992 primary abstract supports CMP/AMP phosphorylation, whereas the current reviewed caution records contrary 1990 and 1993 experiments. The exact competing preparations, substrate controls and full kinetic Methods have not been recovered; balanced CMP chemistry does not settle enzyme assignment. The newly inspected 2026 coupled GTP/CMP experiment provides positive recombinant CMP context but does not reconcile the competing historical preparations or directly verify native ATP-dependent CMP turnover.

## Recommended Actions And Acceptance Checks

### resolve-gtp-cytidine-catalyst

Inspect direct donor-specific yeast cytidine kinase experiments or exact source correction history. Preserve issued reaction identities while resolving or retiring the unsupported pathway role through native history.

- Verify exact yeast protein, preparation, donor and substrate identity, product detection and controls.
- Write only evidence-backed changes through native curation/history; regenerate, validate and save a successor scientific assessment.

### resolve-ura6-cmp-specificity

Recover and compare the original competing Ura6 substrate-specificity experiments, including preparation identity and CMP versus dCMP distinctions, and update the assignment only to the supported scope.

- Verify exact yeast protein, preparation, donor and substrate identity, product detection and controls.
- Write only evidence-backed changes through native curation/history; regenerate, validate and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_YEAST-RNT-SALV; UniProtKB:Q04179; UniProtKB:P27515; UniProtKB:P36010; UniProtKB:P15700; UniProtKB:Q12178; UniProtKB:Q06549; UniProtKB:P18562; RHEA:11600; RHEA:13017; RHEA:15577; RHEA:16069; RHEA:16825; RHEA:20605; RHEA:24674; RHEA:25237; RHEA:27958; RHEA:28162; PMID:1333436; PMID:2172245; PMID:8391780; PMID:10501935; PMID:12111094; PMID:15148397; PMID:2189783; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Ten formal activities and 45 material roles independently balance; Fur1 uses the reverse Rhea synthesis direction and diphosphate(3-). Seven chemical connections express exact intermediates. The new ATP-dependent Urk1 activity has a separate Rhea identity; the original GTP-labelled activity and its chemical assertions remain auditable without an unqualified Urk1 catalyst edge. |
| identity | gomodel:YeastPathways_YEAST-RNT-SALV; UniProtKB:Q04179; UniProtKB:P27515; UniProtKB:P36010; UniProtKB:P15700; UniProtKB:Q12178; UniProtKB:Q06549; UniProtKB:P18562; RHEA:11600; RHEA:13017; RHEA:15577; RHEA:16069; RHEA:16825; RHEA:20605; RHEA:24674; RHEA:25237; RHEA:27958; RHEA:28162; PMID:1333436; PMID:2172245; PMID:8391780; PMID:10501935; PMID:12111094; PMID:15148397; PMID:2189783; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Seven exact SGD-UniProt mappings identify S288c references. FL100-derived Urk1/Urh1/Cdd1 genetics and crude extracts, thrombin-cleaved pET28a Cdd1 in BL21(DE3) CodonPlus, historical Fur1 initiation and competing Ura6 preparations retain distinct scope. Tetrameric Cdd1 is separated from engineered dimers and human comparative models. |
| primary | gomodel:YeastPathways_YEAST-RNT-SALV; UniProtKB:Q04179; UniProtKB:P27515; UniProtKB:P36010; UniProtKB:P15700; UniProtKB:Q12178; UniProtKB:Q06549; UniProtKB:P18562; RHEA:11600; RHEA:13017; RHEA:15577; RHEA:16069; RHEA:16825; RHEA:20605; RHEA:24674; RHEA:25237; RHEA:27958; RHEA:28162; PMID:1333436; PMID:2172245; PMID:8391780; PMID:10501935; PMID:12111094; PMID:15148397; PMID:2189783; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Original 1999 and 2002 papers support ATP-dependent Urk1 phosphorylation, alternative cytidine routes, Urh1 hydrolysis and substrate competition in specified extracts. The Cdd1 structural paper directly supports zinc-containing tetrameric recombinant protein and separate cytidine deaminase activity. The Fur1 abstract supports gene-specific extract activity with historical initiation limits. Ura6 CMP activity has conflicting reports, explicitly retained as a scientific gap. |
| boundaries | gomodel:YeastPathways_YEAST-RNT-SALV; UniProtKB:Q04179; UniProtKB:P27515; UniProtKB:P36010; UniProtKB:P15700; UniProtKB:Q12178; UniProtKB:Q06549; UniProtKB:P18562; RHEA:11600; RHEA:13017; RHEA:15577; RHEA:16069; RHEA:16825; RHEA:20605; RHEA:24674; RHEA:25237; RHEA:27958; RHEA:28162; PMID:1333436; PMID:2172245; PMID:8391780; PMID:10501935; PMID:12111094; PMID:15148397; PMID:2189783; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The original GTP-dependent cytidine kinase lacks a validated yeast catalyst in inspected evidence; ATP assay support does not establish GTP usage. Ura6 CMP specificity remains disputed and full competing Methods were unavailable. Cdd1 original figure pixels and Fur1 full Methods were unavailable. Similarity-derived Fur1 magnesium and GTP annotations are not direct experiments; assay inhibition is not a physiological concentration threshold. |
| projection | data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml; pages/records/gomodel_YeastPathways_YEAST-RNT-SALV.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 96 target edges, all 45 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyrimidine-salvage-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | PMID:42177801; DOI:10.1002/bit.70247; DOI:10.48436/75wtx-m8t21; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/ura6-supplement-construct-followup/candidate-reading-receipt.json; SHA256 8f1621dbc520c4046e90f5bdf4e14a9e843c2dfde043f58d4c5fecd383e61ca3 | supports | The 2026 main article, selected original supplement pages and deposited metadata support recombinant ScURA6 in an EcAcK-coupled GTP/CMP-to-CTP assay. The reported His6-tagged protein core exactly matches P15700; full vector-junction reconstruction and native donor-culture provenance remain unverified. Main text and Figure S3 give pH 8.0, whereas deposited reaction metadata gives 8.5. The coupled CTP readout does not directly establish isolated ATP-dependent CMP-to-CDP turnover or settle historical preparation-dependent disagreement. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The original GTP-dependent cytidine kinase lacks a validated yeast catalyst in inspected evidence; ATP assay support does not establish GTP usage. Ura6 CMP specificity remains disputed and full competing Methods were unavailable. Cdd1 original figure pixels and Fur1 full Methods were unavailable. Similarity-derived Fur1 magnesium and GTP annotations are not direct experiments; assay inhibition is not a physiological concentration threshold.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- The 2026 ScURA6 readout measures coupled CTP formation; isolated native ATP-dependent CMP turnover remains unverified.
- Article/Figure S3 pH 8.0 conflicts with deposited metadata pH 8.5. Reported protein core/tag correspondence does not reconstruct complete vector junctions or donor-culture provenance.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-pyrimidine-salvage-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae pyrimidine ribonucleotide
  salvage
started_at: '2026-12-14T12:04:25.183205Z'
finished_at: '2026-12-14T12:05:35Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed the pathway; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: All 96 edges retain their triples while recombinant CMP assay evidence gains
  exact reported core/tag context and the source pH discrepancy. The Ura6 CMP-specificity
  dispute and unidentified GTP-dependent cytidine catalyst remain open.
source:
  git_revision: 7db529a2124263baf50f773640415f8621ab223e
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d84c3f3a3030d35762ab0cb318bcbec6b166019c6ccf47bcce96d533bfef5040
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    sha256: 5eac6160524e4bbb194583823031a715a1e8d535c059b16225ae4d63e8696d16
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261212T144345Z-pyrimidine-salvage-yeast-causal-graph/review.yaml
    sha256: 5b0635b994b75cf576df5f4ae4656caea9918453605423b063560d80565d5e66
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: gomodel:YeastPathways_YEAST-RNT-SALV
  path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
  label: salvage pathways of pyrimidine ribonucleotides
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  summary: No whitespace errors.
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_YEAST-RNT-SALV; UniProtKB:Q04179; UniProtKB:P27515;
    UniProtKB:P36010; UniProtKB:P15700; UniProtKB:Q12178; UniProtKB:Q06549; UniProtKB:P18562;
    RHEA:11600; RHEA:13017; RHEA:15577; RHEA:16069; RHEA:16825; RHEA:20605; RHEA:24674;
    RHEA:25237; RHEA:27958; RHEA:28162; PMID:1333436; PMID:2172245; PMID:8391780;
    PMID:10501935; PMID:12111094; PMID:15148397; PMID:2189783
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Ten formal activities and 45 material roles independently balance; Fur1
    uses the reverse Rhea synthesis direction and diphosphate(3-). Seven chemical
    connections express exact intermediates. The new ATP-dependent Urk1 activity has
    a separate Rhea identity; the original GTP-labelled activity and its chemical
    assertions remain auditable without an unqualified Urk1 catalyst edge.
  accessed_at: '2026-12-12T14:43:45Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_YEAST-RNT-SALV; UniProtKB:Q04179; UniProtKB:P27515;
    UniProtKB:P36010; UniProtKB:P15700; UniProtKB:Q12178; UniProtKB:Q06549; UniProtKB:P18562;
    RHEA:11600; RHEA:13017; RHEA:15577; RHEA:16069; RHEA:16825; RHEA:20605; RHEA:24674;
    RHEA:25237; RHEA:27958; RHEA:28162; PMID:1333436; PMID:2172245; PMID:8391780;
    PMID:10501935; PMID:12111094; PMID:15148397; PMID:2189783
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Seven exact SGD-UniProt mappings identify S288c references. FL100-derived
    Urk1/Urh1/Cdd1 genetics and crude extracts, thrombin-cleaved pET28a Cdd1 in BL21(DE3)
    CodonPlus, historical Fur1 initiation and competing Ura6 preparations retain distinct
    scope. Tetrameric Cdd1 is separated from engineered dimers and human comparative
    models.
  accessed_at: '2026-12-12T14:43:45Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_YEAST-RNT-SALV; UniProtKB:Q04179; UniProtKB:P27515;
    UniProtKB:P36010; UniProtKB:P15700; UniProtKB:Q12178; UniProtKB:Q06549; UniProtKB:P18562;
    RHEA:11600; RHEA:13017; RHEA:15577; RHEA:16069; RHEA:16825; RHEA:20605; RHEA:24674;
    RHEA:25237; RHEA:27958; RHEA:28162; PMID:1333436; PMID:2172245; PMID:8391780;
    PMID:10501935; PMID:12111094; PMID:15148397; PMID:2189783
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Original 1999 and 2002 papers support ATP-dependent Urk1 phosphorylation,
    alternative cytidine routes, Urh1 hydrolysis and substrate competition in specified
    extracts. The Cdd1 structural paper directly supports zinc-containing tetrameric
    recombinant protein and separate cytidine deaminase activity. The Fur1 abstract
    supports gene-specific extract activity with historical initiation limits. Ura6
    CMP activity has conflicting reports, explicitly retained as a scientific gap.
  accessed_at: '2026-12-12T14:43:45Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_YEAST-RNT-SALV; UniProtKB:Q04179; UniProtKB:P27515;
    UniProtKB:P36010; UniProtKB:P15700; UniProtKB:Q12178; UniProtKB:Q06549; UniProtKB:P18562;
    RHEA:11600; RHEA:13017; RHEA:15577; RHEA:16069; RHEA:16825; RHEA:20605; RHEA:24674;
    RHEA:25237; RHEA:27958; RHEA:28162; PMID:1333436; PMID:2172245; PMID:8391780;
    PMID:10501935; PMID:12111094; PMID:15148397; PMID:2189783
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The original GTP-dependent cytidine kinase lacks a validated yeast catalyst
    in inspected evidence; ATP assay support does not establish GTP usage. Ura6 CMP
    specificity remains disputed and full competing Methods were unavailable. Cdd1
    original figure pixels and Fur1 full Methods were unavailable. Similarity-derived
    Fur1 magnesium and GTP annotations are not direct experiments; assay inhibition
    is not a physiological concentration threshold.
  accessed_at: '2026-12-12T14:43:45Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml; pages/records/gomodel_YeastPathways_YEAST-RNT-SALV.html
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 96 target edges,
    all 45 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyrimidine-salvage-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T14:43:45Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: followup
  kind: primary_source
  reference: PMID:42177801; DOI:10.1002/bit.70247; DOI:10.48436/75wtx-m8t21
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/ura6-supplement-construct-followup/candidate-reading-receipt.json;
    SHA256 8f1621dbc520c4046e90f5bdf4e14a9e843c2dfde043f58d4c5fecd383e61ca3
  accessed_at: '2026-12-14T04:49:22.427448Z'
  support: supports
  summary: The 2026 main article, selected original supplement pages and deposited
    metadata support recombinant ScURA6 in an EcAcK-coupled GTP/CMP-to-CTP assay.
    The reported His6-tagged protein core exactly matches P15700; full vector-junction
    reconstruction and native donor-culture provenance remain unverified. Main text
    and Figure S3 give pH 8.0, whereas deposited reaction metadata gives 8.5. The
    coupled CTP readout does not directly establish isolated ATP-dependent CMP-to-CDP
    turnover or settle historical preparation-dependent disagreement.
assessments:
- assessment_id: identity
  area: identity
  topic: Reference and experimental identity
  outcome: supported
  summary: Seven exact SGD-UniProt mappings identify S288c references. FL100-derived
    Urk1/Urh1/Cdd1 genetics and crude extracts, thrombin-cleaved pET28a Cdd1 in BL21(DE3)
    CodonPlus, historical Fur1 initiation and competing Ura6 preparations retain distinct
    scope. Tetrameric Cdd1 is separated from engineered dimers and human comparative
    models.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Ten formal activities and 45 material roles independently balance; Fur1
    uses the reverse Rhea synthesis direction and diphosphate(3-). Seven chemical
    connections express exact intermediates. The new ATP-dependent Urk1 activity has
    a separate Rhea identity; the original GTP-labelled activity and its chemical
    assertions remain auditable without an unqualified Urk1 catalyst edge.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Original 1999 and 2002 papers support ATP-dependent Urk1 phosphorylation,
    alternative cytidine routes, Urh1 hydrolysis and substrate competition in specified
    extracts. The Cdd1 structural paper directly supports zinc-containing tetrameric
    recombinant protein and separate cytidine deaminase activity. The Fur1 abstract
    supports gene-specific extract activity with historical initiation limits. Ura6
    CMP activity has conflicting reports, explicitly retained as a scientific gap.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: 'All 82 baseline edges have dispositions: 81 retained and one unsupported
    GTP-specific catalyst assignment quarantined, with 15 additions yielding 96 edges.
    All 67 native facts and biological individuals, current protein projections, complete
    baseline and final draft changes were inspected. Seven mapping identities retain
    exact refreshed source locators. Chemical balance does not close the two catalyst-specific
    evidence gaps.'
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Seven exact SGD-UniProt mappings identify S288c references. FL100-derived
      Urk1/Urh1/Cdd1 genetics and crude extracts, thrombin-cleaved pET28a Cdd1 in
      BL21(DE3) CodonPlus, historical Fur1 initiation and competing Ura6 preparations
      retain distinct scope. Tetrameric Cdd1 is separated from engineered dimers and
      human comparative models.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Ten formal activities and 45 material roles independently balance; Fur1
      uses the reverse Rhea synthesis direction and diphosphate(3-). Seven chemical
      connections express exact intermediates. The new ATP-dependent Urk1 activity
      has a separate Rhea identity; the original GTP-labelled activity and its chemical
      assertions remain auditable without an unqualified Urk1 catalyst edge.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: 'All 82 baseline edges have dispositions: 81 retained and one unsupported
      GTP-specific catalyst assignment quarantined, with 15 additions yielding 96
      edges. All 67 native facts and biological individuals, current protein projections,
      complete baseline and final draft changes were inspected. Seven mapping identities
      retain exact refreshed source locators. Chemical balance does not close the
      two catalyst-specific evidence gaps.'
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
  - gomodel:YeastPathways_YEAST-RNT-SALV
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The original GTP-dependent cytidine kinase lacks a validated yeast catalyst
    in inspected evidence; ATP assay support does not establish GTP usage. Ura6 CMP
    specificity remains disputed and full competing Methods were unavailable. Cdd1
    original figure pixels and Fur1 full Methods were unavailable. Similarity-derived
    Fur1 magnesium and GTP annotations are not direct experiments; assay inhibition
    is not a physiological concentration threshold.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The final maintained page and KGX export preserve all 96 target edges,
    all 45 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  evidence_ids:
  - projection
- assessment_id: followup
  area: evidence
  topic: Preparation and evidence scope
  outcome: supported
  summary: The 2026 main article, selected original supplement pages and deposited
    metadata support recombinant ScURA6 in an EcAcK-coupled GTP/CMP-to-CTP assay.
    The reported His6-tagged protein core exactly matches P15700; full vector-junction
    reconstruction and native donor-culture provenance remain unverified. Main text
    and Figure S3 give pH 8.0, whereas deposited reaction metadata gives 8.5. The
    coupled CTP readout does not directly establish isolated ATP-dependent CMP-to-CDP
    turnover or settle historical preparation-dependent disagreement.
  evidence_ids:
  - followup
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
findings:
- finding_id: gtp-cytidine-catalyst
  issue_key: pyrimidine-salvage-20261212-gtp-cytidine-catalyst
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: GTP-dependent cytidine kinase has no validated catalyst
  description: The issued native CYTIDINEKIN-RXN explicitly consumes GTP. Current
    Urk1 annotation and inspected primary assays support ATP; the original catalyst
    edge is quarantined and a separate ATP activity added. No GTP-specific turnover
    experiment or alternative yeast catalyst has been inspected.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  normalization_reason: Formal reaction balance, gene identity and generic annotations
    do not establish substrate- and donor-specific enzymology.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T144345Z-pyrimidine-salvage-yeast-causal-graph
    finding_id: gtp-cytidine-catalyst
- finding_id: ura6-cmp-specificity
  issue_key: pyrimidine-salvage-20261212-ura6-cmp-specificity
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Ura6 CMP substrate specificity remains disputed
  description: The 1992 primary abstract supports CMP/AMP phosphorylation, whereas
    the current reviewed caution records contrary 1990 and 1993 experiments. The exact
    competing preparations, substrate controls and full kinetic Methods have not been
    recovered; balanced CMP chemistry does not settle enzyme assignment. The newly
    inspected 2026 coupled GTP/CMP experiment provides positive recombinant CMP context
    but does not reconcile the competing historical preparations or directly verify
    native ATP-dependent CMP turnover.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  - followup
  normalization_reason: Formal reaction balance, gene identity and generic annotations
    do not establish substrate- and donor-specific enzymology.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T144345Z-pyrimidine-salvage-yeast-causal-graph
    finding_id: ura6-cmp-specificity
actions:
- action_id: resolve-gtp-cytidine-catalyst
  description: Inspect direct donor-specific yeast cytidine kinase experiments or
    exact source correction history. Preserve issued reaction identities while resolving
    or retiring the unsupported pathway role through native history.
  finding_ids:
  - gtp-cytidine-catalyst
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast protein, preparation, donor and substrate identity, product
    detection and controls.
  - Write only evidence-backed changes through native curation/history; regenerate,
    validate and save a successor scientific assessment.
- action_id: resolve-ura6-cmp-specificity
  description: Recover and compare the original competing Ura6 substrate-specificity
    experiments, including preparation identity and CMP versus dCMP distinctions,
    and update the assignment only to the supported scope.
  finding_ids:
  - ura6-cmp-specificity
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast protein, preparation, donor and substrate identity, product
    detection and controls.
  - Write only evidence-backed changes through native curation/history; regenerate,
    validate and save a successor scientific assessment.
limitations:
- Agent self-review, not independent or human approval.
- The original GTP-dependent cytidine kinase lacks a validated yeast catalyst in inspected
  evidence; ATP assay support does not establish GTP usage. Ura6 CMP specificity remains
  disputed and full competing Methods were unavailable. Cdd1 original figure pixels
  and Fur1 full Methods were unavailable. Similarity-derived Fur1 magnesium and GTP
  annotations are not direct experiments; assay inhibition is not a physiological
  concentration threshold.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- The 2026 ScURA6 readout measures coupled CTP formation; isolated native ATP-dependent
  CMP turnover remains unverified.
- Article/Figure S3 pH 8.0 conflicts with deposited metadata pH 8.5. Reported protein
  core/tag correspondence does not reconstruct complete vector junctions or donor-culture
  provenance.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261212T144345Z-pyrimidine-salvage-yeast-causal-graph
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
