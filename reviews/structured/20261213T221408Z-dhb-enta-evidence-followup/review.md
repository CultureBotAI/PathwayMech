# Scientific self-review of DHB primary evidence and tagged EntA assembly scope

- Review: 20261213T221408Z-dhb-enta-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T21:31:31Z
- Finished UTC: 2026-12-13T22:14:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All25 directed edges retain three balanced DHB reactions and source-specific catalytic, assembly and inhibitory claims. Primary quotations and table assertions are distinguished. Tagged EntA AUC evidence now states construct, concentration and model limits; historical conflicts remain explicit.

## Scope And Provenance

Complete maintained DHB record and generated projection, with exact-source reuse and fresh evidence-format/EntA follow-up.

Selection: One exact microbial pathway from the frozen285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 837d6310005de0db7fadbd8016dccf1e0b4d576d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-5901 | data/pathways/2-3-dihydroxybenzoate-biosynthesis.yaml | maintained | 2,3-dihydroxybenzoate biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-5901 | Actual repository check exited0 at 2026-12-13T21:21:16.513854+00:00. Scientific support assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-5901 | Actual repository check exited0 at 2026-12-13T21:22:02.994363+00:00. Scientific support assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/dhb-followup-final/kgx | passed | True | MetaCyc:PWY-5901 | Actual repository check exited0 at 2026-12-13T21:22:45.467347+00:00. Scientific support assessed separately. |
| just lint | passed | True | MetaCyc:PWY-5901 | Actual repository check exited0 at 2026-12-13T21:22:45.771043+00:00. Scientific support assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-5901 | Actual repository check exited0 at 2026-12-13T21:23:46.523401+00:00. Scientific support assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-5901 | Actual repository check exited0 at 2026-12-13T21:24:43.254377+00:00. Scientific support assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-5901 | Actual repository check exited0 at 2026-12-13T21:24:56.287594+00:00. Scientific support assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-5901 | Actual repository check exited0 at 2026-12-13T21:26:16.466631+00:00. Scientific support assessed separately. |
| just validate | passed | True | MetaCyc:PWY-5901 | Actual repository check exited0 at 2026-12-13T21:31:11.034196+00:00. Scientific support assessed separately. |
| just test | passed | True | MetaCyc:PWY-5901 | ========== 8291 passed, 3 skipped, 12 warnings in 2565.31s (0:42:45) =========== |
| git diff --check | passed | True | MetaCyc:PWY-5901 | No whitespace errors. |

## Scientific And Domain Assessments

### Pathway and exact protein identity

identity: supported. Targets: MetaCyc:PWY-5901.

The record still denotes the E.coli DHB route; reference proteins, source-defined assemblies and experimental preparations are distinguished.

### Material roles and pathway order

graph: supported. Targets: MetaCyc:PWY-5901.

All25 triples and coefficients are retained, including eleven material roles, three balanced reactions and exact intermediate handoffs. No separate edge double-counts EntA aromatization.

### Catalysis, assembly, inhibition and channeling

evidence: supported. Targets: MetaCyc:PWY-5901.

The graph distinguishes directly measured catalytic and inhibitory activity, source-defined assembly and conditional ensemble evidence. New AUC context narrows interpretation of edge015 without claiming resolution of the historical assembly conflict.

### Traceable claim and source type

representation: supported. Targets: MetaCyc:PWY-5901.

Twenty primary prose assertions are replaced by short exact quotations, interpretation remains in descriptions, and the two primary tables retain actual cells with exact locators. The accepted manuscript chapter is explicitly distinguished from the whole thesis and publisher version.

### Whole target coverage

completeness: supported. Targets: MetaCyc:PWY-5901.

Every maintained component and edge has retained inspected support. The complete previous record/projection reading is preserved by exact baseline hashes; all candidate changes and final rendered residuals are read. This assessment covers one record, not the remaining corpus.

### Remaining experimental and source limits

evidence: unknown. Targets: MetaCyc:PWY-5901.

Cellular oligomer distribution, physiological feedback, universal channeling fractions, exact catalytic tag state and unresolved source conflicts remain open. Earlier abstract-only studies and inaccessible image/supplement content are not promoted to full-text evidence.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-5901.

