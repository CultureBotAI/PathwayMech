# Hydrogen/CO2 methanogenesis: hydrolysis regulation and Mtr preparation limits

- Review: 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The125-edge candidate adds scoped Mch reversibility, corrects historical Mtr cofactor provenance and supplies direct M.mazei proteoliposome sodium-transport evidence with measured temperature-dependent ratios. All triples and source coefficients remain unchanged. Exact Mch catalyst assignment and native Mtr strain/cofactor reconciliation remain open.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:METHANOGENESIS-PWY | data/pathways/methanogenesis-from-h2-and-co2.yaml | maintained | methanogenesis from H2 and CO2 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:METHANOGENESIS-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:METHANOGENESIS-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | MetaCyc:METHANOGENESIS-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:METHANOGENESIS-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:METHANOGENESIS-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:METHANOGENESIS-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:METHANOGENESIS-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:METHANOGENESIS-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:METHANOGENESIS-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | MetaCyc:METHANOGENESIS-PWY | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
| git diff --check | passed | True | MetaCyc:METHANOGENESIS-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Material occurrences and explicit assembly multiplicities

graph: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

Typed coefficients reproduce exact selected source occurrences; unspecified component counts and generic molecular classes are retained without invented stoichiometry or exact identities.

### Preparation-specific evidence and bounded causal interpretation

evidence: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

Mch reverse-direction evidence is limited to a cell fraction; exact native catalyst identity remains unresolved. The 1995 8Fe/8S statement reuses 1993 data with an assumed 160 kDa enzyme mass. Direct CoM-dependent sodium uptake and ionophore controls were measured in M. mazei Go1 proteoliposomes, with temperature-dependent ratios; these are not universal native Delta H transport coefficients.

### Native and generated agreement

representation: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

The final maintained page and KGX export preserve all 125 target edges, all 57 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### New preparation-specific primary evidence

evidence: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

Qualitative reaction reversibility is supported at cell-fraction scope. Original PDF/figure inspection, exact strain/allele mapping and purified reverse kinetics are not established.

### New preparation-specific primary evidence

evidence: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

Marburg eight-subunit identification and explicit provenance/assumed mass for the cofactor statement. No new independent metal assay, localized FeS cluster or DeltaH identity established.

### New preparation-specific primary evidence

evidence: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

Direct CoM-dependent22Na uptake and ionophore controls in reconstituted M.mazei Go1DSM3647 proteoliposomes. Temperature-dependent measured coupling ratios support transport but not an exact universal coefficient or nativeDeltaH equivalence.

## Findings

### mch-direction: Resolve mch direction

major / open / confirmed; issue key: methanogenesis-from-h2-and-co2-20261212-mch-direction.

The 1985 web-rendered primary text supports cyclization in a cell fraction, narrowing the reaction-direction gap. Exact native activities ENZRXN-662 and ENZRXN-4121 still declare hydrolysis; the retained 1986 purified Delta H results also measure hydrolysis. Cell-fraction evidence does not resolve exact protein/strain mapping or purified reverse kinetics. Original 1985 PDF, figure pixels and OCR-ambiguous quantitative rates remain unverified. No new catalyst assignment or transfer of hydrolysis regulation is made.

### mtr-cofactor-strain: Resolve mtr cofactor strain

major / open / confirmed; issue key: methanogenesis-from-h2-and-co2-20261212-mtr-cofactor-strain.

The native activity lists FeS plus cobamide while complex prose states only cobamide. Both1993 and1995 full originals now have recorded inspections. The1995 paper establishes eight distinct Marburg subunits but its8Fe/8S statement cites1993 with an assumed160kDa enzyme mass; it is not an independent measurement or direct cluster localization. Exact native DeltaH equivalence and conflicting cofactor descriptions remain unresolved; the sodium-transport ratio of that exact native enzyme is not established. The1996 M.mazei Go1 reconstitution paper now supplies direct transport evidence at its own preparation scope, with1.70+/-0.25 at21C and0.7-0.8 at37C. It does not resolve exact nativeDeltaH equivalence or the cofactor conflict.

## Recommended Actions And Acceptance Checks

### resolve-mch-direction

Acquire the original 1985 paper and verify its page images, quantitative reverse assay and preparation lineage; reconcile this cell-fraction result with the exact native hydrolytic activities and purified Delta H enzyme. Keep AM1 bacterial C1 metabolism and hydrolysis-specific regulations distinct.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

### resolve-mtr-cofactor-strain

