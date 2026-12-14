# Scientific successor review of inosine-5'-phosphate biosynthesis II

- Review: 20261214T120535Z-imp-pure-primary-supplement-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The selected original supplement supplies direct forward AIR carboxylation, synthetic construct provenance and an exact independently translated Q73PV9 coding sequence. Table S1 identifies downstream author-reported gene annotations. These advances narrow the previous finding; experimental downstream function and complete microbial pathway reconstruction remain unresolved.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6124 | data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml | maintained | inosine-5'-phosphate biosynthesis II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-6124 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-6124 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | MetaCyc:PWY-6124 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-6124 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-6124 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6124 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6124 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6124 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6124 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | MetaCyc:PWY-6124 | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
| git diff --check | passed | True | MetaCyc:PWY-6124 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-6124.

Q73PV9 is an ATCC 35405 reference. The original supplement identifies a synthetic TdPurE construct; all 480 depicted coding bases independently translate to the exact 159-residue reference core plus stop. PDB 3RG8 lacks donor-strain identification, and its matching deposited sequence does not establish a physiological donor culture. Table S1 supplies downstream gene annotations, not active protein characterization.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY-6124.

Five directed net equations and 21 material roles independently balance against Rhea 142 and ChEBI 255. Four handoffs and five memberships have exact native-source and Rhea links. Formal reaction chemistry is supported; native PWY-6124 lists eukaryotic taxa, so these links alone do not establish the complete bacterial implementation.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY-6124.

The 2011 abstract and selected original supplement support direct forward AIR carboxylation by TdPurE and distinguish AIR/CO2 chemistry from N5-CAIR usage. Selected supplementary assays and sequence figures are now inspected. The deposited 3RG8 octamer describes its structural preparation; complete main-article Methods, unselected supplement sections and physiological pathway reconstruction remain unestablished.

### Source and graph coverage

completeness: unknown. Targets: MetaCyc:PWY-6124.

All 31 baseline edges have dispositions; four precedence relations become explicit material handoffs and five memberships yield 36 edges. The directly supported bacterial entry reaction is separated from downstream reaction-class assertions. The graph remains evidence-limited because native pathway taxonomy does not verify downstream Treponema enzymes or an organism-specific complete route.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY-6124.

Table S1 supplies author-reported PurC, PurB and bifunctional PurH(J) annotation leads, but downstream active identities, organism-specific biochemical functions and complete Treponema pathway reconstruction remain unverified. Native pathway taxonomy lists eukaryotes. Synthetic sequence, deposited crystal preparation and physiological donor culture remain distinct; folate-polyglutamate classes are not equated with the Rhea monoglutamate example.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6124.

The final maintained page and KGX export preserve all 36 target edges, all 21 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### Source representation and unchanged biological scope

evidence: supported. Targets: MetaCyc:PWY-6124.

Two PurE abstract paraphrases become exact short quotations; the PDB construct assertion is limited to deposited accession, sequence, host and donor-strain fields. All 36 triples and 21 material coefficients remain.

### New preparation-specific primary evidence

evidence: supported. Targets: MetaCyc:PWY-6124.

The selected original supplement supplies direct forward AIR carboxylation, synthetic construct provenance and an exact independently translated Q73PV9 coding sequence. Table S1 identifies downstream author-reported gene annotations. These advances narrow the previous finding; experimental downstream function and complete microbial pathway reconstruction remain unresolved.

## Findings

### bacterial-downstream-evidence-gap: Downstream Treponema implementation is not established by the cited native pathway

major / open / confirmed; issue key: imp-20261211-treponema-downstream-scope.

Table S1 supplies author-reported PurC, PurB and bifunctional PurH(J) annotation leads, but downstream active identities, organism-specific biochemical functions and complete Treponema pathway reconstruction remain unverified. Native pathway taxonomy lists eukaryotes. Synthetic sequence, deposited crystal preparation and physiological donor culture remain distinct; folate-polyglutamate classes are not equated with the Rhea monoglutamate example. This is an evidence and organism-scope gap, not evidence that these reactions cannot occur in Treponema.

## Recommended Actions And Acceptance Checks

### verify-bacterial-downstream-route

Inspect organism-specific genome/protein and primary biochemical evidence for the four downstream activities, then add verified identities and mechanistic evidence or revise the microbial pathway scope through native curation.

