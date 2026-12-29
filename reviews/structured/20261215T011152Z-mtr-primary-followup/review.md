# Scientific successor review of methanogenesis from H2 and CO2

- Review: 20261215T011152Z-mtr-primary-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T01:11:45.802689Z
- Finished UTC: 2026-12-15T01:11:52.320725Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 125-edge methanogenesis graph adds 1994 Marburg methyl-transfer and sodium-stimulation evidence with separate preparation and corrinoid-state contexts. Earlier Mch direction and M. mazei transport evidence remain scoped. Exact native Mch assignment and DeltaH Mtr strain/cofactor reconciliation remain unresolved.

## Scope And Provenance

Complete current microbial record and generated projection; source-specific followup and explicit predecessor finding reassessment.

Selection: One exact record from the thirteen applied primary-evidence followups.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 825efba96231630de7b4173074d13bceb224ada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:METHANOGENESIS-PWY | data/pathways/methanogenesis-from-h2-and-co2.yaml | maintained | methanogenesis from H2 and CO2 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:METHANOGENESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:METHANOGENESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx | passed | True | MetaCyc:METHANOGENESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:METHANOGENESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:METHANOGENESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:METHANOGENESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:METHANOGENESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:METHANOGENESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:METHANOGENESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just test | passed | True | MetaCyc:METHANOGENESIS-PWY | 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49) |
| git diff --check | passed | True | MetaCyc:METHANOGENESIS-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Current microbial pathway and source-scoped causal representation

graph: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

The 125-edge methanogenesis graph adds 1994 Marburg methyl-transfer and sodium-stimulation evidence with separate preparation and corrinoid-state contexts. Earlier Mch direction and M. mazei transport evidence remain scoped. Exact native Mch assignment and DeltaH Mtr strain/cofactor reconciliation remain unresolved.

### Followup experiments, identity and preparation limits

evidence: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

The 1994 Marburg study provides sodium-dependent methyl-transfer and corrinoid-state experiments with distinct purity/preparation contexts. It does not supply functional transport reconstitution or an exact DeltaH protein/cofactor mapping.

### Finding disposition and remaining scientific limits

completeness: concern. Targets: MetaCyc:METHANOGENESIS-PWY.

Continue both Mch-direction and Mtr-cofactor/strain findings, retaining the earlier 1985, 1995 and 1996 evidence improvements. Do not transfer Marburg sodium stimulation or Methanosarcina transport stoichiometry to the exact native DeltaH assignment.

### Native and generated agreement

representation: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

