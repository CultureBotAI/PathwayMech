# Scientific self-review of lipoate biosynthesis and incorporation

- Review: 20261214T120535Z-lipoate-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Retain 26 edges and the seven evidence-format repairs; add two inspected primary references and preparation-specific support to the LipA cofactor edge. The independent cluster-formula discrepancy remains unresolved.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-501 | data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml | maintained | lipoate biosynthesis and incorporation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY0-501 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY0-501 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | MetaCyc:PWY0-501 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:PWY0-501 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY0-501 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-501 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-501 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-501 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-501 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | MetaCyc:PWY0-501 | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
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

The final maintained page and KGX export preserve all 26 target edges, all 19 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### Scoped follow-up evidence

evidence: supported. Targets: MetaCyc:PWY0-501.

The complete 2017 BioC text/captions and selected 2018 methods support two LipA clusters, auxiliary-cluster consumption and replenishment by NfuA or reconstituted IscU in anaerobic peptide-substrate assays. W3110 donor genes, N-terminal His6 tags, BL21(DE3) host and Azotobacter isc coexpression are distinct from MG1655 reference identity. Figure pixels and unselected methods remain unread. No exact physiological electron balance, obligatory complex or formula correction is established.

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
| projection | data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml; pages/records/MetaCyc_PWY0-501.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 26 target edges, all 19 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/lipoate-incorporation-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | PMID:29051382; PMID:30097094; .temp/causal-graphs-2026-12-10/lipoate-cluster-primary-followup/candidate-reading-receipt.json; SHA256 779b9a2bd4b7ded95eb5e2aa398c9893c6beecc530d1da0eed92c5447e8e484f | supports | The complete 2017 BioC text/captions and selected 2018 methods support two LipA clusters, auxiliary-cluster consumption and replenishment by NfuA or reconstituted IscU in anaerobic peptide-substrate assays. W3110 donor genes, N-terminal His6 tags, BL21(DE3) host and Azotobacter isc coexpression are distinct from MG1655 reference identity. Figure pixels and unselected methods remain unread. No exact physiological electron balance, obligatory complex or formula correction is established. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 2003 publisher PDF was available as extracted text, with OCR ambiguities and no readable original pixels. Five later studies were available as abstracts; detailed mutant controls, oligomer comparisons and full Methods remain limited accordingly. Nine historical source hashes were not recovered in bounded searches including ignored files. Refreshed current references retain historical metadata in the curation report. The cluster formula conflict is explicit and unresolved; no authority entry or reaction stoichiometry is silently changed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- New 2017/2018 text evidence does not resolve the cluster formula/redox convention, exact W3110–MG1655 allele equivalence, or physiological electron donor.
- Preserve both native equations, coefficients, source identifiers and the open LipA formula finding.
- Keep W3110 recombinant preparations distinct from the MG1655 reference; no new NfuA/IscU identity, causal edge or exact allele equivalence is asserted.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-lipoate-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of lipoate biosynthesis and incorporation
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
summary: Retain 26 edges and the seven evidence-format repairs; add two inspected
  primary references and preparation-specific support to the LipA cofactor edge. The
  independent cluster-formula discrepancy remains unresolved.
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
  - path: data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml
    sha256: fa27bde474d483727597ce1eae0257e7681c184a797896ca7a2205cd4bdf9a1a
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261213T094619Z-lipoate-incorporation-causal-graph/review.yaml
    sha256: c23e51dbb658dc07e8d6eee468cc856fccf55ec154d66ee2cd9dd8d34f9df01d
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
- target_id: MetaCyc:PWY0-501
  path: data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml
  label: lipoate biosynthesis and incorporation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-501
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY0-501
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY0-501
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY0-501
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY0-501
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY0-501
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY0-501
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY0-501
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY0-501
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY0-501
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY0-501
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY0-501
  summary: No whitespace errors.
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
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 26 target edges,
    all 19 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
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
- evidence_id: followup
  kind: primary_source
  reference: PMID:29051382; PMID:30097094
  locator: .temp/causal-graphs-2026-12-10/lipoate-cluster-primary-followup/candidate-reading-receipt.json;
    SHA256 779b9a2bd4b7ded95eb5e2aa398c9893c6beecc530d1da0eed92c5447e8e484f
  accessed_at: '2026-12-13T19:19:05.298826Z'
  support: supports
  summary: The complete 2017 BioC text/captions and selected 2018 methods support
    two LipA clusters, auxiliary-cluster consumption and replenishment by NfuA or
    reconstituted IscU in anaerobic peptide-substrate assays. W3110 donor genes, N-terminal
    His6 tags, BL21(DE3) host and Azotobacter isc coexpression are distinct from MG1655
    reference identity. Figure pixels and unselected methods remain unread. No exact
    physiological electron balance, obligatory complex or formula correction is established.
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
  summary: The final maintained page and KGX export preserve all 26 target edges,
    all 19 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  target_ids:
  - MetaCyc:PWY0-501
  evidence_ids:
  - projection
- assessment_id: followup
  area: evidence
  topic: Scoped follow-up evidence
  outcome: supported
  summary: The complete 2017 BioC text/captions and selected 2018 methods support
    two LipA clusters, auxiliary-cluster consumption and replenishment by NfuA or
    reconstituted IscU in anaerobic peptide-substrate assays. W3110 donor genes, N-terminal
    His6 tags, BL21(DE3) host and Azotobacter isc coexpression are distinct from MG1655
    reference identity. Figure pixels and unselected methods remain unread. No exact
    physiological electron balance, obligatory complex or formula correction is established.
  evidence_ids:
  - followup
  target_ids:
  - MetaCyc:PWY0-501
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
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T094619Z-lipoate-incorporation-causal-graph
    finding_id: lipa-cluster-formula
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
- New 2017/2018 text evidence does not resolve the cluster formula/redox convention,
  exact W3110–MG1655 allele equivalence, or physiological electron donor.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261213T094619Z-lipoate-incorporation-causal-graph
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- Preserve both native equations, coefficients, source identifiers and the open LipA
  formula finding.
- Keep W3110 recombinant preparations distinct from the MG1655 reference; no new NfuA/IscU
  identity, causal edge or exact allele equivalence is asserted.
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
