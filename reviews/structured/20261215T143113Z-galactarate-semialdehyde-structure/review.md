# Scientific successor review of D-galactarate degradation I

- Review: 20261215T143113Z-galactarate-semialdehyde-structure
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 61-edge E. coli K-12 galactarate graph identifies the (2R)-tartronate semialdehyde monoanion at the GarL product and GarR substrate. The two native reaction frames and a separate chemical structure record support the source-defined handoff. All eleven coefficients and preparation qualifiers are preserved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:GALACTARDEG-PWY | data/pathways/d-galactarate-degradation-i.yaml | maintained | D-galactarate degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:GALACTARDEG-PWY | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | MetaCyc:GALACTARDEG-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:GALACTARDEG-PWY.

The 61-edge E. coli K-12 galactarate graph identifies the (2R)-tartronate semialdehyde monoanion at the GarL product and GarR substrate. The two native reaction frames and a separate chemical structure record support the source-defined handoff. All eleven coefficients and preparation qualifiers are preserved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:GALACTARDEG-PWY.

MetaNetX links CPD-26279 to a specified 2R structure and charge −1. PubChem CID 23585789 gives the same complete InChI for the monoanion. The MetaNetX reaction cross-references and previously recovered native reaction XML place this chemical at both middle reactions. Edges galactarate-014 and galactarate-016 therefore have independently inspectable chemical and reaction support. The 22.5 pathway layout and the adjacent 27.0 source sides support the pathway ordering on galactarate-022. The MetaNetX chemical xref derives from MetaCyc 27.1. Its normalized equations link the reaction frames to the chemical but omit the free proton in the reductase equation and do not supply the native direction. The 27.0 reductase specifies right-to-left reduction with proton and alternate NADH/NADPH classes. The 27.0 aldolase is reversible. The earlier exact GarD assembly source and biochemical preparation qualifiers retain their original scope.

### Explicit predecessor finding reassessment

completeness: supported. Targets: MetaCyc:GALACTARDEG-PWY.

The earlier action explicitly allowed an independently inspected chemical identity at both endpoints. The reconciled MetaCyc cross-reference, two reaction mappings and independently inspected PubChem ion structure satisfy that alternative. The historical 27.0 compound XML remains unavailable. The graph can now justify the stereochemical identity of the catalogued intermediate without asserting an in vivo enantiomer measurement, physical transfer or obligatory flux.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:GALACTARDEG-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### historical-source-gap: Exact 2R semialdehyde ion independently identified at both middle reactions

major / resolved / confirmed; issue key: galactarate-20261210-unrecovered-exact-native-evidence.

The native aldolase product and reductase substrate are CPD-26279. The cross-referenced MetaNetX chemical record and PubChem 23585789 supply the same complete 2R monoanion structure, and both MetaNetX reaction records explicitly bind the native frames to that chemical. The historical compound XML remains unavailable.

Disposition: The complete stereochemical and charge assignment can be independently replayed. The original historical compound file and direct measurement of stereospecific transfer in living cells retain separate evidentiary limits.

## Recommended Actions And Acceptance Checks

### recover-exact-native-evidence

The independent chemical-identity route is satisfied by MetaNetX, PubChem and the two verified native 27.0 reaction records. Preserve the missing historical XML as a provenance limit, the native proton and NAD(P) alternatives, and the existing GarD assembly and preparation qualifications.