Complete final projection reading and all target edge comparisons preserve the current biological assertions and their qualifications.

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
| native | MetaCyc:METHANOGENESIS-PWY; exact MetaCyc material/activity/regulation objects and retained issuing protein identities; native-chemistry-reading-receipt.json; edge-native-source-reading-receipt.json; baseline-record-reading-receipt.json; authority-additions.json | supports | Historical observation preserved from predecessor 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup: The complete hydrogen-route native baseline and generated projection were read. Its selected assertions were replayed within the 338-assertion two-record source audit. This target encodes 30 material and 27 assembly coefficients; 16 unspecified component counts remain unset. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| primary | https://doi.org/10.1128/jb.168.3.1372-1377.1986; https://doi.org/10.1111/j.1432-1033.1993.tb17792.x; PMID-specific reading receipts and edge locators | supports | Historical observation preserved from predecessor 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup: The prior 1986 Delta H hydrolysis and 1993 Marburg preparation evidence is supplemented by 1985 cell-fraction cyclization text, the complete original 1995 Marburg eight-subunit paper and the complete 1996 M. mazei Go1 transport paper with page images. Different strains, preparations and assay directions remain distinct; the latter experiments do not identify the native Delta H enzyme or reconcile the cofactor conflict. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| projection | data/pathways/methanogenesis-from-h2-and-co2.yaml; pages/records/MetaCyc_METHANOGENESIS-PWY.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | Historical observation preserved from predecessor 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup: The final maintained page and KGX export preserve all 125 target edges, all 57 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methanogenesis-hydrogen-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Historical observation preserved from predecessor 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup: Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| mch-followup | PMID:4062290; DOI:10.1016/0003-9861(85)90227-9; Printed pp.431–435 and 438, web-rendered text; short quotation and bounded summary retained in a derived note with original PubMed XML and OpenAlex metadata. | supports | Historical observation preserved from predecessor 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup: Qualitative reaction reversibility is supported at cell-fraction scope. Original PDF/figure inspection, exact strain/allele mapping and purified reverse kinetics are not established. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| mtr1995-followup | PMID:7737157; DOI:10.1111/j.1432-1033.1995.0640m.x; Complete original printed640–648 and all page images; particularly Methods641, Figure2 and Discussion646. | supports | Historical observation preserved from predecessor 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup: Marburg eight-subunit identification and explicit provenance/assumed mass for the cofactor statement. No new independent metal assay, localized FeS cluster or DeltaH identity established. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| mtr1996-transport | PMID:8774736; DOI:10.1111/j.1432-1033.1996.0857u.x; Original printed857-864 and all page images, particularly Methods858-859, Figures2-3 and Results862. | supports | Historical observation preserved from predecessor 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup: Direct CoM-dependent22Na uptake and ionophore controls in reconstituted M.mazei Go1DSM3647 proteoliposomes. Temperature-dependent measured coupling ratios support transport but not an exact universal coefficient or nativeDeltaH equivalence. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| current-native | data/pathways/methanogenesis-from-h2-and-co2.yaml; Complete applied native record, including all participants, reactions, edge evidence, source references and qualifiers. | supports | The current record has 125 edges and 151 references. Exact final inputs were inspected; new claims retain the source and preparation limits documented in the current curation report. |
| current-followup | research/causal_graphs/2026-12-10/final-primary-followups-curation.json; The mtr record, exact source-specific candidate and primary-evidence bindings; corresponding native edge and nested-mechanism evidence locators. | supports | The 1994 Marburg study provides sodium-dependent methyl-transfer and corrinoid-state experiments with distinct purity/preparation contexts. It does not supply functional transport reconstitution or an exact DeltaH protein/cofactor mapping. |
| current-projection | Final generated page and KGX export for MetaCyc:METHANOGENESIS-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json | supports | The full candidate projection and all final residual changes and new history were read. Final edge endpoints, predicates, coefficients, references, evidence and qualifiers agree with the native record. |
| predecessor-lineage | reviews/structured/20261214T120535Z-mch-mtr-transport-evidence-evidence-followup/review.yaml; Exact immutable predecessor and its linked finding history. | context_only | Continue both Mch-direction and Mtr-cofactor/strain findings, retaining the earlier 1985, 1995 and 1996 evidence improvements. Do not transfer Marburg sodium stimulation or Methanosarcina transport stoichiometry to the exact native DeltaH assignment. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Some historical primary methods and exact alleles remain unverified; no universal taxon or full-route flux claim is made.
- Generic carrier classes and occurrence-specific compartments prevent an unsupported universal atom-resolved pathway net.
- The current 1994 Marburg study and retained earlier reading receipts do not constitute an independent reread of every historical primary study.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Original 1985 PDF/figure pixels, OCR-ambiguous rates and exact native reverse-activity identity remain unverified.
- M. mazei Go1 transport measurements do not establish exact Delta H equivalence, universal sodium stoichiometry or the conflicting native cofactor assignments.
- Inherited evidence entries retain their original inspection dates and describe predecessor observations. Current native and followup entries identify the changed representation; historical counts and access statements are not asserted as current facts.
- Continue both Mch-direction and Mtr-cofactor/strain findings, retaining the earlier 1985, 1995 and 1996 evidence improvements. Do not transfer Marburg sodium stimulation or Methanosarcina transport stoichiometry to the exact native DeltaH assignment.
- The native correction and fresh full verification precede this assessment. This document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T011152Z-mtr-primary-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of methanogenesis from H2 and CO2
started_at: '2026-12-15T01:11:45.802689Z'
finished_at: '2026-12-15T01:11:52.320725Z'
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
summary: The 125-edge methanogenesis graph adds 1994 Marburg methyl-transfer and sodium-stimulation
  evidence with separate preparation and corrinoid-state contexts. Earlier Mch direction
  and M. mazei transport evidence remain scoped. Exact native Mch assignment and DeltaH
  Mtr strain/cofactor reconciliation remain unresolved.
source:
  git_revision: 825efba96231630de7b4173074d13bceb224ada7
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: db56ff7ab31244928e68075cc7f43fbff4e1bae2a436459ab84ed878b4e26fac
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 9e62dcdfb3e1d9453bceecf37abbf5e9d9eeaab5582d6b8e05226c0aea42ea7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d17d8449012eff692edff30ac44decb859bca9e4b961d6c96f9fe408e7d5612a
    role: context
  - path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    sha256: ddb954858929c2a7f9226dea66d3cadeba564d0618fdbc331cd68d1fd91e2fb5
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
    sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
    role: context
  - path: reviews/structured/20261214T120535Z-mch-mtr-transport-evidence-evidence-followup/review.yaml
    sha256: 58ed240a48b6ab142b452fe6b9b1fc77cea5bcbf32d6945276a9de36a7ac7b95
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: bb3b43f2ec8d7129f26faae8faeffd2311cda490ad380052c971323de12d26af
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
  description: Complete current microbial record and generated projection; source-specific
    followup and explicit predecessor finding reassessment.
  selection: One exact record from the thirteen applied primary-evidence followups.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:METHANOGENESIS-PWY
