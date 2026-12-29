# Scientific self-review of yeast homocysteine and cysteine interconversion causal graph

- Review: 20261211T050528Z-interconversion-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T03:45:16Z
- Finished UTC: 2026-12-11T05:05:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Four issued activities have47 evidence-bearing edges and nineteen balanced material roles. Cys3/Cys4 and EC1118 variant Str3 have preparation-specific primary catalytic support. Str2 O-acetylhomoserine usage remains an explicitly evidence-limited source assignment; localization and substrate specificity are not inferred from deletion or fractionation alone.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 4f87113d33a56757c2d422ef64d80597e66bd149.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_HOMOCYS-CYS-CONVERT | data/pathways/homocysteine-and-cysteine-interconversion.yaml | maintained | homocysteine and cysteine interconversion |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_HOMOCYS-CYS-CONVERT | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_HOMOCYS-CYS-CONVERT | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_HOMOCYS-CYS-CONVERT | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_HOMOCYS-CYS-CONVERT | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_HOMOCYS-CYS-CONVERT | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_HOMOCYS-CYS-CONVERT | ========== 8252 passed, 3 skipped, 12 warnings in 3858.77s (1:04:18) =========== |
| just lint | passed | True | gomodel:YeastPathways_HOMOCYS-CYS-CONVERT | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_HOMOCYS-CYS-CONVERT | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_HOMOCYS-CYS-CONVERT | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch20/kgx | passed | True | gomodel:YeastPathways_HOMOCYS-CYS-CONVERT | All 47 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_HOMOCYS-CYS-CONVERT | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_HOMOCYS-CYS-CONVERT.

Cys4 P32582, Cys3 P31373, Str2 P47164 and Str3 P53101 map exactly to their SGD participants. Cys preparation and strain qualifiers are preserved from the preceding source inspection. Original HQ008776.1 encodes465-aa EC1118 Str3 ADO60906.1, differing solely by A82T from P53101; the purified experimental protein retained a C-terminal His6 tag.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_HOMOCYS-CYS-CONVERT.

All30 native facts and nine original YeastCyc frames were inspected. Cys3 ammonia was normalized to the already declared ammonium node; a formal Str2 proton output was added without duplicating participants. Four complete Rhea families balance nineteen material roles, and four exact record memberships connect the issued activities. No handoff edges are invented for a cyclic source pathway.

### Catalytic and cofactor evidence

evidence: supported. Targets: gomodel:YeastPathways_HOMOCYS-CYS-CONVERT.

Ono1994 native Cys4 and Jhee2000 recombinant Cys4 support catalysis/PLP with their distinct preparations; Ono1993 final DARK1 Cys3 supports cystathionine cleavage and PLP dependence. Hansen2000 abstract identifies Str2/Str3 presumptively from gene disruption. Holt2011 complete text, Tables1-3 and all four original figures support purified variant Str3 beta-lyase activity through HPLC pyruvate and absent alpha-ketobutyrate, with an empty-vector control. A428 co-elution supports PLP association after PLP-containing purification.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_HOMOCYS-CYS-CONVERT.

All30 native facts, four source reactions, four exact protein identities and complete reviewed annotations were checked in both directions. Nineteen balanced material roles, four record memberships and three preparation-specific catalytic edges are covered. Missing direct Str2 substrate evidence and unresolved compartment evidence are explicit.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_HOMOCYS-CYS-CONVERT.