The page graph retains native coefficients. All25 KGX endpoints, predicates, descriptions, evidence items, references and qualifiers match native fields; its separate coefficient column is absent and queued for correction. All SSSOM bytes are unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| chemistry | RHEA:18985/18986; RHEA:11112/11113; RHEA:23824/23825; MetaCyc:PWY-5901; Native edges001-011 and019-023; retained Rhea RDF/directions originals and exact triples; MetaCyc native pathway/reaction objects listed in dhb-ecoli-sources.json. | supports | Previously inspected exact source objects were reverified by SHA256. Three issued reactions, eleven material roles and two exact intermediate handoffs are unchanged. EntA oxidation/aromatization is one net NAD-dependent reaction. |
| identity | UniProtKB:P0AEJ2; UniProtKB:P0ADI4; UniProtKB:P15047; MetaCyc:ENTC-MONOMER; MetaCyc:ENTB-CPLX; MetaCyc:ENTA-CPLX; Native edges012-017, participants and source_mappings; native XML and UniProt JSON originals in dhb-ecoli-sources.json. | supports | The three exact native protein identities and original mappings remain unchanged. Source-defined holo-EntB and EntA assemblies remain distinct from tested apo-EntB and tagged EntA preparations; no carrier-domain maturation requirement for isochorismatase is introduced. |
| abstracts | PMID:2139795; PMID:2139796; PMID:2144454; PMID:21166461; PMID:2521622; PMID:20079748; PMID:4928016; PMID:35952947; Eight EuropePMC core JSON abstractText fields, reread for native edges012-015,018,022-023; exact source hashes in dhb-enta-followup-sources.json. | supports | Only indexed primary abstracts were used for these older activity, metal, genetic, assembly and interaction statements. Short exact excerpts replace prose assertions. The historical210kDa octamer estimate remains alongside later concentration-dependent self-association; docking remains proposed geometry. |
| entc-2016 | PMID:27373320; Registered original JATS Methods: EntC preparation, steady-state kinetics, crystallography, suppression of isochorismate release; Results and Figures2-5,8 captions. Native edges012,018 and dhb-curated-003. | supports | JM109-derived recombinant EntC supports reversible catalysis, one catalytic magnesium under the inspected structural conditions and excess-magnesium suppression of turnover/product release. Histidine-tag removal is explicit for crystallography; it is not assumed for all kinetic assays. Re-refinement disagrees with the older two-site annotation. Figure pixels and supplements remain unavailable. |
| channeling-2024 | PMID:39031458; Registered original JATS protein preparation, coupled-assay Methods, Results/Figures3 and5 captions; native edge022. | supports | MenD competition and EntB R196 substitutions support partial, condition-dependent channeling in the coupled assay. The reported residual fraction is not universal efficiency. The stated20:1 ratio conflicts with listed0.05/1.25micromolar concentrations and is retained as a conflict; docking and intracellular flux are not established. |
| entb-2025 | PMID:40400396; DOI:10.1002/pro.70160; Original PDF p3 section2.3 and p4 section2.5; p5 section3.3; p6 Table1/Figure4. Native dhb-curated-001 and002. | supports | N-terminal His6 apo-EntB expressed in AG1 supports isochorismatase activity and assay-specific DHB inhibition. Actual Table1 cells show rising apparent Km and similar Vmax; the contradictory decreasing-Km prose is not adopted. Expression and assay page locators are corrected. Binding Kd is not inhibition Ki, and intracellular feedback remains a proposal. |
| enta-thesis | DOI:10.1021/bi101558v; Concordia thesis eprint7531; Thesis PDF110 identifies accepted chapter3; PDF116-118 Methods;125 Figure1B;126 Table1;127-128 model interpretation. Original SHA256 e44f665207752d1b867b3981bcd3269f2bb744fd75533578c218dfd09bc316f4. Native edge015. | supports | Selected accepted-manuscript chapter pages and original table/figure pixels were inspected. ASKA pCA24N EntA has N-terminal His6/spacer and C-terminal GLCGR extensions and was expressed in AG1. Ensemble sedimentation varies over2/4/8/18micromolar. The dimer/tetramer model uses2FWM hydrodynamic predictions and assumes no dimer-to-monomer dissociation; Kd12.30micromolar is in monomer equivalents,6.15 in dimer equivalents. Mixed assemblies persist at18micromolar. No unique native oligomer, tetramer-only activity or proposed ternary channeling edge is inferred. |
| projection | data/pathways/2-3-dihydroxybenzoate-biosynthesis.yaml; pages/records/MetaCyc_PWY-5901.html; Complete native record and generated semantic projection, with exact reconstruction from the fully read candidate plus final residual history lines; all25 exported edges. | supports | Native bytes equal the fully read candidate. Final semantic projection retains the prior full reading and separately inspected residual changes. Every exported endpoint, predicate, description, evidence item, reference and construct qualifier agrees with native input. All source-mapping output bytes are unchanged. |
| registration | research/causal_graphs/2026-12-10/dhb-enta-followup-sources.json; Original32 source files and matching library objects; new thesis receipt and exact SHA256. | context_only | All33 source objects were verified against durable local library copies. One original had historical shared status;31 originals and the new thesis retain pending publication status. The whole thesis is registered under its own repository identity, not aliased to the chapter DOI. No new successful Drive publication is claimed. |

