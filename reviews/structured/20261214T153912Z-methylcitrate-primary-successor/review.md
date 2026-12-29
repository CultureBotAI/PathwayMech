# Scientific successor review of methylcitrate primary preparation evidence

- Review: 20261214T153912Z-methylcitrate-primary-successor
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T14:51:26Z
- Finished UTC: 2026-12-14T15:39:12Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Three existing edges in the 41-edge graph gain primary support for 2017 experimental constructs and stereochemical context, and for a preparation-specific 1993 PrpC dimer inference. Full historical/current sequence equivalence, absolute methylcitrate configuration and a universal PrpD metal requirement remain unestablished.

## Scope And Provenance

Complete maintained microbial pathway and generated projection, with exact-source reuse and the bounded primary preparation/assembly update.

Selection: One exact microbial pathway from the285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 5164470b8112e0a604021635dc68dc2b25f379b5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-42 | data/pathways/2-methylcitrate-cycle-i.yaml | maintained | 2-methylcitrate cycle I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T14:27:02.183010+00:00. Scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T14:27:52.533874+00:00. Scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/ready-methylcitrate-followup-20261214/kgx | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T14:28:41.742135+00:00. Scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T14:28:42.234779+00:00. Scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T14:29:44.180891+00:00. Scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T14:30:39.457545+00:00. Scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T14:30:56.259911+00:00. Scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T14:33:00.975850+00:00. Scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T14:38:35.808178+00:00. Scientific support is assessed separately. |
| just test | passed | True | MetaCyc:PWY0-42 | ========== 8341 passed, 3 skipped, 22 warnings in 2842.85s (0:47:22) =========== |
| git diff --check | passed | True | MetaCyc:PWY0-42 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY0-42.

Six reviewed K-12 reference proteins and all thirteen native frames were inspected. Native W3350 PrpB/AcnB, TOP10 N-terminal His-tagged PrpB, tagged PrpD and W3110/JRG3259 PrpD preparations retain their separate scope. Source organism annotations were removed from assay_taxon fields. Current accessions do not establish full historical construct sequence identity.

### Material chemistry and pathway direction

graph: supported. Targets: MetaCyc:PWY0-42.

All forty-one baseline edges have explicit dispositions. The generic methylcitrate intermediates are not equated with stereospecific children. Rhea family directions and ChEBI ionic balances were replayed. Ten of thirteen freshly retrieved native frames exactly match historical hashes, including PWY0-42; three protein frames differ and are treated as current inspected objects. Four source mappings are unchanged.

### Bounded primary causal evidence

evidence: supported. Targets: MetaCyc:PWY0-42.

Complete original PMID11422389 and PMID12473114 scientific bodies, methods, tables and original figures were inspected. These support the tested PrpB assembly/activity and PrpD/AcnB coupled conversion. The complete PMID11782506 scientific body reports a distinct PrpD preparation with incompletely characterized products and disputed iron-sulfur interpretation. PMID22834299 abstract and reviewed IDA annotations provide bounded PrpE activation support; Acs propionate activity is not inferred from its acetate-only catalytic annotation.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PWY0-42.

Complete maintained record and candidate read through exact baseline/delta bindings:24participants,5reactions,41edges,23coefficients,37references and4source mappings. Only three existing evidence-bearing edges and their references changed; all earlier biological limitations remain explicit.

### Unresolved primary and preparation scope

evidence: unknown. Targets: MetaCyc:PWY0-42.

PrpE full Methods, PMID12706720 full text and some historical exact donor/construct sequences remain unavailable. The two PrpD reports differ in preparation and iron-sulfur interpretation; no constitutive cluster requirement is inferred. The absolute configuration of the generic methylcitrate intermediate is not resolved by these source objects. Database localization, cofactor and some alternative activation annotations retain their evidence tier. The 2001 PrpD original figure assets could not be retrieved.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-42.

The selected generated components and graph export preserve the curated biological and experimental scope.

### Source representation and unchanged biological scope

evidence: supported. Targets: MetaCyc:PWY0-42.

