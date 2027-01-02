# Scientific self-review of lipoate biosynthesis and incorporation

- Review: 20261213T094619Z-lipoate-incorporation-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T09:42:48Z
- Finished UTC: 2026-12-13T09:46:19Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

26 edges strengthen LipB/LipA construct and assay evidence; the LipA cluster formula discrepancy prevents a complete chemical-support verdict.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base e77d1cfffb4559483b7f4d81644f4e8e3734c978.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-501 | data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml | maintained | lipoate biosynthesis and incorporation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-501 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-501 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-501 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-501 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-501 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-501 | ========== 8251 passed, 3 skipped, 12 warnings in 2360.37s (0:39:20) =========== Full suite ran once for unchanged cohort86–88 at e77d1cfffb4559483b7f4d81644f4e8e3734c978. |
| just lint | passed | True | MetaCyc:PWY0-501 | All checks passed at the same frozen cohort revision. |
| just render-pages | passed | True | MetaCyc:PWY0-501 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-501 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch87/kgx | passed | True | MetaCyc:PWY0-501 | All 26 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-501 | No whitespace errors. |

## Scientific And Domain Assessments

### Pathway and preparation identity

identity: supported. Targets: MetaCyc:PWY0-501.

The record retains E. coli K-12 source identity and two verified LipB and LipA protein accessions. Source organism, recombinant host and experimentally tested construct remain distinct; the 2003 in-vivo lipA rescue uses Salmonella typhi lipA in E. coli recipients.

### Directed material chemistry

graph: unknown. Targets: MetaCyc:PWY0-501.

Two native activities contain 17 explicit material roles and one core connection. Both equations balance using the selected Rhea formulas; only LipB balances using independent pinned ChEBI formulas. CHEBI:33722 reports H4Fe4S4 with charge 2 while its InChI and the selected Rhea formula omit hydrogen, producing a four-hydrogen discrepancy in the LipA authority replay.

### Causal predicates and empirical scope

evidence: supported. Targets: MetaCyc:PWY0-501.

Complete 2003 LipB scientific text and all seven original figures support tagged 213-residue LipB transfer experiments; the shorter 191-residue overproduced form is unstable. The full text reports complementation by both ORFs despite stronger abstract wording. Complete extracted 2003 LipA text, Methods and captions support octanoylated protein sulfur insertion, with Salmonella rescue distinguished from the separate purified-protein assay. Two SAM molecules per formal reaction do not imply stoichiometric coupling in every assay. Two LipA clusters and the later single-polypeptide sulfur conclusion remain source-scoped.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY0-501.

All 26 original edges retain local endpoints. Native taxa, participants, reactions and source mappings remain unchanged. Every current reference hash has a selected source object.

### Unresolved properties and unavailable sources

evidence: unknown. Targets: MetaCyc:PWY0-501.

The 2003 publisher PDF was available as extracted text, with OCR ambiguities and no readable original pixels. Five later studies were available as abstracts; detailed mutant controls, oligomer comparisons and full Methods remain limited accordingly. Nine historical source hashes were not recovered in bounded searches including ignored files. Refreshed current references retain historical metadata in the curation report. The cluster formula conflict is explicit and unresolved; no authority entry or reaction stoichiometry is silently changed.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-501.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### lipa-cluster-formula: LipA cluster formula disagrees across source representations

major / open / confirmed; issue key: lipoate-incorporation-20261212-cluster-formula.

Two native activities contain 17 explicit material roles and one core connection. Both equations balance using the selected Rhea formulas; only LipB balances using independent pinned ChEBI formulas. CHEBI:33722 reports H4Fe4S4 with charge 2 while its InChI and the selected Rhea formula omit hydrogen, producing a four-hydrogen discrepancy in the LipA authority replay.

## Recommended Actions And Acceptance Checks

### resolve-lipa-cluster-formula

Resolve CHEBI:33722 formula, charge and structure consistency against authoritative source history; then repeat LipA element/charge validation without inventing a hydrogen adjustment.