Reconcile exact historical/native strain and component identities using matched later cofactor and transport experiments. Retain the newly read1995 mass-normalization context; do not count it as an independent FeS assay or infer cluster location from absent sequence motifs.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:METHANOGENESIS-PWY; exact MetaCyc material/activity/regulation objects and retained issuing protein identities; native-chemistry-reading-receipt.json; edge-native-source-reading-receipt.json; baseline-record-reading-receipt.json; authority-additions.json | supports | The complete hydrogen-route native baseline and generated projection were read. Its selected assertions were replayed within the 338-assertion two-record source audit. This target encodes 30 material and 27 assembly coefficients; 16 unspecified component counts remain unset. |
| primary | https://doi.org/10.1128/jb.168.3.1372-1377.1986; https://doi.org/10.1111/j.1432-1033.1993.tb17792.x; PMID-specific reading receipts and edge locators | supports | The prior 1986 Delta H hydrolysis and 1993 Marburg preparation evidence is supplemented by 1985 cell-fraction cyclization text, the complete original 1995 Marburg eight-subunit paper and the complete 1996 M. mazei Go1 transport paper with page images. Different strains, preparations and assay directions remain distinct; the latter experiments do not identify the native Delta H enzyme or reconcile the cofactor conflict. |
| projection | data/pathways/methanogenesis-from-h2-and-co2.yaml; pages/records/MetaCyc_METHANOGENESIS-PWY.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 125 target edges, all 57 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methanogenesis-hydrogen-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| mch-followup | PMID:4062290; DOI:10.1016/0003-9861(85)90227-9; Printed pp.431–435 and 438, web-rendered text; short quotation and bounded summary retained in a derived note with original PubMed XML and OpenAlex metadata. | supports | Qualitative reaction reversibility is supported at cell-fraction scope. Original PDF/figure inspection, exact strain/allele mapping and purified reverse kinetics are not established. |
| mtr1995-followup | PMID:7737157; DOI:10.1111/j.1432-1033.1995.0640m.x; Complete original printed640–648 and all page images; particularly Methods641, Figure2 and Discussion646. | supports | Marburg eight-subunit identification and explicit provenance/assumed mass for the cofactor statement. No new independent metal assay, localized FeS cluster or DeltaH identity established. |
| mtr1996-transport | PMID:8774736; DOI:10.1111/j.1432-1033.1996.0857u.x; Original printed857-864 and all page images, particularly Methods858-859, Figures2-3 and Results862. | supports | Direct CoM-dependent22Na uptake and ionophore controls in reconstituted M.mazei Go1DSM3647 proteoliposomes. Temperature-dependent measured coupling ratios support transport but not an exact universal coefficient or nativeDeltaH equivalence. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Final scientific assessment must be saved only after maintained application, generated projection reading, required gates and full suite.
- Some historical primary methods and exact alleles remain unverified; no universal taxon or full-route flux claim is made.
- Generic carrier classes and occurrence-specific compartments prevent an unsupported universal atom-resolved pathway net.
- Three newly selected full primary sources do not constitute an independent reread of all older primary studies.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Original 1985 PDF/figure pixels, OCR-ambiguous rates and exact native reverse-activity identity remain unverified.
- M. mazei Go1 transport measurements do not establish exact Delta H equivalence, universal sodium stoichiometry or the conflicting native cofactor assignments.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: 'Hydrogen/CO2 methanogenesis: hydrolysis regulation and Mtr preparation limits'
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
summary: The125-edge candidate adds scoped Mch reversibility, corrects historical
  Mtr cofactor provenance and supplies direct M.mazei proteoliposome sodium-transport
  evidence with measured temperature-dependent ratios. All triples and source coefficients
  remain unchanged. Exact Mch catalyst assignment and native Mtr strain/cofactor reconciliation
  remain open.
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
  - path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    sha256: 5d863de0aff7a9bd0178edc36f566c0b9c51a2e7f9db1a428a652ab1216b46ba
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261214T001121Z-methanogenesis-hydrogen-causal-graph/review.yaml
    sha256: 028b84e21a4b5082bb1aeb5999e132c9cbcefa60a445a4a486c0bd96fc511309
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
- target_id: MetaCyc:METHANOGENESIS-PWY
  path: data/pathways/methanogenesis-from-h2-and-co2.yaml
  label: methanogenesis from H2 and CO2
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:METHANOGENESIS-PWY
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  summary: No whitespace errors.
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:METHANOGENESIS-PWY; exact MetaCyc material/activity/regulation
    objects and retained issuing protein identities
  locator: native-chemistry-reading-receipt.json; edge-native-source-reading-receipt.json;
    baseline-record-reading-receipt.json; authority-additions.json
  summary: The complete hydrogen-route native baseline and generated projection were
    read. Its selected assertions were replayed within the 338-assertion two-record
    source audit. This target encodes 30 material and 27 assembly coefficients; 16
    unspecified component counts remain unset.
  accessed_at: '2026-12-14T00:11:21Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1128/jb.168.3.1372-1377.1986; https://doi.org/10.1111/j.1432-1033.1993.tb17792.x
  locator: PMID-specific reading receipts and edge locators
  summary: The prior 1986 Delta H hydrolysis and 1993 Marburg preparation evidence
    is supplemented by 1985 cell-fraction cyclization text, the complete original
    1995 Marburg eight-subunit paper and the complete 1996 M. mazei Go1 transport
    paper with page images. Different strains, preparations and assay directions remain
    distinct; the latter experiments do not identify the native Delta H enzyme or
    reconcile the cofactor conflict.
  accessed_at: '2026-12-14T03:39:00.778853Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/methanogenesis-from-h2-and-co2.yaml; pages/records/MetaCyc_METHANOGENESIS-PWY.html
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 125 target edges,
    all 57 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methanogenesis-hydrogen-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T00:11:21Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: mch-followup
  kind: primary_source
  reference: PMID:4062290; DOI:10.1016/0003-9861(85)90227-9
  locator: Printed pp.431–435 and 438, web-rendered text; short quotation and bounded
    summary retained in a derived note with original PubMed XML and OpenAlex metadata.
  accessed_at: '2026-12-14T03:08:12.209251Z'
  support: supports
  summary: Qualitative reaction reversibility is supported at cell-fraction scope.
    Original PDF/figure inspection, exact strain/allele mapping and purified reverse
    kinetics are not established.