Three primary abstract paraphrases become short exact quotations with precise locations. All 41 triples, generic stereochemistry and preparation qualifications are preserved.

### Source-specific construct and assembly support

evidence: supported. Targets: MetaCyc:PWY0-42.

Three existing edges in the 41-edge graph gain primary support for 2017 experimental constructs and stereochemical context, and for a preparation-specific 1993 PrpC dimer inference. Full historical/current sequence equivalence, absolute methylcitrate configuration and a universal PrpD metal requirement remain unestablished.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY0-42 and twelve selected native frames; Rhea142; ChEBI255; six reviewed UniProtKB entries; Complete selected original source objects and pinned source replay. | supports | All forty-one baseline edges have explicit dispositions. The generic methylcitrate intermediates are not equated with stereospecific children. Rhea family directions and ChEBI ionic balances were replayed. Ten of thirteen freshly retrieved native frames exactly match historical hashes, including PWY0-42; three protein frames differ and are treated as current inspected objects. Four source mappings are unchanged. |
| identity | MetaCyc:PWY0-42 and twelve selected native frames; Rhea142; ChEBI255; six reviewed UniProtKB entries; Complete selected original source objects and pinned source replay. | supports | Six reviewed K-12 reference proteins and all thirteen native frames were inspected. Native W3350 PrpB/AcnB, TOP10 N-terminal His-tagged PrpB, tagged PrpD and W3110/JRG3259 PrpD preparations retain their separate scope. Source organism annotations were removed from assay_taxon fields. Current accessions do not establish full historical construct sequence identity. |
| primary | PMID:11422389; PMID:12473114; PMID:11782506; PMID:22834299; Original Wiley PDFs, all selected figures/tables and Methods; attributed primary-page transcription for PMID11782506; original Europe PMC abstract for PMID22834299. | supports | Complete original PMID11422389 and PMID12473114 scientific bodies, methods, tables and original figures were inspected. These support the tested PrpB assembly/activity and PrpD/AcnB coupled conversion. The complete PMID11782506 scientific body reports a distinct PrpD preparation with incompletely characterized products and disputed iron-sulfur interpretation. PMID22834299 abstract and reviewed IDA annotations provide bounded PrpE activation support; Acs propionate activity is not inferred from its acetate-only catalytic annotation. |
| boundaries | PMID:11422389; PMID:12473114; PMID:11782506; PMID:22834299; Original Wiley PDFs, all selected figures/tables and Methods; attributed primary-page transcription for PMID11782506; original Europe PMC abstract for PMID22834299. | supports | PrpE full Methods, PMID12706720 full text and some historical exact donor/construct sequences remain unavailable. The two PrpD reports differ in preparation and iron-sulfur interpretation; no constitutive cluster requirement is inferred. The absolute configuration of the generic methylcitrate intermediate is not resolved by these source objects. Database localization, cofactor and some alternative activation annotations retain their evidence tier. The 2001 PrpD original figure assets could not be retrieved. |
| projection | data/pathways/2-methylcitrate-cycle-i.yaml; pages/records/MetaCyc_PWY0-42.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | The complete611-line generated projection is covered by the previously read608-line candidate and three inspected history insertions. All41native/exported edges,23coefficients, exact evidence/qualifiers/reference metadata and all16449unrelated download rows were verified. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methylcitrate-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | PMID:12706720; PMID:28956599; Source-specific fields in research/causal_graphs/2026-12-10/evidence-format-three-followup-curation.json for MetaCyc:PWY0-42; exact original/library-object/catalog hashes and candidate reading receipt retained. | supports | Three primary abstract paraphrases become short exact quotations with precise locations. All 41 triples, generic stereochemistry and preparation qualifications are preserved. Absolute methylcitrate stereochemistry, PrpD cluster disagreement, preparation-specific metal responses and exact historical sequence equivalence remain unresolved. |
| supplement2017 | DOI:10.1021/acs.biochem.7b00778.s001; Original14-page ACS Figshare supplement bi7b00778_si_001.pdf, article5479564v1/file9476692: S2 FigureS-1; S3 TableS-1 and footnote; S4-S13 NMR/HPLC interpretation and FiguresS-2/S-3. Original object SHA2562380572de62615d206018042902b221f945f421d72961bb54f6c7cddba3361a2. | supports | The 2017 supplement supplies prpC/prpD primer and pET-200 vector context. Figure S-1 contains only Bacillus subtilis proteins; it provides no Escherichia coli PrpC/PrpD purification lane or sequence-complete construct. The commercial-mixture NMR/HPLC comparison does not independently determine the absolute configuration of an isolated E. coli enzyme product. |
| assembly1993 | PMID:8508809; DOI:10.1111/j.1432-1033.1993.tb17898.x; UniProtKB:P31660; Original WileyTDM article pp75-81: pp75-77 strain and size methods; p77 Table1; p79 purification/N-terminal sequence and Figure3. Reviewed UniProt citation8508809 referencePositions. Original PDF SHA256e8e3d662cdbc3d9a730f5df3e0e7453e5e2da574bba66bfd113ece12a2f037b5. | supports | The 1993 K114r4 preparation supports an approximate dimer from 110 kDa gel-filtration size versus 46/50 kDa SDS/PAGE bands. The same partial N-terminal sequence and a reviewed citation for protein sequence at residues 18–54 link this preparation to PrpC without proving full sequence identity. Asp362Asn belongs to the separate inactive GltA protein. The 1993 acetyl-CoA assay does not establish methylcitrate specificity. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- PrpE full Methods, PMID12706720 full text and some historical exact donor/construct sequences remain unavailable. The two PrpD reports differ in preparation and iron-sulfur interpretation; no constitutive cluster requirement is inferred. The absolute configuration of the generic methylcitrate intermediate is not resolved by these source objects. Database localization, cofactor and some alternative activation annotations retain their evidence tier. The 2001 PrpD original figure assets could not be retrieved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Absolute methylcitrate stereochemistry, PrpD cluster disagreement, preparation-specific metal responses and exact historical sequence equivalence remain unresolved.
- Unchanged scientific assessments reuse the exact previously read native/source baseline and immutable prior review. All bounded candidate changes and final rendered differences require explicit reading; no unavailable full Methods or new biological experiment is inferred.
- Absolute methylcitrate product configuration remains unresolved.
- Historical/current sequence equivalence and residual affinity-tag states remain unresolved.
- PrpD preparation-specific metal/iron-sulfur reports remain in disagreement.
- Size-based PrpC assembly is approximate and preparation-specific; no direct subunit counting or individual-subunit sufficiency is inferred.
- All three newly registered original objects are durable locally, with Drive publication pending.
- The2017 supplement and1993 original are now inspected, but the2017 main paper and1998 assembly paper remain unavailable in full. The1993 acetyl-CoA assay does not independently establish methylcitrate specificity.
- All 285 native files and frozen technical inputs remained unchanged during the fresh full test run.
- The first run was interrupted after two stale corpus assertions failed (2 failed, 4692 passed). Both assertions were corrected, the affected test files passed all 28 tests, and the full suite was rerun. Original failure evidence was retained.
- Earlier complete source/record/projection readings are reused through exact hashes; every candidate and final projection difference was read.
- The initial download comparison was corrected to account for qualifier-sensitive exported IDs; only three expected edge IDs changed and all16449other rows remained exact.
- This review does not establish whole-corpus completion or successful Drive publication of pending sources.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T153912Z-methylcitrate-primary-successor
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of methylcitrate primary preparation evidence
started_at: '2026-12-14T14:51:26Z'
finished_at: '2026-12-14T15:39:12Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same agent curated and reassessed the complete target; no independent
    or human approval.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Three existing edges in the 41-edge graph gain primary support for 2017 experimental
  constructs and stereochemical context, and for a preparation-specific 1993 PrpC
  dimer inference. Full historical/current sequence equivalence, absolute methylcitrate
  configuration and a universal PrpD metal requirement remain unestablished.