- Distinguish exact Treponema strain/protein evidence from generic reaction classes and eukaryotic native source taxonomy.
- Inspect primary methods and source identity for any claimed downstream enzyme or pathway-level evidence.
- Reassess native graph, regenerate projections, pass required checks and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-6124; RHEA:10792; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921; RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; RHEA:10794; UniProtKB:Q73PV9; PMID:21548610; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN; MetaCyc:SAICARSYN-RXN; MetaCyc:AIRCARBOXY-RXN; DOI:10.2210/pdb3rg8/pdb; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Five directed net equations and 21 material roles independently balance against Rhea 142 and ChEBI 255. Four handoffs and five memberships have exact native-source and Rhea links. Formal reaction chemistry is supported; native PWY-6124 lists eukaryotic taxa, so these links alone do not establish the complete bacterial implementation. |
| identity | MetaCyc:PWY-6124; RHEA:10792; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921; RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; RHEA:10794; UniProtKB:Q73PV9; PMID:21548610; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN; MetaCyc:SAICARSYN-RXN; MetaCyc:AIRCARBOXY-RXN; DOI:10.2210/pdb3rg8/pdb; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Q73PV9 is an ATCC 35405 reference. The original supplement identifies a synthetic TdPurE construct; all 480 depicted coding bases independently translate to the exact 159-residue reference core plus stop. PDB 3RG8 lacks donor-strain identification, and its matching deposited sequence does not establish a physiological donor culture. Table S1 supplies downstream gene annotations, not active protein characterization. |
| primary | MetaCyc:PWY-6124; RHEA:10792; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921; RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; RHEA:10794; UniProtKB:Q73PV9; PMID:21548610; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN; MetaCyc:SAICARSYN-RXN; MetaCyc:AIRCARBOXY-RXN; DOI:10.2210/pdb3rg8/pdb; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The 2011 abstract and selected original supplement support direct forward AIR carboxylation by TdPurE and distinguish AIR/CO2 chemistry from N5-CAIR usage. Selected supplementary assays and sequence figures are now inspected. The deposited 3RG8 octamer describes its structural preparation; complete main-article Methods, unselected supplement sections and physiological pathway reconstruction remain unestablished. |
| boundaries | MetaCyc:PWY-6124; RHEA:10792; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921; RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; RHEA:10794; UniProtKB:Q73PV9; PMID:21548610; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN; MetaCyc:SAICARSYN-RXN; MetaCyc:AIRCARBOXY-RXN; DOI:10.2210/pdb3rg8/pdb; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Table S1 supplies author-reported PurC, PurB and bifunctional PurH(J) annotation leads, but downstream active identities, organism-specific biochemical functions and complete Treponema pathway reconstruction remain unverified. Native pathway taxonomy lists eukaryotes. Synthetic sequence, deposited crystal preparation and physiological donor culture remain distinct; folate-polyglutamate classes are not equated with the Rhea monoglutamate example. |
| projection | data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml; pages/records/MetaCyc_PWY-6124.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 36 target edges, all 21 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/imp-bacteria-ii-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | DOI:10.2210/pdb3rg8/pdb; PMID:21548610; Source-specific fields in research/causal_graphs/2026-12-10/evidence-six-followup-curation.json for MetaCyc:PWY-6124; exact original/library-object/catalog hashes and candidate reading receipt retained. | supports | The preceding evidence-format successor corrected two PurE abstract quotations and restricted the PDB assertion to deposited fields. All 36 triples and 21 material coefficients remain; the newly inspected supplement now supplies additional synthetic construct and forward-assay evidence, while downstream organism-specific implementation remains unresolved. |
| pure-supplement | DOI:10.1021/bi102033a.s001; PMID:21548610; Original 29-page supplement: selected text pages 1–3,10,14–15,19–21 and selected images 2,10,14–15,19–21; Table S1 and independently transcribed Figure S7. /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/imp-pure-primary-supplement-followup/candidate-reading-receipt.json | supports | The selected original supplement supplies direct forward AIR carboxylation, synthetic construct provenance and an exact independently translated Q73PV9 coding sequence. Table S1 identifies downstream author-reported gene annotations. These advances narrow the previous finding; experimental downstream function and complete microbial pathway reconstruction remain unresolved. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Table S1 supplies author-reported PurC, PurB and bifunctional PurH(J) annotation leads, but downstream active identities, organism-specific biochemical functions and complete Treponema pathway reconstruction remain unverified. Native pathway taxonomy lists eukaryotes. Synthetic sequence, deposited crystal preparation and physiological donor culture remain distinct; folate-polyglutamate classes are not equated with the Rhea monoglutamate example.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- The Treponema downstream-pathway finding remains open. Full kinetic Methods, exact donor strain and direct downstream reconstruction remain unresolved.
- Unchanged scientific assessments reuse the exact previously read native/source baseline and immutable prior review. All bounded candidate changes and final rendered differences require explicit reading; no unavailable full Methods or new biological experiment is inferred.
- Verify active identities and organism-specific biochemical evidence for annotated PurC, PurB and bifunctional PurH(J).
- Do not treat E. coli PurC coupling-enzyme inhibition as a Treponema result.
- Keep synthetic reference sequence, deposited crystal preparation and physiological donor culture distinct.
- Main article Methods, the unselected supplementary sections and in vivo pathway reconstruction are not established by the selected reading.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-imp-pure-primary-supplement-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of inosine-5'-phosphate biosynthesis II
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
summary: The selected original supplement supplies direct forward AIR carboxylation,
  synthetic construct provenance and an exact independently translated Q73PV9 coding
  sequence. Table S1 identifies downstream author-reported gene annotations. These
  advances narrow the previous finding; experimental downstream function and complete
  microbial pathway reconstruction remain unresolved.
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
  - path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    sha256: 614990d8c5421758ce597bae682a9b29b9e328bc41ace319b2dea2528a079134
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261214T043718Z-imp-entry-evidence-evidence-followup/review.yaml
    sha256: d613b49a87b64277a408eed58ae725a4bde76a777795584098fffc7ff4c3db3d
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
- target_id: MetaCyc:PWY-6124
  path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
  label: inosine-5'-phosphate biosynthesis II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6124
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6124
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6124
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6124
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6124
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6124
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6124
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6124
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6124
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6124
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6124
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6124
  summary: No whitespace errors.
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-6124; RHEA:10792; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921;
    RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; RHEA:10794; UniProtKB:Q73PV9;
    PMID:21548610; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN;
    MetaCyc:SAICARSYN-RXN; MetaCyc:AIRCARBOXY-RXN; DOI:10.2210/pdb3rg8/pdb
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Five directed net equations and 21 material roles independently balance
    against Rhea 142 and ChEBI 255. Four handoffs and five memberships have exact
    native-source and Rhea links. Formal reaction chemistry is supported; native PWY-6124
    lists eukaryotic taxa, so these links alone do not establish the complete bacterial
    implementation.
  accessed_at: '2026-12-11T23:14:35Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY-6124; RHEA:10792; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921;
    RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; RHEA:10794; UniProtKB:Q73PV9;
    PMID:21548610; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN;
    MetaCyc:SAICARSYN-RXN; MetaCyc:AIRCARBOXY-RXN; DOI:10.2210/pdb3rg8/pdb
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Q73PV9 is an ATCC 35405 reference. The original supplement identifies a
    synthetic TdPurE construct; all 480 depicted coding bases independently translate
    to the exact 159-residue reference core plus stop. PDB 3RG8 lacks donor-strain
    identification, and its matching deposited sequence does not establish a physiological
    donor culture. Table S1 supplies downstream gene annotations, not active protein
    characterization.
  accessed_at: '2026-12-14T04:03:10.751957Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY-6124; RHEA:10792; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921;
    RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; RHEA:10794; UniProtKB:Q73PV9;
    PMID:21548610; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN;
    MetaCyc:SAICARSYN-RXN; MetaCyc:AIRCARBOXY-RXN; DOI:10.2210/pdb3rg8/pdb
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The 2011 abstract and selected original supplement support direct forward
    AIR carboxylation by TdPurE and distinguish AIR/CO2 chemistry from N5-CAIR usage.
    Selected supplementary assays and sequence figures are now inspected. The deposited
    3RG8 octamer describes its structural preparation; complete main-article Methods,
    unselected supplement sections and physiological pathway reconstruction remain
    unestablished.
  accessed_at: '2026-12-14T04:03:10.751957Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY-6124; RHEA:10792; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921;
    RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; RHEA:10794; UniProtKB:Q73PV9;
    PMID:21548610; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN;
    MetaCyc:SAICARSYN-RXN; MetaCyc:AIRCARBOXY-RXN; DOI:10.2210/pdb3rg8/pdb
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Table S1 supplies author-reported PurC, PurB and bifunctional PurH(J) annotation
    leads, but downstream active identities, organism-specific biochemical functions
    and complete Treponema pathway reconstruction remain unverified. Native pathway
    taxonomy lists eukaryotes. Synthetic sequence, deposited crystal preparation and
    physiological donor culture remain distinct; folate-polyglutamate classes are
    not equated with the Rhea monoglutamate example.
  accessed_at: '2026-12-14T04:03:10.751957Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml; pages/records/MetaCyc_PWY-6124.html
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 36 target edges,
    all 21 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/imp-bacteria-ii-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T23:14:35Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: followup
  kind: primary_source
  reference: DOI:10.2210/pdb3rg8/pdb; PMID:21548610
  locator: Source-specific fields in research/causal_graphs/2026-12-10/evidence-six-followup-curation.json
    for MetaCyc:PWY-6124; exact original/library-object/catalog hashes and candidate
    reading receipt retained.
  summary: The preceding evidence-format successor corrected two PurE abstract quotations
    and restricted the PDB assertion to deposited fields. All 36 triples and 21 material
    coefficients remain; the newly inspected supplement now supplies additional synthetic
    construct and forward-assay evidence, while downstream organism-specific implementation
    remains unresolved.
  support: supports
  accessed_at: '2026-12-14T04:03:10.751957Z'
