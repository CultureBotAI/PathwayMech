# Scientific self-review of yeast assimilatory sulfate reduction causal graph

- Review: 20261211T023822Z-sulfate-reduction-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T01:25:03Z
- Finished UTC: 2026-12-11T02:38:22Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Four issued activities have 59 evidence-bearing edges and 22 balanced material roles. Whole-thioredoxin redox states, native H2S stoichiometry, complex composition and qualified enzyme evidence are explicit. Donor exclusivity, historical sequence conflicts and FMN-subunit assignment remain unresolved.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base a74be8934256305dee1dbfb48564287a3cd2141a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_SO4ASSIM-PWY | data/pathways/assimilatory-sulfate-reduction.yaml | maintained | assimilatory sulfate reduction I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_SO4ASSIM-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_SO4ASSIM-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_SO4ASSIM-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_SO4ASSIM-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_SO4ASSIM-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_SO4ASSIM-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 4370.62s (1:12:50) =========== |
| just lint | passed | True | gomodel:YeastPathways_SO4ASSIM-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_SO4ASSIM-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_SO4ASSIM-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch19/kgx | passed | True | gomodel:YeastPathways_SO4ASSIM-PWY | All 59 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_SO4ASSIM-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_SO4ASSIM-PWY.

Met3 P08536, Met14 Q02196, Met16 P18408, Met10 P39692 and Met5 P47169 have exact SGD mappings. CPX-3163 composition is inferred and is not a measured physiological occupancy. Historical Met16 C-terminal sequence differences prevent equating the old unique-cysteine mutation with modern Cys245. S.cerevisiae and S.carlsbergensis MET10 alleles and reference sequence conflicts remain distinct.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_SO4ASSIM-PWY.

All 39 native facts and eleven original YeastCyc frames were inspected. Distinct generic reduced and oxidized whole-thioredoxin participants replace the collapsed chemical endpoint, without assigning a Trx isoform. Four equations balance 22 material roles. The native H2S product consumes five protons; Rhea HS- consumes four, and the formal acid relation is stated. Four exact memberships, three qualified native handoffs and six coefficient-two complex parts preserve source scope.

### Catalytic and cofactor evidence

evidence: supported. Targets: gomodel:YeastPathways_SO4ASSIM-PWY.

Shared activation evidence is preparation-scoped. Schwenn 1988 purified PAPS-reductase abstract supports thioredoxin-dependent sulfite/PAP production. Thomas 1990 mutation and Yu 2008 structural abstracts do not resolve the modern catalytic intermediate. Hansen 1994 complete original paper supports MET10 by complementation and disruption, not isolated subunit turnover. Kobayashi 1982 abstracts support holoenzyme sulfite/NADPH assays and assay-dependent dissociation. Draculic 2000 conditional genetics and 35S assimilation show that thioredoxins are not universally required for cellular sulfate assimilation.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_SO4ASSIM-PWY.

All 39 native facts, four source reactions, five exact protein identities and all CPX scientific fields were reviewed in both directions. All 22 material roles, four exact memberships and retained native order/location claims have traceable source support. Modern sequence, assembly, cofactor and donor limitations are retained alongside the primary experimental scope.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_SO4ASSIM-PWY.

