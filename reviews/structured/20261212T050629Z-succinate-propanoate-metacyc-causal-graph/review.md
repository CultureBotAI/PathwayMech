# Scientific self-review of the proposed E. coli MetaCyc succinate-to-propanoate cycle

- Review: 20261212T050629Z-succinate-propanoate-metacyc-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T04:06:13Z
- Finished UTC: 2026-12-12T05:06:29Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

22 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 774a12b4424f94193cef56a8c8a25c110f2f08fe.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-43 | data/pathways/succinate-to-propanoate.yaml | maintained | conversion of succinate to propanoate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-43 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-43 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-43 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-43 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-43 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-43 | ========== 8251 passed, 3 skipped, 12 warnings in 3399.14s (0:56:39) =========== |
| just lint | passed | True | MetaCyc:PWY0-43 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-43 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-43 | Five original mapping pairs retained with refreshed native locators and one exact ScpC mapping added. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch55/kgx | passed | True | MetaCyc:PWY0-43 | All 22 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-43 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY0-43.

Reviewed K-12 Sbm P27253, ScpB P52045 and ScpC P52043 identities are separated from experimental donor and expression strains. The Haller donor is reported as strain 1655 without inventing an exact current sequence. His-tagged activity preparations, cleaved ScpC with a Gly-Ser-His remnant, and untagged crystallographic ScpB S2A remain distinct. Sbm dimers and ScpB hexamers are source-defined conditional assemblies; 1EF8 trimer and software hexamer, 1EF9 monomer, and 6N92 S2A hexamer do not establish a universal native population.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY0-43.

Three directed net equations and ten formal material roles independently balance against Rhea142 and ChEBI255. Three explicit material handoffs close the proposed cycle. Succinate is consumed and propanoate produced through CoA transfer while succinyl-CoA is recycled. Balanced normalized equations are distinguished from measured cellular flux or exclusive substrate stereospecificity.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY0-43.

Complete Haller2000 text and selected assay pages support activities under explicit temperature, pH, tag and coupling conditions. Froese2009 supports nucleotide-dependent Sbm/YgfD interaction without proving physiological activation or precise complex stoichiometry. Complete Gonzalez-Garcia2017 text supports engineered-strain propionate production with an added Propionibacterium epimerase under glucose-minimal conditions; rich-medium results and HPLC ghost peaks remain separate. Selected original Stunkard2019 supplementary Methods and figure captions/pixels distinguish DH5alpha-derived His6 ScpB assays with a mixed R/S substrate from untagged S2A crystals. Decarboxylation and hydrolysis are both reported; no enantiomer-resolved catalytic preference is invented.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY0-43.

All 22 original edges, exact reaction identifiers, participants and taxa remain. Three native reaction orientations, cyclic order, two assembly memberships and exact UniProt unification links were replayed from original XML. A verified ScpC protein mapping extends the prior two exact mappings to three. All seven native chemical identities match the independently normalized ionic graph. Historical source assertions and inspected primary experiments retain distinct evidence tiers.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY0-43.

