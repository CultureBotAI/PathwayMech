# Scientific successor review of conversion of succinate to propanoate

- Review: 20261214T043718Z-succinate-propanoate-metacyc-evidence-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T03:46:40Z
- Finished UTC: 2026-12-14T04:37:18Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Thirteen evidence items are represented by exact short quotations or precise table data. Six descriptions retain the source-limited interpretations. All 22 triples, ten material coefficients, two assembly counts, three handoffs and three mappings remain.

## Scope And Provenance

Complete maintained microbial pathway and generated projection, with exact-source reuse and the bounded follow-up changes.

Selection: One exact microbial pathway from the285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 5fbc7d2a5d5cd8da11e4b42148b1c54ce7411fd8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-43 | data/pathways/succinate-to-propanoate.yaml | maintained | conversion of succinate to propanoate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY0-43 | Actual check exited0 at 2026-12-14T03:34:38.613892+00:00. Scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY0-43 | Actual check exited0 at 2026-12-14T03:35:21.772709+00:00. Scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-evidence-six/kgx | passed | True | MetaCyc:PWY0-43 | Actual check exited0 at 2026-12-14T03:36:14.740530+00:00. Scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:PWY0-43 | Actual check exited0 at 2026-12-14T03:36:15.209621+00:00. Scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY0-43 | Actual check exited0 at 2026-12-14T03:37:28.261447+00:00. Scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-43 | Actual check exited0 at 2026-12-14T03:38:23.226904+00:00. Scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-43 | Actual check exited0 at 2026-12-14T03:38:37.793925+00:00. Scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-43 | Actual check exited0 at 2026-12-14T03:40:21.505948+00:00. Scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-43 | Actual check exited0 at 2026-12-14T03:45:55.336269+00:00. Scientific support is assessed separately. |
| just test | passed | True | MetaCyc:PWY0-43 | ========== 8294 passed, 3 skipped, 12 warnings in 3065.41s (0:51:05) =========== |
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

### Source representation and unchanged biological scope

evidence: supported. Targets: MetaCyc:PWY0-43.

Thirteen evidence items are represented by exact short quotations or precise table data. Six descriptions retain the source-limited interpretations. All 22 triples, ten material coefficients, two assembly counts, three handoffs and three mappings remain.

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
| followup | DOI:10.1021/jacs.9b00650.s001; PMID:10769117; PMID:10769118; PMID:18950999; PMID:28716098; Source-specific fields in research/causal_graphs/2026-12-10/evidence-six-followup-curation.json for MetaCyc:PWY0-43; exact original/library-object/catalog hashes and candidate reading receipt retained. | supports | Thirteen evidence items are represented by exact short quotations or precise table data. Six descriptions retain the source-limited interpretations. All 22 triples, ten material coefficients, two assembly counts, three handoffs and three mappings remain. Engineered-expression and growth-medium conditions remain explicit. Wild-type physiological flux and resolved ScpB enantiomer specificity remain unestablished. Untagged crystallographic and His-tagged activity preparations remain separate. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Haller coupled assays and the later mixed R/S ScpB assay do not resolve the epimerase or substrate-stereospecificity question. The two 2000/2002 structural papers and Stunkard2019 main article remain abstract-only here; selected original PDB metadata and supplementary Methods were inspected. Native wild-type pathway flux, universal assembly, Sbm activation by YgfD, elementary residue-level catalysis and magnesium necessity are not established by these data. Literature registration with exit2 is durable locally and pending Drive publication, not shared availability.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Engineered-expression and growth-medium conditions remain explicit. Wild-type physiological flux and resolved ScpB enantiomer specificity remain unestablished. Untagged crystallographic and His-tagged activity preparations remain separate.
- Unchanged scientific assessments reuse the exact previously read native/source baseline and immutable prior review. All bounded candidate changes and final rendered differences require explicit reading; no unavailable full Methods or new biological experiment is inferred.
- All285 native files and all frozen technical inputs remained unchanged throughout the full test run.
- Earlier complete source/record/projection readings are reused only through exact baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable primary experiments or imply whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T043718Z-succinate-propanoate-metacyc-evidence-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of conversion of succinate to propanoate
started_at: '2026-12-14T03:46:40Z'
finished_at: '2026-12-14T04:37:18Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same agent curated and reassessed the complete target; no independent
    or human approval.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Thirteen evidence items are represented by exact short quotations or precise
  table data. Six descriptions retain the source-limited interpretations. All 22 triples,
  ten material coefficients, two assembly counts, three handoffs and three mappings
  remain.