checks:
- check_id: gate-1
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49)
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:METHANOGENESIS-PWY; exact MetaCyc material/activity/regulation
    objects and retained issuing protein identities
  locator: native-chemistry-reading-receipt.json; edge-native-source-reading-receipt.json;
    baseline-record-reading-receipt.json; authority-additions.json
  summary: 'Historical observation preserved from predecessor 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup:
    The complete hydrogen-route native baseline and generated projection were read.
    Its selected assertions were replayed within the 338-assertion two-record source
    audit. This target encodes 30 material and 27 assembly coefficients; 16 unspecified
    component counts remain unset. The current followup assessment below supersedes
    any changed source availability, counts or mechanistic scope.'
  accessed_at: '2026-12-14T00:11:21Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1128/jb.168.3.1372-1377.1986; https://doi.org/10.1111/j.1432-1033.1993.tb17792.x
  locator: PMID-specific reading receipts and edge locators
  summary: 'Historical observation preserved from predecessor 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup:
    The prior 1986 Delta H hydrolysis and 1993 Marburg preparation evidence is supplemented
    by 1985 cell-fraction cyclization text, the complete original 1995 Marburg eight-subunit
    paper and the complete 1996 M. mazei Go1 transport paper with page images. Different
    strains, preparations and assay directions remain distinct; the latter experiments
    do not identify the native Delta H enzyme or reconcile the cofactor conflict.
    The current followup assessment below supersedes any changed source availability,
    counts or mechanistic scope.'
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
  summary: 'Historical observation preserved from predecessor 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup:
    The final maintained page and KGX export preserve all 125 target edges, all 57
    declared coefficients, exact evidence, endpoint qualifiers and reference metadata.
    Every final projection change was inspected. These representation checks do not
    close the separately stated scientific gaps. The current followup assessment below
    supersedes any changed source availability, counts or mechanistic scope.'
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methanogenesis-hydrogen-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T00:11:21Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup:
    Selected evidence files and truthful provenance are retained. A pending Drive
    publication is not claimed as shared availability. The current followup assessment
    below supersedes any changed source availability, counts or mechanistic scope.'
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
  summary: 'Historical observation preserved from predecessor 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup:
    Qualitative reaction reversibility is supported at cell-fraction scope. Original
    PDF/figure inspection, exact strain/allele mapping and purified reverse kinetics
    are not established. The current followup assessment below supersedes any changed
    source availability, counts or mechanistic scope.'
- evidence_id: mtr1995-followup
  kind: primary_source
  reference: PMID:7737157; DOI:10.1111/j.1432-1033.1995.0640m.x
  locator: Complete original printed640–648 and all page images; particularly Methods641,
    Figure2 and Discussion646.
  accessed_at: '2026-12-14T03:17:42.648832Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup:
    Marburg eight-subunit identification and explicit provenance/assumed mass for
    the cofactor statement. No new independent metal assay, localized FeS cluster
    or DeltaH identity established. The current followup assessment below supersedes
    any changed source availability, counts or mechanistic scope.'
- evidence_id: mtr1996-transport
  kind: primary_source
  reference: PMID:8774736; DOI:10.1111/j.1432-1033.1996.0857u.x
  locator: Original printed857-864 and all page images, particularly Methods858-859,
    Figures2-3 and Results862.
  accessed_at: '2026-12-14T03:39:00.778853Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup:
    Direct CoM-dependent22Na uptake and ionophore controls in reconstituted M.mazei
    Go1DSM3647 proteoliposomes. Temperature-dependent measured coupling ratios support
    transport but not an exact universal coefficient or nativeDeltaH equivalence.
    The current followup assessment below supersedes any changed source availability,
    counts or mechanistic scope.'
- evidence_id: current-native
  kind: record_content
  reference: data/pathways/methanogenesis-from-h2-and-co2.yaml
  locator: Complete applied native record, including all participants, reactions,
    edge evidence, source references and qualifiers.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: ddb954858929c2a7f9226dea66d3cadeba564d0618fdbc331cd68d1fd91e2fb5
  summary: The current record has 125 edges and 151 references. Exact final inputs
    were inspected; new claims retain the source and preparation limits documented
    in the current curation report.