Haller coupled assays and the later mixed R/S ScpB assay do not resolve the epimerase or substrate-stereospecificity question. The two 2000/2002 structural papers and Stunkard2019 main article remain abstract-only here; selected original PDB metadata and supplementary Methods were inspected. Native wild-type pathway flux, universal assembly, Sbm activation by YgfD, elementary residue-level catalysis and magnesium necessity are not established by these data. Literature registration with exit2 is durable locally and pending Drive publication, not shared availability.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-43.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY0-43; MetaCyc:CPLX0-7741; MetaCyc:CPLX0-254; MetaCyc:METHYLMALONYL-COA-MUT-MONOMER; MetaCyc:G7516-MONOMER; MetaCyc:G7517-MONOMER; MetaCyc:METHYLMALONYL-COA-MUT-RXN; MetaCyc:RXN0-310; MetaCyc:RXN0-268; UniProtKB:P27253; UniProtKB:P52045; UniProtKB:P52043; RHEA:22890; RHEA:27667; RHEA:28011; PMID:10769117; PMID:18950999; PMID:10769118; PMID:28716098; DOI:10.1021/jacs.9b00650.s001; RHEA:22888; RHEA:27666; RHEA:28010; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three directed net equations and ten formal material roles independently balance against Rhea142 and ChEBI255. Three explicit material handoffs close the proposed cycle. Succinate is consumed and propanoate produced through CoA transfer while succinyl-CoA is recycled. Balanced normalized equations are distinguished from measured cellular flux or exclusive substrate stereospecificity. |
| identity | MetaCyc:PWY0-43; MetaCyc:CPLX0-7741; MetaCyc:CPLX0-254; MetaCyc:METHYLMALONYL-COA-MUT-MONOMER; MetaCyc:G7516-MONOMER; MetaCyc:G7517-MONOMER; MetaCyc:METHYLMALONYL-COA-MUT-RXN; MetaCyc:RXN0-310; MetaCyc:RXN0-268; UniProtKB:P27253; UniProtKB:P52045; UniProtKB:P52043; RHEA:22890; RHEA:27667; RHEA:28011; PMID:10769117; PMID:18950999; PMID:10769118; PMID:28716098; DOI:10.1021/jacs.9b00650.s001; RHEA:22888; RHEA:27666; RHEA:28010; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Reviewed K-12 Sbm P27253, ScpB P52045 and ScpC P52043 identities are separated from experimental donor and expression strains. The Haller donor is reported as strain 1655 without inventing an exact current sequence. His-tagged activity preparations, cleaved ScpC with a Gly-Ser-His remnant, and untagged crystallographic ScpB S2A remain distinct. Sbm dimers and ScpB hexamers are source-defined conditional assemblies; 1EF8 trimer and software hexamer, 1EF9 monomer, and 6N92 S2A hexamer do not establish a universal native population. |
| primary | MetaCyc:PWY0-43; MetaCyc:CPLX0-7741; MetaCyc:CPLX0-254; MetaCyc:METHYLMALONYL-COA-MUT-MONOMER; MetaCyc:G7516-MONOMER; MetaCyc:G7517-MONOMER; MetaCyc:METHYLMALONYL-COA-MUT-RXN; MetaCyc:RXN0-310; MetaCyc:RXN0-268; UniProtKB:P27253; UniProtKB:P52045; UniProtKB:P52043; RHEA:22890; RHEA:27667; RHEA:28011; PMID:10769117; PMID:18950999; PMID:10769118; PMID:28716098; DOI:10.1021/jacs.9b00650.s001; RHEA:22888; RHEA:27666; RHEA:28010; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete Haller2000 text and selected assay pages support activities under explicit temperature, pH, tag and coupling conditions. Froese2009 supports nucleotide-dependent Sbm/YgfD interaction without proving physiological activation or precise complex stoichiometry. Complete Gonzalez-Garcia2017 text supports engineered-strain propionate production with an added Propionibacterium epimerase under glucose-minimal conditions; rich-medium results and HPLC ghost peaks remain separate. Selected original Stunkard2019 supplementary Methods and figure captions/pixels distinguish DH5alpha-derived His6 ScpB assays with a mixed R/S substrate from untagged S2A crystals. Decarboxylation and hydrolysis are both reported; no enantiomer-resolved catalytic preference is invented. |
| boundaries | MetaCyc:PWY0-43; MetaCyc:CPLX0-7741; MetaCyc:CPLX0-254; MetaCyc:METHYLMALONYL-COA-MUT-MONOMER; MetaCyc:G7516-MONOMER; MetaCyc:G7517-MONOMER; MetaCyc:METHYLMALONYL-COA-MUT-RXN; MetaCyc:RXN0-310; MetaCyc:RXN0-268; UniProtKB:P27253; UniProtKB:P52045; UniProtKB:P52043; RHEA:22890; RHEA:27667; RHEA:28011; PMID:10769117; PMID:18950999; PMID:10769118; PMID:28716098; DOI:10.1021/jacs.9b00650.s001; RHEA:22888; RHEA:27666; RHEA:28010; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Haller coupled assays and the later mixed R/S ScpB assay do not resolve the epimerase or substrate-stereospecificity question. The two 2000/2002 structural papers and Stunkard2019 main article remain abstract-only here; selected original PDB metadata and supplementary Methods were inspected. Native wild-type pathway flux, universal assembly, Sbm activation by YgfD, elementary residue-level catalysis and magnesium necessity are not established by these data. Literature registration with exit2 is durable locally and pending Drive publication, not shared availability. |
| projection | data/pathways/succinate-to-propanoate.yaml; pages/records/MetaCyc_PWY0-43.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 22 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/succinate-propanoate-metacyc-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Haller coupled assays and the later mixed R/S ScpB assay do not resolve the epimerase or substrate-stereospecificity question. The two 2000/2002 structural papers and Stunkard2019 main article remain abstract-only here; selected original PDB metadata and supplementary Methods were inspected. Native wild-type pathway flux, universal assembly, Sbm activation by YgfD, elementary residue-level catalysis and magnesium necessity are not established by these data. Literature registration with exit2 is durable locally and pending Drive publication, not shared availability.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 44 original edges remain, with exact native bindings corrected. Six reaction instances and 20 material roles independently balance; six handoffs and four source assembly memberships were checked. Five prior protein mappings remain and one verified ScpC mapping is added. Purified activity, conditional complexes, engineered-cell flux and unresolved stereospecificity remain distinct. Selected primary text, images, original structures and abstracts have explicit reading scopes.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T050629Z-succinate-propanoate-metacyc-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of the proposed E. coli MetaCyc succinate-to-propanoate
  cycle