- evidence_id: mtr1995-followup
  kind: primary_source
  reference: PMID:7737157; DOI:10.1111/j.1432-1033.1995.0640m.x
  locator: Complete original printed640–648 and all page images; particularly Methods641,
    Figure2 and Discussion646.
  accessed_at: '2026-12-14T03:17:42.648832Z'
  support: supports
  summary: Marburg eight-subunit identification and explicit provenance/assumed mass
    for the cofactor statement. No new independent metal assay, localized FeS cluster
    or DeltaH identity established.
- evidence_id: mtr1996-transport
  kind: primary_source
  reference: PMID:8774736; DOI:10.1111/j.1432-1033.1996.0857u.x
  locator: Original printed857-864 and all page images, particularly Methods858-859,
    Figures2-3 and Results862.
  accessed_at: '2026-12-14T03:39:00.778853Z'
  support: supports
  summary: Direct CoM-dependent22Na uptake and ionophore controls in reconstituted
    M.mazei Go1DSM3647 proteoliposomes. Temperature-dependent measured coupling ratios
    support transport but not an exact universal coefficient or nativeDeltaH equivalence.
assessments:
- assessment_id: native-chemistry
  area: graph
  topic: Material occurrences and explicit assembly multiplicities
  outcome: supported
  summary: Typed coefficients reproduce exact selected source occurrences; unspecified
    component counts and generic molecular classes are retained without invented stoichiometry
    or exact identities.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- assessment_id: primary-scope
  area: evidence
  topic: Preparation-specific evidence and bounded causal interpretation
  outcome: supported
  summary: Mch reverse-direction evidence is limited to a cell fraction; exact native
    catalyst identity remains unresolved. The 1995 8Fe/8S statement reuses 1993 data
    with an assumed 160 kDa enzyme mass. Direct CoM-dependent sodium uptake and ionophore
    controls were measured in M. mazei Go1 proteoliposomes, with temperature-dependent
    ratios; these are not universal native Delta H transport coefficients.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The final maintained page and KGX export preserve all 125 target edges,
    all 57 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  evidence_ids:
  - projection