source:
  git_revision: 5fbc7d2a5d5cd8da11e4b42148b1c54ce7411fd8
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 002627dbcd699eb32e8fd4b0ac227f503173d48d824ab880a2353af6d95e6d48
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/succinate-to-propanoate.yaml
    sha256: 5944162de5311a06a2b0adb4af6151af317f96a6e07da81cf688172788d56fce
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/evidence-six-followup-curation.json
    sha256: dd47a8efe271096a503aa138ae0ccd321e393c24a19c083e74e7637ed8a7e9e6
    role: context
  - path: reviews/structured/20261212T050629Z-succinate-propanoate-metacyc-causal-graph/review.yaml
    sha256: e6f7d9879262f4386bbda610dd9c7fa5a52456a30921f7bb3bfdf31fcc17ac4d
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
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
  description: Complete maintained microbial pathway and generated projection, with
    exact-source reuse and the bounded follow-up changes.
  selection: One exact microbial pathway from the285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-43
checks:
- check_id: gate-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:34:38.613892+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:35:21.772709+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-evidence-six/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-evidence-six/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:36:14.740530+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:36:15.209621+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:37:28.261447+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:38:23.226904+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:38:37.793925+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:40:21.505948+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:45:55.336269+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-43
- check_id: gate-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 3065.41s (0:51:05) ===========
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
  accessed_at: '2026-12-14T03:36:59Z'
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
- evidence_id: followup
  kind: primary_source
  reference: DOI:10.1021/jacs.9b00650.s001; PMID:10769117; PMID:10769118; PMID:18950999;
    PMID:28716098
  locator: Source-specific fields in research/causal_graphs/2026-12-10/evidence-six-followup-curation.json
    for MetaCyc:PWY0-43; exact original/library-object/catalog hashes and candidate
    reading receipt retained.
  summary: Thirteen evidence items are represented by exact short quotations or precise
    table data. Six descriptions retain the source-limited interpretations. All 22
    triples, ten material coefficients, two assembly counts, three handoffs and three
    mappings remain. Engineered-expression and growth-medium conditions remain explicit.
    Wild-type physiological flux and resolved ScpB enantiomer specificity remain unestablished.
    Untagged crystallographic and His-tagged activity preparations remain separate.
  support: supports
  accessed_at: '2026-12-14T02:05:00Z'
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
  evidence_ids:
  - projection
  target_ids:
  - MetaCyc:PWY0-43
- assessment_id: evidence-followup
  area: evidence
  topic: Source representation and unchanged biological scope
  outcome: supported
  summary: Thirteen evidence items are represented by exact short quotations or precise
    table data. Six descriptions retain the source-limited interpretations. All 22
    triples, ten material coefficients, two assembly counts, three handoffs and three
    mappings remain.
  evidence_ids:
  - followup
  dimensions:
  - name: evidence_tier
    value: Primary prose is quoted briefly; table, figure and deposited-structure
      observations remain traceable assertions. Interpretation and unresolved limits
      stay in descriptions.
    definition: Source representation checked separately from biological support.
    evidence_ids:
    - followup
  - name: taxon_condition
    value: Engineered-expression and growth-medium conditions remain explicit. Wild-type
      physiological flux and resolved ScpB enantiomer specificity remain unestablished.
      Untagged crystallographic and His-tagged activity preparations remain separate.
    definition: Exact experimental preparation and unresolved scope retained.
    evidence_ids:
    - followup
  target_ids:
  - MetaCyc:PWY0-43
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
- Engineered-expression and growth-medium conditions remain explicit. Wild-type physiological
  flux and resolved ScpB enantiomer specificity remain unestablished. Untagged crystallographic
  and His-tagged activity preparations remain separate.
- Unchanged scientific assessments reuse the exact previously read native/source baseline
  and immutable prior review. All bounded candidate changes and final rendered differences
  require explicit reading; no unavailable full Methods or new biological experiment
  is inferred.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261212T050629Z-succinate-propanoate-metacyc-causal-graph
  relationship: Successor observation of the updated complete target. The prior observation
    had no findings; its limitations are preserved. Immutable history is preserved.
notes:
- All285 native files and all frozen technical inputs remained unchanged throughout
  the full test run.
- Earlier complete source/record/projection readings are reused only through exact
  baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable
  primary experiments or imply whole-corpus completion.
```
