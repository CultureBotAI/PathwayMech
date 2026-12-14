# Scientific self-review of PathBank E. coli MEP pathway with an unresolved IspH donor representation

- Review: 20261214T120535Z-isph-pathbank-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

99 edges add two preparation-specific His6-IspH contexts and repair thirty primary-evidence representations. Seven complete equations and two explicitly partial IspH projections remain distinct; the donor finding stays open.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0000991 | data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml | maintained | Secondary Metabolites: Isoprenoid Biosynthesis (Nonmevalonate Pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | PathBank:SMP0000991 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | PathBank:SMP0000991 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | PathBank:SMP0000991 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | PathBank:SMP0000991 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | PathBank:SMP0000991 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0000991 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | PathBank:SMP0000991 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | PathBank:SMP0000991 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | PathBank:SMP0000991 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | PathBank:SMP0000991 | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
| git diff --check | passed | True | PathBank:SMP0000991 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: PathBank:SMP0000991.

Eight exact reviewed E. coli K-12 proteins are distinguished from LJ110/W3110 Dxs, XL1-Blue IspE and N-His6 IspF, BL21(DE3) C-His6 IspF and MalE-IspG/IspH preparations. Reference organism fields are not assay taxa. Native Idi has a Bacteria taxon assertion; the exact UniProt example is K-12. Six PathBank component multiplicities remain source-specific; inferred IspE homodimer annotation does not establish a universal native assembly.

### Balanced chemistry and material handoffs

graph: supported. Targets: PathBank:SMP0000991.

Nine exact directed Rhea source equations formally balance against ChEBI 255. The graph contains 39 material-role edges and seven complete equations, including both whole-flavodoxin IspG states. Two IspH equations remain chemical-side projections: the four ferredoxin roles in the issued source families are omitted because inspected E. coli assays use FldA/Fpr/NADPH or deazaflavin. Eight shared-intermediate handoffs and nine explicit memberships are supported; no complete nine-reaction stoichiometric graph is claimed.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: PathBank:SMP0000991.

Full or focused primary Methods/Results support Dxs condensation, IspE phosphorylation, IspF cyclic diphosphate formation and both IspH products. Purified His-tag IspH in the 2002 feeding study was used for antibodies, not a direct enzyme assay. The 2003 MalE-IspH deazaflavin assay was anaerobic, while FldA/Fpr/NADPH Method B was explicitly aerobic. Five original IspF figures support MEP activation and FDP inhibition conditional on added MEP in the C-His6 preparation; no in-cell feedback or allosteric binding site is established.

### Source and graph coverage

completeness: unknown. Targets: PathBank:SMP0000991.

All 92 baseline edges have dispositions. Eight unsupported temporal edges are removed while eight handoffs remain. Two carrier roles, nine memberships and two conditional regulation edges yield 97 edges. Six component coefficients and seven modeled-complex catalytic edges retain their source scope; three cytosol wrappers and all eight original mappings remain. The native file has no nextStep relation. The present candidate adds two preparation-specific catalytic edges; it does not fill the four omitted donor roles.

### Remaining source and physiological limits

evidence: unknown. Targets: PathBank:SMP0000991.

The physiological IspH carrier and corresponding source-compatible complete graph equation remain unresolved. Direct flavodoxin-supported assays cannot be rewritten as physiological ferredoxin evidence. Six primary papers remain indexed-abstract only; full construct sequences and universal oligomeric states are not inferred. IspF commercial FDP stereochemistry, intracellular feedback strength and supplemental data remain unresolved. Formal source balance, selected direction and preparation-specific product ratios do not establish native flux or elementary intermediates.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0000991.

The final maintained page and KGX export preserve all 99 target edges, all 45 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### Preparation and evidence scope

evidence: supported. Targets: PathBank:SMP0000991.

The selected 2006 dissertation construct and results pages support separate His6-IspH catalytic contexts. Figure 10 depicts a 316-residue unmutated protein core identical to P62623 sequence version 1; this does not independently sequence every preparation. The 2003 MalE photoreduced-deazaflavin NMR products remain distinct from the aerobic FldA/Fpr/NADPH HPLC assay with unresolved product peaks. The fldA genetic abstract reports abolished mevalonate-independent growth and decreased HMBPP levels; complementation restores growth, not a directly measured IspH donor state. Thirty primary-evidence representations per record were repaired. Issued Rhea ferredoxin roles and immediate assay flavodoxin redox states remain unresolved.

## Findings

### isph-donor-representation: IspH donor identity and complete source-compatible equation remain unresolved

major / open / confirmed; issue key: mep-pathbank-20261211-isph-donor.

The issued IspH Rhea families use two generic ferredoxin states, whereas inspected E. coli assays use flavodoxin/Fpr/NADPH or artificial deazaflavin. The four donor roles are omitted explicitly. This is an evidence/representation gap, not evidence that E. coli lacks IspH activity.

## Recommended Actions And Acceptance Checks

### resolve-isph-donor

Inspect direct E. coli IspH donor-state and stoichiometry evidence, then represent a complete supported source-compatible equation or a clearly distinct verified local reaction context while preserving issued Rhea identities. Do not equate flavodoxin with ferredoxin or infer in-cell donor use from artificial reduction.

- Verify exact electron donor states, coefficients, protein preparation and organism against inspected primary evidence.
- Record any supported refinement through native curation/history, regenerate projections, pass required gates and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | PathBank:SMP0000991; RHEA:12606; RHEA:13719; RHEA:13430; RHEA:18438; RHEA:23865; RHEA:43606; RHEA:24490; RHEA:24827; RHEA:23285; UniProtKB:P77488; UniProtKB:P45568; UniProtKB:Q46893; UniProtKB:P62615; UniProtKB:P62617; UniProtKB:P62620; UniProtKB:P62623; UniProtKB:Q46822; PMID:11818558; PMID:12571359; RHEA:12605; RHEA:13429; RHEA:13717; RHEA:18437; RHEA:23284; RHEA:23864; RHEA:24488; RHEA:24825; RHEA:43604; PMID:22839733; PMID:9707569; PMID:10518523; PMID:10655484; PMID:10694574; PMID:10419945; PMID:16268586; PMID:15978585; PMID:12706830; PMID:9371765; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Nine exact directed Rhea source equations formally balance against ChEBI 255. The graph contains 39 material-role edges and seven complete equations, including both whole-flavodoxin IspG states. Two IspH equations remain chemical-side projections: the four ferredoxin roles in the issued source families are omitted because inspected E. coli assays use FldA/Fpr/NADPH or deazaflavin. Eight shared-intermediate handoffs and nine explicit memberships are supported; no complete nine-reaction stoichiometric graph is claimed. |
| identity | PathBank:SMP0000991; RHEA:12606; RHEA:13719; RHEA:13430; RHEA:18438; RHEA:23865; RHEA:43606; RHEA:24490; RHEA:24827; RHEA:23285; UniProtKB:P77488; UniProtKB:P45568; UniProtKB:Q46893; UniProtKB:P62615; UniProtKB:P62617; UniProtKB:P62620; UniProtKB:P62623; UniProtKB:Q46822; PMID:11818558; PMID:12571359; RHEA:12605; RHEA:13429; RHEA:13717; RHEA:18437; RHEA:23284; RHEA:23864; RHEA:24488; RHEA:24825; RHEA:43604; PMID:22839733; PMID:9707569; PMID:10518523; PMID:10655484; PMID:10694574; PMID:10419945; PMID:16268586; PMID:15978585; PMID:12706830; PMID:9371765; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Eight exact reviewed E. coli K-12 proteins are distinguished from LJ110/W3110 Dxs, XL1-Blue IspE and N-His6 IspF, BL21(DE3) C-His6 IspF and MalE-IspG/IspH preparations. Reference organism fields are not assay taxa. Native Idi has a Bacteria taxon assertion; the exact UniProt example is K-12. Six PathBank component multiplicities remain source-specific; inferred IspE homodimer annotation does not establish a universal native assembly. |
| primary | PathBank:SMP0000991; RHEA:12606; RHEA:13719; RHEA:13430; RHEA:18438; RHEA:23865; RHEA:43606; RHEA:24490; RHEA:24827; RHEA:23285; UniProtKB:P77488; UniProtKB:P45568; UniProtKB:Q46893; UniProtKB:P62615; UniProtKB:P62617; UniProtKB:P62620; UniProtKB:P62623; UniProtKB:Q46822; PMID:11818558; PMID:12571359; RHEA:12605; RHEA:13429; RHEA:13717; RHEA:18437; RHEA:23284; RHEA:23864; RHEA:24488; RHEA:24825; RHEA:43604; PMID:22839733; PMID:9707569; PMID:10518523; PMID:10655484; PMID:10694574; PMID:10419945; PMID:16268586; PMID:15978585; PMID:12706830; PMID:9371765; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Full or focused primary Methods/Results support Dxs condensation, IspE phosphorylation, IspF cyclic diphosphate formation and both IspH products. Purified His-tag IspH in the 2002 feeding study was used for antibodies, not a direct enzyme assay. The 2003 MalE-IspH deazaflavin assay was anaerobic, while FldA/Fpr/NADPH Method B was explicitly aerobic. Five original IspF figures support MEP activation and FDP inhibition conditional on added MEP in the C-His6 preparation; no in-cell feedback or allosteric binding site is established. |
| boundaries | PathBank:SMP0000991; RHEA:12606; RHEA:13719; RHEA:13430; RHEA:18438; RHEA:23865; RHEA:43606; RHEA:24490; RHEA:24827; RHEA:23285; UniProtKB:P77488; UniProtKB:P45568; UniProtKB:Q46893; UniProtKB:P62615; UniProtKB:P62617; UniProtKB:P62620; UniProtKB:P62623; UniProtKB:Q46822; PMID:11818558; PMID:12571359; RHEA:12605; RHEA:13429; RHEA:13717; RHEA:18437; RHEA:23284; RHEA:23864; RHEA:24488; RHEA:24825; RHEA:43604; PMID:22839733; PMID:9707569; PMID:10518523; PMID:10655484; PMID:10694574; PMID:10419945; PMID:16268586; PMID:15978585; PMID:12706830; PMID:9371765; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The physiological IspH carrier and corresponding source-compatible complete graph equation remain unresolved. Direct flavodoxin-supported assays cannot be rewritten as physiological ferredoxin evidence. Six primary papers remain indexed-abstract only; full construct sequences and universal oligomeric states are not inferred. IspF commercial FDP stereochemistry, intracellular feedback strength and supplemental data remain unresolved. Formal source balance, selected direction and preparation-specific product ratios do not establish native flux or elementary intermediates. |
| projection | data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml; pages/records/PathBank_SMP0000991.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 99 target edges, all 45 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mep-pathbank-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | urn:nbn:de:bvb:91-diss20060602-1315354911; PMID:12571359; PMID:15978585; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/isph-donor-primary-followup/candidate-reading-receipt.json; SHA256 c3b1cc1c88594871b56004b4119601ef40d9f4f549fee8066581fe66b02fda75 | supports | The selected 2006 dissertation construct and results pages support separate His6-IspH catalytic contexts. Figure 10 depicts a 316-residue unmutated protein core identical to P62623 sequence version 1; this does not independently sequence every preparation. The 2003 MalE photoreduced-deazaflavin NMR products remain distinct from the aerobic FldA/Fpr/NADPH HPLC assay with unresolved product peaks. The fldA genetic abstract reports abolished mevalonate-independent growth and decreased HMBPP levels; complementation restores growth, not a directly measured IspH donor state. Thirty primary-evidence representations per record were repaired. Issued Rhea ferredoxin roles and immediate assay flavodoxin redox states remain unresolved. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The physiological IspH carrier and corresponding source-compatible complete graph equation remain unresolved. Direct flavodoxin-supported assays cannot be rewritten as physiological ferredoxin evidence. Six primary papers remain indexed-abstract only; full construct sequences and universal oligomeric states are not inferred. IspF commercial FDP stereochemistry, intracellular feedback strength and supplemental data remain unresolved. Formal source balance, selected direction and preparation-specific product ratios do not establish native flux or elementary intermediates.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Only selected dissertation pages and figures were inspected. The depicted protein core is sequence-matched, while complete tag/vector boundaries and every preparation sequence are not established. Both source-compatible IspH donor equations remain incomplete.
- Reference-only NBN citation support was applied with the native follow-up and passed the required schema checks and full test suite. It permits the issued thesis reference, without introducing NBN identifiers for participant or reaction nodes.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-isph-pathbank-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of PathBank E. coli MEP pathway with an unresolved IspH
  donor representation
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
summary: 99 edges add two preparation-specific His6-IspH contexts and repair thirty
  primary-evidence representations. Seven complete equations and two explicitly partial
  IspH projections remain distinct; the donor finding stays open.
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
  - path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
    sha256: 3b43b356975bfc85fdccfca20d7f7608be3216b1f770f59004bf1c683c677dcd
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261212T101323Z-mep-pathbank-causal-graph/review.yaml
    sha256: 91cc50fee141a68ea22f52d84c79dce9f9db2666ba080f7f6b03171104b42b5d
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
- target_id: PathBank:SMP0000991
  path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
  label: 'Secondary Metabolites: Isoprenoid Biosynthesis (Nonmevalonate Pathway)'
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0000991
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - PathBank:SMP0000991
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - PathBank:SMP0000991
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - PathBank:SMP0000991
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - PathBank:SMP0000991
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - PathBank:SMP0000991
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - PathBank:SMP0000991
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - PathBank:SMP0000991
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - PathBank:SMP0000991
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - PathBank:SMP0000991
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - PathBank:SMP0000991
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - PathBank:SMP0000991
  summary: No whitespace errors.
evidence:
- evidence_id: native
  kind: database
  reference: PathBank:SMP0000991; RHEA:12606; RHEA:13719; RHEA:13430; RHEA:18438;
    RHEA:23865; RHEA:43606; RHEA:24490; RHEA:24827; RHEA:23285; UniProtKB:P77488;
    UniProtKB:P45568; UniProtKB:Q46893; UniProtKB:P62615; UniProtKB:P62617; UniProtKB:P62620;
    UniProtKB:P62623; UniProtKB:Q46822; PMID:11818558; PMID:12571359; RHEA:12605;
    RHEA:13429; RHEA:13717; RHEA:18437; RHEA:23284; RHEA:23864; RHEA:24488; RHEA:24825;
    RHEA:43604; PMID:22839733; PMID:9707569; PMID:10518523; PMID:10655484; PMID:10694574;
    PMID:10419945; PMID:16268586; PMID:15978585; PMID:12706830; PMID:9371765
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: 'Nine exact directed Rhea source equations formally balance against ChEBI
    255. The graph contains 39 material-role edges and seven complete equations, including
    both whole-flavodoxin IspG states. Two IspH equations remain chemical-side projections:
    the four ferredoxin roles in the issued source families are omitted because inspected
    E. coli assays use FldA/Fpr/NADPH or deazaflavin. Eight shared-intermediate handoffs
    and nine explicit memberships are supported; no complete nine-reaction stoichiometric
    graph is claimed.'
  accessed_at: '2026-12-12T10:13:23Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: PathBank:SMP0000991; RHEA:12606; RHEA:13719; RHEA:13430; RHEA:18438;
    RHEA:23865; RHEA:43606; RHEA:24490; RHEA:24827; RHEA:23285; UniProtKB:P77488;
    UniProtKB:P45568; UniProtKB:Q46893; UniProtKB:P62615; UniProtKB:P62617; UniProtKB:P62620;
    UniProtKB:P62623; UniProtKB:Q46822; PMID:11818558; PMID:12571359; RHEA:12605;
    RHEA:13429; RHEA:13717; RHEA:18437; RHEA:23284; RHEA:23864; RHEA:24488; RHEA:24825;
    RHEA:43604; PMID:22839733; PMID:9707569; PMID:10518523; PMID:10655484; PMID:10694574;
    PMID:10419945; PMID:16268586; PMID:15978585; PMID:12706830; PMID:9371765
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Eight exact reviewed E. coli K-12 proteins are distinguished from LJ110/W3110
    Dxs, XL1-Blue IspE and N-His6 IspF, BL21(DE3) C-His6 IspF and MalE-IspG/IspH preparations.
    Reference organism fields are not assay taxa. Native Idi has a Bacteria taxon
    assertion; the exact UniProt example is K-12. Six PathBank component multiplicities
    remain source-specific; inferred IspE homodimer annotation does not establish
    a universal native assembly.
  accessed_at: '2026-12-12T10:13:23Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PathBank:SMP0000991; RHEA:12606; RHEA:13719; RHEA:13430; RHEA:18438;
    RHEA:23865; RHEA:43606; RHEA:24490; RHEA:24827; RHEA:23285; UniProtKB:P77488;
    UniProtKB:P45568; UniProtKB:Q46893; UniProtKB:P62615; UniProtKB:P62617; UniProtKB:P62620;
    UniProtKB:P62623; UniProtKB:Q46822; PMID:11818558; PMID:12571359; RHEA:12605;
    RHEA:13429; RHEA:13717; RHEA:18437; RHEA:23284; RHEA:23864; RHEA:24488; RHEA:24825;
    RHEA:43604; PMID:22839733; PMID:9707569; PMID:10518523; PMID:10655484; PMID:10694574;
    PMID:10419945; PMID:16268586; PMID:15978585; PMID:12706830; PMID:9371765
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Full or focused primary Methods/Results support Dxs condensation, IspE
    phosphorylation, IspF cyclic diphosphate formation and both IspH products. Purified
    His-tag IspH in the 2002 feeding study was used for antibodies, not a direct enzyme
    assay. The 2003 MalE-IspH deazaflavin assay was anaerobic, while FldA/Fpr/NADPH
    Method B was explicitly aerobic. Five original IspF figures support MEP activation
    and FDP inhibition conditional on added MEP in the C-His6 preparation; no in-cell
    feedback or allosteric binding site is established.
  accessed_at: '2026-12-12T10:13:23Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PathBank:SMP0000991; RHEA:12606; RHEA:13719; RHEA:13430; RHEA:18438;
    RHEA:23865; RHEA:43606; RHEA:24490; RHEA:24827; RHEA:23285; UniProtKB:P77488;
    UniProtKB:P45568; UniProtKB:Q46893; UniProtKB:P62615; UniProtKB:P62617; UniProtKB:P62620;
    UniProtKB:P62623; UniProtKB:Q46822; PMID:11818558; PMID:12571359; RHEA:12605;
    RHEA:13429; RHEA:13717; RHEA:18437; RHEA:23284; RHEA:23864; RHEA:24488; RHEA:24825;
    RHEA:43604; PMID:22839733; PMID:9707569; PMID:10518523; PMID:10655484; PMID:10694574;
    PMID:10419945; PMID:16268586; PMID:15978585; PMID:12706830; PMID:9371765
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The physiological IspH carrier and corresponding source-compatible complete
    graph equation remain unresolved. Direct flavodoxin-supported assays cannot be
    rewritten as physiological ferredoxin evidence. Six primary papers remain indexed-abstract
    only; full construct sequences and universal oligomeric states are not inferred.
    IspF commercial FDP stereochemistry, intracellular feedback strength and supplemental
    data remain unresolved. Formal source balance, selected direction and preparation-specific
    product ratios do not establish native flux or elementary intermediates.
  accessed_at: '2026-12-12T10:13:23Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml;
    pages/records/PathBank_SMP0000991.html
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 99 target edges,
    all 45 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mep-pathbank-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T10:13:23Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: followup
  kind: primary_source
  reference: urn:nbn:de:bvb:91-diss20060602-1315354911; PMID:12571359; PMID:15978585
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/isph-donor-primary-followup/candidate-reading-receipt.json;
    SHA256 c3b1cc1c88594871b56004b4119601ef40d9f4f549fee8066581fe66b02fda75
  accessed_at: '2026-12-13T20:02:41.286356Z'
  support: supports
  summary: The selected 2006 dissertation construct and results pages support separate
    His6-IspH catalytic contexts. Figure 10 depicts a 316-residue unmutated protein
    core identical to P62623 sequence version 1; this does not independently sequence
    every preparation. The 2003 MalE photoreduced-deazaflavin NMR products remain
    distinct from the aerobic FldA/Fpr/NADPH HPLC assay with unresolved product peaks.
    The fldA genetic abstract reports abolished mevalonate-independent growth and
    decreased HMBPP levels; complementation restores growth, not a directly measured
    IspH donor state. Thirty primary-evidence representations per record were repaired.
    Issued Rhea ferredoxin roles and immediate assay flavodoxin redox states remain
    unresolved.
assessments:
- assessment_id: identity
  area: identity
  topic: Reference and experimental identity
  outcome: supported
  summary: Eight exact reviewed E. coli K-12 proteins are distinguished from LJ110/W3110
    Dxs, XL1-Blue IspE and N-His6 IspF, BL21(DE3) C-His6 IspF and MalE-IspG/IspH preparations.
    Reference organism fields are not assay taxa. Native Idi has a Bacteria taxon
    assertion; the exact UniProt example is K-12. Six PathBank component multiplicities
    remain source-specific; inferred IspE homodimer annotation does not establish
    a universal native assembly.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - PathBank:SMP0000991
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: 'Nine exact directed Rhea source equations formally balance against ChEBI
    255. The graph contains 39 material-role edges and seven complete equations, including
    both whole-flavodoxin IspG states. Two IspH equations remain chemical-side projections:
    the four ferredoxin roles in the issued source families are omitted because inspected
    E. coli assays use FldA/Fpr/NADPH or deazaflavin. Eight shared-intermediate handoffs
    and nine explicit memberships are supported; no complete nine-reaction stoichiometric
    graph is claimed.'
  evidence_ids:
  - native
  target_ids:
  - PathBank:SMP0000991
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Full or focused primary Methods/Results support Dxs condensation, IspE
    phosphorylation, IspF cyclic diphosphate formation and both IspH products. Purified
    His-tag IspH in the 2002 feeding study was used for antibodies, not a direct enzyme
    assay. The 2003 MalE-IspH deazaflavin assay was anaerobic, while FldA/Fpr/NADPH
    Method B was explicitly aerobic. Five original IspF figures support MEP activation
    and FDP inhibition conditional on added MEP in the C-His6 preparation; no in-cell
    feedback or allosteric binding site is established.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - PathBank:SMP0000991
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: All 92 baseline edges have dispositions. Eight unsupported temporal edges
    are removed while eight handoffs remain. Two carrier roles, nine memberships and
    two conditional regulation edges yield 97 edges. Six component coefficients and
    seven modeled-complex catalytic edges retain their source scope; three cytosol
    wrappers and all eight original mappings remain. The native file has no nextStep
    relation. The present candidate adds two preparation-specific catalytic edges;
    it does not fill the four omitted donor roles.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Eight exact reviewed E. coli K-12 proteins are distinguished from LJ110/W3110
      Dxs, XL1-Blue IspE and N-His6 IspF, BL21(DE3) C-His6 IspF and MalE-IspG/IspH
      preparations. Reference organism fields are not assay taxa. Native Idi has a
      Bacteria taxon assertion; the exact UniProt example is K-12. Six PathBank component
      multiplicities remain source-specific; inferred IspE homodimer annotation does
      not establish a universal native assembly.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: 'Nine exact directed Rhea source equations formally balance against ChEBI
      255. The graph contains 39 material-role edges and seven complete equations,
      including both whole-flavodoxin IspG states. Two IspH equations remain chemical-side
      projections: the four ferredoxin roles in the issued source families are omitted
      because inspected E. coli assays use FldA/Fpr/NADPH or deazaflavin. Eight shared-intermediate
      handoffs and nine explicit memberships are supported; no complete nine-reaction
      stoichiometric graph is claimed.'
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 92 baseline edges have dispositions. Eight unsupported temporal edges
      are removed while eight handoffs remain. Two carrier roles, nine memberships
      and two conditional regulation edges yield 97 edges. Six component coefficients
      and seven modeled-complex catalytic edges retain their source scope; three cytosol
      wrappers and all eight original mappings remain. The native file has no nextStep
      relation. The present candidate adds two preparation-specific catalytic edges;
      it does not fill the four omitted donor roles.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Primary full texts, inspected figures/scans, abstracts, original database
      assertions and inferred annotations retain their distinct scopes.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - PathBank:SMP0000991
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The physiological IspH carrier and corresponding source-compatible complete
    graph equation remain unresolved. Direct flavodoxin-supported assays cannot be
    rewritten as physiological ferredoxin evidence. Six primary papers remain indexed-abstract
    only; full construct sequences and universal oligomeric states are not inferred.
    IspF commercial FDP stereochemistry, intracellular feedback strength and supplemental
    data remain unresolved. Formal source balance, selected direction and preparation-specific
    product ratios do not establish native flux or elementary intermediates.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - PathBank:SMP0000991
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The final maintained page and KGX export preserve all 99 target edges,
    all 45 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  target_ids:
  - PathBank:SMP0000991
  evidence_ids:
  - projection
- assessment_id: followup
  area: evidence
  topic: Preparation and evidence scope
  outcome: supported
  summary: The selected 2006 dissertation construct and results pages support separate
    His6-IspH catalytic contexts. Figure 10 depicts a 316-residue unmutated protein
    core identical to P62623 sequence version 1; this does not independently sequence
    every preparation. The 2003 MalE photoreduced-deazaflavin NMR products remain
    distinct from the aerobic FldA/Fpr/NADPH HPLC assay with unresolved product peaks.
    The fldA genetic abstract reports abolished mevalonate-independent growth and
    decreased HMBPP levels; complementation restores growth, not a directly measured
    IspH donor state. Thirty primary-evidence representations per record were repaired.
    Issued Rhea ferredoxin roles and immediate assay flavodoxin redox states remain
    unresolved.
  evidence_ids:
  - followup
  target_ids:
  - PathBank:SMP0000991
findings:
- finding_id: isph-donor-representation
  issue_key: mep-pathbank-20261211-isph-donor
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: IspH donor identity and complete source-compatible equation remain unresolved
  description: The issued IspH Rhea families use two generic ferredoxin states, whereas
    inspected E. coli assays use flavodoxin/Fpr/NADPH or artificial deazaflavin. The
    four donor roles are omitted explicitly. This is an evidence/representation gap,
    not evidence that E. coli lacks IspH activity.
  target_ids:
  - PathBank:SMP0000991
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  normalization_reason: Chemical product evidence and formal source balance cannot
    identify the physiological donor or justify transferring ferredoxin roles to the
    E. coli assay.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101323Z-mep-pathbank-causal-graph
    finding_id: isph-donor-representation
actions:
- action_id: resolve-isph-donor
  description: Inspect direct E. coli IspH donor-state and stoichiometry evidence,
    then represent a complete supported source-compatible equation or a clearly distinct
    verified local reaction context while preserving issued Rhea identities. Do not
    equate flavodoxin with ferredoxin or infer in-cell donor use from artificial reduction.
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
- Agent self-review, not independent or human approval.
- The physiological IspH carrier and corresponding source-compatible complete graph
  equation remain unresolved. Direct flavodoxin-supported assays cannot be rewritten
  as physiological ferredoxin evidence. Six primary papers remain indexed-abstract
  only; full construct sequences and universal oligomeric states are not inferred.
  IspF commercial FDP stereochemistry, intracellular feedback strength and supplemental
  data remain unresolved. Formal source balance, selected direction and preparation-specific
  product ratios do not establish native flux or elementary intermediates.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Only selected dissertation pages and figures were inspected. The depicted protein
  core is sequence-matched, while complete tag/vector boundaries and every preparation
  sequence are not established. Both source-compatible IspH donor equations remain
  incomplete.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261212T101323Z-mep-pathbank-causal-graph
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- Reference-only NBN citation support was applied with the native follow-up and passed
  the required schema checks and full test suite. It permits the issued thesis reference,
  without introducing NBN identifiers for participant or reaction nodes.
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