YeastCyc assigns both O-acetyl and O-succinyl reactions to Str2; current UniProt only assigns O-succinyl RHEA20397. Genetic evidence does not directly validate O-acetyl substrate usage, so no Str2 catalyzes edge is added. Str3 kinetic-unit inconsistency, homology-based Lys213 and variant/tag limits remain explicit. Yi2002 and Schafer2001 peroxisomal-fraction proteomics are not promoted to a definitive organellar-location edge because contamination and matrix carryover remain relevant.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_HOMOCYS-CYS-CONVERT.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_HOMOCYS-CYS-CONVERT; nine original YeastCyc22.5 frames; Rhea142; ChEBI255; Complete original source objects, exact endpoint identity and evidence annotations. | supports | All30 native facts and nine original YeastCyc frames were inspected. Cys3 ammonia was normalized to the already declared ammonium node; a formal Str2 proton output was added without duplicating participants. Four complete Rhea families balance nineteen material roles, and four exact record memberships connect the issued activities. No handoff edges are invented for a cyclic source pathway. |
| identity | UniProtKB:P32582, P31373, P47164, P53101; original NCBI HQ008776.1 CDS ADO60906.1; Complete original source objects, exact endpoint identity and evidence annotations. | supports | Cys4 P32582, Cys3 P31373, Str2 P47164 and Str3 P53101 map exactly to their SGD participants. Cys preparation and strain qualifiers are preserved from the preceding source inspection. Original HQ008776.1 encodes465-aa EC1118 Str3 ADO60906.1, differing solely by A82T from P53101; the purified experimental protein retained a C-terminal His6 tag. |
| primary | PMID:8017103; PMID:10766767; PMID:8511969; PMID:11051561; PMID:10821189; PMID:21478306; PMID:12298092; PMID:11565790; Reused complete Ono1993/1994 and Jhee2000 scientific texts and inspected figures; Holt2011 entire scientific text/Methods/Tables1-3/captions and four original figures; Yi2002/Schafer2001 entire scientific texts/tables plus selected original Methods/Str3-row/discussion pages. Maclean2000 and Hansen2000 primary abstracts only. | supports | Ono1994 native Cys4 and Jhee2000 recombinant Cys4 support catalysis/PLP with their distinct preparations; Ono1993 final DARK1 Cys3 supports cystathionine cleavage and PLP dependence. Hansen2000 abstract identifies Str2/Str3 presumptively from gene disruption. Holt2011 complete text, Tables1-3 and all four original figures support purified variant Str3 beta-lyase activity through HPLC pyruvate and absent alpha-ketobutyrate, with an empty-vector control. A428 co-elution supports PLP association after PLP-containing purification. |
| boundaries | PMID:8017103; PMID:10766767; PMID:8511969; PMID:11051561; PMID:10821189; PMID:21478306; PMID:12298092; PMID:11565790; Reused complete Ono1993/1994 and Jhee2000 scientific texts and inspected figures; Holt2011 entire scientific text/Methods/Tables1-3/captions and four original figures; Yi2002/Schafer2001 entire scientific texts/tables plus selected original Methods/Str3-row/discussion pages. Maclean2000 and Hansen2000 primary abstracts only. | supports | YeastCyc assigns both O-acetyl and O-succinyl reactions to Str2; current UniProt only assigns O-succinyl RHEA20397. Genetic evidence does not directly validate O-acetyl substrate usage, so no Str2 catalyzes edge is added. Str3 kinetic-unit inconsistency, homology-based Lys213 and variant/tag limits remain explicit. Yi2002 and Schafer2001 peroxisomal-fraction proteomics are not promoted to a definitive organellar-location edge because contamination and matrix carryover remain relevant. |
| projection | data/pathways/homocysteine-and-cysteine-interconversion.yaml; pages/records/gomodel_YeastPathways_HOMOCYS-CYS-CONVERT.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 47 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/interconversion-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Str2 O-acetyl substrate usage is an integrated native assignment; no inspected substrate-specific primary assay resolves its difference from the UniProt O-succinyl annotation.
- Historical native Cys preparations and recombinant inserts are not assumed sequence-identical to current S288c proteins. Early Cys3 fractions contained Met17/proteolytic products; the final DARK1 preparation is distinguished.
- The1994 modest Cys4 SAM effect conflicts with the later primary abstract; no universal activation edge is added. Spectroscopic aminoacrylate evidence is not a resolved yeast residue mechanism.
- Purified Str3 is the EC1118 A82T allele with C-terminal His6. Table1 specific-activity/turnover-unit inconsistency prevents exact kinetic constants. DTNB detects free thiol; HPLC directly supports pyruvate, not every formal product.
- Str3 PLP-associated absorption is not an apoenzyme rescue, occupancy measurement or direct Lys213-adduct observation.
- Yi2002/Schafer2001 fraction-MS observations support condition-specific association; contamination and matrix carryover prevent a definitive peroxisome-location edge. Existing Huh2003 protein-location assertions remain reviewed database annotations, not independently re-reviewed imaging.
- Native reaction cytosol assignments do not follow automatically from protein location. No physical handoff, transport, channeling or universal cellular complex stoichiometry is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All eight cohort records were held unchanged during the shared required full suite. Four Rhea identities were added from an independent pinned ontology and matched to complete current source equations. Met8 cobalt assays remain distinct from iron-insertion complementation; Str2 O-acetyl substrate assignment remains integrated and evidence-limited. All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T050528Z-interconversion-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast homocysteine and cysteine interconversion causal
  graph
started_at: '2026-12-11T03:45:16Z'
finished_at: '2026-12-11T05:05:28Z'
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
summary: Four issued activities have47 evidence-bearing edges and nineteen balanced
  material roles. Cys3/Cys4 and EC1118 variant Str3 have preparation-specific primary
  catalytic support. Str2 O-acetylhomoserine usage remains an explicitly evidence-limited
  source assignment; localization and substrate specificity are not inferred from
  deletion or fractionation alone.