- Verify original identity and hash, complete stereochemistry, reaction orientation, NAD(P) alternatives and assembly-to-protein link.
- Compare every affected material, membership and catalyst edge against inspected exact source objects; preserve distinctions from stereounspecified Rhea chemistry.
- Publish any supported changes through the native curation and history paths, regenerate projections, run required gates and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/d-galactarate-degradation-i.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 61 top-level edges, 0 detailed contexts, and 37 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T054254Z-galactarate-original-source-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The earlier action explicitly allowed an independently inspected chemical identity at both endpoints. The reconciled MetaCyc cross-reference, two reaction mappings and independently inspected PubChem ion structure satisfy that alternative. The historical 27.0 compound XML remains unavailable. The graph can now justify the stereochemical identity of the catalogued intermediate without asserting an in vivo enantiomer measurement, physical transfer or obligatory flux. |
| projection | Final generated record page and KGX export for MetaCyc:GALACTARDEG-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | MetaNetX links CPD-26279 to a specified 2R structure and charge −1. PubChem CID 23585789 gives the same complete InChI for the monoanion. The MetaNetX reaction cross-references and previously recovered native reaction XML place this chemical at both middle reactions. Edges galactarate-014 and galactarate-016 therefore have independently inspectable chemical and reaction support. The 22.5 pathway layout and the adjacent 27.0 source sides support the pathway ordering on galactarate-022. |
| mnx-structure | https://www.metanetx.org/chem_info/MNXM1559988; MNXref 4.5 MolecularEntity JSON-LD sameAs, identifier, name, inChI, inChIKey and smiles. Properties table, global charge. | supports | MetaNetX names CPD-26279 in the MetaCyc 27.1 cross-reference and encodes the (2R) ion at charge −1 with InChIKey QWBAFPFNGRFSFB-UWTATZPHSA-M. |
| mnx-aldolase | https://www.metanetx.org/equa_info/MNXR195434; MNXref 4.5 Xrefs table and reaction equation. | supports | The normalized aldolase equation contains MNXM1559988 and pyruvate and maps explicitly to KDGALDOL-RXN. The native 27.0 source supplies the reaction direction. |
| mnx-reductase | https://www.metanetx.org/equa_info/MNXR197242; MNXref 4.5 Xrefs table and reaction equation. | supports | The normalized reductase equation contains MNXM1559988 and maps explicitly to TSA-REDUCT-RXN. The native 27.0 source supplies proton, donor alternatives and reaction direction. |
| anion-structure | https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/23585789/JSON; PubChem PUG REST PC_Compounds[0].id.id.cid, charge, stereo, preferred IUPAC name, standard InChI and InChIKey. | supports | CID 23585789 encodes (2R)-2-hydroxy-3-oxopropanoate, formal charge −1. Its complete stereochemical InChI agrees with the MetaNetX chemical object. |
| acid-structure | https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/23585790/JSON; PubChem PUG REST PC_Compounds[0].id.id.cid, charge, preferred IUPAC name and standard InChI. | supports | The historical PubChem xref CID 23585790 denotes the neutral 2R acid. PubChem separately identifies the monoanion as CID 23585789. |
| native-aldolase | MetaCyc:KDGALDOL-RXN; MetaCyc 27.0 Reaction left, right and reaction-direction | supports | The reversible reaction places 5-keto-4-deoxy-D-glucarate on its left and CPD-26279 with pyruvate on its right. |
| native-reductase | MetaCyc:TSA-REDUCT-RXN; MetaCyc 27.0 Reaction left, right and reaction-direction | supports | The right-to-left reductase takes CPD-26279, NADH-P-OR-NOP and PROTON to glycerate and NAD-P-OR-NOP. |
| historical-identity | research/pathway_additions/2026-10-13-next-245/galactarate/identity-audit/exact-mapping.json; exact_native_intermediate.name and exact_native_intermediate.inchi | supports | The retained 27.0 extraction preserves a stereochemical InChI identical to the independently inspected cross-referenced chemical object. The original 27.0 compound XML itself remains unavailable. |

## Limits And Additional Notes

- MetaNetX reconciles database assertions. PubChem records chemical identity. Neither measures the enantiomer made or consumed in intact E. coli cells, physical channeling or obligatory flux.
- The MetaCyc 27.0 compound XML remains unavailable. The 27.1 xref and the historical 27.0 extraction have explicit release boundaries.
- Recombinant GarD, MC4100 reporters, engineered GarK selection and BW25113 complementation describe distinct preparations. The earlier GarL alternative-metal and donor/construct limitations persist.
- This scientific self-review used the applied record. The regenerated pathway page and KGX export were checked, and the required repository checks passed.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-galactarate-semialdehyde-structure
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of D-galactarate degradation I
started_at: '2026-12-15T14:30:40.269880Z'
finished_at: '2026-12-15T14:31:13.280409Z'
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
summary: The 61-edge E. coli K-12 galactarate graph identifies the (2R)-tartronate
  semialdehyde monoanion at the GarL product and GarR substrate. The two native reaction
  frames and a separate chemical structure record support the source-defined handoff.
  All eleven coefficients and preparation qualifiers are preserved.