source:
  git_revision: 5164470b8112e0a604021635dc68dc2b25f379b5
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: bc54f1ad48275e57120a37f0fb6783dddb9bb89692dfe2d6948a001711697133
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 34a655843694a3dab08a9f17905bb4ecba170eb4a0ed9d094f97b5f4c61b3fab
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 8cba7cff83ecb899097499d31397b8785990ce014414c26e5cc5aca9effe5369
    role: context
  - path: data/pathways/2-methylcitrate-cycle-i.yaml
    sha256: b376800fe777d021295bfc687bdeb3ba9480b34cbc97b65d2d950baec5f73080
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: pages/records/MetaCyc_PWY0-42.html
    sha256: e0ed65b108689e134d53e3b25d8306107939362e34df5292c0a0009188393fd6
    role: context
  - path: research/causal_graphs/2026-12-10/methylcitrate-primary-followup-curation.json
    sha256: 8f0829dff745e4f58e6f2c8285f3738f0386df041be3cbf7cffeac34950cd305
    role: context
  - path: reviews/structured/20261214T083509Z-methylcitrate-evidence-followup/review.yaml
    sha256: d094319df726a1d0b886801b4f13f1abba6290fed7c55b9770c0e2738f918f97
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
  - path: tests/test_gocam_chemical_identities.py
    sha256: 291ccfb20a9eff19cad2b9be2216a9058c4ba6c213c430344923077653401e3a
    role: context
  - path: tests/test_kgx_export.py
    sha256: 8f51c9d7a52b8166f4d828b33795d04444da0c4301ce3b3bd08a5402113b9a07
    role: context