- evidence_id: current-followup
  kind: record_content
  reference: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
  locator: The mtr record, exact source-specific candidate and primary-evidence bindings;
    corresponding native edge and nested-mechanism evidence locators.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
  summary: The 1994 Marburg study provides sodium-dependent methyl-transfer and corrinoid-state
    experiments with distinct purity/preparation contexts. It does not supply functional
    transport reconstitution or an exact DeltaH protein/cofactor mapping.
- evidence_id: current-projection
  kind: record_content
  reference: Final generated page and KGX export for MetaCyc:METHANOGENESIS-PWY
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  summary: The full candidate projection and all final residual changes and new history
    were read. Final edge endpoints, predicates, coefficients, references, evidence
    and qualifiers agree with the native record.
- evidence_id: predecessor-lineage
  kind: record_content
  reference: reviews/structured/20261214T120535Z-mch-mtr-transport-evidence-evidence-followup/review.yaml
  locator: Exact immutable predecessor and its linked finding history.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: context_only
  snapshot_sha256: 58ed240a48b6ab142b452fe6b9b1fc77cea5bcbf32d6945276a9de36a7ac7b95
  summary: Continue both Mch-direction and Mtr-cofactor/strain findings, retaining
    the earlier 1985, 1995 and 1996 evidence improvements. Do not transfer Marburg
    sodium stimulation or Methanosarcina transport stoichiometry to the exact native
    DeltaH assignment.
assessments:
- assessment_id: current-scope
  area: graph
  topic: Current microbial pathway and source-scoped causal representation
  outcome: supported
  summary: The 125-edge methanogenesis graph adds 1994 Marburg methyl-transfer and
    sodium-stimulation evidence with separate preparation and corrinoid-state contexts.
    Earlier Mch direction and M. mazei transport evidence remain scoped. Exact native
    Mch assignment and DeltaH Mtr strain/cofactor reconciliation remain unresolved.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  evidence_ids:
  - current-native
  - current-followup
  - predecessor-lineage
- assessment_id: current-evidence
  area: evidence
  topic: Followup experiments, identity and preparation limits
  outcome: supported
  summary: The 1994 Marburg study provides sodium-dependent methyl-transfer and corrinoid-state
    experiments with distinct purity/preparation contexts. It does not supply functional
    transport reconstitution or an exact DeltaH protein/cofactor mapping.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  evidence_ids:
  - current-followup
  - current-native
- assessment_id: remaining-scope
  area: completeness
  topic: Finding disposition and remaining scientific limits
  outcome: concern
  summary: Continue both Mch-direction and Mtr-cofactor/strain findings, retaining
    the earlier 1985, 1995 and 1996 evidence improvements. Do not transfer Marburg
    sodium stimulation or Methanosarcina transport stoichiometry to the exact native
    DeltaH assignment.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  evidence_ids:
  - current-followup
  - predecessor-lineage
  - current-native
- assessment_id: current-projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: Complete final projection reading and all target edge comparisons preserve
    the current biological assertions and their qualifications.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  evidence_ids:
  - current-projection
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
  - current-native
  - current-followup
  - predecessor-lineage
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup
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
  - current-native
  - current-followup
  - predecessor-lineage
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup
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
- Some historical primary methods and exact alleles remain unverified; no universal
  taxon or full-route flux claim is made.
- Generic carrier classes and occurrence-specific compartments prevent an unsupported
  universal atom-resolved pathway net.
- The current 1994 Marburg study and retained earlier reading receipts do not constitute
  an independent reread of every historical primary study.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Original 1985 PDF/figure pixels, OCR-ambiguous rates and exact native reverse-activity
  identity remain unverified.
- M. mazei Go1 transport measurements do not establish exact Delta H equivalence,
  universal sodium stoichiometry or the conflicting native cofactor assignments.
- Inherited evidence entries retain their original inspection dates and describe predecessor
  observations. Current native and followup entries identify the changed representation;
  historical counts and access statements are not asserted as current facts.
- Continue both Mch-direction and Mtr-cofactor/strain findings, retaining the earlier
  1985, 1995 and 1996 evidence improvements. Do not transfer Marburg sodium stimulation
  or Methanosarcina transport stoichiometry to the exact native DeltaH assignment.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T120535Z-mch-mtr-transport-evidence-evidence-followup
  relationship: Scientific successor retaining every prior finding and its exact lineage.
notes:
- The native correction and fresh full verification precede this assessment. This
  document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.
```
