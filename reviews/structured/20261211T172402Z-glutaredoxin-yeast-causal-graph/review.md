# Scientific self-review of yeast glutathione and glutaredoxin redox reactions

- Review: 20261211T172402Z-glutaredoxin-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T16:39:42Z
- Finished UTC: 2026-12-11T17:24:02Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Forty-one edges balance the source glutathione recycling, conjugation and peroxide activities, add exact Hyr1 H2O2/thioredoxin chemistry, and ground the omitted generic glutaredoxin reduction branch. Current protein mappings and preparation evidence are explicit; the diagram does not identify a yeast glutaredoxin isoform.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 5154c73470f2d287c22dedd78f4070ea05a44929.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP392 | data/pathways/glutathione-glutaredoxin-redox-reaction.yaml | maintained | Glutathione-glutaredoxin redox reaction |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | WikiPathways:WP392 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP392 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | WikiPathways:WP392 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | WikiPathways:WP392 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | WikiPathways:WP392 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | WikiPathways:WP392 | ========== 8251 passed, 3 skipped, 12 warnings in 2628.00s (0:43:47) =========== |
| just lint | passed | True | WikiPathways:WP392 | All checks passed. |
| just render-pages | passed | True | WikiPathways:WP392 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | WikiPathways:WP392 | 6 exact source-element locator comments refreshed; all mapping identities and every other export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch39/kgx | passed | True | WikiPathways:WP392 | All 41 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | WikiPathways:WP392 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: WikiPathways:WP392.

Six exact SGD-UniProt mappings preserve their identities and refresh current source-element pointers. GLR1 truncation and heterologous terminal residues, Hyr1 His-tag/Rosetta preparation, and Gtt2 N-terminal deletion have separate construct scope. Generic glutaredoxin classes are not assigned to an invented yeast isoform.

### Material chemistry and reaction scope

graph: supported. Targets: WikiPathways:WP392.

The issued GPML chemistry is balanced by correcting NADPH and the S-conjugate ionic forms, restoring RX/halide/proton material roles, and using two GSH molecules where required. Generic thioredoxin and glutaredoxin redox-state proteins are balanced through their cysteine/cystine reactive parts. Rhea62624 supplies component identities only; its hydroperoxide reaction is not added.

### Bounded primary causal evidence

evidence: supported. Targets: WikiPathways:WP392.

Hyr1 is linked to the directly assayed H2O2-specific Rhea63529 activity using the Trx2/Trr1 assay; its unsupported diagram assignment to the GSH reaction is removed without claiming GSH activity is impossible. GPX1/GPX2 broader annotations and their donor-dependent evidence remain separate. The 2024 PfGrx mutant experiment supports only class-level internal-disulfide chemistry, not yeast isoform kinetics.

### Bidirectional source coverage

completeness: supported. Targets: WikiPathways:WP392.

All 18 baseline edges have dispositions, including removal of one unsupported Hyr1/GSH catalyst assignment. The final graph has 41 edges, 23 participants, six activities, 22 references and six preserved protein mappings. All six equations balance; five material-transfer links connect shared products. The previously omitted GPML glutaredoxin branch now uses two grounded generic protein states.

### Unresolved preparation and physiological scope

evidence: unknown. Targets: WikiPathways:WP392.

GPX1/GPX2 and Gtt1 Methods remain abstract-limited. Gtt2 figure pixels/supplements and exact expression tag/host were not inspected. Hyr1 structural redox ambiguity and GLR1 residue-numbering differences prevent additional residue-level mechanism claims. The generic glutaredoxin internal disulfide is not a mixed glutathione disulfide, and its physiological predominance is unknown.

### Native and generated agreement