No direct alternative glutaredoxin donor, physical multienzyme channeling, complete atomic electron path or universal feedback is asserted. Current Met10 FMN annotation is based on similarity; the 1994 beta-subunit FMN hypothesis remains a conflicting historical proposal. CPX generic siroheme/Fe-S terms and the precise UniProt redox species are not silently equated. Structural Cys245/His248 proposals and the old sequence-dependent cysteine result remain unresolved.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_SO4ASSIM-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Original gomodel:YeastPathways_SO4ASSIM-PWY; eleven YeastCyc22.5 frames; Rhea142; ChEBI255; Complex Portal CPX-3163; Complete original source objects, exact endpoint identity and evidence annotations. | supports | All 39 native facts and eleven original YeastCyc frames were inspected. Distinct generic reduced and oxidized whole-thioredoxin participants replace the collapsed chemical endpoint, without assigning a Trx isoform. Four equations balance 22 material roles. The native H2S product consumes five protons; Rhea HS- consumes four, and the formal acid relation is stated. Four exact memberships, three qualified native handoffs and six coefficient-two complex parts preserve source scope. |
| identity | UniProtKB:P08536, Q02196, P18408, P39692 and P47169; CPX-3163; original native reaction frames; Complete original source objects, exact endpoint identity and evidence annotations. | supports | Met3 P08536, Met14 Q02196, Met16 P18408, Met10 P39692 and Met5 P47169 have exact SGD mappings. CPX-3163 composition is inferred and is not a measured physiological occupancy. Historical Met16 C-terminal sequence differences prevent equating the old unique-cysteine mutation with modern Cys245. S.cerevisiae and S.carlsbergensis MET10 alleles and reference sequence conflicts remain distinct. |
| primary | PMID:4582048; PMID:11157739; PMID:10092498; PMID:14983089; PMID:3019265; PMID:1654509; PMID:3060034; PMID:2203779; PMID:18991405; PMID:7928966; PMID:6751400; PMID:6758854; PMID:10844700; Four primary full texts at declared scope: Hawes scans, Ullrich HTML/figures, all nine Hansen pages/figures and Draculic complete text with original Figures1–5; the other nine studies are abstract-only. | supports | Shared activation evidence is preparation-scoped. Schwenn 1988 purified PAPS-reductase abstract supports thioredoxin-dependent sulfite/PAP production. Thomas 1990 mutation and Yu 2008 structural abstracts do not resolve the modern catalytic intermediate. Hansen 1994 complete original paper supports MET10 by complementation and disruption, not isolated subunit turnover. Kobayashi 1982 abstracts support holoenzyme sulfite/NADPH assays and assay-dependent dissociation. Draculic 2000 conditional genetics and 35S assimilation show that thioredoxins are not universally required for cellular sulfate assimilation. |
| boundaries | PMID:4582048; PMID:11157739; PMID:10092498; PMID:14983089; PMID:3019265; PMID:1654509; PMID:3060034; PMID:2203779; PMID:18991405; PMID:7928966; PMID:6751400; PMID:6758854; PMID:10844700; Four primary full texts at declared scope: Hawes scans, Ullrich HTML/figures, all nine Hansen pages/figures and Draculic complete text with original Figures1–5; the other nine studies are abstract-only. | supports | No direct alternative glutaredoxin donor, physical multienzyme channeling, complete atomic electron path or universal feedback is asserted. Current Met10 FMN annotation is based on similarity; the 1994 beta-subunit FMN hypothesis remains a conflicting historical proposal. CPX generic siroheme/Fe-S terms and the precise UniProt redox species are not silently equated. Structural Cys245/His248 proposals and the old sequence-dependent cysteine result remain unresolved. |
| projection | data/pathways/assimilatory-sulfate-reduction.yaml; pages/records/gomodel_YeastPathways_SO4ASSIM-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 59 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/sulfate-reduction-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Nine primary studies were available at abstract scope; exact constructs and detailed assay conditions are not inferred from those abstracts.
- The old Met16 C-terminal sequence differs from the modern reference. The old unique-cysteine mutation and modern Cys245/His248 structure proposal do not establish one resolved atomic mechanism.
- Conditional Trx deletion and radiolabeled sulfate assimilation do not identify an alternative direct PAPS electron donor. No direct Grx1/Grx2 donor edge is added.
- The historical FMN beta-subunit hypothesis differs from current Met10 similarity-based annotation. This difference is explicit and unresolved.
- Complex composition is curated/inferred; historical holoenzyme mass, cofactor counts and ionic-strength dissociation are preparation-specific, not a universal cellular stoichiometry.
- Generic CPX siroheme and Fe-S terms remain distinct from precise UniProt chemical forms. No physical multienzyme channeling or complete electron-transfer pathway is inferred.
- The native H2S product and five-proton equation are preserved and balanced independently from the Rhea HS- form; they are not treated as identical species.
- The 1973 native fraction was about 140-fold enriched and still showed three protein bands; neither strain nor sequence was identified. Direct APS product detection and routine molybdate assays are distinct.
- The crystallographic preparation strain is unspecified. ATP geometry, transition-state chemistry and channeling are proposals. Cadmium was a crystallization additive; magnesium was not located in the crystal.
- Recombinant apparent octamer, native hexamer and truncated monomer are not reconciled into one physiological oligomer.
- Four primary studies were available only as verified abstracts. Exact Met14 assay conditions, kinetic constants and direct thiol regulation are not imported.
- Pathway ordering and reaction compartmentation remain native database assertions, not independent flux or localization experiments.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All two selected microbial records were held unchanged during the required full suite. Four Rhea identities were added from independently inspected pinned ontology and matched to the balanced current Rhea source; the native hydrogen-sulfide product and five-proton stoichiometry remain distinguished from the Rhea hydrogensulfide form. All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T023822Z-sulfate-reduction-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast assimilatory sulfate reduction causal graph
started_at: '2026-12-11T01:25:03Z'
finished_at: '2026-12-11T02:38:22Z'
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
summary: Four issued activities have 59 evidence-bearing edges and 22 balanced material
  roles. Whole-thioredoxin redox states, native H2S stoichiometry, complex composition
  and qualified enzyme evidence are explicit. Donor exclusivity, historical sequence
  conflicts and FMN-subunit assignment remain unresolved.
