# Scientific self-review of dtdp-l-rhamnose-biosynthesis

- Review: 20261214T120535Z-rhamnose-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Retain 31 edges, the prior six evidence-format corrections and the newly inspected 1994 original scan archive. Add bounded homology-assignment and Table1 construct support without promoting RmlB/RmlD to direct K-12 purified-enzyme evidence.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0019305 | data/pathways/dtdp-l-rhamnose-biosynthesis.yaml | maintained | dTDP-rhamnose biosynthetic process |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | GO:0019305 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | GO:0019305 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | GO:0019305 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | GO:0019305 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | GO:0019305 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | GO:0019305 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | GO:0019305 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | GO:0019305 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | GO:0019305 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | GO:0019305 | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
| git diff --check | passed | True | GO:0019305 | No whitespace errors. |

## Scientific And Domain Assessments

### identity

identity: supported. Targets: GO:0019305.

Selected E. coli K-12 protein identities and MG1655 native assemblies remain distinct from expression hosts, domain fragments and other bacterial homologs. UniProt source organism is no longer represented as assay_taxon.

### material

graph: supported. Targets: GO:0019305.

Fifteen material coefficients, four directed elemental/charge balances, two native assembly counts and three exact intermediate handoffs were verified. The final NADPH reduction uses the right-to-left member of the issued Rhea family.

### causality

evidence: supported. Targets: GO:0019305.

The RmlA abstract supports a homotetramer and both catalytic directions. The RmlC abstract separates E. coli mutant extracts from purified M. tuberculosis enzyme. The subsequently inspected thirteen original 1994 scans support source-scoped K-12 rfb-cluster homology assignments and Table 1 construct context. RmlB/RmlD are not promoted to direct K-12 purified-enzyme assignments.

### coverage

completeness: supported. Targets: GO:0019305.

All 31 edges have local endpoints and traceable source-specific evidence. Current reference hashes match selected objects. Source coverage is not equated with direct experimental evidence.

### limits

evidence: unknown. Targets: GO:0019305.

All thirteen original 1994 page scans were subsequently inspected, including six figures and five tables; original PDF bytes were not obtained. Full 1999 RmlC and 2001 RmlA methods remain unavailable. Homolog/paralog annotation limits and absent direct K-12 RmlB/RmlD assays remain explicit.

### Native and generated agreement

representation: supported. Targets: GO:0019305.

The final maintained page and KGX export preserve all 31 target edges, all 17 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### Scoped follow-up evidence

evidence: supported. Targets: GO:0019305.