representation: supported. Targets: WikiPathways:WP392.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | WikiPathways:WP392 original GPML; six current reviewed yeast UniProt entries and recovered historical bulk; eight inspected Rhea142 families and ChEBI255; PMID17554778,18767166,19851333,20572871,16251189,9792709,10480913,39488995; All 55 GPML top-level objects; complete current and selected historical protein scientific projections; original GLR1/Hyr1 PDFs, Gtt2 HTML, earlier indexed GPx text and primary abstracts; 2024 original JATS Methods, Results3.3-3.4, selected Discussion and Fig1/4 captions. | supports | The issued GPML chemistry is balanced by correcting NADPH and the S-conjugate ionic forms, restoring RX/halide/proton material roles, and using two GSH molecules where required. Generic thioredoxin and glutaredoxin redox-state proteins are balanced through their cysteine/cystine reactive parts. Rhea62624 supplies component identities only; its hydroperoxide reaction is not added. |
| identity | WikiPathways:WP392 original GPML; six current reviewed yeast UniProt entries and recovered historical bulk; eight inspected Rhea142 families and ChEBI255; PMID17554778,18767166,19851333,20572871,16251189,9792709,10480913,39488995; All 55 GPML top-level objects; complete current and selected historical protein scientific projections; original GLR1/Hyr1 PDFs, Gtt2 HTML, earlier indexed GPx text and primary abstracts; 2024 original JATS Methods, Results3.3-3.4, selected Discussion and Fig1/4 captions. | supports | Six exact SGD-UniProt mappings preserve their identities and refresh current source-element pointers. GLR1 truncation and heterologous terminal residues, Hyr1 His-tag/Rosetta preparation, and Gtt2 N-terminal deletion have separate construct scope. Generic glutaredoxin classes are not assigned to an invented yeast isoform. |
| primary | WikiPathways:WP392 original GPML; six current reviewed yeast UniProt entries and recovered historical bulk; eight inspected Rhea142 families and ChEBI255; PMID17554778,18767166,19851333,20572871,16251189,9792709,10480913,39488995; All 55 GPML top-level objects; complete current and selected historical protein scientific projections; original GLR1/Hyr1 PDFs, Gtt2 HTML, earlier indexed GPx text and primary abstracts; 2024 original JATS Methods, Results3.3-3.4, selected Discussion and Fig1/4 captions. | supports | Hyr1 is linked to the directly assayed H2O2-specific Rhea63529 activity using the Trx2/Trr1 assay; its unsupported diagram assignment to the GSH reaction is removed without claiming GSH activity is impossible. GPX1/GPX2 broader annotations and their donor-dependent evidence remain separate. The 2024 PfGrx mutant experiment supports only class-level internal-disulfide chemistry, not yeast isoform kinetics. |
| boundaries | WikiPathways:WP392 original GPML; six current reviewed yeast UniProt entries and recovered historical bulk; eight inspected Rhea142 families and ChEBI255; PMID17554778,18767166,19851333,20572871,16251189,9792709,10480913,39488995; All 55 GPML top-level objects; complete current and selected historical protein scientific projections; original GLR1/Hyr1 PDFs, Gtt2 HTML, earlier indexed GPx text and primary abstracts; 2024 original JATS Methods, Results3.3-3.4, selected Discussion and Fig1/4 captions. | supports | GPX1/GPX2 and Gtt1 Methods remain abstract-limited. Gtt2 figure pixels/supplements and exact expression tag/host were not inspected. Hyr1 structural redox ambiguity and GLR1 residue-numbering differences prevent additional residue-level mechanism claims. The generic glutaredoxin internal disulfide is not a mixed glutathione disulfide, and its physiological predominance is unknown. |
| projection | data/pathways/glutathione-glutaredoxin-redox-reaction.yaml; pages/records/WikiPathways_WP392.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 41 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glutaredoxin-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- GPX1/GPX2 and Gtt1 Methods remain abstract-limited. Gtt2 figure pixels/supplements and exact expression tag/host were not inspected. Hyr1 structural redox ambiguity and GLR1 residue-numbering differences prevent additional residue-level mechanism claims. The generic glutaredoxin internal disulfide is not a mixed glutathione disulfide, and its physiological predominance is unknown.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Fifty-five edges retain the mycothiol conjugate chemistry and conditional metal evidence, and extend the yeast glutathione graph with exact Hyr1 H2O2 chemistry and a generic glutaredoxin reduction branch. Seven native equations balance, with protein reactive parts and variable conjugates explicit. Six current SGD-UniProt source-element locators are verified; no unspecified glutaredoxin isoform was invented.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T172402Z-glutaredoxin-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast glutathione and glutaredoxin redox reactions
started_at: '2026-12-11T16:39:42Z'
finished_at: '2026-12-11T17:24:02Z'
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
summary: Forty-one edges balance the source glutathione recycling, conjugation and
  peroxide activities, add exact Hyr1 H2O2/thioredoxin chemistry, and ground the omitted
  generic glutaredoxin reduction branch. Current protein mappings and preparation
  evidence are explicit; the diagram does not identify a yeast glutaredoxin isoform.
