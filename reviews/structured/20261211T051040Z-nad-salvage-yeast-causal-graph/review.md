# Scientific self-review of yeast NAD salvage and Sir2 causal graph

- Review: 20261211T051040Z-nad-salvage-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T03:45:37Z
- Finished UTC: 2026-12-11T05:10:40Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Five native activities have 44 evidence-bearing edges and thirty-two balanced material roles. NAD, ammonium and protonated lysyl-residue identities are corrected. Pnc1-mediated nicotinamide clearance relieves Sir2 inhibition in a construct-scoped reporter assay; structural zinc and Nma/Npt mechanistic limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 4f87113d33a56757c2d422ef64d80597e66bd149.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP171 | data/pathways/nad-salvage-pathway-v.yaml | maintained | NAD salvage pathway V |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | WikiPathways:WP171 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP171 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | WikiPathways:WP171 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | WikiPathways:WP171 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | WikiPathways:WP171 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | WikiPathways:WP171 | ========== 8252 passed, 3 skipped, 12 warnings in 3858.77s (1:04:18) =========== |
| just lint | passed | True | WikiPathways:WP171 | All checks passed. |
| just render-pages | passed | True | WikiPathways:WP171 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | WikiPathways:WP171 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch22/kgx | passed | True | WikiPathways:WP171 | All 44 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | WikiPathways:WP171 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: WikiPathways:WP171.

Six exact S288c protein identities are retained within the species-scoped pathway: Pnc1 P53184, Npt1 P39683, Nma1 Q06178, Nma2 P53204, Qns1 P38795 and Sir2 P06700. Untagged recombinant Pnc1, native contaminant-crystal Pnc1, His6-Pnc1/C167A at40-50% purity, GST-Sir2 reporter assays and tag-cleaved truncated C543S Sir2-Sir4 crystals are distinct preparations.

### Complete material chemistry

graph: supported. Targets: WikiPathways:WP171.

The complete pinned WP171 GPML was inspected, including all 38 represented source roles, alternative Nma nodes, source attributes and excluded external pathway connectors. Five Rhea reactions balance thirty-two material roles. Sir2 generic protein remainder cancels while CHEBI61930 and29969 encode the reactive acetyllysyl and protonated lysyl residues. The SIR2 node has a wrong PNC1 webpage attribute but an agreeing Sir2 label and SGD ID. Npt1 Rhea139/142 labels differ only in the display order of nicotinate and PRPP.

### Catalytic and cofactor evidence

evidence: supported. Targets: WikiPathways:WP171.

Ghislain2002 native fractions/deletion and Hu2007 recombinant ammonia assays support Pnc1 nicotinamide hydrolysis. Gallo2004 reporter experiments show added NAM inhibition and WT Pnc1 rescue; C167A does not rescue, supporting indirect activation by inhibitor clearance. Hsu2013 and Hu2007 structures support bound Sir2 and Pnc1 zinc. Bieganowski2003 directly supports Qns1 glutamine-dependent synthesis; the shared Nma evidence retains the NMN-versus-NaMN distinction.

### Bidirectional source coverage

completeness: supported. Targets: WikiPathways:WP171.

All native GPML elements and 38 represented assertions, six full reviewed protein projections and five complete Rhea families were assessed against the complete baseline/generated record. Thirty-two material roles remain directionally faithful. Three added relations cover Pnc1-bound zinc, NAM inhibition of Sir2 and indirect Pnc1 activation of Sir2; experimental and protein-residue scope is explicit.

### Unresolved experimental scope

evidence: unknown. Targets: WikiPathways:WP171.

Pnc1 activation of Sir2 is indirect metabolic relief, not demonstrated binding or allostery. The Sir2 activity assay uses tagged protein and a proprietary acetyllysine reporter, not intact chromatin or complete product speciation. Bound zinc structures do not establish metal dependence by depletion/rescue. Sir2 structure4IAO is a truncated C543S/Sir4 complex containing ADPr and a Sir4 methionine in the substrate channel. Npt1 bacterial His219 experiments are not transferred to yeast His232; yeast full Methods remain unavailable. Nma2 cobalt and NaMN evidence retain curated/abstract limits, and Qns1 net stoichiometry does not imply perfect coupling.