## Limits And Additional Notes

- Same-agent scientific self-review; no independent or human approval.
- The 2016 and2024 original figure pixels and supplements remain inaccessible. The2025 Figure6 and supplement were not visually inspected. Older activity and oligomer publications remain abstract-only except the explicitly inspected accepted-manuscript chapter.
- The EntA publisher version was not acquired. Selected thesis chapter pages were inspected; other chapters and most interaction assays were not. The chapter model does not resolve the historical210kDa octamer estimate or prove a unique native oligomer.
- EntC one-versus-two magnesium disagreement, the2024 assay ratio inconsistency and the2025 Km prose/table conflict remain explicit.
- No universal physiological flux, intracellular inhibition threshold, obligatory assembly, carrier-domain maturation requirement or universal channeling fraction is inferred.
- New thesis Drive publication is pending; no new successful sharing claim. Remaining corpus targets require separate assessment.
- The current KGX export omits the separate native coefficient field. Native YAML and SVG diagrams retain declared coefficients; numeric source assertions remain in exported evidence. A guarded technical correction is prepared but not applied. Export agreement here covers endpoints, predicates, descriptions, evidence, references and qualifiers, not a numeric coefficient column.
- All285 maintained pathway files remained byte-identical throughout this full test run.
- Earlier whole-record and source readings are reused only through exact hash equality; follow-up claims were inspected against the original sources.
- No native scientific status promotion or whole-corpus completion is implied.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T221408Z-dhb-enta-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of DHB primary evidence and tagged EntA assembly scope
started_at: '2026-12-13T21:31:31Z'
finished_at: '2026-12-13T22:14:08Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed the record; no independent
    or human approval.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: All25 directed edges retain three balanced DHB reactions and source-specific
  catalytic, assembly and inhibitory claims. Primary quotations and table assertions
  are distinguished. Tagged EntA AUC evidence now states construct, concentration
  and model limits; historical conflicts remain explicit.
source:
  git_revision: 837d6310005de0db7fadbd8016dccf1e0b4d576d
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: f390d42978723d0d1ff8c9912cba8bd053735beec3db9ff08632d9c8a328e201
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 0d358ac1e5569ccbcdb8276c1c58f8e1742558aafc8611d83696186c7c20c250
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: b31369473b099bd6f13be118709a121f620fa54a8d40e57d7738018bcf3c1eff
    role: context
  - path: data/pathways/2-3-dihydroxybenzoate-biosynthesis.yaml
    sha256: e45b69ff668c28531c8d7ea919adc09f09443a29cd2cfbb483330ec49c21a7c6
    role: target
  - path: research/causal_graphs/2026-12-10/dhb-ecoli-sources.json
    sha256: 63a671061a3e0d8d9b083a02773bdad9fde38b67b49590b9c1549fadf2d9da35
    role: context
  - path: research/causal_graphs/2026-12-10/dhb-enta-followup-curation.json
    sha256: 802849a261273390e6bd4608c3475556d3e198b796f5605adfeb2b0d0dd7d83f
    role: context
  - path: research/causal_graphs/2026-12-10/dhb-enta-followup-sources.json
    sha256: 31d029efc397045728cf2e8e478579f6b78dfe2629df99e0f746d5b5acb5b9e3
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-5901
  path: data/pathways/2-3-dihydroxybenzoate-biosynthesis.yaml
  label: 2,3-dihydroxybenzoate biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/2-3-dihydroxybenzoate-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete maintained DHB record and generated projection, with exact-source
    reuse and fresh evidence-format/EntA follow-up.
  selection: One exact microbial pathway from the frozen285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-5901