source:
  git_revision: 5154c73470f2d287c22dedd78f4070ea05a44929
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5ed4013830212cfe9516cdd686fed67bfbeeb436f540aac30dfe8979643b40e8
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d3aaaa928cd7af747a2ce3d5cfc3406127b614de0bab1a84db4bc2d207c58b20
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a63e58419486ce657b80345c694cc35c467095d1676ec007162df49323b33529
    role: context
  - path: data/pathways/glutathione-glutaredoxin-redox-reaction.yaml
    sha256: 4639bddfbb29226da2bde48109346b491948958cbfff983de81f624b6faf1363
    role: target
  - path: research/causal_graphs/2026-12-10/glutaredoxin-yeast-sources.json
    sha256: f081ae73b3bbd6d698484fdd662f951061f0aff808b83a404d20ca7b72b90408
    role: context
  - path: research/causal_graphs/2026-12-10/thirty-ninth-batch-authority-additions.json
    sha256: 32adabf8a36f9e192205c2abacbd307b12048f54af83c8e5fde0a54e6ee5aad0
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: WikiPathways:WP392
  path: data/pathways/glutathione-glutaredoxin-redox-reaction.yaml
  label: Glutathione-glutaredoxin redox reaction
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutathione-glutaredoxin-redox-reaction.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP392
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP392
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP392
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP392
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP392
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP392
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2628.00s (0:43:47) ===========
  target_ids:
  - WikiPathways:WP392
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - WikiPathways:WP392
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - WikiPathways:WP392
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: 6 exact source-element locator comments refreshed; all mapping identities
    and every other export byte preserved.
  target_ids:
  - WikiPathways:WP392
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch39/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch39/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 41 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - WikiPathways:WP392
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP392
evidence:
- evidence_id: native
  kind: database
  reference: WikiPathways:WP392 original GPML; six current reviewed yeast UniProt
    entries and recovered historical bulk; eight inspected Rhea142 families and ChEBI255;
    PMID17554778,18767166,19851333,20572871,16251189,9792709,10480913,39488995
  locator: All 55 GPML top-level objects; complete current and selected historical
    protein scientific projections; original GLR1/Hyr1 PDFs, Gtt2 HTML, earlier indexed
    GPx text and primary abstracts; 2024 original JATS Methods, Results3.3-3.4, selected
    Discussion and Fig1/4 captions.
  summary: The issued GPML chemistry is balanced by correcting NADPH and the S-conjugate
    ionic forms, restoring RX/halide/proton material roles, and using two GSH molecules
    where required. Generic thioredoxin and glutaredoxin redox-state proteins are
    balanced through their cysteine/cystine reactive parts. Rhea62624 supplies component
    identities only; its hydroperoxide reaction is not added.
  accessed_at: '2026-12-11T17:24:02Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: WikiPathways:WP392 original GPML; six current reviewed yeast UniProt
    entries and recovered historical bulk; eight inspected Rhea142 families and ChEBI255;
    PMID17554778,18767166,19851333,20572871,16251189,9792709,10480913,39488995
  locator: All 55 GPML top-level objects; complete current and selected historical
    protein scientific projections; original GLR1/Hyr1 PDFs, Gtt2 HTML, earlier indexed
    GPx text and primary abstracts; 2024 original JATS Methods, Results3.3-3.4, selected
    Discussion and Fig1/4 captions.
  summary: Six exact SGD-UniProt mappings preserve their identities and refresh current
    source-element pointers. GLR1 truncation and heterologous terminal residues, Hyr1
    His-tag/Rosetta preparation, and Gtt2 N-terminal deletion have separate construct
    scope. Generic glutaredoxin classes are not assigned to an invented yeast isoform.
  accessed_at: '2026-12-11T17:24:02Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: WikiPathways:WP392 original GPML; six current reviewed yeast UniProt
    entries and recovered historical bulk; eight inspected Rhea142 families and ChEBI255;
    PMID17554778,18767166,19851333,20572871,16251189,9792709,10480913,39488995
  locator: All 55 GPML top-level objects; complete current and selected historical
    protein scientific projections; original GLR1/Hyr1 PDFs, Gtt2 HTML, earlier indexed
    GPx text and primary abstracts; 2024 original JATS Methods, Results3.3-3.4, selected
    Discussion and Fig1/4 captions.
  summary: Hyr1 is linked to the directly assayed H2O2-specific Rhea63529 activity
    using the Trx2/Trr1 assay; its unsupported diagram assignment to the GSH reaction
    is removed without claiming GSH activity is impossible. GPX1/GPX2 broader annotations
    and their donor-dependent evidence remain separate. The 2024 PfGrx mutant experiment
    supports only class-level internal-disulfide chemistry, not yeast isoform kinetics.
  accessed_at: '2026-12-11T17:24:02Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: WikiPathways:WP392 original GPML; six current reviewed yeast UniProt
    entries and recovered historical bulk; eight inspected Rhea142 families and ChEBI255;
    PMID17554778,18767166,19851333,20572871,16251189,9792709,10480913,39488995
  locator: All 55 GPML top-level objects; complete current and selected historical
    protein scientific projections; original GLR1/Hyr1 PDFs, Gtt2 HTML, earlier indexed
    GPx text and primary abstracts; 2024 original JATS Methods, Results3.3-3.4, selected
    Discussion and Fig1/4 captions.
  summary: GPX1/GPX2 and Gtt1 Methods remain abstract-limited. Gtt2 figure pixels/supplements
    and exact expression tag/host were not inspected. Hyr1 structural redox ambiguity
    and GLR1 residue-numbering differences prevent additional residue-level mechanism
    claims. The generic glutaredoxin internal disulfide is not a mixed glutathione
    disulfide, and its physiological predominance is unknown.
  accessed_at: '2026-12-11T17:24:02Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/glutathione-glutaredoxin-redox-reaction.yaml; pages/records/WikiPathways_WP392.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T17:24:02Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 41 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glutaredoxin-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T17:24:02Z'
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
  summary: Six exact SGD-UniProt mappings preserve their identities and refresh current
    source-element pointers. GLR1 truncation and heterologous terminal residues, Hyr1
    His-tag/Rosetta preparation, and Gtt2 N-terminal deletion have separate construct
    scope. Generic glutaredoxin classes are not assigned to an invented yeast isoform.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - WikiPathways:WP392