The thirteen original PMC page scans, printed pages 4144–4156, include all six figures and five tables. Their unchanged bytes and per-page acquisition manifest are retained in the registered archive. Homology assignments and Table 1 constructs support the bounded annotation without new K-12 purified RmlB/RmlD assays.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Selected exact pathway evidence and retained provenance; formal-chemistry-check.json; native-scientific-reading-receipt.json | supports | Fifteen material coefficients, four directed elemental/charge balances, two native assembly counts and three exact intermediate handoffs were verified. The final NADPH reduction uses the right-to-left member of the issued Rhea family. |
| identity | Selected exact pathway evidence and retained provenance; protein-reading-receipt.json; draft-reading-receipt.json | supports | Selected E. coli K-12 protein identities and MG1655 native assemblies remain distinct from expression hosts, domain fragments and other bacterial homologs. UniProt source organism is no longer represented as assay_taxon. |
| primary | Selected exact pathway evidence and retained provenance; primary-abstract-reading-receipt.json | supports | The RmlA abstract supports a homotetramer and both catalytic directions. The RmlC abstract separates E. coli mutant extracts from purified M. tuberculosis enzyme. The subsequently inspected thirteen original 1994 scans support source-scoped K-12 rfb-cluster homology assignments and Table 1 construct context. RmlB/RmlD are not promoted to direct K-12 purified-enzyme assignments. |
| boundaries | Selected exact pathway evidence and retained provenance; historical-source-gaps.json; source-specific acquisition/rejection receipts | supports | All thirteen original 1994 page scans were subsequently inspected, including six figures and five tables; original PDF bytes were not obtained. Full 1999 RmlC and 2001 RmlA methods remain unavailable. Homolog/paralog annotation limits and absent direct K-12 RmlB/RmlD assays remain explicit. |
| projection | data/pathways/dtdp-l-rhamnose-biosynthesis.yaml; pages/records/GO_0019305.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 31 target edges, all 17 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/rhamnose-biosynthesis-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | DOI:10.1128/jb.176.13.4144-4156.1994; .temp/causal-graphs-2026-12-10/rhamnose-primary-followup/candidate-reading-receipt.json; SHA256 91c48fbc0a90617781afb177b4045b7b544a2d443750d6afb2e46b8b64b1ac8b | supports | The thirteen original PMC page scans, printed pages 4144–4156, include all six figures and five tables. Their unchanged bytes and per-page acquisition manifest are retained in the registered archive. Homology assignments and Table 1 constructs support the bounded annotation without new K-12 purified RmlB/RmlD assays. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- RmlB, RmlC and RmlD assignments retain explicit homolog/paralog annotation limits; no new K-12 purified-enzyme or physiological flux claim.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- All thirteen 1994 original scans were inspected; the original PDF, full 1999 RmlC and full 2001 RmlA methods remain unavailable.
- Replace the obsolete statement that the 1994 original was unavailable: its thirteen original scans were subsequently inspected and registered locally.
- The 1999 RmlC and 2001 RmlA full-method access limits remain; experimental strain and physiological scope remain explicit.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-rhamnose-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of dtdp-l-rhamnose-biosynthesis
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
verdict: pass_with_limitations
scientific_review: true
summary: Retain 31 edges, the prior six evidence-format corrections and the newly
  inspected 1994 original scan archive. Add bounded homology-assignment and Table1
  construct support without promoting RmlB/RmlD to direct K-12 purified-enzyme evidence.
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
  - path: data/pathways/dtdp-l-rhamnose-biosynthesis.yaml
    sha256: 1b3cf3d3e268b7356f2641b6d1e0415dfc2b71d36727b62daaa27ca1559a2b79
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261213T121851Z-rhamnose-biosynthesis-causal-graph/review.yaml
    sha256: 19fb26fe74a9f09984ab1e2bd9f8f0461a797cf590213e68113eb4b4b3d9f4b6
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
- target_id: GO:0019305
  path: data/pathways/dtdp-l-rhamnose-biosynthesis.yaml
  label: dTDP-rhamnose biosynthetic process
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/dtdp-l-rhamnose-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:0019305
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019305
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019305
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019305
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019305
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019305
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019305
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019305
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019305
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019305
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019305
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019305
  summary: No whitespace errors.
evidence:
- evidence_id: native
  kind: database
  reference: Selected exact pathway evidence and retained provenance
  locator: formal-chemistry-check.json; native-scientific-reading-receipt.json
  summary: Fifteen material coefficients, four directed elemental/charge balances,
    two native assembly counts and three exact intermediate handoffs were verified.
    The final NADPH reduction uses the right-to-left member of the issued Rhea family.
  accessed_at: '2026-12-13T12:18:51Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: Selected exact pathway evidence and retained provenance
  locator: protein-reading-receipt.json; draft-reading-receipt.json
  summary: Selected E. coli K-12 protein identities and MG1655 native assemblies remain
    distinct from expression hosts, domain fragments and other bacterial homologs.
    UniProt source organism is no longer represented as assay_taxon.
  accessed_at: '2026-12-13T12:18:51Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Selected exact pathway evidence and retained provenance
  locator: primary-abstract-reading-receipt.json
  summary: The RmlA abstract supports a homotetramer and both catalytic directions.
    The RmlC abstract separates E. coli mutant extracts from purified M. tuberculosis
    enzyme. The subsequently inspected thirteen original 1994 scans support source-scoped
    K-12 rfb-cluster homology assignments and Table 1 construct context. RmlB/RmlD
    are not promoted to direct K-12 purified-enzyme assignments.
  accessed_at: '2026-12-13T18:14:02.712408Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Selected exact pathway evidence and retained provenance
  locator: historical-source-gaps.json; source-specific acquisition/rejection receipts
  summary: All thirteen original 1994 page scans were subsequently inspected, including
    six figures and five tables; original PDF bytes were not obtained. Full 1999 RmlC
    and 2001 RmlA methods remain unavailable. Homolog/paralog annotation limits and
    absent direct K-12 RmlB/RmlD assays remain explicit.
  search_scope: Named pathway claims and primary leads; local historical-object recovery
    included hidden and ignored files. Bounded recovery failure is not global absence.
  accessed_at: '2026-12-13T18:14:02.712408Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/dtdp-l-rhamnose-biosynthesis.yaml; pages/records/GO_0019305.html
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 31 target edges,
    all 17 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/rhamnose-biosynthesis-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T12:18:51Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: followup
  kind: primary_source
  reference: DOI:10.1128/jb.176.13.4144-4156.1994
  locator: .temp/causal-graphs-2026-12-10/rhamnose-primary-followup/candidate-reading-receipt.json;
    SHA256 91c48fbc0a90617781afb177b4045b7b544a2d443750d6afb2e46b8b64b1ac8b
  accessed_at: '2026-12-13T18:14:02.712408Z'
  support: supports
  summary: The thirteen original PMC page scans, printed pages 4144–4156, include
    all six figures and five tables. Their unchanged bytes and per-page acquisition
    manifest are retained in the registered archive. Homology assignments and Table
    1 constructs support the bounded annotation without new K-12 purified RmlB/RmlD
    assays.