- evidence_id: pure-supplement
  kind: primary_source
  reference: DOI:10.1021/bi102033a.s001; PMID:21548610
  locator: 'Original 29-page supplement: selected text pages 1–3,10,14–15,19–21 and
    selected images 2,10,14–15,19–21; Table S1 and independently transcribed Figure
    S7. /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/imp-pure-primary-supplement-followup/candidate-reading-receipt.json'
  accessed_at: '2026-12-14T04:03:10.751957Z'
  support: supports
  summary: The selected original supplement supplies direct forward AIR carboxylation,
    synthetic construct provenance and an exact independently translated Q73PV9 coding
    sequence. Table S1 identifies downstream author-reported gene annotations. These
    advances narrow the previous finding; experimental downstream function and complete
    microbial pathway reconstruction remain unresolved.
assessments:
- assessment_id: identity
  area: identity
  topic: Reference and experimental identity
  outcome: supported
  summary: Q73PV9 is an ATCC 35405 reference. The original supplement identifies a
    synthetic TdPurE construct; all 480 depicted coding bases independently translate
    to the exact 159-residue reference core plus stop. PDB 3RG8 lacks donor-strain
    identification, and its matching deposited sequence does not establish a physiological
    donor culture. Table S1 supplies downstream gene annotations, not active protein
    characterization.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-6124
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Five directed net equations and 21 material roles independently balance
    against Rhea 142 and ChEBI 255. Four handoffs and five memberships have exact
    native-source and Rhea links. Formal reaction chemistry is supported; native PWY-6124
    lists eukaryotic taxa, so these links alone do not establish the complete bacterial
    implementation.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-6124
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: The 2011 abstract and selected original supplement support direct forward
    AIR carboxylation by TdPurE and distinguish AIR/CO2 chemistry from N5-CAIR usage.
    Selected supplementary assays and sequence figures are now inspected. The deposited
    3RG8 octamer describes its structural preparation; complete main-article Methods,
    unselected supplement sections and physiological pathway reconstruction remain
    unestablished.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-6124
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: All 31 baseline edges have dispositions; four precedence relations become
    explicit material handoffs and five memberships yield 36 edges. The directly supported
    bacterial entry reaction is separated from downstream reaction-class assertions.
    The graph remains evidence-limited because native pathway taxonomy does not verify
    downstream Treponema enzymes or an organism-specific complete route.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Q73PV9 is an ATCC 35405 reference. The original supplement identifies a
      synthetic TdPurE construct; all 480 depicted coding bases independently translate
      to the exact 159-residue reference core plus stop. PDB 3RG8 lacks donor-strain
      identification, and its matching deposited sequence does not establish a physiological
      donor culture. Table S1 supplies downstream gene annotations, not active protein
      characterization.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Five directed net equations and 21 material roles independently balance
      against Rhea 142 and ChEBI 255. Four handoffs and five memberships have exact
      native-source and Rhea links. Formal reaction chemistry is supported; native
      PWY-6124 lists eukaryotic taxa, so these links alone do not establish the complete
      bacterial implementation.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 31 baseline edges have dispositions; four precedence relations become
      explicit material handoffs and five memberships yield 36 edges. The directly
      supported bacterial entry reaction is separated from downstream reaction-class
      assertions. The graph remains evidence-limited because native pathway taxonomy
      does not verify downstream Treponema enzymes or an organism-specific complete
      route.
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
  - MetaCyc:PWY-6124
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Table S1 supplies author-reported PurC, PurB and bifunctional PurH(J) annotation
    leads, but downstream active identities, organism-specific biochemical functions
    and complete Treponema pathway reconstruction remain unverified. Native pathway
    taxonomy lists eukaryotes. Synthetic sequence, deposited crystal preparation and
    physiological donor culture remain distinct; folate-polyglutamate classes are
    not equated with the Rhea monoglutamate example.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-6124
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The final maintained page and KGX export preserve all 36 target edges,
    all 21 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  evidence_ids:
  - projection
  target_ids:
  - MetaCyc:PWY-6124