- assessment_id: material
  area: graph
  topic: Material chemistry and reaction scope
  outcome: supported
  summary: The issued GPML chemistry is balanced by correcting NADPH and the S-conjugate
    ionic forms, restoring RX/halide/proton material roles, and using two GSH molecules
    where required. Generic thioredoxin and glutaredoxin redox-state proteins are
    balanced through their cysteine/cystine reactive parts. Rhea62624 supplies component
    identities only; its hydroperoxide reaction is not added.
  evidence_ids:
  - native
  target_ids:
  - WikiPathways:WP392
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: Hyr1 is linked to the directly assayed H2O2-specific Rhea63529 activity
    using the Trx2/Trr1 assay; its unsupported diagram assignment to the GSH reaction
    is removed without claiming GSH activity is impossible. GPX1/GPX2 broader annotations
    and their donor-dependent evidence remain separate. The 2024 PfGrx mutant experiment
    supports only class-level internal-disulfide chemistry, not yeast isoform kinetics.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - WikiPathways:WP392
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All 18 baseline edges have dispositions, including removal of one unsupported
    Hyr1/GSH catalyst assignment. The final graph has 41 edges, 23 participants, six
    activities, 22 references and six preserved protein mappings. All six equations
    balance; five material-transfer links connect shared products. The previously
    omitted GPML glutaredoxin branch now uses two grounded generic protein states.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference proteins versus heterologous GLR1/Hyr1/Gtt2 preparations;
      PfGrx mutant evidence is class context only and not assigned as a yeast assay.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The issued GPML chemistry is balanced by correcting NADPH and the S-conjugate
      ionic forms, restoring RX/halide/proton material roles, and using two GSH molecules
      where required. Generic thioredoxin and glutaredoxin redox-state proteins are
      balanced through their cysteine/cystine reactive parts. Rhea62624 supplies component
      identities only; its hydroperoxide reaction is not added.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 18 baseline edges have dispositions, including removal of one unsupported
      Hyr1/GSH catalyst assignment. The final graph has 41 edges, 23 participants,
      six activities, 22 references and six preserved protein mappings. All six equations
      balance; five material-transfer links connect shared products. The previously
      omitted GPML glutaredoxin branch now uses two grounded generic protein states.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original experiments, indexed transcription, primary abstracts, exact chemical/reactive-part
      balance and source diagram assertions retain distinct evidential scope.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - WikiPathways:WP392
- assessment_id: limits
  area: evidence
  topic: Unresolved preparation and physiological scope
  outcome: unknown
  summary: GPX1/GPX2 and Gtt1 Methods remain abstract-limited. Gtt2 figure pixels/supplements
    and exact expression tag/host were not inspected. Hyr1 structural redox ambiguity
    and GLR1 residue-numbering differences prevent additional residue-level mechanism
    claims. The generic glutaredoxin internal disulfide is not a mixed glutathione
    disulfide, and its physiological predominance is unknown.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - WikiPathways:WP392
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - WikiPathways:WP392
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- GPX1/GPX2 and Gtt1 Methods remain abstract-limited. Gtt2 figure pixels/supplements
  and exact expression tag/host were not inspected. Hyr1 structural redox ambiguity
  and GLR1 residue-numbering differences prevent additional residue-level mechanism
  claims. The generic glutaredoxin internal disulfide is not a mixed glutathione disulfide,
  and its physiological predominance is unknown.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Fifty-five edges
  retain the mycothiol conjugate chemistry and conditional metal evidence, and extend
  the yeast glutathione graph with exact Hyr1 H2O2 chemistry and a generic glutaredoxin
  reduction branch. Seven native equations balance, with protein reactive parts and
  variable conjugates explicit. Six current SGD-UniProt source-element locators are
  verified; no unspecified glutaredoxin isoform was invented.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