targets:
- target_id: MetaCyc:PWY0-42
  path: data/pathways/2-methylcitrate-cycle-i.yaml
  label: 2-methylcitrate cycle I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/2-methylcitrate-cycle-i.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and generated projection, with
    exact-source reuse and the bounded primary preparation/assembly update.
  selection: One exact microbial pathway from the285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-42
checks:
- check_id: gate-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T14:27:02.183010+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T14:27:52.533874+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/ready-methylcitrate-followup-20261214/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/ready-methylcitrate-followup-20261214/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T14:28:41.742135+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T14:28:42.234779+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T14:29:44.180891+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T14:30:39.457545+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T14:30:56.259911+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T14:33:00.975850+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T14:38:35.808178+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 2842.85s (0:47:22) ===========
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-42
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY0-42 and twelve selected native frames; Rhea142; ChEBI255;
    six reviewed UniProtKB entries
  locator: Complete selected original source objects and pinned source replay.
  summary: All forty-one baseline edges have explicit dispositions. The generic methylcitrate
    intermediates are not equated with stereospecific children. Rhea family directions
    and ChEBI ionic balances were replayed. Ten of thirteen freshly retrieved native
    frames exactly match historical hashes, including PWY0-42; three protein frames
    differ and are treated as current inspected objects. Four source mappings are
    unchanged.
  accessed_at: '2026-12-11T12:00:08Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY0-42 and twelve selected native frames; Rhea142; ChEBI255;
    six reviewed UniProtKB entries
  locator: Complete selected original source objects and pinned source replay.
  summary: Six reviewed K-12 reference proteins and all thirteen native frames were
    inspected. Native W3350 PrpB/AcnB, TOP10 N-terminal His-tagged PrpB, tagged PrpD
    and W3110/JRG3259 PrpD preparations retain their separate scope. Source organism
    annotations were removed from assay_taxon fields. Current accessions do not establish
    full historical construct sequence identity.
  accessed_at: '2026-12-11T12:00:08Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:11422389; PMID:12473114; PMID:11782506; PMID:22834299
  locator: Original Wiley PDFs, all selected figures/tables and Methods; attributed
    primary-page transcription for PMID11782506; original Europe PMC abstract for
    PMID22834299.
  summary: Complete original PMID11422389 and PMID12473114 scientific bodies, methods,
    tables and original figures were inspected. These support the tested PrpB assembly/activity
    and PrpD/AcnB coupled conversion. The complete PMID11782506 scientific body reports
    a distinct PrpD preparation with incompletely characterized products and disputed
    iron-sulfur interpretation. PMID22834299 abstract and reviewed IDA annotations
    provide bounded PrpE activation support; Acs propionate activity is not inferred
    from its acetate-only catalytic annotation.
  accessed_at: '2026-12-11T12:00:08Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:11422389; PMID:12473114; PMID:11782506; PMID:22834299
  locator: Original Wiley PDFs, all selected figures/tables and Methods; attributed
    primary-page transcription for PMID11782506; original Europe PMC abstract for
    PMID22834299.
  summary: PrpE full Methods, PMID12706720 full text and some historical exact donor/construct
    sequences remain unavailable. The two PrpD reports differ in preparation and iron-sulfur
    interpretation; no constitutive cluster requirement is inferred. The absolute
    configuration of the generic methylcitrate intermediate is not resolved by these
    source objects. Database localization, cofactor and some alternative activation
    annotations retain their evidence tier. The 2001 PrpD original figure assets could
    not be retrieved.
  accessed_at: '2026-12-11T12:00:08Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/2-methylcitrate-cycle-i.yaml; pages/records/MetaCyc_PWY0-42.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T14:29:26Z'
  support: supports
  summary: The complete611-line generated projection is covered by the previously
    read608-line candidate and three inspected history insertions. All41native/exported
    edges,23coefficients, exact evidence/qualifiers/reference metadata and all16449unrelated
    download rows were verified.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methylcitrate-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T12:00:08Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: followup
  kind: primary_source
  reference: PMID:12706720; PMID:28956599
  locator: Source-specific fields in research/causal_graphs/2026-12-10/evidence-format-three-followup-curation.json
    for MetaCyc:PWY0-42; exact original/library-object/catalog hashes and candidate
    reading receipt retained.
  summary: Three primary abstract paraphrases become short exact quotations with precise
    locations. All 41 triples, generic stereochemistry and preparation qualifications
    are preserved. Absolute methylcitrate stereochemistry, PrpD cluster disagreement,
    preparation-specific metal responses and exact historical sequence equivalence
    remain unresolved.
  support: supports
  accessed_at: '2026-12-13T18:24:31Z'