source:
  git_revision: 55efc0b5d23d60b71dfcc3681438f9ff54771012
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 38dc8dd0f81b9809c1825bdf76c95073783616eaaffd4b5466e46342bbf9af97
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e51da6a8a7b52f3eb58b316a5f4ce1e3582dad89180e97674028061bd132f2c0
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a22108341dfec5720b243e7ee1b1750bc8ecbda1f953d9929648eb5cffe0b67c
    role: context
  - path: data/pathways/d-galactarate-degradation-i.yaml
    sha256: b1c8c49269b816a5a597f879374661b8e66414cf09bd71cf4bb428696789d261
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261215T054254Z-galactarate-original-source-followup/review.yaml
    sha256: 5d06feaf9d8efd16ed5e28609895d2fba9736798fdb520fc94ba9bc0de8b9244
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 6b9efe0e147ba6356fd7a686bbc8f6325902224f15bcf62ee08a974c37a28d07
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 6b405883e9f4acc68a659cc2f880510cf522294f664a2fcfe1d513af97851484
    role: context
targets:
- target_id: MetaCyc:GALACTARDEG-PWY
  path: data/pathways/d-galactarate-degradation-i.yaml
  label: D-galactarate degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-galactarate-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:GALACTARDEG-PWY
checks:
- check_id: gate-1
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/d-galactarate-degradation-i.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: b1c8c49269b816a5a597f879374661b8e66414cf09bd71cf4bb428696789d261
  summary: The current native record has 61 top-level edges, 0 detailed contexts,
    and 37 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T054254Z-galactarate-original-source-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: 5d06feaf9d8efd16ed5e28609895d2fba9736798fdb520fc94ba9bc0de8b9244
  summary: The earlier action explicitly allowed an independently inspected chemical
    identity at both endpoints. The reconciled MetaCyc cross-reference, two reaction
    mappings and independently inspected PubChem ion structure satisfy that alternative.
    The historical 27.0 compound XML remains unavailable. The graph can now justify
    the stereochemical identity of the catalogued intermediate without asserting an
    in vivo enantiomer measurement, physical transfer or obligatory flux.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:GALACTARDEG-PWY
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
  summary: MetaNetX links CPD-26279 to a specified 2R structure and charge −1. PubChem
    CID 23585789 gives the same complete InChI for the monoanion. The MetaNetX reaction
    cross-references and previously recovered native reaction XML place this chemical
    at both middle reactions. Edges galactarate-014 and galactarate-016 therefore
    have independently inspectable chemical and reaction support. The 22.5 pathway
    layout and the adjacent 27.0 source sides support the pathway ordering on galactarate-022.