checks:
- check_id: gate-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual repository check exited0 at 2026-12-13T21:21:16.513854+00:00. Scientific
    support assessed separately.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Actual repository check exited0 at 2026-12-13T21:22:02.994363+00:00. Scientific
    support assessed separately.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/dhb-followup-final/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/dhb-followup-final/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Actual repository check exited0 at 2026-12-13T21:22:45.467347+00:00. Scientific
    support assessed separately.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: Actual repository check exited0 at 2026-12-13T21:22:45.771043+00:00. Scientific
    support assessed separately.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Actual repository check exited0 at 2026-12-13T21:23:46.523401+00:00. Scientific
    support assessed separately.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Actual repository check exited0 at 2026-12-13T21:24:43.254377+00:00. Scientific
    support assessed separately.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Actual repository check exited0 at 2026-12-13T21:24:56.287594+00:00. Scientific
    support assessed separately.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual repository check exited0 at 2026-12-13T21:26:16.466631+00:00. Scientific
    support assessed separately.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Actual repository check exited0 at 2026-12-13T21:31:11.034196+00:00. Scientific
    support assessed separately.
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2565.31s (0:42:45) ===========
  target_ids:
  - MetaCyc:PWY-5901
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-5901
evidence:
- evidence_id: chemistry
  kind: database
  reference: RHEA:18985/18986; RHEA:11112/11113; RHEA:23824/23825; MetaCyc:PWY-5901
  locator: Native edges001-011 and019-023; retained Rhea RDF/directions originals
    and exact triples; MetaCyc native pathway/reaction objects listed in dhb-ecoli-sources.json.
  summary: Previously inspected exact source objects were reverified by SHA256. Three
    issued reactions, eleven material roles and two exact intermediate handoffs are
    unchanged. EntA oxidation/aromatization is one net NAD-dependent reaction.
  support: supports
  accessed_at: '2026-12-13T21:19:36Z'
- evidence_id: identity
  kind: database
  reference: UniProtKB:P0AEJ2; UniProtKB:P0ADI4; UniProtKB:P15047; MetaCyc:ENTC-MONOMER;
    MetaCyc:ENTB-CPLX; MetaCyc:ENTA-CPLX
  locator: Native edges012-017, participants and source_mappings; native XML and UniProt
    JSON originals in dhb-ecoli-sources.json.
  summary: The three exact native protein identities and original mappings remain
    unchanged. Source-defined holo-EntB and EntA assemblies remain distinct from tested
    apo-EntB and tagged EntA preparations; no carrier-domain maturation requirement
    for isochorismatase is introduced.
  support: supports
  accessed_at: '2026-12-13T21:19:36Z'
- evidence_id: abstracts
  kind: primary_source
  reference: PMID:2139795; PMID:2139796; PMID:2144454; PMID:21166461; PMID:2521622;
    PMID:20079748; PMID:4928016; PMID:35952947
  locator: Eight EuropePMC core JSON abstractText fields, reread for native edges012-015,018,022-023;
    exact source hashes in dhb-enta-followup-sources.json.
  summary: Only indexed primary abstracts were used for these older activity, metal,
    genetic, assembly and interaction statements. Short exact excerpts replace prose
    assertions. The historical210kDa octamer estimate remains alongside later concentration-dependent
    self-association; docking remains proposed geometry.
  support: supports
  accessed_at: '2026-12-13T21:19:36Z'
- evidence_id: entc-2016
  kind: primary_source
  reference: PMID:27373320
  locator: 'Registered original JATS Methods: EntC preparation, steady-state kinetics,
    crystallography, suppression of isochorismate release; Results and Figures2-5,8
    captions. Native edges012,018 and dhb-curated-003.'
  summary: JM109-derived recombinant EntC supports reversible catalysis, one catalytic
    magnesium under the inspected structural conditions and excess-magnesium suppression
    of turnover/product release. Histidine-tag removal is explicit for crystallography;
    it is not assumed for all kinetic assays. Re-refinement disagrees with the older
    two-site annotation. Figure pixels and supplements remain unavailable.
  support: supports
  accessed_at: '2026-12-13T21:19:36Z'