- evidence_id: supplement2017
  kind: primary_source
  reference: DOI:10.1021/acs.biochem.7b00778.s001
  locator: 'Original14-page ACS Figshare supplement bi7b00778_si_001.pdf, article5479564v1/file9476692:
    S2 FigureS-1; S3 TableS-1 and footnote; S4-S13 NMR/HPLC interpretation and FiguresS-2/S-3.
    Original object SHA2562380572de62615d206018042902b221f945f421d72961bb54f6c7cddba3361a2.'
  accessed_at: '2026-12-14T07:09:25Z'
  support: supports
  summary: The 2017 supplement supplies prpC/prpD primer and pET-200 vector context.
    Figure S-1 contains only Bacillus subtilis proteins; it provides no Escherichia
    coli PrpC/PrpD purification lane or sequence-complete construct. The commercial-mixture
    NMR/HPLC comparison does not independently determine the absolute configuration
    of an isolated E. coli enzyme product.
- evidence_id: assembly1993
  kind: primary_source
  reference: PMID:8508809; DOI:10.1111/j.1432-1033.1993.tb17898.x; UniProtKB:P31660
  locator: 'Original WileyTDM article pp75-81: pp75-77 strain and size methods; p77
    Table1; p79 purification/N-terminal sequence and Figure3. Reviewed UniProt citation8508809
    referencePositions. Original PDF SHA256e8e3d662cdbc3d9a730f5df3e0e7453e5e2da574bba66bfd113ece12a2f037b5.'
  accessed_at: '2026-12-14T07:24:18Z'
  support: supports
  summary: The 1993 K114r4 preparation supports an approximate dimer from 110 kDa
    gel-filtration size versus 46/50 kDa SDS/PAGE bands. The same partial N-terminal
    sequence and a reviewed citation for protein sequence at residues 18–54 link this
    preparation to PrpC without proving full sequence identity. Asp362Asn belongs
    to the separate inactive GltA protein. The 1993 acetyl-CoA assay does not establish
    methylcitrate specificity.