- evidence_id: mnx-structure
  kind: database
  reference: https://www.metanetx.org/chem_info/MNXM1559988
  locator: MNXref 4.5 MolecularEntity JSON-LD sameAs, identifier, name, inChI, inChIKey
    and smiles. Properties table, global charge.
  support: supports
  snapshot_sha256: 16bde832ee68bb074becee84c5d03aeabe86cbc7c047b63b7801509063225a3f
  summary: MetaNetX names CPD-26279 in the MetaCyc 27.1 cross-reference and encodes
    the (2R) ion at charge −1 with InChIKey QWBAFPFNGRFSFB-UWTATZPHSA-M.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: mnx-aldolase
  kind: database
  reference: https://www.metanetx.org/equa_info/MNXR195434
  locator: MNXref 4.5 Xrefs table and reaction equation.
  support: supports
  snapshot_sha256: 3d64cb4035e1cd6930ccc9b603b98d467b2adeb596cc7dab231690654228023e
  summary: The normalized aldolase equation contains MNXM1559988 and pyruvate and
    maps explicitly to KDGALDOL-RXN. The native 27.0 source supplies the reaction
    direction.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: mnx-reductase
  kind: database
  reference: https://www.metanetx.org/equa_info/MNXR197242
  locator: MNXref 4.5 Xrefs table and reaction equation.
  support: supports
  snapshot_sha256: 97d9492108f109b9fe261a147a2f9452bc7e1472f5113200edb379a592c4e972
  summary: The normalized reductase equation contains MNXM1559988 and maps explicitly
    to TSA-REDUCT-RXN. The native 27.0 source supplies proton, donor alternatives
    and reaction direction.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: anion-structure
  kind: database
  reference: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/23585789/JSON
  locator: PubChem PUG REST PC_Compounds[0].id.id.cid, charge, stereo, preferred IUPAC
    name, standard InChI and InChIKey.
  support: supports
  snapshot_sha256: 3dd29e17b7503dd7d2fbde889d566bfd79da2e647d83bb28f71603419e11612e
  summary: CID 23585789 encodes (2R)-2-hydroxy-3-oxopropanoate, formal charge −1.
    Its complete stereochemical InChI agrees with the MetaNetX chemical object.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: acid-structure
  kind: database
  reference: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/23585790/JSON
  locator: PubChem PUG REST PC_Compounds[0].id.id.cid, charge, preferred IUPAC name
    and standard InChI.
  support: supports
  snapshot_sha256: b708da0cdc60e422c9b655ea0b2aaee93638339a083949329ea6fd8f810566f2
  summary: The historical PubChem xref CID 23585790 denotes the neutral 2R acid. PubChem
    separately identifies the monoanion as CID 23585789.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: native-aldolase
  kind: database
  reference: MetaCyc:KDGALDOL-RXN
  locator: MetaCyc 27.0 Reaction left, right and reaction-direction
  support: supports
  snapshot_sha256: 007f483866f6b37a060e6440011bf9216d17c5548acc51de505995444fa4c446
  summary: The reversible reaction places 5-keto-4-deoxy-D-glucarate on its left and
    CPD-26279 with pyruvate on its right.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: native-reductase
  kind: database
  reference: MetaCyc:TSA-REDUCT-RXN
  locator: MetaCyc 27.0 Reaction left, right and reaction-direction
  support: supports
  snapshot_sha256: dd67ee2156709cae7bfd08d3abe927e5bfc340cb927010f393d18b387814a99a
  summary: The right-to-left reductase takes CPD-26279, NADH-P-OR-NOP and PROTON to
    glycerate and NAD-P-OR-NOP.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: historical-identity
  kind: record_content
  reference: research/pathway_additions/2026-10-13-next-245/galactarate/identity-audit/exact-mapping.json
  locator: exact_native_intermediate.name and exact_native_intermediate.inchi
  support: supports
  snapshot_sha256: a2a48e4ab9abe9b56e52c9dc4001f7b6bc0d377375d05233f3c68e9b6cf5d800
  summary: The retained 27.0 extraction preserves a stereochemical InChI identical
    to the independently inspected cross-referenced chemical object. The original
    27.0 compound XML itself remains unavailable.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The 61-edge E. coli K-12 galactarate graph identifies the (2R)-tartronate
    semialdehyde monoanion at the GarL product and GarR substrate. The two native
    reaction frames and a separate chemical structure record support the source-defined
    handoff. All eleven coefficients and preparation qualifiers are preserved.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
  evidence_ids:
  - native
  - mnx-structure
  - mnx-aldolase
  - mnx-reductase
  - anion-structure
  - acid-structure
  - native-aldolase
  - native-reductase
  - historical-identity
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: MetaNetX links CPD-26279 to a specified 2R structure and charge −1. PubChem
    CID 23585789 gives the same complete InChI for the monoanion. The MetaNetX reaction
    cross-references and previously recovered native reaction XML place this chemical
    at both middle reactions. Edges galactarate-014 and galactarate-016 therefore
    have independently inspectable chemical and reaction support. The 22.5 pathway
    layout and the adjacent 27.0 source sides support the pathway ordering on galactarate-022.
    The MetaNetX chemical xref derives from MetaCyc 27.1. Its normalized equations
    link the reaction frames to the chemical but omit the free proton in the reductase
    equation and do not supply the native direction. The 27.0 reductase specifies
    right-to-left reduction with proton and alternate NADH/NADPH classes. The 27.0
    aldolase is reversible. The earlier exact GarD assembly source and biochemical
    preparation qualifiers retain their original scope.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
  evidence_ids:
  - native
  - mnx-structure
  - mnx-aldolase
  - mnx-reductase
  - anion-structure
  - acid-structure
  - native-aldolase
  - native-reductase
  - historical-identity
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: supported
  summary: The earlier action explicitly allowed an independently inspected chemical
    identity at both endpoints. The reconciled MetaCyc cross-reference, two reaction
    mappings and independently inspected PubChem ion structure satisfy that alternative.
    The historical 27.0 compound XML remains unavailable. The graph can now justify
    the stereochemical identity of the catalogued intermediate without asserting an
    in vivo enantiomer measurement, physical transfer or obligatory flux.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
  evidence_ids:
  - native
  - mnx-structure
  - mnx-aldolase
  - mnx-reductase
  - anion-structure
  - acid-structure
  - native-aldolase
  - native-reductase
  - historical-identity
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
  evidence_ids:
  - projection