source:
  git_revision: 4f87113d33a56757c2d422ef64d80597e66bd149
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: d1ce64aa12ed4105e2f63b5bec8f23ae56171f0a3fdeb24dff69c12bd4671f60
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: cfc56fea9648e6541f762dd8d909899c9988f51324fddd8265e847eac27980cb
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 813989937d0f4485c3203562591fcfc64758f81567630510c7d2ac8361cc3916
    role: context
  - path: data/pathways/homocysteine-and-cysteine-interconversion.yaml
    sha256: 17d669feaa59a86c5306395ddb343d71d9847e54f908de195e98c7b2d7c00214
    role: target
  - path: research/causal_graphs/2026-12-10/interconversion-yeast-sources.json
    sha256: d0058cc2a8a9e513a3cac61c3866c23b74fe375534604623a30a879b39459cae
    role: context
  - path: research/causal_graphs/2026-12-10/twentieth-batch-authority-additions.json
    sha256: 5308570f896a6a0504b691735b01db8a5fc3e8c8675270be4900c2175e59848e
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
  path: data/pathways/homocysteine-and-cysteine-interconversion.yaml
  label: homocysteine and cysteine interconversion
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/homocysteine-and-cysteine-interconversion.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 3858.77s (1:04:18) ===========
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch20/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch20/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 47 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_HOMOCYS-CYS-CONVERT; nine original YeastCyc22.5
    frames; Rhea142; ChEBI255
  locator: Complete original source objects, exact endpoint identity and evidence
    annotations.
  summary: All30 native facts and nine original YeastCyc frames were inspected. Cys3
    ammonia was normalized to the already declared ammonium node; a formal Str2 proton
    output was added without duplicating participants. Four complete Rhea families
    balance nineteen material roles, and four exact record memberships connect the
    issued activities. No handoff edges are invented for a cyclic source pathway.
  accessed_at: '2026-12-11T05:05:28Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P32582, P31373, P47164, P53101; original NCBI HQ008776.1 CDS
    ADO60906.1
  locator: Complete original source objects, exact endpoint identity and evidence
    annotations.
  summary: Cys4 P32582, Cys3 P31373, Str2 P47164 and Str3 P53101 map exactly to their
    SGD participants. Cys preparation and strain qualifiers are preserved from the
    preceding source inspection. Original HQ008776.1 encodes465-aa EC1118 Str3 ADO60906.1,
    differing solely by A82T from P53101; the purified experimental protein retained
    a C-terminal His6 tag.
  accessed_at: '2026-12-11T05:05:28Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:8017103; PMID:10766767; PMID:8511969; PMID:11051561; PMID:10821189;
    PMID:21478306; PMID:12298092; PMID:11565790
  locator: Reused complete Ono1993/1994 and Jhee2000 scientific texts and inspected
    figures; Holt2011 entire scientific text/Methods/Tables1-3/captions and four original
    figures; Yi2002/Schafer2001 entire scientific texts/tables plus selected original
    Methods/Str3-row/discussion pages. Maclean2000 and Hansen2000 primary abstracts
    only.
  summary: Ono1994 native Cys4 and Jhee2000 recombinant Cys4 support catalysis/PLP
    with their distinct preparations; Ono1993 final DARK1 Cys3 supports cystathionine
    cleavage and PLP dependence. Hansen2000 abstract identifies Str2/Str3 presumptively
    from gene disruption. Holt2011 complete text, Tables1-3 and all four original
    figures support purified variant Str3 beta-lyase activity through HPLC pyruvate
    and absent alpha-ketobutyrate, with an empty-vector control. A428 co-elution supports
    PLP association after PLP-containing purification.
  accessed_at: '2026-12-11T05:05:28Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:8017103; PMID:10766767; PMID:8511969; PMID:11051561; PMID:10821189;
    PMID:21478306; PMID:12298092; PMID:11565790
  locator: Reused complete Ono1993/1994 and Jhee2000 scientific texts and inspected
    figures; Holt2011 entire scientific text/Methods/Tables1-3/captions and four original
    figures; Yi2002/Schafer2001 entire scientific texts/tables plus selected original
    Methods/Str3-row/discussion pages. Maclean2000 and Hansen2000 primary abstracts
    only.
  summary: YeastCyc assigns both O-acetyl and O-succinyl reactions to Str2; current
    UniProt only assigns O-succinyl RHEA20397. Genetic evidence does not directly
    validate O-acetyl substrate usage, so no Str2 catalyzes edge is added. Str3 kinetic-unit
    inconsistency, homology-based Lys213 and variant/tag limits remain explicit. Yi2002
    and Schafer2001 peroxisomal-fraction proteomics are not promoted to a definitive
    organellar-location edge because contamination and matrix carryover remain relevant.
  accessed_at: '2026-12-11T05:05:28Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/homocysteine-and-cysteine-interconversion.yaml; pages/records/gomodel_YeastPathways_HOMOCYS-CYS-CONVERT.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T05:05:28Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 47 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/interconversion-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T05:05:28Z'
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
  summary: Cys4 P32582, Cys3 P31373, Str2 P47164 and Str3 P53101 map exactly to their
    SGD participants. Cys preparation and strain qualifiers are preserved from the
    preceding source inspection. Original HQ008776.1 encodes465-aa EC1118 Str3 ADO60906.1,
    differing solely by A82T from P53101; the purified experimental protein retained
    a C-terminal His6 tag.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All30 native facts and nine original YeastCyc frames were inspected. Cys3
    ammonia was normalized to the already declared ammonium node; a formal Str2 proton
    output was added without duplicating participants. Four complete Rhea families
    balance nineteen material roles, and four exact record memberships connect the
    issued activities. No handoff edges are invented for a cyclic source pathway.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: Ono1994 native Cys4 and Jhee2000 recombinant Cys4 support catalysis/PLP
    with their distinct preparations; Ono1993 final DARK1 Cys3 supports cystathionine
    cleavage and PLP dependence. Hansen2000 abstract identifies Str2/Str3 presumptively
    from gene disruption. Holt2011 complete text, Tables1-3 and all four original
    figures support purified variant Str3 beta-lyase activity through HPLC pyruvate
    and absent alpha-ketobutyrate, with an empty-vector control. A428 co-elution supports
    PLP association after PLP-containing purification.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All30 native facts, four source reactions, four exact protein identities
    and complete reviewed annotations were checked in both directions. Nineteen balanced
    material roles, four record memberships and three preparation-specific catalytic
    edges are covered. Missing direct Str2 substrate evidence and unresolved compartment
    evidence are explicit.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference proteins are distinguished from native IS66-4C/DARK1 Cys
      preparations, PSTR4-2 Cys4 expressed in XL1-blue, EC1118 Str3 expressed in BL21(DE3),
      and oleate-induced BY4743/BJ1991 peroxisomal-fraction studies.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All30 native facts and nine original YeastCyc frames were inspected. Cys3
      ammonia was normalized to the already declared ammonium node; a formal Str2
      proton output was added without duplicating participants. Four complete Rhea
      families balance nineteen material roles, and four exact record memberships
      connect the issued activities. No handoff edges are invented for a cyclic source
      pathway.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All30 native facts, four source reactions, four exact protein identities
      and complete reviewed annotations were checked in both directions. Nineteen
      balanced material roles, four record memberships and three preparation-specific
      catalytic edges are covered. Missing direct Str2 substrate evidence and unresolved
      compartment evidence are explicit.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Integrated assertions, homology annotations, primary biochemical/genetic
      assays and proposed mechanisms remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: YeastCyc assigns both O-acetyl and O-succinyl reactions to Str2; current
    UniProt only assigns O-succinyl RHEA20397. Genetic evidence does not directly
    validate O-acetyl substrate usage, so no Str2 catalyzes edge is added. Str3 kinetic-unit
    inconsistency, homology-based Lys213 and variant/tag limits remain explicit. Yi2002
    and Schafer2001 peroxisomal-fraction proteomics are not promoted to a definitive
    organellar-location edge because contamination and matrix carryover remain relevant.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_HOMOCYS-CYS-CONVERT
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Str2 O-acetyl substrate usage is an integrated native assignment; no inspected substrate-specific
  primary assay resolves its difference from the UniProt O-succinyl annotation.