assessments:
- assessment_id: identity
  area: identity
  topic: Reference and experimental identity
  outcome: supported
  summary: Six reviewed K-12 reference proteins and all thirteen native frames were
    inspected. Native W3350 PrpB/AcnB, TOP10 N-terminal His-tagged PrpB, tagged PrpD
    and W3110/JRG3259 PrpD preparations retain their separate scope. Source organism
    annotations were removed from assay_taxon fields. Current accessions do not establish
    full historical construct sequence identity.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY0-42
- assessment_id: material
  area: graph
  topic: Material chemistry and pathway direction
  outcome: supported
  summary: All forty-one baseline edges have explicit dispositions. The generic methylcitrate
    intermediates are not equated with stereospecific children. Rhea family directions
    and ChEBI ionic balances were replayed. Ten of thirteen freshly retrieved native
    frames exactly match historical hashes, including PWY0-42; three protein frames
    differ and are treated as current inspected objects. Four source mappings are
    unchanged.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY0-42
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: Complete original PMID11422389 and PMID12473114 scientific bodies, methods,
    tables and original figures were inspected. These support the tested PrpB assembly/activity
    and PrpD/AcnB coupled conversion. The complete PMID11782506 scientific body reports
    a distinct PrpD preparation with incompletely characterized products and disputed
    iron-sulfur interpretation. PMID22834299 abstract and reviewed IDA annotations
    provide bounded PrpE activation support; Acs propionate activity is not inferred
    from its acetate-only catalytic annotation.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY0-42
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Complete maintained record and candidate read through exact baseline/delta
    bindings:24participants,5reactions,41edges,23coefficients,37references and4source
    mappings. Only three existing evidence-bearing edges and their references changed;
    all earlier biological limitations remain explicit.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  - supplement2017
  - assembly1993
  dimensions:
  - name: taxon_condition
    value: K-12 reference annotations, W3350 native purification, TOP10 heterologous
      PrpB and W3110/JRG3259 PrpD preparations are separately scoped.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All forty-one baseline edges have explicit dispositions. The generic methylcitrate
      intermediates are not equated with stereospecific children. Rhea family directions
      and ChEBI ionic balances were replayed. Ten of thirteen freshly retrieved native
      frames exactly match historical hashes, including PWY0-42; three protein frames
      differ and are treated as current inspected objects. Four source mappings are
      unchanged.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Complete maintained record and candidate read through exact baseline/delta
      bindings:24participants,5reactions,41edges,23coefficients,37references and4source
      mappings. Only three existing evidence-bearing edges and their references changed;
      all earlier biological limitations remain explicit.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
    - supplement2017
    - assembly1993
  - name: evidence_tier
    value: Direct experiments, reviewed annotations, formal chemistry and unresolved
      provenance remain distinguishable.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY0-42
- assessment_id: limits
  area: evidence
  topic: Unresolved primary and preparation scope
  outcome: unknown
  summary: PrpE full Methods, PMID12706720 full text and some historical exact donor/construct
    sequences remain unavailable. The two PrpD reports differ in preparation and iron-sulfur
    interpretation; no constitutive cluster requirement is inferred. The absolute
    configuration of the generic methylcitrate intermediate is not resolved by these
    source objects. Database localization, cofactor and some alternative activation
    annotations retain their evidence tier. The 2001 PrpD original figure assets could
    not be retrieved.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY0-42
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  evidence_ids:
  - projection
  target_ids:
  - MetaCyc:PWY0-42
- assessment_id: evidence-followup
  area: evidence
  topic: Source representation and unchanged biological scope
  outcome: supported
  summary: Three primary abstract paraphrases become short exact quotations with precise
    locations. All 41 triples, generic stereochemistry and preparation qualifications
    are preserved.
  evidence_ids:
  - followup
  dimensions:
  - name: evidence_tier
    value: Primary prose is quoted briefly; table, figure and deposited-structure
      observations remain traceable assertions. Interpretation and unresolved limits
      stay in descriptions.
    definition: Source representation checked separately from biological support.
    evidence_ids:
    - followup
  - name: taxon_condition
    value: Absolute methylcitrate stereochemistry, PrpD cluster disagreement, preparation-specific
      metal responses and exact historical sequence equivalence remain unresolved.
    definition: Exact experimental preparation and unresolved scope retained.
    evidence_ids:
    - followup
  target_ids:
  - MetaCyc:PWY0-42
