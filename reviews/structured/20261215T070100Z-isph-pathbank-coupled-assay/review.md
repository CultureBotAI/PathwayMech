# Scientific successor review of Secondary Metabolites: Isoprenoid Biosynthesis (Nonmevalonate Pathway)

- Review: 20261215T070100Z-isph-pathbank-coupled-assay
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T07:00:45.654315Z
- Finished UTC: 2026-12-15T07:01:00.364409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 99-edge MEP graph gains two explicitly separate IspH coupled-assay contexts, with 14 nested edges, complete original Rhea equations and five source quantity differences per context. Measured products and preparation-specific dependencies support the aggregate interpretation; formal coefficients remain inferred. Physiological donor and microscopic carrier-state uncertainties remain explicit.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 27d60480d59d447390b28e128b828da7fffc1241.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0000991 | data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml | maintained | Secondary Metabolites: Isoprenoid Biosynthesis (Nonmevalonate Pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| uv run pytest -q tests/test_reaction_mechanisms.py tests/test_mechanism_quantity_changes.py tests/test_linkml_schema.py | passed | True | PathBank:SMP0000991 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just render-pages | passed | True | PathBank:SMP0000991 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | PathBank:SMP0000991 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/isph-amino3/kgx | passed | True | PathBank:SMP0000991 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | PathBank:SMP0000991 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | PathBank:SMP0000991 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0000991 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | PathBank:SMP0000991 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | PathBank:SMP0000991 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | PathBank:SMP0000991 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | PathBank:SMP0000991 | 8405 passed, 3 skipped, 22 warnings in 2464.47s (0:41:04) |
| git diff --check | passed | True | PathBank:SMP0000991 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: PathBank:SMP0000991.

The 99-edge MEP graph gains two explicitly separate IspH coupled-assay contexts, with 14 nested edges, complete original Rhea equations and five source quantity differences per context. Measured products and preparation-specific dependencies support the aggregate interpretation; formal coefficients remain inferred. Physiological donor and microscopic carrier-state uncertainties remain explicit.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: PathBank:SMP0000991.

The selected 2006 original dissertation Methods and Results identify both IPP and DMAPP by NMR in the His6-IspH/FldA/Fpr/NADPH system. Separate photometry reports endpoint NADPH consumption equal to supplied HMBPP; it does not resolve the stoichiometry of each product branch. Removing either auxiliary FldA or Fpr lowers activity below the stated assay detection limit, which is not a zero-activity measurement. The depicted 316-residue unmutated IspH core matches P62623 sequence version 1, while the His6 tag, expression strain and preparation remain qualified. Each new context therefore uses an inferred aggregate material net and a supported, construct-qualified IspH enables role. FldA/Fpr requirements are explicit without invented accessions, carrier microstates or a claim that IspH alone catalyzes the entire net.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: PathBank:SMP0000991.

The predecessor action explicitly permits a clearly distinct verified local reaction context while preserving issued Rhea identities. The committed update supplies that representation: complete source equations remain visible, and two separately labeled aggregate assay contexts include all six material roles plus the qualified IspH dependency. The four ferredoxin roles are preserved in the source-equation fields rather than transferred to the E. coli assay graph. This resolves the missing source-versus-assay representation at its explicit aggregate scope. It does not identify the physiological donor or microscopic FldA redox states, nor establish individually measured product-specific stoichiometry, a fixed native ratio or direct NADPH/IspH contact. These unresolved biological questions remain limitations rather than positive graph claims.

### Native and generated graph agreement

representation: supported. Targets: PathBank:SMP0000991.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### isph-donor-representation: IspH source-equation and donor-scope representation

major / resolved / confirmed; issue key: mep-pathbank-20261211-isph-donor.

Two distinct preparation-qualified coupled-assay contexts now expose complete inferred material nets, while exact issued Rhea equations retain both whole-ferredoxin states. All source-to-assay quantity differences are explicit. The graph no longer presents the two partial chemical-side projections as its only IspH material account. Physiological donor identity, microscopic carrier states and individually measured product-branch stoichiometry remain unresolved and are not asserted.

Disposition: The maintained representation supplies both exact source equations and separate complete coupled-assay nets, each with six inferred material roles and one supported construct-qualified IspH dependency. This closes the representation defect at the scoped assay level; it does not settle physiological carrier identity or microscopic transfer chemistry.

## Recommended Actions And Acceptance Checks

### resolve-isph-donor

Completed for the current representation by retaining exact whole-ferredoxin source equations and adding separate complete inferred FldA/Fpr/NADPH assay nets, with explicit experimental preparation and source differences. Any future physiological donor or microscopic-state assertion requires new direct evidence; branch-specific stoichiometry must not be relabeled as measured.

- Verify exact electron donor states, coefficients, protein preparation and organism against inspected primary evidence.
- Record any supported refinement through native curation/history, regenerate projections, pass required gates and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 99 top-level edges, 2 detailed contexts, and 41 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T120535Z-isph-pathbank-evidence-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The predecessor action explicitly permits a clearly distinct verified local reaction context while preserving issued Rhea identities. The committed update supplies that representation: complete source equations remain visible, and two separately labeled aggregate assay contexts include all six material roles plus the qualified IspH dependency. The four ferredoxin roles are preserved in the source-equation fields rather than transferred to the E. coli assay graph. This resolves the missing source-versus-assay representation at its explicit aggregate scope. It does not identify the physiological donor or microscopic FldA redox states, nor establish individually measured product-specific stoichiometry, a fixed native ratio or direct NADPH/IspH contact. These unresolved biological questions remain limitations rather than positive graph claims. |
| projection | Final generated record page and KGX export for PathBank:SMP0000991; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/isph-amino3/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/isph-amino3/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records, authorities and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/isph-amino-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The selected 2006 original dissertation Methods and Results identify both IPP and DMAPP by NMR in the His6-IspH/FldA/Fpr/NADPH system. Separate photometry reports endpoint NADPH consumption equal to supplied HMBPP; it does not resolve the stoichiometry of each product branch. Removing either auxiliary FldA or Fpr lowers activity below the stated assay detection limit, which is not a zero-activity measurement. The depicted 316-residue unmutated IspH core matches P62623 sequence version 1, while the His6 tag, expression strain and preparation remain qualified. Each new context therefore uses an inferred aggregate material net and a supported, construct-qualified IspH enables role. FldA/Fpr requirements are explicit without invented accessions, carrier microstates or a claim that IspH alone catalyzes the entire net. |
| primary | urn:nbn:de:bvb:91-diss20060602-1315354911; Tobias Wilhelm Graewert dissertation, 2006. Selected printed pages 39–41, 53–54, 70–75 and 82–85, including Figure 10, Figures 22–24 and Tables 10 and 16. PDF and reading bindings in research/causal_graphs/2026-12-10/isph-amino-followup.json. | supports | The selected 2006 original dissertation Methods and Results identify both IPP and DMAPP by NMR in the His6-IspH/FldA/Fpr/NADPH system. Separate photometry reports endpoint NADPH consumption equal to supplied HMBPP; it does not resolve the stoichiometry of each product branch. Removing either auxiliary FldA or Fpr lowers activity below the stated assay detection limit, which is not a zero-activity measurement. The depicted 316-residue unmutated IspH core matches P62623 sequence version 1, while the His6 tag, expression strain and preparation remain qualified. Each new context therefore uses an inferred aggregate material net and a supported, construct-qualified IspH enables role. FldA/Fpr requirements are explicit without invented accessions, carrier microstates or a claim that IspH alone catalyzes the entire net. |
| source-definition | RHEA:24488; RHEA:24490; RHEA:24825; RHEA:24827; RHEA-COMP:10000; RHEA-COMP:10001; ChEBI release 255; Thirty-three exact RDF subjects from the pinned complete Rhea 142 archive; seven selected ChEBI ionic structure/formula/charge objects. Source and catalog bindings in research/causal_graphs/2026-12-10/isph-amino-followup.json. | supports | Re-extraction of 33 exact RDF subjects from the pinned complete Rhea 142 archive verifies the two selected reaction-family members and their source sides. RHEA-COMP:10001 and RHEA-COMP:10000 retain whole reduced and oxidized ferredoxin identity with coefficient 2; their reactive clusters are not substituted as graph nodes. Seven selected ChEBI ionic formulas and charges support formal balance of separate HMBPP/NADPH/hydron-to-one-IPP-or-DMAPP/NADP/water nets. The five explicitly proposed quantity differences per context compare the distinct assay interpretation with the unchanged source equation. They are not asserted as universal corrections to Rhea or direct measurements of each product branch. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- Physiological IspH donor identity, microscopic carrier redox states and elementary transfer order remain unresolved.
- NMR product identification and NADPH endpoint photometry are separate assays. Per-product ionic coefficients and NADP/water accounting are inferred, not individually measured branch stoichiometry.
- The two product contexts are alternatives, not a simultaneous one-each coproduct equation or a fixed cellular IPP:DMAPP ratio.
- Exact auxiliary FldA/Fpr sequences and complete tag/vector boundaries are not established. A depicted IspH core match does not independently sequence every preparation.
- Only selected dissertation sections and figure images were inspected. Six other primary sources retain their previously recorded indexed-abstract scope; historical evidence limitations are not silently broadened.
- IspF commercial FDP stereochemistry, in-cell feedback strength, supplements, universal oligomeric states and native flux remain outside the established evidence.
- The proposed source quantity differences describe a distinct assay system, not chemical equivalence or a universal correction to the original Rhea equations.
- Selected source and local catalog hashes are verified. Latest recorded derivative-publication attempts remain pending; no new successful shared availability is claimed.
- PathBank component multiplicities and inferred IspE assembly retain their source scope; native Idi bacterial metadata and the exact K-12 protein example remain distinct.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T070100Z-isph-pathbank-coupled-assay
kind: record
repository: CultureBotAI/PathwayMech
title: 'Scientific successor review of Secondary Metabolites: Isoprenoid Biosynthesis
  (Nonmevalonate Pathway)'
started_at: '2026-12-15T07:00:45.654315Z'
finished_at: '2026-12-15T07:01:00.364409Z'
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
summary: The 99-edge MEP graph gains two explicitly separate IspH coupled-assay contexts,
  with 14 nested edges, complete original Rhea equations and five source quantity
  differences per context. Measured products and preparation-specific dependencies
  support the aggregate interpretation; formal coefficients remain inferred. Physiological
  donor and microscopic carrier-state uncertainties remain explicit.
source:
  git_revision: 27d60480d59d447390b28e128b828da7fffc1241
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
  - path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
    sha256: 1da6e81a2e75964462cf295f4308538d8508f57b09749a2dd12852fefbdcbca0
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/isph-amino-followup.json
    sha256: 73ff5c12ed00df7e436713f4b5764273f1e0c525d4ab2a2dfea78d0cf00ff994
    role: context
  - path: reviews/structured/20261214T120535Z-isph-pathbank-evidence-followup/review.yaml
    sha256: 4c9cc800d3780d3f1569445c901dd38ff5aa1d7426cb0c44bb418464c0b3c7f8
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/mechanism_view.py
    sha256: f067f8ec37773c72055ee9d4dc3e123473ea7d0317471cedd1b75fbfce4e5c4e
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
  - path: tests/test_mechanism_quantity_changes.py
    sha256: ee727aa0256dbe93584d9f29a0b81aa6c3e6a491ac7984ef93ee52a934d63c26
    role: context
  - path: tests/test_reaction_mechanisms.py
    sha256: aacd9f70c4093649586bf9b67907adeb0a44dfaa0a4b7c629e37b6f5b69caf29
    role: context
targets:
- target_id: PathBank:SMP0000991
  path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
  label: 'Secondary Metabolites: Isoprenoid Biosynthesis (Nonmevalonate Pathway)'
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0000991
checks:
- check_id: gate-1
  name: uv run pytest -q tests/test_reaction_mechanisms.py tests/test_mechanism_quantity_changes.py
    tests/test_linkml_schema.py
  command: uv run pytest -q tests/test_reaction_mechanisms.py tests/test_mechanism_quantity_changes.py
    tests/test_linkml_schema.py
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0000991
- check_id: gate-2
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0000991
- check_id: gate-3
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0000991
- check_id: gate-4
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/isph-amino3/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/isph-amino3/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0000991
- check_id: gate-5
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0000991
- check_id: gate-6
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0000991
- check_id: gate-7
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0000991
- check_id: gate-8
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0000991
- check_id: gate-9
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0000991
- check_id: gate-10
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - PathBank:SMP0000991
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 2464.47s (0:41:04)
  target_ids:
  - PathBank:SMP0000991
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0000991
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T07:01:00.364409Z'
  support: supports
  snapshot_sha256: 1da6e81a2e75964462cf295f4308538d8508f57b09749a2dd12852fefbdcbca0
  summary: The current native record has 99 top-level edges, 2 detailed contexts,
    and 41 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T120535Z-isph-pathbank-evidence-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T07:01:00.364409Z'
  support: context_only
  snapshot_sha256: 4c9cc800d3780d3f1569445c901dd38ff5aa1d7426cb0c44bb418464c0b3c7f8
  summary: 'The predecessor action explicitly permits a clearly distinct verified
    local reaction context while preserving issued Rhea identities. The committed
    update supplies that representation: complete source equations remain visible,
    and two separately labeled aggregate assay contexts include all six material roles
    plus the qualified IspH dependency. The four ferredoxin roles are preserved in
    the source-equation fields rather than transferred to the E. coli assay graph.
    This resolves the missing source-versus-assay representation at its explicit aggregate
    scope. It does not identify the physiological donor or microscopic FldA redox
    states, nor establish individually measured product-specific stoichiometry, a
    fixed native ratio or direct NADPH/IspH contact. These unresolved biological questions
    remain limitations rather than positive graph claims.'
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for PathBank:SMP0000991
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/isph-amino3/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/isph-amino3/final-output-checks.json
  accessed_at: '2026-12-15T07:01:00.364409Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records, authorities
    and mappings remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/isph-amino-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T07:01:00.364409Z'
  support: supports
  snapshot_sha256: 73ff5c12ed00df7e436713f4b5764273f1e0c525d4ab2a2dfea78d0cf00ff994
  summary: The selected 2006 original dissertation Methods and Results identify both
    IPP and DMAPP by NMR in the His6-IspH/FldA/Fpr/NADPH system. Separate photometry
    reports endpoint NADPH consumption equal to supplied HMBPP; it does not resolve
    the stoichiometry of each product branch. Removing either auxiliary FldA or Fpr
    lowers activity below the stated assay detection limit, which is not a zero-activity
    measurement. The depicted 316-residue unmutated IspH core matches P62623 sequence
    version 1, while the His6 tag, expression strain and preparation remain qualified.
    Each new context therefore uses an inferred aggregate material net and a supported,
    construct-qualified IspH enables role. FldA/Fpr requirements are explicit without
    invented accessions, carrier microstates or a claim that IspH alone catalyzes
    the entire net.
- evidence_id: primary
  kind: primary_source
  reference: urn:nbn:de:bvb:91-diss20060602-1315354911
  locator: Tobias Wilhelm Graewert dissertation, 2006. Selected printed pages 39–41,
    53–54, 70–75 and 82–85, including Figure 10, Figures 22–24 and Tables 10 and 16.
    PDF and reading bindings in research/causal_graphs/2026-12-10/isph-amino-followup.json.
  support: supports
  snapshot_sha256: 59908d9cc98573424e1da4b596f14d4f1c62e07a832c92a10ea712ba3d931bf5
  summary: The selected 2006 original dissertation Methods and Results identify both
    IPP and DMAPP by NMR in the His6-IspH/FldA/Fpr/NADPH system. Separate photometry
    reports endpoint NADPH consumption equal to supplied HMBPP; it does not resolve
    the stoichiometry of each product branch. Removing either auxiliary FldA or Fpr
    lowers activity below the stated assay detection limit, which is not a zero-activity
    measurement. The depicted 316-residue unmutated IspH core matches P62623 sequence
    version 1, while the His6 tag, expression strain and preparation remain qualified.
    Each new context therefore uses an inferred aggregate material net and a supported,
    construct-qualified IspH enables role. FldA/Fpr requirements are explicit without
    invented accessions, carrier microstates or a claim that IspH alone catalyzes
    the entire net.
  accessed_at: '2026-12-15T07:01:00.364409Z'
- evidence_id: source-definition
  kind: database
  reference: RHEA:24488; RHEA:24490; RHEA:24825; RHEA:24827; RHEA-COMP:10000; RHEA-COMP:10001;
    ChEBI release 255
  locator: Thirty-three exact RDF subjects from the pinned complete Rhea 142 archive;
    seven selected ChEBI ionic structure/formula/charge objects. Source and catalog
    bindings in research/causal_graphs/2026-12-10/isph-amino-followup.json.
  support: supports
  snapshot_sha256: e3d5408e91285b563d33935be116bdd44dd9d7989e70df2f0ea1a63d3e982c4e
  summary: Re-extraction of 33 exact RDF subjects from the pinned complete Rhea 142
    archive verifies the two selected reaction-family members and their source sides.
    RHEA-COMP:10001 and RHEA-COMP:10000 retain whole reduced and oxidized ferredoxin
    identity with coefficient 2; their reactive clusters are not substituted as graph
    nodes. Seven selected ChEBI ionic formulas and charges support formal balance
    of separate HMBPP/NADPH/hydron-to-one-IPP-or-DMAPP/NADP/water nets. The five explicitly
    proposed quantity differences per context compare the distinct assay interpretation
    with the unchanged source equation. They are not asserted as universal corrections
    to Rhea or direct measurements of each product branch.
  accessed_at: '2026-12-15T07:01:00.364409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The 99-edge MEP graph gains two explicitly separate IspH coupled-assay
    contexts, with 14 nested edges, complete original Rhea equations and five source
    quantity differences per context. Measured products and preparation-specific dependencies
    support the aggregate interpretation; formal coefficients remain inferred. Physiological
    donor and microscopic carrier-state uncertainties remain explicit.
  target_ids:
  - PathBank:SMP0000991
  evidence_ids:
  - native
  - primary
  - source-definition
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The selected 2006 original dissertation Methods and Results identify both
    IPP and DMAPP by NMR in the His6-IspH/FldA/Fpr/NADPH system. Separate photometry
    reports endpoint NADPH consumption equal to supplied HMBPP; it does not resolve
    the stoichiometry of each product branch. Removing either auxiliary FldA or Fpr
    lowers activity below the stated assay detection limit, which is not a zero-activity
    measurement. The depicted 316-residue unmutated IspH core matches P62623 sequence
    version 1, while the His6 tag, expression strain and preparation remain qualified.
    Each new context therefore uses an inferred aggregate material net and a supported,
    construct-qualified IspH enables role. FldA/Fpr requirements are explicit without
    invented accessions, carrier microstates or a claim that IspH alone catalyzes
    the entire net.
  target_ids:
  - PathBank:SMP0000991
  evidence_ids:
  - native
  - primary
  - source-definition
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: 'The predecessor action explicitly permits a clearly distinct verified
    local reaction context while preserving issued Rhea identities. The committed
    update supplies that representation: complete source equations remain visible,
    and two separately labeled aggregate assay contexts include all six material roles
    plus the qualified IspH dependency. The four ferredoxin roles are preserved in
    the source-equation fields rather than transferred to the E. coli assay graph.
    This resolves the missing source-versus-assay representation at its explicit aggregate
    scope. It does not identify the physiological donor or microscopic FldA redox
    states, nor establish individually measured product-specific stoichiometry, a
    fixed native ratio or direct NADPH/IspH contact. These unresolved biological questions
    remain limitations rather than positive graph claims.'
  target_ids:
  - PathBank:SMP0000991
  evidence_ids:
  - native
  - primary
  - source-definition
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - PathBank:SMP0000991
  evidence_ids:
  - projection
findings:
- finding_id: isph-donor-representation
  issue_key: mep-pathbank-20261211-isph-donor
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: IspH source-equation and donor-scope representation
  description: Two distinct preparation-qualified coupled-assay contexts now expose
    complete inferred material nets, while exact issued Rhea equations retain both
    whole-ferredoxin states. All source-to-assay quantity differences are explicit.
    The graph no longer presents the two partial chemical-side projections as its
    only IspH material account. Physiological donor identity, microscopic carrier
    states and individually measured product-branch stoichiometry remain unresolved
    and are not asserted.
  target_ids:
  - PathBank:SMP0000991
  field_paths:
  - reaction_mechanisms
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - primary
  - source-definition
  - predecessor
  normalization_reason: Complete explicitly distinct assay contexts satisfy the predecessor
    alternative-context action without equating ferredoxin with flavodoxin, altering
    issued reactions or converting formal balance into a physiological donor assignment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101323Z-mep-pathbank-causal-graph
    finding_id: isph-donor-representation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-isph-pathbank-evidence-followup
    finding_id: isph-donor-representation
  disposition_reason: The maintained representation supplies both exact source equations
    and separate complete coupled-assay nets, each with six inferred material roles
    and one supported construct-qualified IspH dependency. This closes the representation
    defect at the scoped assay level; it does not settle physiological carrier identity
    or microscopic transfer chemistry.
actions:
- action_id: resolve-isph-donor
  description: Completed for the current representation by retaining exact whole-ferredoxin
    source equations and adding separate complete inferred FldA/Fpr/NADPH assay nets,
    with explicit experimental preparation and source differences. Any future physiological
    donor or microscopic-state assertion requires new direct evidence; branch-specific
    stoichiometry must not be relabeled as measured.
  finding_ids:
  - isph-donor-representation
  target_ids:
  - PathBank:SMP0000991
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact electron donor states, coefficients, protein preparation and organism
    against inspected primary evidence.
  - Record any supported refinement through native curation/history, regenerate projections,
    pass required gates and save a successor scientific review.
limitations:
- Agent self-review; no independent or human approval.
- Physiological IspH donor identity, microscopic carrier redox states and elementary
  transfer order remain unresolved.
- NMR product identification and NADPH endpoint photometry are separate assays. Per-product
  ionic coefficients and NADP/water accounting are inferred, not individually measured
  branch stoichiometry.
- The two product contexts are alternatives, not a simultaneous one-each coproduct
  equation or a fixed cellular IPP:DMAPP ratio.
- Exact auxiliary FldA/Fpr sequences and complete tag/vector boundaries are not established.
  A depicted IspH core match does not independently sequence every preparation.
- Only selected dissertation sections and figure images were inspected. Six other
  primary sources retain their previously recorded indexed-abstract scope; historical
  evidence limitations are not silently broadened.
- IspF commercial FDP stereochemistry, in-cell feedback strength, supplements, universal
  oligomeric states and native flux remain outside the established evidence.
- The proposed source quantity differences describe a distinct assay system, not chemical
  equivalence or a universal correction to the original Rhea equations.
- Selected source and local catalog hashes are verified. Latest recorded derivative-publication
  attempts remain pending; no new successful shared availability is claimed.
- PathBank component multiplicities and inferred IspE assembly retain their source
  scope; native Idi bacterial metadata and the exact K-12 protein example remain distinct.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T120535Z-isph-pathbank-evidence-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