- Historical native Cys preparations and recombinant inserts are not assumed sequence-identical
  to current S288c proteins. Early Cys3 fractions contained Met17/proteolytic products;
  the final DARK1 preparation is distinguished.
- The1994 modest Cys4 SAM effect conflicts with the later primary abstract; no universal
  activation edge is added. Spectroscopic aminoacrylate evidence is not a resolved
  yeast residue mechanism.
- Purified Str3 is the EC1118 A82T allele with C-terminal His6. Table1 specific-activity/turnover-unit
  inconsistency prevents exact kinetic constants. DTNB detects free thiol; HPLC directly
  supports pyruvate, not every formal product.
- Str3 PLP-associated absorption is not an apoenzyme rescue, occupancy measurement
  or direct Lys213-adduct observation.
- Yi2002/Schafer2001 fraction-MS observations support condition-specific association;
  contamination and matrix carryover prevent a definitive peroxisome-location edge.
  Existing Huh2003 protein-location assertions remain reviewed database annotations,
  not independently re-reviewed imaging.
- Native reaction cytosol assignments do not follow automatically from protein location.
  No physical handoff, transport, channeling or universal cellular complex stoichiometry
  is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All eight cohort records were held unchanged during the shared required full suite.
  Four Rhea identities were added from an independent pinned ontology and matched
  to complete current source equations. Met8 cobalt assays remain distinct from iron-insertion
  complementation; Str2 O-acetyl substrate assignment remains integrated and evidence-limited.
  All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