- assessment_id: primary-preparation-and-assembly
  area: evidence
  topic: Source-specific construct and assembly support
  outcome: supported
  summary: Three existing edges in the 41-edge graph gain primary support for 2017
    experimental constructs and stereochemical context, and for a preparation-specific
    1993 PrpC dimer inference. Full historical/current sequence equivalence, absolute
    methylcitrate configuration and a universal PrpD metal requirement remain unestablished.
  evidence_ids:
  - supplement2017
  - assembly1993
  - identity
  - boundaries
  dimensions:
  - name: taxon_condition
    value: 1993 K-12 K114r4 cell-derived preparation and2017 prpC/prpD pET-200 comparison
      constructs are distinct from the MG1655 reference.
    definition: Experimental preparations retained separately from reference identities.
    evidence_ids:
    - assembly1993
    - supplement2017
  - name: evidence_tier
    value: Directly inspected original paper and supplement; approximate size-based
      assembly inference; unresolved absolute stereochemistry and sequence equivalence.
    definition: Positive support does not promote bounded measurements to universal
      biological claims.
    evidence_ids:
    - assembly1993
    - supplement2017
  target_ids:
  - MetaCyc:PWY0-42
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- PrpE full Methods, PMID12706720 full text and some historical exact donor/construct
  sequences remain unavailable. The two PrpD reports differ in preparation and iron-sulfur
  interpretation; no constitutive cluster requirement is inferred. The absolute configuration
  of the generic methylcitrate intermediate is not resolved by these source objects.
  Database localization, cofactor and some alternative activation annotations retain
  their evidence tier. The 2001 PrpD original figure assets could not be retrieved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Absolute methylcitrate stereochemistry, PrpD cluster disagreement, preparation-specific
  metal responses and exact historical sequence equivalence remain unresolved.
- Unchanged scientific assessments reuse the exact previously read native/source baseline
  and immutable prior review. All bounded candidate changes and final rendered differences
  require explicit reading; no unavailable full Methods or new biological experiment
  is inferred.
- Absolute methylcitrate product configuration remains unresolved.
- Historical/current sequence equivalence and residual affinity-tag states remain
  unresolved.
- PrpD preparation-specific metal/iron-sulfur reports remain in disagreement.
- Size-based PrpC assembly is approximate and preparation-specific; no direct subunit
  counting or individual-subunit sufficiency is inferred.
- All three newly registered original objects are durable locally, with Drive publication
  pending.
- The2017 supplement and1993 original are now inspected, but the2017 main paper and1998
  assembly paper remain unavailable in full. The1993 acetyl-CoA assay does not independently
  establish methylcitrate specificity.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T083509Z-methylcitrate-evidence-followup
  relationship: Successor observation of the updated complete target. Prior limitations
    remain explicit; no finding is newly closed.
- repository: CultureBotAI/PathwayMech
  review_id: 20261011T063119Z-methylcitrate-resolved-independent-review
  relationship: Historical resolved PrpD source-attribution finding remains unchanged;
    retained native and primary conflict evidence was checked. No new disposition
    is made.
notes:
- All 285 native files and frozen technical inputs remained unchanged during the fresh
  full test run.
- The first run was interrupted after two stale corpus assertions failed (2 failed,
  4692 passed). Both assertions were corrected, the affected test files passed all
  28 tests, and the full suite was rerun. Original failure evidence was retained.
- Earlier complete source/record/projection readings are reused through exact hashes;
  every candidate and final projection difference was read.
- The initial download comparison was corrected to account for qualifier-sensitive
  exported IDs; only three expected edge IDs changed and all16449other rows remained
  exact.
- This review does not establish whole-corpus completion or successful Drive publication
  of pending sources.
```