- assessment_id: mch-followup
  area: evidence
  topic: New preparation-specific primary evidence
  outcome: supported
  summary: Qualitative reaction reversibility is supported at cell-fraction scope.
    Original PDF/figure inspection, exact strain/allele mapping and purified reverse
    kinetics are not established.
  evidence_ids:
  - mch-followup
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- assessment_id: mtr1995-followup
  area: evidence
  topic: New preparation-specific primary evidence
  outcome: supported
  summary: Marburg eight-subunit identification and explicit provenance/assumed mass
    for the cofactor statement. No new independent metal assay, localized FeS cluster
    or DeltaH identity established.
  evidence_ids:
  - mtr1995-followup
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- assessment_id: mtr1996-transport
  area: evidence
  topic: New preparation-specific primary evidence
  outcome: supported
  summary: Direct CoM-dependent22Na uptake and ionophore controls in reconstituted
    M.mazei Go1DSM3647 proteoliposomes. Temperature-dependent measured coupling ratios
    support transport but not an exact universal coefficient or nativeDeltaH equivalence.
  evidence_ids:
  - mtr1996-transport
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
findings:
- finding_id: mch-direction
  issue_key: methanogenesis-from-h2-and-co2-20261212-mch-direction
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve mch direction
  description: The 1985 web-rendered primary text supports cyclization in a cell fraction,
    narrowing the reaction-direction gap. Exact native activities ENZRXN-662 and ENZRXN-4121
    still declare hydrolysis; the retained 1986 purified Delta H results also measure
    hydrolysis. Cell-fraction evidence does not resolve exact protein/strain mapping
    or purified reverse kinetics. Original 1985 PDF, figure pixels and OCR-ambiguous
    quantitative rates remain unverified. No new catalyst assignment or transfer of
    hydrolysis regulation is made.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  field_paths:
  - mechanistic_edges[native-ne003]
  - mechanistic_edges[native-ne049]
  - mechanistic_edges[native-ne122]
  - mechanistic_edges[native-ne124]
  - mechanistic_edges[native-ne125]
  - mechanistic_edges[native-ne024]
  - mechanistic_edges[native-ne027]
  evidence_ids:
  - native
  - primary
  - mch-followup
  normalization_reason: Reaction-direction evidence has improved, but preparation
    and source-activity identity remain unresolved; the existing finding is continued
    with its narrower remaining scope.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001121Z-methanogenesis-hydrogen-causal-graph
    finding_id: mch-direction
- finding_id: mtr-cofactor-strain
  issue_key: methanogenesis-from-h2-and-co2-20261212-mtr-cofactor-strain
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve mtr cofactor strain
  description: The native activity lists FeS plus cobamide while complex prose states
    only cobamide. Both1993 and1995 full originals now have recorded inspections.
    The1995 paper establishes eight distinct Marburg subunits but its8Fe/8S statement
    cites1993 with an assumed160kDa enzyme mass; it is not an independent measurement
    or direct cluster localization. Exact native DeltaH equivalence and conflicting
    cofactor descriptions remain unresolved; the sodium-transport ratio of that exact
    native enzyme is not established. The1996 M.mazei Go1 reconstitution paper now
    supplies direct transport evidence at its own preparation scope, with1.70+/-0.25
    at21C and0.7-0.8 at37C. It does not resolve exact nativeDeltaH equivalence or
    the cofactor conflict.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  field_paths:
  - mechanistic_edges[native-ne052]
  - mechanistic_edges[native-ne107]
  - mechanistic_edges[native-ne108]
  - mechanistic_edges[native-ne123]
  evidence_ids:
  - native
  - primary
  - mtr1995-followup
  - mtr1996-transport
  normalization_reason: Original1995 reading resolves the attribution/normalization
    gap, while exact strain mapping and the cofactor conflict remain open under the
    existing finding head.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001121Z-methanogenesis-hydrogen-causal-graph
    finding_id: mtr-cofactor-strain
actions:
- action_id: resolve-mch-direction
  description: Acquire the original 1985 paper and verify its page images, quantitative
    reverse assay and preparation lineage; reconcile this cell-fraction result with
    the exact native hydrolytic activities and purified Delta H enzyme. Keep AM1 bacterial
    C1 metabolism and hydrolysis-specific regulations distinct.
  finding_ids:
  - mch-direction
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    role: maintained pathway record
  acceptance_checks:
  - Use inspected primary methods/results with exact organism and construct context.
  - Retain contradictory evidence and source history until the conflict is resolved.
  - Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from
    source association alone.
- action_id: resolve-mtr-cofactor-strain
  description: Reconcile exact historical/native strain and component identities using
    matched later cofactor and transport experiments. Retain the newly read1995 mass-normalization
    context; do not count it as an independent FeS assay or infer cluster location
    from absent sequence motifs.
  finding_ids:
  - mtr-cofactor-strain
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    role: maintained pathway record
  acceptance_checks:
  - Use inspected primary methods/results with exact organism and construct context.
  - Retain contradictory evidence and source history until the conflict is resolved.
  - Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from
    source association alone.
limitations:
- Agent self-review, not independent or human approval.
- Final scientific assessment must be saved only after maintained application, generated
  projection reading, required gates and full suite.
- Some historical primary methods and exact alleles remain unverified; no universal
  taxon or full-route flux claim is made.
- Generic carrier classes and occurrence-specific compartments prevent an unsupported
  universal atom-resolved pathway net.
- Three newly selected full primary sources do not constitute an independent reread
  of all older primary studies.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Original 1985 PDF/figure pixels, OCR-ambiguous rates and exact native reverse-activity
  identity remain unverified.
- M. mazei Go1 transport measurements do not establish exact Delta H equivalence,
  universal sodium stoichiometry or the conflicting native cofactor assignments.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T001121Z-methanogenesis-hydrogen-causal-graph
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