findings:
- finding_id: historical-source-gap
  issue_key: galactarate-20261210-unrecovered-exact-native-evidence
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Exact 2R semialdehyde ion independently identified at both middle reactions
  description: The native aldolase product and reductase substrate are CPD-26279.
    The cross-referenced MetaNetX chemical record and PubChem 23585789 supply the
    same complete 2R monoanion structure, and both MetaNetX reaction records explicitly
    bind the native frames to that chemical. The historical compound XML remains unavailable.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
  field_paths:
  - references[id=MetaCyc:CPD-26279]
  - mechanistic_edges[id=galactarate-014]
  - mechanistic_edges[id=galactarate-016]
  - mechanistic_edges[id=galactarate-022]
  evidence_ids:
  - native
  - mnx-structure
  - mnx-aldolase
  - mnx-reductase
  - anion-structure
  - acid-structure
  - native-aldolase
  - native-reductase
  - historical-identity
  - predecessor
  normalization_reason: The current chemical and reaction evidence satisfies the predecessor’s
    independent-identity route at both endpoints.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-galactarate-degradation-i.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261211T092647Z-galactarate-bacteria-causal-graph
    finding_id: historical-source-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T054254Z-galactarate-original-source-followup
    finding_id: historical-source-gap
  disposition_reason: The complete stereochemical and charge assignment can be independently
    replayed. The original historical compound file and direct measurement of stereospecific
    transfer in living cells retain separate evidentiary limits.
actions:
- action_id: recover-exact-native-evidence
  description: The independent chemical-identity route is satisfied by MetaNetX, PubChem
    and the two verified native 27.0 reaction records. Preserve the missing historical
    XML as a provenance limit, the native proton and NAD(P) alternatives, and the
    existing GarD assembly and preparation qualifications.
  finding_ids:
  - historical-source-gap
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-galactarate-degradation-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify original identity and hash, complete stereochemistry, reaction orientation,
    NAD(P) alternatives and assembly-to-protein link.
  - Compare every affected material, membership and catalyst edge against inspected
    exact source objects; preserve distinctions from stereounspecified Rhea chemistry.
  - Publish any supported changes through the native curation and history paths, regenerate
    projections, run required gates and save a successor scientific assessment.
limitations:
- MetaNetX reconciles database assertions. PubChem records chemical identity. Neither
  measures the enantiomer made or consumed in intact E. coli cells, physical channeling
  or obligatory flux.
- The MetaCyc 27.0 compound XML remains unavailable. The 27.1 xref and the historical
  27.0 extraction have explicit release boundaries.
- Recombinant GarD, MC4100 reporters, engineered GarK selection and BW25113 complementation
  describe distinct preparations. The earlier GarL alternative-metal and donor/construct
  limitations persist.
- This scientific self-review used the applied record. The regenerated pathway page
  and KGX export were checked, and the required repository checks passed.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T054254Z-galactarate-original-source-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