### Native and generated agreement

representation: supported. Targets: WikiPathways:WP171.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | WikiPathways:WP171; original native source; Rhea142; ChEBI255; Complete exact source objects and evidence annotations. | supports | The complete pinned WP171 GPML was inspected, including all 38 represented source roles, alternative Nma nodes, source attributes and excluded external pathway connectors. Five Rhea reactions balance thirty-two material roles. Sir2 generic protein remainder cancels while CHEBI61930 and29969 encode the reactive acetyllysyl and protonated lysyl residues. The SIR2 node has a wrong PNC1 webpage attribute but an agreeing Sir2 label and SGD ID. Npt1 Rhea139/142 labels differ only in the display order of nicotinate and PRPP. |
| identity | UniProtKB:Q06178; UniProtKB:P53204; UniProtKB:P06700; UniProtKB:P39683; UniProtKB:P53184; UniProtKB:P38795; Complete exact source objects and evidence annotations. | supports | Six exact S288c protein identities are retained within the species-scoped pathway: Pnc1 P53184, Npt1 P39683, Nma1 Q06178, Nma2 P53204, Qns1 P38795 and Sir2 P06700. Untagged recombinant Pnc1, native contaminant-crystal Pnc1, His6-Pnc1/C167A at40-50% purity, GST-Sir2 reporter assays and tag-cleaved truncated C543S Sir2-Sir4 crystals are distinct preparations. |
| primary | PMID:10428462; PMID:12771147; PMID:12597897; PMID:3013296; PMID:16954203; PMID:11816029; PMID:17382284; PMID:14729974; PMID:23307867; PMID:9521740; PMID:16154095; PMID:10693811; PMID:15274642; Ghislain2002, Emanuelli1999 and Bieganowski2003 complete scientific PDF text/tables/captions with decisive pages visually inspected. Hu2007, Gallo2004 and Hsu2013 complete primary scientific text/Methods/captions read through validated original HTML or explicitly derived Tavily extraction; original HuFigure4, GalloFigure2 and HsuFigure3/Table1 pixels inspected. Npt1 and earlier Sir2 kinetics were inspected at abstract scope only. | supports | Ghislain2002 native fractions/deletion and Hu2007 recombinant ammonia assays support Pnc1 nicotinamide hydrolysis. Gallo2004 reporter experiments show added NAM inhibition and WT Pnc1 rescue; C167A does not rescue, supporting indirect activation by inhibitor clearance. Hsu2013 and Hu2007 structures support bound Sir2 and Pnc1 zinc. Bieganowski2003 directly supports Qns1 glutamine-dependent synthesis; the shared Nma evidence retains the NMN-versus-NaMN distinction. |
| boundaries | PMID:10428462; PMID:12771147; PMID:12597897; PMID:3013296; PMID:16954203; PMID:11816029; PMID:17382284; PMID:14729974; PMID:23307867; PMID:9521740; PMID:16154095; PMID:10693811; PMID:15274642; Ghislain2002, Emanuelli1999 and Bieganowski2003 complete scientific PDF text/tables/captions with decisive pages visually inspected. Hu2007, Gallo2004 and Hsu2013 complete primary scientific text/Methods/captions read through validated original HTML or explicitly derived Tavily extraction; original HuFigure4, GalloFigure2 and HsuFigure3/Table1 pixels inspected. Npt1 and earlier Sir2 kinetics were inspected at abstract scope only. | supports | Pnc1 activation of Sir2 is indirect metabolic relief, not demonstrated binding or allostery. The Sir2 activity assay uses tagged protein and a proprietary acetyllysine reporter, not intact chromatin or complete product speciation. Bound zinc structures do not establish metal dependence by depletion/rescue. Sir2 structure4IAO is a truncated C543S/Sir4 complex containing ADPr and a Sir4 methionine in the substrate channel. Npt1 bacterial His219 experiments are not transferred to yeast His232; yeast full Methods remain unavailable. Nma2 cobalt and NaMN evidence retain curated/abstract limits, and Qns1 net stoichiometry does not imply perfect coupling. |
| projection | data/pathways/nad-salvage-pathway-v.yaml; pages/records/WikiPathways_WP171.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 44 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nad-salvage-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Nma2 NaMN reaction and cobalt annotations retain curated or abstract-level limits; Nma1 NMN metal preference is not physiological specificity.
- Yeast Npt1 elementary ATP coupling is not established by transferring Salmonella His219 experiments.
- Sir2 reporter deacetylation does not quantify every formal product or establish intact-chromatin kinetics.
- Pnc1/Sir2 zinc structures show bound metal, not experimentally established metal dependence; atomic catalytic and allosteric proposals remain models.
- Pnc1 activation is indirect through NAM clearance, not demonstrated physical binding; lifespan generalizations and other sirtuins are outside this record.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All eight cohort records were held unchanged during the shared required full suite. Rhea43636 was added from an independent pinned ontology; Npt1 Rhea36163 differs only in display order of its first two substrates across versions. Sixty material roles balance, native coverage is retained with explicit ionic normalization, and Nma substrate/cation, Qns1 coupling, Pnc1 clearance and Sir2 reporter/structure limitations remain. All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T051040Z-nad-salvage-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast NAD salvage and Sir2 causal graph
started_at: '2026-12-11T03:45:37Z'
finished_at: '2026-12-11T05:10:40Z'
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
summary: Five native activities have 44 evidence-bearing edges and thirty-two balanced
  material roles. NAD, ammonium and protonated lysyl-residue identities are corrected.
  Pnc1-mediated nicotinamide clearance relieves Sir2 inhibition in a construct-scoped
  reporter assay; structural zinc and Nma/Npt mechanistic limits remain explicit.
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
  - path: data/pathways/nad-salvage-pathway-v.yaml
    sha256: 241483269fc346d6b9d9c7abb32fe2cfc618c70b4e8b7a1058df88790031655b
    role: target
  - path: research/causal_graphs/2026-12-10/nad-salvage-yeast-sources.json
    sha256: b6e0c708b71f8a0ecc08844e6fa313d38e9caee0bbea4a21acaad57c075edca5
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-first-batch-authority-additions.json
    sha256: 76d522eee1a278ecb841e178717f143f0c7cdc2a96566acb83749576790a65b1
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: WikiPathways:WP171
  path: data/pathways/nad-salvage-pathway-v.yaml
  label: NAD salvage pathway V
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-salvage-pathway-v.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP171
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP171
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP171
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP171
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP171
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP171
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 3858.77s (1:04:18) ===========
  target_ids:
  - WikiPathways:WP171
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - WikiPathways:WP171
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - WikiPathways:WP171
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - WikiPathways:WP171
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch22/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch22/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 44 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - WikiPathways:WP171
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP171
evidence:
- evidence_id: native
  kind: database
  reference: WikiPathways:WP171; original native source; Rhea142; ChEBI255
  locator: Complete exact source objects and evidence annotations.
  summary: The complete pinned WP171 GPML was inspected, including all 38 represented
    source roles, alternative Nma nodes, source attributes and excluded external pathway
    connectors. Five Rhea reactions balance thirty-two material roles. Sir2 generic
    protein remainder cancels while CHEBI61930 and29969 encode the reactive acetyllysyl
    and protonated lysyl residues. The SIR2 node has a wrong PNC1 webpage attribute
    but an agreeing Sir2 label and SGD ID. Npt1 Rhea139/142 labels differ only in
    the display order of nicotinate and PRPP.
  accessed_at: '2026-12-11T05:10:40Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:Q06178; UniProtKB:P53204; UniProtKB:P06700; UniProtKB:P39683;
    UniProtKB:P53184; UniProtKB:P38795
  locator: Complete exact source objects and evidence annotations.
  summary: 'Six exact S288c protein identities are retained within the species-scoped
    pathway: Pnc1 P53184, Npt1 P39683, Nma1 Q06178, Nma2 P53204, Qns1 P38795 and Sir2
    P06700. Untagged recombinant Pnc1, native contaminant-crystal Pnc1, His6-Pnc1/C167A
    at40-50% purity, GST-Sir2 reporter assays and tag-cleaved truncated C543S Sir2-Sir4
    crystals are distinct preparations.'
  accessed_at: '2026-12-11T05:10:40Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:10428462; PMID:12771147; PMID:12597897; PMID:3013296; PMID:16954203;
    PMID:11816029; PMID:17382284; PMID:14729974; PMID:23307867; PMID:9521740; PMID:16154095;
    PMID:10693811; PMID:15274642
  locator: Ghislain2002, Emanuelli1999 and Bieganowski2003 complete scientific PDF
    text/tables/captions with decisive pages visually inspected. Hu2007, Gallo2004
    and Hsu2013 complete primary scientific text/Methods/captions read through validated
    original HTML or explicitly derived Tavily extraction; original HuFigure4, GalloFigure2
    and HsuFigure3/Table1 pixels inspected. Npt1 and earlier Sir2 kinetics were inspected
    at abstract scope only.
  summary: Ghislain2002 native fractions/deletion and Hu2007 recombinant ammonia assays
    support Pnc1 nicotinamide hydrolysis. Gallo2004 reporter experiments show added
    NAM inhibition and WT Pnc1 rescue; C167A does not rescue, supporting indirect
    activation by inhibitor clearance. Hsu2013 and Hu2007 structures support bound
    Sir2 and Pnc1 zinc. Bieganowski2003 directly supports Qns1 glutamine-dependent
    synthesis; the shared Nma evidence retains the NMN-versus-NaMN distinction.
  accessed_at: '2026-12-11T05:10:40Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:10428462; PMID:12771147; PMID:12597897; PMID:3013296; PMID:16954203;
    PMID:11816029; PMID:17382284; PMID:14729974; PMID:23307867; PMID:9521740; PMID:16154095;
    PMID:10693811; PMID:15274642
  locator: Ghislain2002, Emanuelli1999 and Bieganowski2003 complete scientific PDF
    text/tables/captions with decisive pages visually inspected. Hu2007, Gallo2004
    and Hsu2013 complete primary scientific text/Methods/captions read through validated
    original HTML or explicitly derived Tavily extraction; original HuFigure4, GalloFigure2
    and HsuFigure3/Table1 pixels inspected. Npt1 and earlier Sir2 kinetics were inspected
    at abstract scope only.
  summary: Pnc1 activation of Sir2 is indirect metabolic relief, not demonstrated
    binding or allostery. The Sir2 activity assay uses tagged protein and a proprietary
    acetyllysine reporter, not intact chromatin or complete product speciation. Bound
    zinc structures do not establish metal dependence by depletion/rescue. Sir2 structure4IAO
    is a truncated C543S/Sir4 complex containing ADPr and a Sir4 methionine in the
    substrate channel. Npt1 bacterial His219 experiments are not transferred to yeast
    His232; yeast full Methods remain unavailable. Nma2 cobalt and NaMN evidence retain
    curated/abstract limits, and Qns1 net stoichiometry does not imply perfect coupling.
  accessed_at: '2026-12-11T05:10:40Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/nad-salvage-pathway-v.yaml; pages/records/WikiPathways_WP171.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T05:10:40Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 44 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nad-salvage-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T05:10:40Z'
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
  summary: 'Six exact S288c protein identities are retained within the species-scoped
    pathway: Pnc1 P53184, Npt1 P39683, Nma1 Q06178, Nma2 P53204, Qns1 P38795 and Sir2
    P06700. Untagged recombinant Pnc1, native contaminant-crystal Pnc1, His6-Pnc1/C167A
    at40-50% purity, GST-Sir2 reporter assays and tag-cleaved truncated C543S Sir2-Sir4
    crystals are distinct preparations.'
  evidence_ids:
  - identity
  - primary
  target_ids:
  - WikiPathways:WP171
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: The complete pinned WP171 GPML was inspected, including all 38 represented
    source roles, alternative Nma nodes, source attributes and excluded external pathway
    connectors. Five Rhea reactions balance thirty-two material roles. Sir2 generic
    protein remainder cancels while CHEBI61930 and29969 encode the reactive acetyllysyl
    and protonated lysyl residues. The SIR2 node has a wrong PNC1 webpage attribute
    but an agreeing Sir2 label and SGD ID. Npt1 Rhea139/142 labels differ only in
    the display order of nicotinate and PRPP.
  evidence_ids:
  - native
  target_ids:
  - WikiPathways:WP171
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: Ghislain2002 native fractions/deletion and Hu2007 recombinant ammonia assays
    support Pnc1 nicotinamide hydrolysis. Gallo2004 reporter experiments show added
    NAM inhibition and WT Pnc1 rescue; C167A does not rescue, supporting indirect
    activation by inhibitor clearance. Hsu2013 and Hu2007 structures support bound
    Sir2 and Pnc1 zinc. Bieganowski2003 directly supports Qns1 glutamine-dependent
    synthesis; the shared Nma evidence retains the NMN-versus-NaMN distinction.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - WikiPathways:WP171
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All native GPML elements and 38 represented assertions, six full reviewed
    protein projections and five complete Rhea families were assessed against the
    complete baseline/generated record. Thirty-two material roles remain directionally
    faithful. Three added relations cover Pnc1-bound zinc, NAM inhibition of Sir2
    and indirect Pnc1 activation of Sir2; experimental and protein-residue scope is
    explicit.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: The native pathway remains Saccharomyces cerevisiae4932; mapped S288c sequences
      do not establish an S288c-specific assay. Yeast preparations, E. coli expression
      hosts and comparisons with bacterial or mammalian homologs retain their own
      scopes.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The complete pinned WP171 GPML was inspected, including all 38 represented
      source roles, alternative Nma nodes, source attributes and excluded external
      pathway connectors. Five Rhea reactions balance thirty-two material roles. Sir2
      generic protein remainder cancels while CHEBI61930 and29969 encode the reactive
      acetyllysyl and protonated lysyl residues. The SIR2 node has a wrong PNC1 webpage
      attribute but an agreeing Sir2 label and SGD ID. Npt1 Rhea139/142 labels differ
      only in the display order of nicotinate and PRPP.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All native GPML elements and 38 represented assertions, six full reviewed
      protein projections and five complete Rhea families were assessed against the
      complete baseline/generated record. Thirty-two material roles remain directionally
      faithful. Three added relations cover Pnc1-bound zinc, NAM inhibition of Sir2
      and indirect Pnc1 activation of Sir2; experimental and protein-residue scope
      is explicit.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Integrated assertions, reviewed homology, primary genetics/biochemistry
      and proposed mechanisms remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - WikiPathways:WP171
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Pnc1 activation of Sir2 is indirect metabolic relief, not demonstrated
    binding or allostery. The Sir2 activity assay uses tagged protein and a proprietary
    acetyllysine reporter, not intact chromatin or complete product speciation. Bound
    zinc structures do not establish metal dependence by depletion/rescue. Sir2 structure4IAO
    is a truncated C543S/Sir4 complex containing ADPr and a Sir4 methionine in the
    substrate channel. Npt1 bacterial His219 experiments are not transferred to yeast
    His232; yeast full Methods remain unavailable. Nma2 cobalt and NaMN evidence retain
    curated/abstract limits, and Qns1 net stoichiometry does not imply perfect coupling.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - WikiPathways:WP171
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - WikiPathways:WP171
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Nma2 NaMN reaction and cobalt annotations retain curated or abstract-level limits;
  Nma1 NMN metal preference is not physiological specificity.
- Yeast Npt1 elementary ATP coupling is not established by transferring Salmonella
  His219 experiments.
- Sir2 reporter deacetylation does not quantify every formal product or establish
  intact-chromatin kinetics.
- Pnc1/Sir2 zinc structures show bound metal, not experimentally established metal
  dependence; atomic catalytic and allosteric proposals remain models.
- Pnc1 activation is indirect through NAM clearance, not demonstrated physical binding;
  lifespan generalizations and other sirtuins are outside this record.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All eight cohort records were held unchanged during the shared required full suite.
  Rhea43636 was added from an independent pinned ontology; Npt1 Rhea36163 differs
  only in display order of its first two substrates across versions. Sixty material
  roles balance, native coverage is retained with explicit ionic normalization, and
  Nma substrate/cation, Qns1 coupling, Pnc1 clearance and Sir2 reporter/structure
  limitations remain. All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