started_at: '2026-12-12T04:06:13Z'
finished_at: '2026-12-12T05:06:29Z'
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
summary: 22 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit.
source:
  git_revision: 774a12b4424f94193cef56a8c8a25c110f2f08fe
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 3358c270f3e889392b19c7e111a7846706f29d1bcfd772c4ff237814c763fab7
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: ed7493fba2da9e874a8d6d7565220d225e9474cd10b0a8880d45576ad3d81551
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 31f48390b00504b9ae64f7ffd22381430e8a302c305d05a5f5b0e19e226cccd3
    role: context
  - path: data/pathways/succinate-to-propanoate.yaml
    sha256: e1b5f68aaa752ae705ae8062faee4f03223c65daf496f23f7004eddfc462f213
    role: target
  - path: research/causal_graphs/2026-12-10/fifty-fifth-batch-authority-additions.json
    sha256: f87eeb88868e7c646ae124b140cef6119f976aa94fd710fe038e3a0fc221dee8
    role: context
  - path: research/causal_graphs/2026-12-10/succinate-propanoate-metacyc-sources.json
    sha256: 53402b61de4b5a47fb8add88def1f4fe8c38815500c53c2b43e4f72ba1d19d0c
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY0-43
  path: data/pathways/succinate-to-propanoate.yaml
  label: conversion of succinate to propanoate
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/succinate-to-propanoate.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-43
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3399.14s (0:56:39) ===========
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Five original mapping pairs retained with refreshed native locators and
    one exact ScpC mapping added. All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch55/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch55/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 22 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-43
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY0-43; MetaCyc:CPLX0-7741; MetaCyc:CPLX0-254; MetaCyc:METHYLMALONYL-COA-MUT-MONOMER;
    MetaCyc:G7516-MONOMER; MetaCyc:G7517-MONOMER; MetaCyc:METHYLMALONYL-COA-MUT-RXN;
    MetaCyc:RXN0-310; MetaCyc:RXN0-268; UniProtKB:P27253; UniProtKB:P52045; UniProtKB:P52043;
    RHEA:22890; RHEA:27667; RHEA:28011; PMID:10769117; PMID:18950999; PMID:10769118;
    PMID:28716098; DOI:10.1021/jacs.9b00650.s001; RHEA:22888; RHEA:27666; RHEA:28010
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three directed net equations and ten formal material roles independently
    balance against Rhea142 and ChEBI255. Three explicit material handoffs close the
    proposed cycle. Succinate is consumed and propanoate produced through CoA transfer
    while succinyl-CoA is recycled. Balanced normalized equations are distinguished
    from measured cellular flux or exclusive substrate stereospecificity.
  accessed_at: '2026-12-12T05:06:29Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY0-43; MetaCyc:CPLX0-7741; MetaCyc:CPLX0-254; MetaCyc:METHYLMALONYL-COA-MUT-MONOMER;
    MetaCyc:G7516-MONOMER; MetaCyc:G7517-MONOMER; MetaCyc:METHYLMALONYL-COA-MUT-RXN;
    MetaCyc:RXN0-310; MetaCyc:RXN0-268; UniProtKB:P27253; UniProtKB:P52045; UniProtKB:P52043;
    RHEA:22890; RHEA:27667; RHEA:28011; PMID:10769117; PMID:18950999; PMID:10769118;
    PMID:28716098; DOI:10.1021/jacs.9b00650.s001; RHEA:22888; RHEA:27666; RHEA:28010
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Reviewed K-12 Sbm P27253, ScpB P52045 and ScpC P52043 identities are separated
    from experimental donor and expression strains. The Haller donor is reported as
    strain 1655 without inventing an exact current sequence. His-tagged activity preparations,
    cleaved ScpC with a Gly-Ser-His remnant, and untagged crystallographic ScpB S2A
    remain distinct. Sbm dimers and ScpB hexamers are source-defined conditional assemblies;
    1EF8 trimer and software hexamer, 1EF9 monomer, and 6N92 S2A hexamer do not establish
    a universal native population.
  accessed_at: '2026-12-12T05:06:29Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY0-43; MetaCyc:CPLX0-7741; MetaCyc:CPLX0-254; MetaCyc:METHYLMALONYL-COA-MUT-MONOMER;
    MetaCyc:G7516-MONOMER; MetaCyc:G7517-MONOMER; MetaCyc:METHYLMALONYL-COA-MUT-RXN;
    MetaCyc:RXN0-310; MetaCyc:RXN0-268; UniProtKB:P27253; UniProtKB:P52045; UniProtKB:P52043;
    RHEA:22890; RHEA:27667; RHEA:28011; PMID:10769117; PMID:18950999; PMID:10769118;
    PMID:28716098; DOI:10.1021/jacs.9b00650.s001; RHEA:22888; RHEA:27666; RHEA:28010
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete Haller2000 text and selected assay pages support activities under
    explicit temperature, pH, tag and coupling conditions. Froese2009 supports nucleotide-dependent
    Sbm/YgfD interaction without proving physiological activation or precise complex
    stoichiometry. Complete Gonzalez-Garcia2017 text supports engineered-strain propionate
    production with an added Propionibacterium epimerase under glucose-minimal conditions;
    rich-medium results and HPLC ghost peaks remain separate. Selected original Stunkard2019
    supplementary Methods and figure captions/pixels distinguish DH5alpha-derived
    His6 ScpB assays with a mixed R/S substrate from untagged S2A crystals. Decarboxylation
    and hydrolysis are both reported; no enantiomer-resolved catalytic preference
    is invented.
  accessed_at: '2026-12-12T05:06:29Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY0-43; MetaCyc:CPLX0-7741; MetaCyc:CPLX0-254; MetaCyc:METHYLMALONYL-COA-MUT-MONOMER;
    MetaCyc:G7516-MONOMER; MetaCyc:G7517-MONOMER; MetaCyc:METHYLMALONYL-COA-MUT-RXN;
    MetaCyc:RXN0-310; MetaCyc:RXN0-268; UniProtKB:P27253; UniProtKB:P52045; UniProtKB:P52043;
    RHEA:22890; RHEA:27667; RHEA:28011; PMID:10769117; PMID:18950999; PMID:10769118;
    PMID:28716098; DOI:10.1021/jacs.9b00650.s001; RHEA:22888; RHEA:27666; RHEA:28010
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Haller coupled assays and the later mixed R/S ScpB assay do not resolve
    the epimerase or substrate-stereospecificity question. The two 2000/2002 structural
    papers and Stunkard2019 main article remain abstract-only here; selected original
    PDB metadata and supplementary Methods were inspected. Native wild-type pathway
    flux, universal assembly, Sbm activation by YgfD, elementary residue-level catalysis
    and magnesium necessity are not established by these data. Literature registration
    with exit2 is durable locally and pending Drive publication, not shared availability.
  accessed_at: '2026-12-12T05:06:29Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/succinate-to-propanoate.yaml; pages/records/MetaCyc_PWY0-43.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T05:06:29Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 22 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/succinate-propanoate-metacyc-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T05:06:29Z'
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
  summary: Reviewed K-12 Sbm P27253, ScpB P52045 and ScpC P52043 identities are separated
    from experimental donor and expression strains. The Haller donor is reported as
    strain 1655 without inventing an exact current sequence. His-tagged activity preparations,
    cleaved ScpC with a Gly-Ser-His remnant, and untagged crystallographic ScpB S2A
    remain distinct. Sbm dimers and ScpB hexamers are source-defined conditional assemblies;
    1EF8 trimer and software hexamer, 1EF9 monomer, and 6N92 S2A hexamer do not establish
    a universal native population.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY0-43
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Three directed net equations and ten formal material roles independently
    balance against Rhea142 and ChEBI255. Three explicit material handoffs close the
    proposed cycle. Succinate is consumed and propanoate produced through CoA transfer
    while succinyl-CoA is recycled. Balanced normalized equations are distinguished
    from measured cellular flux or exclusive substrate stereospecificity.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY0-43
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Complete Haller2000 text and selected assay pages support activities under
    explicit temperature, pH, tag and coupling conditions. Froese2009 supports nucleotide-dependent
    Sbm/YgfD interaction without proving physiological activation or precise complex
    stoichiometry. Complete Gonzalez-Garcia2017 text supports engineered-strain propionate
    production with an added Propionibacterium epimerase under glucose-minimal conditions;
    rich-medium results and HPLC ghost peaks remain separate. Selected original Stunkard2019
    supplementary Methods and figure captions/pixels distinguish DH5alpha-derived
    His6 ScpB assays with a mixed R/S substrate from untagged S2A crystals. Decarboxylation
    and hydrolysis are both reported; no enantiomer-resolved catalytic preference
    is invented.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY0-43
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 22 original edges, exact reaction identifiers, participants and taxa
    remain. Three native reaction orientations, cyclic order, two assembly memberships
    and exact UniProt unification links were replayed from original XML. A verified
    ScpC protein mapping extends the prior two exact mappings to three. All seven
    native chemical identities match the independently normalized ionic graph. Historical
    source assertions and inspected primary experiments retain distinct evidence tiers.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Reviewed K-12 Sbm P27253, ScpB P52045 and ScpC P52043 identities are separated
      from experimental donor and expression strains. The Haller donor is reported
      as strain 1655 without inventing an exact current sequence. His-tagged activity
      preparations, cleaved ScpC with a Gly-Ser-His remnant, and untagged crystallographic
      ScpB S2A remain distinct. Sbm dimers and ScpB hexamers are source-defined conditional
      assemblies; 1EF8 trimer and software hexamer, 1EF9 monomer, and 6N92 S2A hexamer
      do not establish a universal native population.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three directed net equations and ten formal material roles independently
      balance against Rhea142 and ChEBI255. Three explicit material handoffs close
      the proposed cycle. Succinate is consumed and propanoate produced through CoA
      transfer while succinyl-CoA is recycled. Balanced normalized equations are distinguished
      from measured cellular flux or exclusive substrate stereospecificity.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 22 original edges, exact reaction identifiers, participants and taxa
      remain. Three native reaction orientations, cyclic order, two assembly memberships
      and exact UniProt unification links were replayed from original XML. A verified
      ScpC protein mapping extends the prior two exact mappings to three. All seven
      native chemical identities match the independently normalized ionic graph. Historical
      source assertions and inspected primary experiments retain distinct evidence
      tiers.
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
  - MetaCyc:PWY0-43
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Haller coupled assays and the later mixed R/S ScpB assay do not resolve
    the epimerase or substrate-stereospecificity question. The two 2000/2002 structural
    papers and Stunkard2019 main article remain abstract-only here; selected original
    PDB metadata and supplementary Methods were inspected. Native wild-type pathway
    flux, universal assembly, Sbm activation by YgfD, elementary residue-level catalysis
    and magnesium necessity are not established by these data. Literature registration
    with exit2 is durable locally and pending Drive publication, not shared availability.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY0-43
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-43
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Haller coupled assays and the later mixed R/S ScpB assay do not resolve the epimerase
  or substrate-stereospecificity question. The two 2000/2002 structural papers and
  Stunkard2019 main article remain abstract-only here; selected original PDB metadata
  and supplementary Methods were inspected. Native wild-type pathway flux, universal
  assembly, Sbm activation by YgfD, elementary residue-level catalysis and magnesium
  necessity are not established by these data. Literature registration with exit2
  is durable locally and pending Drive publication, not shared availability.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 44 original
  edges remain, with exact native bindings corrected. Six reaction instances and 20
  material roles independently balance; six handoffs and four source assembly memberships
  were checked. Five prior protein mappings remain and one verified ScpC mapping is
  added. Purified activity, conditional complexes, engineered-cell flux and unresolved
  stereospecificity remain distinct. Selected primary text, images, original structures
  and abstracts have explicit reading scopes.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