- assessment_id: evidence-followup
  area: evidence
  topic: Source representation and unchanged biological scope
  outcome: supported
  summary: Two PurE abstract paraphrases become exact short quotations; the PDB construct
    assertion is limited to deposited accession, sequence, host and donor-strain fields.
    All 36 triples and 21 material coefficients remain.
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
    value: Table S1 supplies author-reported PurC, PurB and bifunctional PurH(J) annotation
      leads, but downstream active identities, organism-specific biochemical functions
      and complete Treponema pathway reconstruction remain unverified. Native pathway
      taxonomy lists eukaryotes. Synthetic sequence, deposited crystal preparation
      and physiological donor culture remain distinct; folate-polyglutamate classes
      are not equated with the Rhea monoglutamate example.
    definition: Exact experimental preparation and unresolved scope retained.
    evidence_ids:
    - followup
  target_ids:
  - MetaCyc:PWY-6124
- assessment_id: pure-supplement
  area: evidence
  topic: New preparation-specific primary evidence
  outcome: supported
  summary: The selected original supplement supplies direct forward AIR carboxylation,
    synthetic construct provenance and an exact independently translated Q73PV9 coding
    sequence. Table S1 identifies downstream author-reported gene annotations. These
    advances narrow the previous finding; experimental downstream function and complete
    microbial pathway reconstruction remain unresolved.
  evidence_ids:
  - pure-supplement
  target_ids:
  - MetaCyc:PWY-6124