- Inspect exact authority versions and the Rhea participant representation; retain evidence for any correction.
- Write supported changes through native history, regenerate and validate, and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Exact MetaCyc objects, directed Rhea families and pinned ChEBI authority; native-reading-receipt.json; formal-chemistry-check.json; chemistry-reading-receipt.json | supports | Two native activities contain 17 explicit material roles and one core connection. Both equations balance using the selected Rhea formulas; only LipB balances using independent pinned ChEBI formulas. CHEBI:33722 reports H4Fe4S4 with charge 2 while its InChI and the selected Rhea formula omit hydrogen, producing a four-hydrogen discrepancy in the LipA authority replay. |
| identity | Complete pathway and source-specific endpoint qualifiers; baseline-reading-receipt.json; protein-reading-receipt.json; draft-reading-receipt.json | supports | The record retains E. coli K-12 source identity and two verified LipB and LipA protein accessions. Source organism, recombinant host and experimentally tested construct remain distinct; the 2003 in-vivo lipA rescue uses Salmonella typhi lipA in E. coli recipients. |
| primary | PMID:12591875; PMID:14700636; PMID:15157071; PMID:15362861; PMID:15642479; PMID:15740115; PMID:16342964; Source-specific primary reading receipts and validated source files | supports | Complete 2003 LipB scientific text and all seven original figures support tagged 213-residue LipB transfer experiments; the shorter 191-residue overproduced form is unstable. The full text reports complementation by both ORFs despite stronger abstract wording. Complete extracted 2003 LipA text, Methods and captions support octanoylated protein sulfur insertion, with Salmonella rescue distinguished from the separate purified-protein assay. Two SAM molecules per formal reaction do not imply stoichiometric coupling in every assay. Two LipA clusters and the later single-polypeptide sulfur conclusion remain source-scoped. |
| boundaries | Bounded original-hash recovery and lawful source acquisition; baseline-source-locations.json; primary reading receipts; preview-curation.json | supports | The 2003 publisher PDF was available as extracted text, with OCR ambiguities and no readable original pixels. Five later studies were available as abstracts; detailed mutant controls, oligomer comparisons and full Methods remain limited accordingly. Nine historical source hashes were not recovered in bounded searches including ignored files. Refreshed current references retain historical metadata in the curation report. The cluster formula conflict is explicit and unresolved; no authority entry or reaction stoichiometry is silently changed. |
| projection | data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml; pages/records/MetaCyc_PWY0-501.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 26 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/lipoate-incorporation-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 2003 publisher PDF was available as extracted text, with OCR ambiguities and no readable original pixels. Five later studies were available as abstracts; detailed mutant controls, oligomer comparisons and full Methods remain limited accordingly. Nine historical source hashes were not recovered in bounded searches including ignored files. Refreshed current references retain historical metadata in the curation report. The cluster formula conflict is explicit and unresolved; no authority entry or reaction stoichiometry is silently changed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 48 edges preserve local endpoints. All 31 material roles retain native coefficients; five Rhea equations balance and four independent ChEBI equations balance. The LipA four-hydrogen authority discrepancy remains unresolved. CitC preparation identity, LipB constructs and LipA rescue species retain explicit evidence boundaries. Source-specific text and image inspection receipts distinguish full texts, abstracts and inaccessible originals.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T094619Z-lipoate-incorporation-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of lipoate biosynthesis and incorporation
started_at: '2026-12-13T09:42:48Z'
finished_at: '2026-12-13T09:46:19Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: 26 edges strengthen LipB/LipA construct and assay evidence; the LipA cluster
  formula discrepancy prevents a complete chemical-support verdict.