source:
  git_revision: a74be8934256305dee1dbfb48564287a3cd2141a
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 653e31962b1999fccef220f90d87980486c99a0c44d0495b7486b0991611c6e1
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: ba467c4f400a696ad26668f1589e5370eb9166e54e90af39268c9a9d526fd220
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 556a0740b7e176840742838a64f1e68287610b682cbe7b9defd9f7aa271531c6
    role: context
  - path: data/pathways/assimilatory-sulfate-reduction.yaml
    sha256: cc642f147b3da2028216223f506b3316ef7fb81209c559f85eb02e1e82fc2ac4
    role: target
  - path: research/causal_graphs/2026-12-10/nineteenth-batch-authority-additions.json
    sha256: 77f9021b29748bb3d8289d45d1c243a41d2f7272e57a8dacf3427ee29e2373ef
    role: context
  - path: research/causal_graphs/2026-12-10/sulfate-reduction-yeast-sources.json
    sha256: 7147ae4d8f04887efa9a9cd230b4f5c70fcdb4f9cd0e0cd8558da08403a0c091
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_SO4ASSIM-PWY
  path: data/pathways/assimilatory-sulfate-reduction.yaml
  label: assimilatory sulfate reduction I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/assimilatory-sulfate-reduction.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 4370.62s (1:12:50) ===========
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch19/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch19/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 59 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Original gomodel:YeastPathways_SO4ASSIM-PWY; eleven YeastCyc22.5 frames;
    Rhea142; ChEBI255; Complex Portal CPX-3163
  locator: Complete original source objects, exact endpoint identity and evidence
    annotations.
  summary: All 39 native facts and eleven original YeastCyc frames were inspected.
    Distinct generic reduced and oxidized whole-thioredoxin participants replace the
    collapsed chemical endpoint, without assigning a Trx isoform. Four equations balance
    22 material roles. The native H2S product consumes five protons; Rhea HS- consumes
    four, and the formal acid relation is stated. Four exact memberships, three qualified
    native handoffs and six coefficient-two complex parts preserve source scope.
  accessed_at: '2026-12-11T02:38:22Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P08536, Q02196, P18408, P39692 and P47169; CPX-3163; original
    native reaction frames
  locator: Complete original source objects, exact endpoint identity and evidence
    annotations.
  summary: Met3 P08536, Met14 Q02196, Met16 P18408, Met10 P39692 and Met5 P47169 have
    exact SGD mappings. CPX-3163 composition is inferred and is not a measured physiological
    occupancy. Historical Met16 C-terminal sequence differences prevent equating the
    old unique-cysteine mutation with modern Cys245. S.cerevisiae and S.carlsbergensis
    MET10 alleles and reference sequence conflicts remain distinct.
  accessed_at: '2026-12-11T02:38:22Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:4582048; PMID:11157739; PMID:10092498; PMID:14983089; PMID:3019265;
    PMID:1654509; PMID:3060034; PMID:2203779; PMID:18991405; PMID:7928966; PMID:6751400;
    PMID:6758854; PMID:10844700
  locator: 'Four primary full texts at declared scope: Hawes scans, Ullrich HTML/figures,
    all nine Hansen pages/figures and Draculic complete text with original Figures1–5;
    the other nine studies are abstract-only.'
  summary: Shared activation evidence is preparation-scoped. Schwenn 1988 purified
    PAPS-reductase abstract supports thioredoxin-dependent sulfite/PAP production.
    Thomas 1990 mutation and Yu 2008 structural abstracts do not resolve the modern
    catalytic intermediate. Hansen 1994 complete original paper supports MET10 by
    complementation and disruption, not isolated subunit turnover. Kobayashi 1982
    abstracts support holoenzyme sulfite/NADPH assays and assay-dependent dissociation.
    Draculic 2000 conditional genetics and 35S assimilation show that thioredoxins
    are not universally required for cellular sulfate assimilation.
  accessed_at: '2026-12-11T02:38:22Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:4582048; PMID:11157739; PMID:10092498; PMID:14983089; PMID:3019265;
    PMID:1654509; PMID:3060034; PMID:2203779; PMID:18991405; PMID:7928966; PMID:6751400;
    PMID:6758854; PMID:10844700
  locator: 'Four primary full texts at declared scope: Hawes scans, Ullrich HTML/figures,
    all nine Hansen pages/figures and Draculic complete text with original Figures1–5;
    the other nine studies are abstract-only.'
  summary: No direct alternative glutaredoxin donor, physical multienzyme channeling,
    complete atomic electron path or universal feedback is asserted. Current Met10
    FMN annotation is based on similarity; the 1994 beta-subunit FMN hypothesis remains
    a conflicting historical proposal. CPX generic siroheme/Fe-S terms and the precise
    UniProt redox species are not silently equated. Structural Cys245/His248 proposals
    and the old sequence-dependent cysteine result remain unresolved.
  accessed_at: '2026-12-11T02:38:22Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/assimilatory-sulfate-reduction.yaml; pages/records/gomodel_YeastPathways_SO4ASSIM-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T02:38:22Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 59 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/sulfate-reduction-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T02:38:22Z'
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
  summary: Met3 P08536, Met14 Q02196, Met16 P18408, Met10 P39692 and Met5 P47169 have
    exact SGD mappings. CPX-3163 composition is inferred and is not a measured physiological
    occupancy. Historical Met16 C-terminal sequence differences prevent equating the
    old unique-cysteine mutation with modern Cys245. S.cerevisiae and S.carlsbergensis
    MET10 alleles and reference sequence conflicts remain distinct.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All 39 native facts and eleven original YeastCyc frames were inspected.
    Distinct generic reduced and oxidized whole-thioredoxin participants replace the
    collapsed chemical endpoint, without assigning a Trx isoform. Four equations balance
    22 material roles. The native H2S product consumes five protons; Rhea HS- consumes
    four, and the formal acid relation is stated. Four exact memberships, three qualified
    native handoffs and six coefficient-two complex parts preserve source scope.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: Shared activation evidence is preparation-scoped. Schwenn 1988 purified
    PAPS-reductase abstract supports thioredoxin-dependent sulfite/PAP production.
    Thomas 1990 mutation and Yu 2008 structural abstracts do not resolve the modern
    catalytic intermediate. Hansen 1994 complete original paper supports MET10 by
    complementation and disruption, not isolated subunit turnover. Kobayashi 1982
    abstracts support holoenzyme sulfite/NADPH assays and assay-dependent dissociation.
    Draculic 2000 conditional genetics and 35S assimilation show that thioredoxins
    are not universally required for cellular sulfate assimilation.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All 39 native facts, four source reactions, five exact protein identities
    and all CPX scientific fields were reviewed in both directions. All 22 material
    roles, four exact memberships and retained native order/location claims have traceable
    source support. Modern sequence, assembly, cofactor and donor limitations are
    retained alongside the primary experimental scope.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference identities are distinguished from historical commercial
      yeast, unspecified purified preparations, CC501-2 complementation, S288c disruption,
      distinct S.carlsbergensis alleles and CY4/CY4a-derived thioredoxin/glutaredoxin
      deletion strains under different aeration conditions.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 39 native facts and eleven original YeastCyc frames were inspected.
      Distinct generic reduced and oxidized whole-thioredoxin participants replace
      the collapsed chemical endpoint, without assigning a Trx isoform. Four equations
      balance 22 material roles. The native H2S product consumes five protons; Rhea
      HS- consumes four, and the formal acid relation is stated. Four exact memberships,
      three qualified native handoffs and six coefficient-two complex parts preserve
      source scope.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 39 native facts, four source reactions, five exact protein identities
      and all CPX scientific fields were reviewed in both directions. All 22 material
      roles, four exact memberships and retained native order/location claims have
      traceable source support. Modern sequence, assembly, cofactor and donor limitations
      are retained alongside the primary experimental scope.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Integrated source assertions, inferred or similarity annotations, primary
      biochemical/genetic assays and structural proposals remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: No direct alternative glutaredoxin donor, physical multienzyme channeling,
    complete atomic electron path or universal feedback is asserted. Current Met10
    FMN annotation is based on similarity; the 1994 beta-subunit FMN hypothesis remains
    a conflicting historical proposal. CPX generic siroheme/Fe-S terms and the precise
    UniProt redox species are not silently equated. Structural Cys245/His248 proposals
    and the old sequence-dependent cysteine result remain unresolved.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_SO4ASSIM-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Nine primary studies were available at abstract scope; exact constructs and detailed
  assay conditions are not inferred from those abstracts.