findings:
- finding_id: bacterial-downstream-evidence-gap
  issue_key: imp-20261211-treponema-downstream-scope
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Downstream Treponema implementation is not established by the cited native
    pathway
  description: Table S1 supplies author-reported PurC, PurB and bifunctional PurH(J)
    annotation leads, but downstream active identities, organism-specific biochemical
    functions and complete Treponema pathway reconstruction remain unverified. Native
    pathway taxonomy lists eukaryotes. Synthetic sequence, deposited crystal preparation
    and physiological donor culture remain distinct; folate-polyglutamate classes
    are not equated with the Rhea monoglutamate example. This is an evidence and organism-scope
    gap, not evidence that these reactions cannot occur in Treponema.
  target_ids:
  - MetaCyc:PWY-6124
  field_paths:
  - taxa
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  - pure-supplement
  normalization_reason: A directly verified first enzyme and formally valid pathway
    chemistry do not complete the requested organism-specific causal graph.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261211T231435Z-imp-bacteria-ii-causal-graph
    finding_id: bacterial-downstream-evidence-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T043718Z-imp-entry-evidence-evidence-followup
    finding_id: bacterial-downstream-evidence-gap
actions:
- action_id: verify-bacterial-downstream-route
  description: Inspect organism-specific genome/protein and primary biochemical evidence
    for the four downstream activities, then add verified identities and mechanistic
    evidence or revise the microbial pathway scope through native curation.
  finding_ids:
  - bacterial-downstream-evidence-gap
  target_ids:
  - MetaCyc:PWY-6124
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Distinguish exact Treponema strain/protein evidence from generic reaction classes
    and eukaryotic native source taxonomy.
  - Inspect primary methods and source identity for any claimed downstream enzyme
    or pathway-level evidence.
  - Reassess native graph, regenerate projections, pass required checks and save a
    successor scientific review.
limitations:
- Agent self-review, not independent or human approval.
- Table S1 supplies author-reported PurC, PurB and bifunctional PurH(J) annotation
  leads, but downstream active identities, organism-specific biochemical functions
  and complete Treponema pathway reconstruction remain unverified. Native pathway
  taxonomy lists eukaryotes. Synthetic sequence, deposited crystal preparation and
  physiological donor culture remain distinct; folate-polyglutamate classes are not
  equated with the Rhea monoglutamate example.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- The Treponema downstream-pathway finding remains open. Full kinetic Methods, exact
  donor strain and direct downstream reconstruction remain unresolved.
- Unchanged scientific assessments reuse the exact previously read native/source baseline
  and immutable prior review. All bounded candidate changes and final rendered differences
  require explicit reading; no unavailable full Methods or new biological experiment
  is inferred.
- Verify active identities and organism-specific biochemical evidence for annotated
  PurC, PurB and bifunctional PurH(J).
- Do not treat E. coli PurC coupling-enzyme inhibition as a Treponema result.
- Keep synthetic reference sequence, deposited crystal preparation and physiological
  donor culture distinct.
- Main article Methods, the unselected supplementary sections and in vivo pathway
  reconstruction are not established by the selected reading.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T043718Z-imp-entry-evidence-evidence-followup
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