- evidence_id: channeling-2024
  kind: primary_source
  reference: PMID:39031458
  locator: Registered original JATS protein preparation, coupled-assay Methods, Results/Figures3
    and5 captions; native edge022.
  summary: MenD competition and EntB R196 substitutions support partial, condition-dependent
    channeling in the coupled assay. The reported residual fraction is not universal
    efficiency. The stated20:1 ratio conflicts with listed0.05/1.25micromolar concentrations
    and is retained as a conflict; docking and intracellular flux are not established.
  support: supports
  accessed_at: '2026-12-13T21:19:36Z'
- evidence_id: entb-2025
  kind: primary_source
  reference: PMID:40400396; DOI:10.1002/pro.70160
  locator: Original PDF p3 section2.3 and p4 section2.5; p5 section3.3; p6 Table1/Figure4.
    Native dhb-curated-001 and002.
  summary: N-terminal His6 apo-EntB expressed in AG1 supports isochorismatase activity
    and assay-specific DHB inhibition. Actual Table1 cells show rising apparent Km
    and similar Vmax; the contradictory decreasing-Km prose is not adopted. Expression
    and assay page locators are corrected. Binding Kd is not inhibition Ki, and intracellular
    feedback remains a proposal.
  support: supports
  accessed_at: '2026-12-13T21:19:36Z'
- evidence_id: enta-thesis
  kind: primary_source
  reference: DOI:10.1021/bi101558v; Concordia thesis eprint7531
  locator: Thesis PDF110 identifies accepted chapter3; PDF116-118 Methods;125 Figure1B;126
    Table1;127-128 model interpretation. Original SHA256 e44f665207752d1b867b3981bcd3269f2bb744fd75533578c218dfd09bc316f4.
    Native edge015.
  summary: Selected accepted-manuscript chapter pages and original table/figure pixels
    were inspected. ASKA pCA24N EntA has N-terminal His6/spacer and C-terminal GLCGR
    extensions and was expressed in AG1. Ensemble sedimentation varies over2/4/8/18micromolar.
    The dimer/tetramer model uses2FWM hydrodynamic predictions and assumes no dimer-to-monomer
    dissociation; Kd12.30micromolar is in monomer equivalents,6.15 in dimer equivalents.
    Mixed assemblies persist at18micromolar. No unique native oligomer, tetramer-only
    activity or proposed ternary channeling edge is inferred.
  support: supports
  accessed_at: '2026-12-13T20:58:50Z'
- evidence_id: projection
  kind: record_content
  reference: data/pathways/2-3-dihydroxybenzoate-biosynthesis.yaml; pages/records/MetaCyc_PWY-5901.html
  locator: Complete native record and generated semantic projection, with exact reconstruction
    from the fully read candidate plus final residual history lines; all25 exported
    edges.
  summary: Native bytes equal the fully read candidate. Final semantic projection
    retains the prior full reading and separately inspected residual changes. Every
    exported endpoint, predicate, description, evidence item, reference and construct
    qualifier agrees with native input. All source-mapping output bytes are unchanged.
  support: supports
  accessed_at: '2026-12-13T21:23:33Z'
- evidence_id: registration
  kind: record_content
  reference: research/causal_graphs/2026-12-10/dhb-enta-followup-sources.json
  locator: Original32 source files and matching library objects; new thesis receipt
    and exact SHA256.
  summary: All33 source objects were verified against durable local library copies.
    One original had historical shared status;31 originals and the new thesis retain
    pending publication status. The whole thesis is registered under its own repository
    identity, not aliased to the chapter DOI. No new successful Drive publication
    is claimed.
  support: context_only
  accessed_at: '2026-12-13T21:19:36Z'
assessments:
- assessment_id: identity
  area: identity
  topic: Pathway and exact protein identity
  outcome: supported
  summary: The record still denotes the E.coli DHB route; reference proteins, source-defined
    assemblies and experimental preparations are distinguished.
  evidence_ids:
  - chemistry
  - identity
  - abstracts
  - entc-2016
  - entb-2025
  - enta-thesis
  target_ids:
  - MetaCyc:PWY-5901