source:
  git_revision: e77d1cfffb4559483b7f4d81644f4e8e3734c978
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 2680908ef1c61dd4b335982065e22cd87ebd5d2c8e7b130691fd294c93a401e4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 29961821ea8167402b8272535d33d05c850d42b84d17477074da459a29175532
    role: context
  - path: data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml
    sha256: 3ac2c263640cf00b276fc7dc7e17dd08bbd290b45fd9956d49c4a67a463e0201
    role: target
  - path: research/causal_graphs/2026-12-10/eighty-seventh-batch-authority-additions.json
    sha256: 1c925b3f303c48aa4b558bff33228812516d24c8ff850c1fd6cdca8d279767e4
    role: context
  - path: research/causal_graphs/2026-12-10/lipoate-incorporation-sources.json
    sha256: acad7f26ad441df7094818a08b8139d862c6f4e850a5bdec1e79bd796fdc65f6
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY0-501
  path: data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml
  label: lipoate biosynthesis and incorporation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-501
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-501
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-501
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-501
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-501
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-501
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2360.37s (0:39:20) ===========
    Full suite ran once for unchanged cohort86–88 at e77d1cfffb4559483b7f4d81644f4e8e3734c978.
  target_ids:
  - MetaCyc:PWY0-501
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed at the same frozen cohort revision.
  target_ids:
  - MetaCyc:PWY0-501
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-501
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:PWY0-501
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch87/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch87/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 26 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-501
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-501
evidence:
- evidence_id: native
  kind: database
  reference: Exact MetaCyc objects, directed Rhea families and pinned ChEBI authority
  locator: native-reading-receipt.json; formal-chemistry-check.json; chemistry-reading-receipt.json
  summary: Two native activities contain 17 explicit material roles and one core connection.
    Both equations balance using the selected Rhea formulas; only LipB balances using
    independent pinned ChEBI formulas. CHEBI:33722 reports H4Fe4S4 with charge 2 while
    its InChI and the selected Rhea formula omit hydrogen, producing a four-hydrogen
    discrepancy in the LipA authority replay.
  accessed_at: '2026-12-13T09:46:19Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: Complete pathway and source-specific endpoint qualifiers
  locator: baseline-reading-receipt.json; protein-reading-receipt.json; draft-reading-receipt.json
  summary: The record retains E. coli K-12 source identity and two verified LipB and
    LipA protein accessions. Source organism, recombinant host and experimentally
    tested construct remain distinct; the 2003 in-vivo lipA rescue uses Salmonella
    typhi lipA in E. coli recipients.
  accessed_at: '2026-12-13T09:46:19Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:12591875; PMID:14700636; PMID:15157071; PMID:15362861; PMID:15642479;
    PMID:15740115; PMID:16342964
  locator: Source-specific primary reading receipts and validated source files
  summary: Complete 2003 LipB scientific text and all seven original figures support
    tagged 213-residue LipB transfer experiments; the shorter 191-residue overproduced
    form is unstable. The full text reports complementation by both ORFs despite stronger
    abstract wording. Complete extracted 2003 LipA text, Methods and captions support
    octanoylated protein sulfur insertion, with Salmonella rescue distinguished from
    the separate purified-protein assay. Two SAM molecules per formal reaction do
    not imply stoichiometric coupling in every assay. Two LipA clusters and the later
    single-polypeptide sulfur conclusion remain source-scoped.
  accessed_at: '2026-12-13T09:46:19Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Bounded original-hash recovery and lawful source acquisition
  locator: baseline-source-locations.json; primary reading receipts; preview-curation.json
  summary: The 2003 publisher PDF was available as extracted text, with OCR ambiguities
    and no readable original pixels. Five later studies were available as abstracts;
    detailed mutant controls, oligomer comparisons and full Methods remain limited
    accordingly. Nine historical source hashes were not recovered in bounded searches
    including ignored files. Refreshed current references retain historical metadata
    in the curation report. The cluster formula conflict is explicit and unresolved;
    no authority entry or reaction stoichiometry is silently changed.
  search_scope: Exact selected pathways and explicitly searched local roots, including
    hidden and ignored files; no global absence claim.
  accessed_at: '2026-12-13T09:46:19Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml; pages/records/MetaCyc_PWY0-501.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T09:46:19Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 26 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/lipoate-incorporation-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T09:46:19Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Pathway and preparation identity
  outcome: supported
  summary: The record retains E. coli K-12 source identity and two verified LipB and
    LipA protein accessions. Source organism, recombinant host and experimentally
    tested construct remain distinct; the 2003 in-vivo lipA rescue uses Salmonella
    typhi lipA in E. coli recipients.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY0-501
- assessment_id: material
  area: graph
  topic: Directed material chemistry
  outcome: unknown
  summary: Two native activities contain 17 explicit material roles and one core connection.
    Both equations balance using the selected Rhea formulas; only LipB balances using
    independent pinned ChEBI formulas. CHEBI:33722 reports H4Fe4S4 with charge 2 while
    its InChI and the selected Rhea formula omit hydrogen, producing a four-hydrogen
    discrepancy in the LipA authority replay.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY0-501