- The old Met16 C-terminal sequence differs from the modern reference. The old unique-cysteine
  mutation and modern Cys245/His248 structure proposal do not establish one resolved
  atomic mechanism.
- Conditional Trx deletion and radiolabeled sulfate assimilation do not identify an
  alternative direct PAPS electron donor. No direct Grx1/Grx2 donor edge is added.
- The historical FMN beta-subunit hypothesis differs from current Met10 similarity-based
  annotation. This difference is explicit and unresolved.
- Complex composition is curated/inferred; historical holoenzyme mass, cofactor counts
  and ionic-strength dissociation are preparation-specific, not a universal cellular
  stoichiometry.
- Generic CPX siroheme and Fe-S terms remain distinct from precise UniProt chemical
  forms. No physical multienzyme channeling or complete electron-transfer pathway
  is inferred.
- The native H2S product and five-proton equation are preserved and balanced independently
  from the Rhea HS- form; they are not treated as identical species.
- The 1973 native fraction was about 140-fold enriched and still showed three protein
  bands; neither strain nor sequence was identified. Direct APS product detection
  and routine molybdate assays are distinct.
- The crystallographic preparation strain is unspecified. ATP geometry, transition-state
  chemistry and channeling are proposals. Cadmium was a crystallization additive;
  magnesium was not located in the crystal.
- Recombinant apparent octamer, native hexamer and truncated monomer are not reconciled
  into one physiological oligomer.
- Four primary studies were available only as verified abstracts. Exact Met14 assay
  conditions, kinetic constants and direct thiol regulation are not imported.
- Pathway ordering and reaction compartmentation remain native database assertions,
  not independent flux or localization experiments.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All two selected microbial records were held unchanged during the required full
  suite. Four Rhea identities were added from independently inspected pinned ontology
  and matched to the balanced current Rhea source; the native hydrogen-sulfide product
  and five-proton stoichiometry remain distinguished from the Rhea hydrogensulfide
  form. All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