assessments:
- assessment_id: identity
  area: identity
  topic: identity
  outcome: supported
  summary: Selected E. coli K-12 protein identities and MG1655 native assemblies remain
    distinct from expression hosts, domain fragments and other bacterial homologs.
    UniProt source organism is no longer represented as assay_taxon.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - GO:0019305
- assessment_id: material
  area: graph
  topic: material
  outcome: supported
  summary: Fifteen material coefficients, four directed elemental/charge balances,
    two native assembly counts and three exact intermediate handoffs were verified.
    The final NADPH reduction uses the right-to-left member of the issued Rhea family.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - GO:0019305
- assessment_id: causality
  area: evidence
  topic: causality
  outcome: supported
  summary: The RmlA abstract supports a homotetramer and both catalytic directions.
    The RmlC abstract separates E. coli mutant extracts from purified M. tuberculosis
    enzyme. The subsequently inspected thirteen original 1994 scans support source-scoped
    K-12 rfb-cluster homology assignments and Table 1 construct context. RmlB/RmlD
    are not promoted to direct K-12 purified-enzyme assignments.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - GO:0019305
- assessment_id: coverage
  area: completeness
  topic: coverage
  outcome: supported
  summary: All 31 edges have local endpoints and traceable source-specific evidence.
    Current reference hashes match selected objects. Source coverage is not equated
    with direct experimental evidence.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Selected E. coli K-12 protein identities and MG1655 native assemblies remain
      distinct from expression hosts, domain fragments and other bacterial homologs.
      UniProt source organism is no longer represented as assay_taxon.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All thirteen original 1994 page scans were subsequently inspected, including
      six figures and five tables; original PDF bytes were not obtained. Full 1999
      RmlC and 2001 RmlA methods remain unavailable. Homolog/paralog annotation limits
      and absent direct K-12 RmlB/RmlD assays remain explicit.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 31 edges have local endpoints and traceable source-specific evidence.
      Current reference hashes match selected objects. Source coverage is not equated
      with direct experimental evidence.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: The RmlA abstract supports a homotetramer and both catalytic directions.
      The RmlC abstract separates E. coli mutant extracts from purified M. tuberculosis
      enzyme. The subsequently inspected thirteen original 1994 scans support source-scoped
      K-12 rfb-cluster homology assignments and Table 1 construct context. RmlB/RmlD
      are not promoted to direct K-12 purified-enzyme assignments.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - GO:0019305
- assessment_id: limits
  area: evidence
  topic: limits
  outcome: unknown
  summary: All thirteen original 1994 page scans were subsequently inspected, including
    six figures and five tables; original PDF bytes were not obtained. Full 1999 RmlC
    and 2001 RmlA methods remain unavailable. Homolog/paralog annotation limits and
    absent direct K-12 RmlB/RmlD assays remain explicit.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - GO:0019305
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The final maintained page and KGX export preserve all 31 target edges,
    all 17 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  target_ids:
  - GO:0019305
  evidence_ids:
  - projection
- assessment_id: followup
  area: evidence
  topic: Scoped follow-up evidence
  outcome: supported
  summary: The thirteen original PMC page scans, printed pages 4144–4156, include
    all six figures and five tables. Their unchanged bytes and per-page acquisition
    manifest are retained in the registered archive. Homology assignments and Table
    1 constructs support the bounded annotation without new K-12 purified RmlB/RmlD
    assays.
  evidence_ids:
  - followup
  target_ids:
  - GO:0019305
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- RmlB, RmlC and RmlD assignments retain explicit homolog/paralog annotation limits;
  no new K-12 purified-enzyme or physiological flux claim.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- All thirteen 1994 original scans were inspected; the original PDF, full 1999 RmlC
  and full 2001 RmlA methods remain unavailable.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261213T121851Z-rhamnose-biosynthesis-causal-graph
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- 'Replace the obsolete statement that the 1994 original was unavailable: its thirteen
  original scans were subsequently inspected and registered locally.'
- The 1999 RmlC and 2001 RmlA full-method access limits remain; experimental strain
  and physiological scope remain explicit.
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