- assessment_id: causality
  area: evidence
  topic: Causal predicates and empirical scope
  outcome: supported
  summary: Complete 2003 LipB scientific text and all seven original figures support
    tagged 213-residue LipB transfer experiments; the shorter 191-residue overproduced
    form is unstable. The full text reports complementation by both ORFs despite stronger
    abstract wording. Complete extracted 2003 LipA text, Methods and captions support
    octanoylated protein sulfur insertion, with Salmonella rescue distinguished from
    the separate purified-protein assay. Two SAM molecules per formal reaction do
    not imply stoichiometric coupling in every assay. Two LipA clusters and the later
    single-polypeptide sulfur conclusion remain source-scoped.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY0-501
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 26 original edges retain local endpoints. Native taxa, participants,
    reactions and source mappings remain unchanged. Every current reference hash has
    a selected source object.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: The record retains E. coli K-12 source identity and two verified LipB and
      LipA protein accessions. Source organism, recombinant host and experimentally
      tested construct remain distinct; the 2003 in-vivo lipA rescue uses Salmonella
      typhi lipA in E. coli recipients.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The 2003 publisher PDF was available as extracted text, with OCR ambiguities
      and no readable original pixels. Five later studies were available as abstracts;
      detailed mutant controls, oligomer comparisons and full Methods remain limited
      accordingly. Nine historical source hashes were not recovered in bounded searches
      including ignored files. Refreshed current references retain historical metadata
      in the curation report. The cluster formula conflict is explicit and unresolved;
      no authority entry or reaction stoichiometry is silently changed.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 26 original edges retain local endpoints. Native taxa, participants,
      reactions and source mappings remain unchanged. Every current reference hash
      has a selected source object.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Purified-protein experiments, complementation, historical extracts and
      database annotations retain distinct support levels.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY0-501
- assessment_id: limits
  area: evidence
  topic: Unresolved properties and unavailable sources
  outcome: unknown
  summary: The 2003 publisher PDF was available as extracted text, with OCR ambiguities
    and no readable original pixels. Five later studies were available as abstracts;
    detailed mutant controls, oligomer comparisons and full Methods remain limited
    accordingly. Nine historical source hashes were not recovered in bounded searches
    including ignored files. Refreshed current references retain historical metadata
    in the curation report. The cluster formula conflict is explicit and unresolved;
    no authority entry or reaction stoichiometry is silently changed.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY0-501
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-501
  evidence_ids:
  - projection
findings:
- finding_id: lipa-cluster-formula
  issue_key: lipoate-incorporation-20261212-cluster-formula
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: LipA cluster formula disagrees across source representations
  description: Two native activities contain 17 explicit material roles and one core
    connection. Both equations balance using the selected Rhea formulas; only LipB
    balances using independent pinned ChEBI formulas. CHEBI:33722 reports H4Fe4S4
    with charge 2 while its InChI and the selected Rhea formula omit hydrogen, producing
    a four-hydrogen discrepancy in the LipA authority replay.
  target_ids:
  - MetaCyc:PWY0-501
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - boundaries
  normalization_reason: A balanced Rhea formula replay does not resolve conflicting
    pinned authority formula and structure representations.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml
    role: maintained pathway record
actions:
- action_id: resolve-lipa-cluster-formula
  description: Resolve CHEBI:33722 formula, charge and structure consistency against
    authoritative source history; then repeat LipA element/charge validation without
    inventing a hydrogen adjustment.
  finding_ids:
  - lipa-cluster-formula
  target_ids:
  - MetaCyc:PWY0-501
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact authority versions and the Rhea participant representation; retain
    evidence for any correction.
  - Write supported changes through native history, regenerate and validate, and save
    a successor scientific assessment.
limitations:
- Agent self-review, not independent or human approval.
- The 2003 publisher PDF was available as extracted text, with OCR ambiguities and
  no readable original pixels. Five later studies were available as abstracts; detailed
  mutant controls, oligomer comparisons and full Methods remain limited accordingly.
  Nine historical source hashes were not recovered in bounded searches including ignored
  files. Refreshed current references retain historical metadata in the curation report.
  The cluster formula conflict is explicit and unresolved; no authority entry or reaction
  stoichiometry is silently changed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 48 edges preserve local
  endpoints. All 31 material roles retain native coefficients; five Rhea equations
  balance and four independent ChEBI equations balance. The LipA four-hydrogen authority
  discrepancy remains unresolved. CitC preparation identity, LipB constructs and LipA
  rescue species retain explicit evidence boundaries. Source-specific text and image
  inspection receipts distinguish full texts, abstracts and inaccessible originals.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