- assessment_id: chemistry
  area: graph
  topic: Material roles and pathway order
  outcome: supported
  summary: All25 triples and coefficients are retained, including eleven material
    roles, three balanced reactions and exact intermediate handoffs. No separate edge
    double-counts EntA aromatization.
  evidence_ids:
  - chemistry
  - identity
  target_ids:
  - MetaCyc:PWY-5901
- assessment_id: mechanism
  area: evidence
  topic: Catalysis, assembly, inhibition and channeling
  outcome: supported
  summary: The graph distinguishes directly measured catalytic and inhibitory activity,
    source-defined assembly and conditional ensemble evidence. New AUC context narrows
    interpretation of edge015 without claiming resolution of the historical assembly
    conflict.
  evidence_ids:
  - abstracts
  - entc-2016
  - channeling-2024
  - entb-2025
  - enta-thesis
  target_ids:
  - MetaCyc:PWY-5901
- assessment_id: format
  area: representation
  topic: Traceable claim and source type
  outcome: supported
  summary: Twenty primary prose assertions are replaced by short exact quotations,
    interpretation remains in descriptions, and the two primary tables retain actual
    cells with exact locators. The accepted manuscript chapter is explicitly distinguished
    from the whole thesis and publisher version.
  evidence_ids:
  - abstracts
  - entc-2016
  - channeling-2024
  - entb-2025
  - enta-thesis
  target_ids:
  - MetaCyc:PWY-5901
- assessment_id: coverage
  area: completeness
  topic: Whole target coverage
  outcome: supported
  summary: Every maintained component and edge has retained inspected support. The
    complete previous record/projection reading is preserved by exact baseline hashes;
    all candidate changes and final rendered residuals are read. This assessment covers
    one record, not the remaining corpus.
  evidence_ids:
  - chemistry
  - identity
  - projection
  target_ids:
  - MetaCyc:PWY-5901
- assessment_id: boundaries
  area: evidence
  topic: Remaining experimental and source limits
  outcome: unknown
  summary: Cellular oligomer distribution, physiological feedback, universal channeling
    fractions, exact catalytic tag state and unresolved source conflicts remain open.
    Earlier abstract-only studies and inaccessible image/supplement content are not
    promoted to full-text evidence.
  evidence_ids:
  - abstracts
  - entc-2016
  - channeling-2024
  - entb-2025
  - enta-thesis
  target_ids:
  - MetaCyc:PWY-5901
- assessment_id: exports
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The page graph retains native coefficients. All25 KGX endpoints, predicates,
    descriptions, evidence items, references and qualifiers match native fields; its
    separate coefficient column is absent and queued for correction. All SSSOM bytes
    are unchanged.
  evidence_ids:
  - projection
  target_ids:
  - MetaCyc:PWY-5901
findings: []
actions: []
limitations:
- Same-agent scientific self-review; no independent or human approval.
- The 2016 and2024 original figure pixels and supplements remain inaccessible. The2025
  Figure6 and supplement were not visually inspected. Older activity and oligomer
  publications remain abstract-only except the explicitly inspected accepted-manuscript
  chapter.
- The EntA publisher version was not acquired. Selected thesis chapter pages were
  inspected; other chapters and most interaction assays were not. The chapter model
  does not resolve the historical210kDa octamer estimate or prove a unique native
  oligomer.
- EntC one-versus-two magnesium disagreement, the2024 assay ratio inconsistency and
  the2025 Km prose/table conflict remain explicit.
- No universal physiological flux, intracellular inhibition threshold, obligatory
  assembly, carrier-domain maturation requirement or universal channeling fraction
  is inferred.
- New thesis Drive publication is pending; no new successful sharing claim. Remaining
  corpus targets require separate assessment.
- The current KGX export omits the separate native coefficient field. Native YAML
  and SVG diagrams retain declared coefficients; numeric source assertions remain
  in exported evidence. A guarded technical correction is prepared but not applied.
  Export agreement here covers endpoints, predicates, descriptions, evidence, references
  and qualifiers, not a numeric coefficient column.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261212T161116Z-dhb-ecoli-causal-graph
  relationship: Successor observation of the updated record. Prior review and its
    historical source hashes are preserved; it had no findings to close.
notes:
- All285 maintained pathway files remained byte-identical throughout this full test
  run.
- Earlier whole-record and source readings are reused only through exact hash equality;
  follow-up claims were inspected against the original sources.
- No native scientific status promotion or whole-corpus completion is implied.
```
