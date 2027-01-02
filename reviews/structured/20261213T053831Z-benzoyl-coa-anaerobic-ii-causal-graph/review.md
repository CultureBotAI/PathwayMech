# Scientific self-review of Microbial anaerobic benzoyl-CoA degradation II

- Review: 20261213T053831Z-benzoyl-coa-anaerobic-ii-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T04:55:28Z
- Finished UTC: 2026-12-13T05:38:31Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

87 evidence-scoped edges retain verified chemistry and native gene identities; lower catalyst assignments remain unresolved.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 188bc7adb94436ce7ed2e7171fe301f7a90114a8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:CENTBENZCOA-PWY | data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml | maintained | benzoyl-CoA degradation II (anaerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:CENTBENZCOA-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:CENTBENZCOA-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:CENTBENZCOA-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:CENTBENZCOA-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:CENTBENZCOA-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:CENTBENZCOA-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2552.47s (0:42:32) =========== |
| just lint | passed | True | MetaCyc:CENTBENZCOA-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:CENTBENZCOA-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:CENTBENZCOA-PWY | Neither record declares a source mapping. All existing parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch82/kgx | passed | True | MetaCyc:CENTBENZCOA-PWY | All 87 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:CENTBENZCOA-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:CENTBENZCOA-PWY.

Eleven reciprocal native gene/product links resolve issuing UniProt entries without assigning a complete assayed fusion sequence. The historical BadDEFG entries require Rhodopseudomonas palustris species scope, separately from CGA009. Dch and Oah gene objects lack the direct UniProt crosslink required for the added encoding edges; shared AJ224959 sequence accession and similar names alone were not used as exact identity proof.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:CENTBENZCOA-PWY.

Eight reactions, including the auxiliary Oah net reaction, retain 36 material roles and six exact pathway handoffs. All equations balance independently by elements and charge. Native ferredoxin coefficients count two single-cluster redox units; the Rhea two-cluster carrier convention is compared explicitly without replacing the native endpoint. Net Oah catalysis does not assign either formal constituent reaction to an isolated enzyme.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:CENTBENZCOA-PWY.

Original BCR purification and selected later stoichiometry experiments distinguish early estimates from two ATP per two-electron reduction. Three-cluster EPR evidence remains abstract-only. Full Dch and Had/Oah publisher text extractions support preparation-specific dimer/tetramer estimates, reversible Dch hydration and the negative saturated-substrate Had result. Original BamR Methods establish a C-terminal His fusion and recombinant tetramer. Selected original BamQ supplement pages resolve primers, vector and nickel purification but not the complete fusion sequence.

### Source and graph coverage

completeness: unknown. Targets: MetaCyc:CENTBENZCOA-PWY.

All 76 baseline edges and 25 original reference objects remain traceable. Eleven encoding edges yield 87 edges. Original native source fields, both complete baseline projections, all draft changes and exact chemical roles were inspected. Lower dehydrogenase and strain-specific thiolase assignments remain unresolved; the graph is improved but not scientifically complete.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:CENTBENZCOA-PWY.

The BamA2008 full Methods were inaccessible; tag and hexamer claims remain explicit source assertions. The Dch indexed erratum contents were not read. Had historical sequence boundaries and the Oah possible copurifying hydratase remain unresolved. Selected supplementary reading is not complete supplement coverage. No complete pathway flux, native carrier partner or interspecies transfer of catalyst specificity is established.

### Native and generated agreement

representation: supported. Targets: MetaCyc:CENTBENZCOA-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### lower-catalyst-gap: Lower anaerobic route lacks complete organism-specific catalyst support

major / open / confirmed; issue key: centbenzcoa-20261212-lower-catalysts.

The lower 3-hydroxypimeloyl-CoA dehydrogenase and strain-specific thiolase lack inspected causal enzyme assignments. Oah net activity does not close individual formal substeps. This is an evidence gap, not evidence that these activities are absent.

## Recommended Actions And Acceptance Checks

### resolve-lower-catalysts

Inspect organism- and preparation-specific primary studies for each unresolved lower activity, preserving current source assertions and limitations until direct evidence closes the assignment.

- Verify enzyme identity, taxon or strain, construct, reaction substrates/products and direct biochemical or genetic evidence.
- Preserve prediction versus measurement and cross-species distinctions; save supported changes through native history with a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:1.3.99.15-RXN; MetaCyc:CENTBENZCOA-PWY; MetaCyc:4.2.1.100-RXN; MetaCyc:HADTHAUERA-RXN; MetaCyc:RXN-15012; MetaCyc:RXN-15013; MetaCyc:1.1.1.259-RXN; MetaCyc:RXN-8032; MetaCyc:OAHTHAUERA-RXN; MetaCyc:CPLX-8779; MetaCyc:CPLX-8780; MetaCyc:ENZRXN-1821; MetaCyc:CPLX-1341; MetaCyc:ENZRXN-1822; MetaCyc:CPLX-1342; MetaCyc:ENZRXN-1823; MetaCyc:CPLX-1343; MetaCyc:ENZRXN-1841; MetaCyc:CPLX-1361; MetaCyc:ENZRXN-22282; MetaCyc:ENZRXN-22284; MetaCyc:ENZRXN-1102; MetaCyc:CPLX-883; PMID:30895699; PMID:35557486; MetaCyc:3-HYDROXYPIMELYL-COA; MetaCyc:3-OXOPIMELOYL-COA; MetaCyc:6-HYDROXYCYCLOHEX-1-ENE-1-CARBONYL-COA; MetaCyc:6-OXOCYCLOHEX-1-ENE-1-CARBONYL-COA; MetaCyc:ACETYL-COA; MetaCyc:ADP; MetaCyc:ATP; MetaCyc:BCRATHAUERA-MONOMER; MetaCyc:BCRBTHAUERA-MONOMER; MetaCyc:BCRCTHAUER-MONOMER; MetaCyc:BCRDTHAUERA-MONOMER; MetaCyc:BENZOYLCOA; MetaCyc:CO-A; MetaCyc:CPD-15900; MetaCyc:CYCLOHEXA-15-DIENE-1-CARBONYL-COA; MetaCyc:DCHTHAUERA-MONOMER; MetaCyc:G-17821; MetaCyc:G-17823; MetaCyc:G-240; MetaCyc:G-241; MetaCyc:G-242; MetaCyc:G-243; MetaCyc:G-244; MetaCyc:G-245; MetaCyc:G-246; MetaCyc:G-545; MetaCyc:G-546; MetaCyc:G-547; MetaCyc:G-548; MetaCyc:GLUTARYL-COA; MetaCyc:HADTHAUERA-MONOMER; MetaCyc:MONOMER-18320; MetaCyc:MONOMER-18322; MetaCyc:MONOMER-888; MetaCyc:MONOMER-889; MetaCyc:MONOMER-890; MetaCyc:MONOMER-891; MetaCyc:NAD; MetaCyc:NADH; MetaCyc:OAHTHAUERA-MONOMER; MetaCyc:PROTON; MetaCyc:Pi; MetaCyc:WATER; UniProtKB:O87876; UniProtKB:O87875; UniProtKB:O87874; UniProtKB:O87877; UniProtKB:O87871; UniProtKB:O87872; UniProtKB:O87873; UniProtKB:O07460; UniProtKB:O07461; UniProtKB:O07462; UniProtKB:O07463; UniProtKB:Q2LXU6; UniProtKB:Q2LXU2; PMID:8575453; PMID:9108255; PMID:12081970; PMID:9177244; PMID:10903310; PMID:9738901; PMID:10406950; PMID:17122342; PMID:18312395; DOI:10.1111/1462-2920.14601; NCBIProtein:WP_011418919.1; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Eight reactions, including the auxiliary Oah net reaction, retain 36 material roles and six exact pathway handoffs. All equations balance independently by elements and charge. Native ferredoxin coefficients count two single-cluster redox units; the Rhea two-cluster carrier convention is compared explicitly without replacing the native endpoint. Net Oah catalysis does not assign either formal constituent reaction to an isolated enzyme. |
| identity | MetaCyc:1.3.99.15-RXN; MetaCyc:CENTBENZCOA-PWY; MetaCyc:4.2.1.100-RXN; MetaCyc:HADTHAUERA-RXN; MetaCyc:RXN-15012; MetaCyc:RXN-15013; MetaCyc:1.1.1.259-RXN; MetaCyc:RXN-8032; MetaCyc:OAHTHAUERA-RXN; MetaCyc:CPLX-8779; MetaCyc:CPLX-8780; MetaCyc:ENZRXN-1821; MetaCyc:CPLX-1341; MetaCyc:ENZRXN-1822; MetaCyc:CPLX-1342; MetaCyc:ENZRXN-1823; MetaCyc:CPLX-1343; MetaCyc:ENZRXN-1841; MetaCyc:CPLX-1361; MetaCyc:ENZRXN-22282; MetaCyc:ENZRXN-22284; MetaCyc:ENZRXN-1102; MetaCyc:CPLX-883; PMID:30895699; PMID:35557486; MetaCyc:3-HYDROXYPIMELYL-COA; MetaCyc:3-OXOPIMELOYL-COA; MetaCyc:6-HYDROXYCYCLOHEX-1-ENE-1-CARBONYL-COA; MetaCyc:6-OXOCYCLOHEX-1-ENE-1-CARBONYL-COA; MetaCyc:ACETYL-COA; MetaCyc:ADP; MetaCyc:ATP; MetaCyc:BCRATHAUERA-MONOMER; MetaCyc:BCRBTHAUERA-MONOMER; MetaCyc:BCRCTHAUER-MONOMER; MetaCyc:BCRDTHAUERA-MONOMER; MetaCyc:BENZOYLCOA; MetaCyc:CO-A; MetaCyc:CPD-15900; MetaCyc:CYCLOHEXA-15-DIENE-1-CARBONYL-COA; MetaCyc:DCHTHAUERA-MONOMER; MetaCyc:G-17821; MetaCyc:G-17823; MetaCyc:G-240; MetaCyc:G-241; MetaCyc:G-242; MetaCyc:G-243; MetaCyc:G-244; MetaCyc:G-245; MetaCyc:G-246; MetaCyc:G-545; MetaCyc:G-546; MetaCyc:G-547; MetaCyc:G-548; MetaCyc:GLUTARYL-COA; MetaCyc:HADTHAUERA-MONOMER; MetaCyc:MONOMER-18320; MetaCyc:MONOMER-18322; MetaCyc:MONOMER-888; MetaCyc:MONOMER-889; MetaCyc:MONOMER-890; MetaCyc:MONOMER-891; MetaCyc:NAD; MetaCyc:NADH; MetaCyc:OAHTHAUERA-MONOMER; MetaCyc:PROTON; MetaCyc:Pi; MetaCyc:WATER; UniProtKB:O87876; UniProtKB:O87875; UniProtKB:O87874; UniProtKB:O87877; UniProtKB:O87871; UniProtKB:O87872; UniProtKB:O87873; UniProtKB:O07460; UniProtKB:O07461; UniProtKB:O07462; UniProtKB:O07463; UniProtKB:Q2LXU6; UniProtKB:Q2LXU2; PMID:8575453; PMID:9108255; PMID:12081970; PMID:9177244; PMID:10903310; PMID:9738901; PMID:10406950; PMID:17122342; PMID:18312395; DOI:10.1111/1462-2920.14601; NCBIProtein:WP_011418919.1; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Eleven reciprocal native gene/product links resolve issuing UniProt entries without assigning a complete assayed fusion sequence. The historical BadDEFG entries require Rhodopseudomonas palustris species scope, separately from CGA009. Dch and Oah gene objects lack the direct UniProt crosslink required for the added encoding edges; shared AJ224959 sequence accession and similar names alone were not used as exact identity proof. |
| primary | MetaCyc:1.3.99.15-RXN; MetaCyc:CENTBENZCOA-PWY; MetaCyc:4.2.1.100-RXN; MetaCyc:HADTHAUERA-RXN; MetaCyc:RXN-15012; MetaCyc:RXN-15013; MetaCyc:1.1.1.259-RXN; MetaCyc:RXN-8032; MetaCyc:OAHTHAUERA-RXN; MetaCyc:CPLX-8779; MetaCyc:CPLX-8780; MetaCyc:ENZRXN-1821; MetaCyc:CPLX-1341; MetaCyc:ENZRXN-1822; MetaCyc:CPLX-1342; MetaCyc:ENZRXN-1823; MetaCyc:CPLX-1343; MetaCyc:ENZRXN-1841; MetaCyc:CPLX-1361; MetaCyc:ENZRXN-22282; MetaCyc:ENZRXN-22284; MetaCyc:ENZRXN-1102; MetaCyc:CPLX-883; PMID:30895699; PMID:35557486; MetaCyc:3-HYDROXYPIMELYL-COA; MetaCyc:3-OXOPIMELOYL-COA; MetaCyc:6-HYDROXYCYCLOHEX-1-ENE-1-CARBONYL-COA; MetaCyc:6-OXOCYCLOHEX-1-ENE-1-CARBONYL-COA; MetaCyc:ACETYL-COA; MetaCyc:ADP; MetaCyc:ATP; MetaCyc:BCRATHAUERA-MONOMER; MetaCyc:BCRBTHAUERA-MONOMER; MetaCyc:BCRCTHAUER-MONOMER; MetaCyc:BCRDTHAUERA-MONOMER; MetaCyc:BENZOYLCOA; MetaCyc:CO-A; MetaCyc:CPD-15900; MetaCyc:CYCLOHEXA-15-DIENE-1-CARBONYL-COA; MetaCyc:DCHTHAUERA-MONOMER; MetaCyc:G-17821; MetaCyc:G-17823; MetaCyc:G-240; MetaCyc:G-241; MetaCyc:G-242; MetaCyc:G-243; MetaCyc:G-244; MetaCyc:G-245; MetaCyc:G-246; MetaCyc:G-545; MetaCyc:G-546; MetaCyc:G-547; MetaCyc:G-548; MetaCyc:GLUTARYL-COA; MetaCyc:HADTHAUERA-MONOMER; MetaCyc:MONOMER-18320; MetaCyc:MONOMER-18322; MetaCyc:MONOMER-888; MetaCyc:MONOMER-889; MetaCyc:MONOMER-890; MetaCyc:MONOMER-891; MetaCyc:NAD; MetaCyc:NADH; MetaCyc:OAHTHAUERA-MONOMER; MetaCyc:PROTON; MetaCyc:Pi; MetaCyc:WATER; UniProtKB:O87876; UniProtKB:O87875; UniProtKB:O87874; UniProtKB:O87877; UniProtKB:O87871; UniProtKB:O87872; UniProtKB:O87873; UniProtKB:O07460; UniProtKB:O07461; UniProtKB:O07462; UniProtKB:O07463; UniProtKB:Q2LXU6; UniProtKB:Q2LXU2; PMID:8575453; PMID:9108255; PMID:12081970; PMID:9177244; PMID:10903310; PMID:9738901; PMID:10406950; PMID:17122342; PMID:18312395; DOI:10.1111/1462-2920.14601; NCBIProtein:WP_011418919.1; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Original BCR purification and selected later stoichiometry experiments distinguish early estimates from two ATP per two-electron reduction. Three-cluster EPR evidence remains abstract-only. Full Dch and Had/Oah publisher text extractions support preparation-specific dimer/tetramer estimates, reversible Dch hydration and the negative saturated-substrate Had result. Original BamR Methods establish a C-terminal His fusion and recombinant tetramer. Selected original BamQ supplement pages resolve primers, vector and nickel purification but not the complete fusion sequence. |
| boundaries | MetaCyc:1.3.99.15-RXN; MetaCyc:CENTBENZCOA-PWY; MetaCyc:4.2.1.100-RXN; MetaCyc:HADTHAUERA-RXN; MetaCyc:RXN-15012; MetaCyc:RXN-15013; MetaCyc:1.1.1.259-RXN; MetaCyc:RXN-8032; MetaCyc:OAHTHAUERA-RXN; MetaCyc:CPLX-8779; MetaCyc:CPLX-8780; MetaCyc:ENZRXN-1821; MetaCyc:CPLX-1341; MetaCyc:ENZRXN-1822; MetaCyc:CPLX-1342; MetaCyc:ENZRXN-1823; MetaCyc:CPLX-1343; MetaCyc:ENZRXN-1841; MetaCyc:CPLX-1361; MetaCyc:ENZRXN-22282; MetaCyc:ENZRXN-22284; MetaCyc:ENZRXN-1102; MetaCyc:CPLX-883; PMID:30895699; PMID:35557486; MetaCyc:3-HYDROXYPIMELYL-COA; MetaCyc:3-OXOPIMELOYL-COA; MetaCyc:6-HYDROXYCYCLOHEX-1-ENE-1-CARBONYL-COA; MetaCyc:6-OXOCYCLOHEX-1-ENE-1-CARBONYL-COA; MetaCyc:ACETYL-COA; MetaCyc:ADP; MetaCyc:ATP; MetaCyc:BCRATHAUERA-MONOMER; MetaCyc:BCRBTHAUERA-MONOMER; MetaCyc:BCRCTHAUER-MONOMER; MetaCyc:BCRDTHAUERA-MONOMER; MetaCyc:BENZOYLCOA; MetaCyc:CO-A; MetaCyc:CPD-15900; MetaCyc:CYCLOHEXA-15-DIENE-1-CARBONYL-COA; MetaCyc:DCHTHAUERA-MONOMER; MetaCyc:G-17821; MetaCyc:G-17823; MetaCyc:G-240; MetaCyc:G-241; MetaCyc:G-242; MetaCyc:G-243; MetaCyc:G-244; MetaCyc:G-245; MetaCyc:G-246; MetaCyc:G-545; MetaCyc:G-546; MetaCyc:G-547; MetaCyc:G-548; MetaCyc:GLUTARYL-COA; MetaCyc:HADTHAUERA-MONOMER; MetaCyc:MONOMER-18320; MetaCyc:MONOMER-18322; MetaCyc:MONOMER-888; MetaCyc:MONOMER-889; MetaCyc:MONOMER-890; MetaCyc:MONOMER-891; MetaCyc:NAD; MetaCyc:NADH; MetaCyc:OAHTHAUERA-MONOMER; MetaCyc:PROTON; MetaCyc:Pi; MetaCyc:WATER; UniProtKB:O87876; UniProtKB:O87875; UniProtKB:O87874; UniProtKB:O87877; UniProtKB:O87871; UniProtKB:O87872; UniProtKB:O87873; UniProtKB:O07460; UniProtKB:O07461; UniProtKB:O07462; UniProtKB:O07463; UniProtKB:Q2LXU6; UniProtKB:Q2LXU2; PMID:8575453; PMID:9108255; PMID:12081970; PMID:9177244; PMID:10903310; PMID:9738901; PMID:10406950; PMID:17122342; PMID:18312395; DOI:10.1111/1462-2920.14601; NCBIProtein:WP_011418919.1; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The BamA2008 full Methods were inaccessible; tag and hexamer claims remain explicit source assertions. The Dch indexed erratum contents were not read. Had historical sequence boundaries and the Oah possible copurifying hydratase remain unresolved. Selected supplementary reading is not complete supplement coverage. No complete pathway flux, native carrier partner or interspecies transfer of catalyst specificity is established. |
| projection | data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml; pages/records/MetaCyc_CENTBENZCOA-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 87 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/benzoyl-coa-anaerobic-ii-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The BamA2008 full Methods were inaccessible; tag and hexamer claims remain explicit source assertions. The Dch indexed erratum contents were not read. Had historical sequence boundaries and the Oah possible copurifying hydratase remain unresolved. Selected supplementary reading is not complete supplement coverage. No complete pathway flux, native carrier partner or interspecies transfer of catalyst specificity is established.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 199 edges include 82 material roles and 14 handoffs across 18 independently balanced reactions. Twenty-three reciprocal encoding links and 13 original gene authority pages preserve issuing identities. Native BCR/Dch/Had/Oah and recombinant BamR evidence is strengthened; original supplementary protocols resolve bounded BadM/BadL and BamQ details. Lower-route catalysts and physiological ligand/partner assignments remain evidence-limited.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T053831Z-benzoyl-coa-anaerobic-ii-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Microbial anaerobic benzoyl-CoA degradation II
started_at: '2026-12-13T04:55:28Z'
finished_at: '2026-12-13T05:38:31Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: 87 evidence-scoped edges retain verified chemistry and native gene identities;
  lower catalyst assignments remain unresolved.
source:
  git_revision: 188bc7adb94436ce7ed2e7171fe301f7a90114a8
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 2680908ef1c61dd4b335982065e22cd87ebd5d2c8e7b130691fd294c93a401e4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 29961821ea8167402b8272535d33d05c850d42b84d17477074da459a29175532
    role: context
  - path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    sha256: 1e3a9f9fc89b85ab1d80cb68e3efa40e731c72ff590a29d39d57a02a7a1888c0
    role: target
  - path: research/causal_graphs/2026-12-10/benzoyl-coa-anaerobic-ii-sources.json
    sha256: 9cc987926238830a190a73343e45a92158ec7a64e96bc1b833b72d133adb85ba
    role: context
  - path: research/causal_graphs/2026-12-10/eighty-second-batch-authority-additions.json
    sha256: 6eaf6e8873cf0e7941c9a57f68d39b749116a17f667d32d56b7ff73f0b9c19dc
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:CENTBENZCOA-PWY
  path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
  label: benzoyl-CoA degradation II (anaerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:CENTBENZCOA-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2552.47s (0:42:32) ===========
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Neither record declares a source mapping. All existing parsed export rows
    remain unchanged.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch82/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch82/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 87 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:1.3.99.15-RXN; MetaCyc:CENTBENZCOA-PWY; MetaCyc:4.2.1.100-RXN;
    MetaCyc:HADTHAUERA-RXN; MetaCyc:RXN-15012; MetaCyc:RXN-15013; MetaCyc:1.1.1.259-RXN;
    MetaCyc:RXN-8032; MetaCyc:OAHTHAUERA-RXN; MetaCyc:CPLX-8779; MetaCyc:CPLX-8780;
    MetaCyc:ENZRXN-1821; MetaCyc:CPLX-1341; MetaCyc:ENZRXN-1822; MetaCyc:CPLX-1342;
    MetaCyc:ENZRXN-1823; MetaCyc:CPLX-1343; MetaCyc:ENZRXN-1841; MetaCyc:CPLX-1361;
    MetaCyc:ENZRXN-22282; MetaCyc:ENZRXN-22284; MetaCyc:ENZRXN-1102; MetaCyc:CPLX-883;
    PMID:30895699; PMID:35557486; MetaCyc:3-HYDROXYPIMELYL-COA; MetaCyc:3-OXOPIMELOYL-COA;
    MetaCyc:6-HYDROXYCYCLOHEX-1-ENE-1-CARBONYL-COA; MetaCyc:6-OXOCYCLOHEX-1-ENE-1-CARBONYL-COA;
    MetaCyc:ACETYL-COA; MetaCyc:ADP; MetaCyc:ATP; MetaCyc:BCRATHAUERA-MONOMER; MetaCyc:BCRBTHAUERA-MONOMER;
    MetaCyc:BCRCTHAUER-MONOMER; MetaCyc:BCRDTHAUERA-MONOMER; MetaCyc:BENZOYLCOA; MetaCyc:CO-A;
    MetaCyc:CPD-15900; MetaCyc:CYCLOHEXA-15-DIENE-1-CARBONYL-COA; MetaCyc:DCHTHAUERA-MONOMER;
    MetaCyc:G-17821; MetaCyc:G-17823; MetaCyc:G-240; MetaCyc:G-241; MetaCyc:G-242;
    MetaCyc:G-243; MetaCyc:G-244; MetaCyc:G-245; MetaCyc:G-246; MetaCyc:G-545; MetaCyc:G-546;
    MetaCyc:G-547; MetaCyc:G-548; MetaCyc:GLUTARYL-COA; MetaCyc:HADTHAUERA-MONOMER;
    MetaCyc:MONOMER-18320; MetaCyc:MONOMER-18322; MetaCyc:MONOMER-888; MetaCyc:MONOMER-889;
    MetaCyc:MONOMER-890; MetaCyc:MONOMER-891; MetaCyc:NAD; MetaCyc:NADH; MetaCyc:OAHTHAUERA-MONOMER;
    MetaCyc:PROTON; MetaCyc:Pi; MetaCyc:WATER; UniProtKB:O87876; UniProtKB:O87875;
    UniProtKB:O87874; UniProtKB:O87877; UniProtKB:O87871; UniProtKB:O87872; UniProtKB:O87873;
    UniProtKB:O07460; UniProtKB:O07461; UniProtKB:O07462; UniProtKB:O07463; UniProtKB:Q2LXU6;
    UniProtKB:Q2LXU2; PMID:8575453; PMID:9108255; PMID:12081970; PMID:9177244; PMID:10903310;
    PMID:9738901; PMID:10406950; PMID:17122342; PMID:18312395; DOI:10.1111/1462-2920.14601;
    NCBIProtein:WP_011418919.1
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Eight reactions, including the auxiliary Oah net reaction, retain 36 material
    roles and six exact pathway handoffs. All equations balance independently by elements
    and charge. Native ferredoxin coefficients count two single-cluster redox units;
    the Rhea two-cluster carrier convention is compared explicitly without replacing
    the native endpoint. Net Oah catalysis does not assign either formal constituent
    reaction to an isolated enzyme.
  accessed_at: '2026-12-13T05:38:31Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:1.3.99.15-RXN; MetaCyc:CENTBENZCOA-PWY; MetaCyc:4.2.1.100-RXN;
    MetaCyc:HADTHAUERA-RXN; MetaCyc:RXN-15012; MetaCyc:RXN-15013; MetaCyc:1.1.1.259-RXN;
    MetaCyc:RXN-8032; MetaCyc:OAHTHAUERA-RXN; MetaCyc:CPLX-8779; MetaCyc:CPLX-8780;
    MetaCyc:ENZRXN-1821; MetaCyc:CPLX-1341; MetaCyc:ENZRXN-1822; MetaCyc:CPLX-1342;
    MetaCyc:ENZRXN-1823; MetaCyc:CPLX-1343; MetaCyc:ENZRXN-1841; MetaCyc:CPLX-1361;
    MetaCyc:ENZRXN-22282; MetaCyc:ENZRXN-22284; MetaCyc:ENZRXN-1102; MetaCyc:CPLX-883;
    PMID:30895699; PMID:35557486; MetaCyc:3-HYDROXYPIMELYL-COA; MetaCyc:3-OXOPIMELOYL-COA;
    MetaCyc:6-HYDROXYCYCLOHEX-1-ENE-1-CARBONYL-COA; MetaCyc:6-OXOCYCLOHEX-1-ENE-1-CARBONYL-COA;
    MetaCyc:ACETYL-COA; MetaCyc:ADP; MetaCyc:ATP; MetaCyc:BCRATHAUERA-MONOMER; MetaCyc:BCRBTHAUERA-MONOMER;
    MetaCyc:BCRCTHAUER-MONOMER; MetaCyc:BCRDTHAUERA-MONOMER; MetaCyc:BENZOYLCOA; MetaCyc:CO-A;
    MetaCyc:CPD-15900; MetaCyc:CYCLOHEXA-15-DIENE-1-CARBONYL-COA; MetaCyc:DCHTHAUERA-MONOMER;
    MetaCyc:G-17821; MetaCyc:G-17823; MetaCyc:G-240; MetaCyc:G-241; MetaCyc:G-242;
    MetaCyc:G-243; MetaCyc:G-244; MetaCyc:G-245; MetaCyc:G-246; MetaCyc:G-545; MetaCyc:G-546;
    MetaCyc:G-547; MetaCyc:G-548; MetaCyc:GLUTARYL-COA; MetaCyc:HADTHAUERA-MONOMER;
    MetaCyc:MONOMER-18320; MetaCyc:MONOMER-18322; MetaCyc:MONOMER-888; MetaCyc:MONOMER-889;
    MetaCyc:MONOMER-890; MetaCyc:MONOMER-891; MetaCyc:NAD; MetaCyc:NADH; MetaCyc:OAHTHAUERA-MONOMER;
    MetaCyc:PROTON; MetaCyc:Pi; MetaCyc:WATER; UniProtKB:O87876; UniProtKB:O87875;
    UniProtKB:O87874; UniProtKB:O87877; UniProtKB:O87871; UniProtKB:O87872; UniProtKB:O87873;
    UniProtKB:O07460; UniProtKB:O07461; UniProtKB:O07462; UniProtKB:O07463; UniProtKB:Q2LXU6;
    UniProtKB:Q2LXU2; PMID:8575453; PMID:9108255; PMID:12081970; PMID:9177244; PMID:10903310;
    PMID:9738901; PMID:10406950; PMID:17122342; PMID:18312395; DOI:10.1111/1462-2920.14601;
    NCBIProtein:WP_011418919.1
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Eleven reciprocal native gene/product links resolve issuing UniProt entries
    without assigning a complete assayed fusion sequence. The historical BadDEFG entries
    require Rhodopseudomonas palustris species scope, separately from CGA009. Dch
    and Oah gene objects lack the direct UniProt crosslink required for the added
    encoding edges; shared AJ224959 sequence accession and similar names alone were
    not used as exact identity proof.
  accessed_at: '2026-12-13T05:38:31Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:1.3.99.15-RXN; MetaCyc:CENTBENZCOA-PWY; MetaCyc:4.2.1.100-RXN;
    MetaCyc:HADTHAUERA-RXN; MetaCyc:RXN-15012; MetaCyc:RXN-15013; MetaCyc:1.1.1.259-RXN;
    MetaCyc:RXN-8032; MetaCyc:OAHTHAUERA-RXN; MetaCyc:CPLX-8779; MetaCyc:CPLX-8780;
    MetaCyc:ENZRXN-1821; MetaCyc:CPLX-1341; MetaCyc:ENZRXN-1822; MetaCyc:CPLX-1342;
    MetaCyc:ENZRXN-1823; MetaCyc:CPLX-1343; MetaCyc:ENZRXN-1841; MetaCyc:CPLX-1361;
    MetaCyc:ENZRXN-22282; MetaCyc:ENZRXN-22284; MetaCyc:ENZRXN-1102; MetaCyc:CPLX-883;
    PMID:30895699; PMID:35557486; MetaCyc:3-HYDROXYPIMELYL-COA; MetaCyc:3-OXOPIMELOYL-COA;
    MetaCyc:6-HYDROXYCYCLOHEX-1-ENE-1-CARBONYL-COA; MetaCyc:6-OXOCYCLOHEX-1-ENE-1-CARBONYL-COA;
    MetaCyc:ACETYL-COA; MetaCyc:ADP; MetaCyc:ATP; MetaCyc:BCRATHAUERA-MONOMER; MetaCyc:BCRBTHAUERA-MONOMER;
    MetaCyc:BCRCTHAUER-MONOMER; MetaCyc:BCRDTHAUERA-MONOMER; MetaCyc:BENZOYLCOA; MetaCyc:CO-A;
    MetaCyc:CPD-15900; MetaCyc:CYCLOHEXA-15-DIENE-1-CARBONYL-COA; MetaCyc:DCHTHAUERA-MONOMER;
    MetaCyc:G-17821; MetaCyc:G-17823; MetaCyc:G-240; MetaCyc:G-241; MetaCyc:G-242;
    MetaCyc:G-243; MetaCyc:G-244; MetaCyc:G-245; MetaCyc:G-246; MetaCyc:G-545; MetaCyc:G-546;
    MetaCyc:G-547; MetaCyc:G-548; MetaCyc:GLUTARYL-COA; MetaCyc:HADTHAUERA-MONOMER;
    MetaCyc:MONOMER-18320; MetaCyc:MONOMER-18322; MetaCyc:MONOMER-888; MetaCyc:MONOMER-889;
    MetaCyc:MONOMER-890; MetaCyc:MONOMER-891; MetaCyc:NAD; MetaCyc:NADH; MetaCyc:OAHTHAUERA-MONOMER;
    MetaCyc:PROTON; MetaCyc:Pi; MetaCyc:WATER; UniProtKB:O87876; UniProtKB:O87875;
    UniProtKB:O87874; UniProtKB:O87877; UniProtKB:O87871; UniProtKB:O87872; UniProtKB:O87873;
    UniProtKB:O07460; UniProtKB:O07461; UniProtKB:O07462; UniProtKB:O07463; UniProtKB:Q2LXU6;
    UniProtKB:Q2LXU2; PMID:8575453; PMID:9108255; PMID:12081970; PMID:9177244; PMID:10903310;
    PMID:9738901; PMID:10406950; PMID:17122342; PMID:18312395; DOI:10.1111/1462-2920.14601;
    NCBIProtein:WP_011418919.1
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Original BCR purification and selected later stoichiometry experiments
    distinguish early estimates from two ATP per two-electron reduction. Three-cluster
    EPR evidence remains abstract-only. Full Dch and Had/Oah publisher text extractions
    support preparation-specific dimer/tetramer estimates, reversible Dch hydration
    and the negative saturated-substrate Had result. Original BamR Methods establish
    a C-terminal His fusion and recombinant tetramer. Selected original BamQ supplement
    pages resolve primers, vector and nickel purification but not the complete fusion
    sequence.
  accessed_at: '2026-12-13T05:38:31Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:1.3.99.15-RXN; MetaCyc:CENTBENZCOA-PWY; MetaCyc:4.2.1.100-RXN;
    MetaCyc:HADTHAUERA-RXN; MetaCyc:RXN-15012; MetaCyc:RXN-15013; MetaCyc:1.1.1.259-RXN;
    MetaCyc:RXN-8032; MetaCyc:OAHTHAUERA-RXN; MetaCyc:CPLX-8779; MetaCyc:CPLX-8780;
    MetaCyc:ENZRXN-1821; MetaCyc:CPLX-1341; MetaCyc:ENZRXN-1822; MetaCyc:CPLX-1342;
    MetaCyc:ENZRXN-1823; MetaCyc:CPLX-1343; MetaCyc:ENZRXN-1841; MetaCyc:CPLX-1361;
    MetaCyc:ENZRXN-22282; MetaCyc:ENZRXN-22284; MetaCyc:ENZRXN-1102; MetaCyc:CPLX-883;
    PMID:30895699; PMID:35557486; MetaCyc:3-HYDROXYPIMELYL-COA; MetaCyc:3-OXOPIMELOYL-COA;
    MetaCyc:6-HYDROXYCYCLOHEX-1-ENE-1-CARBONYL-COA; MetaCyc:6-OXOCYCLOHEX-1-ENE-1-CARBONYL-COA;
    MetaCyc:ACETYL-COA; MetaCyc:ADP; MetaCyc:ATP; MetaCyc:BCRATHAUERA-MONOMER; MetaCyc:BCRBTHAUERA-MONOMER;
    MetaCyc:BCRCTHAUER-MONOMER; MetaCyc:BCRDTHAUERA-MONOMER; MetaCyc:BENZOYLCOA; MetaCyc:CO-A;
    MetaCyc:CPD-15900; MetaCyc:CYCLOHEXA-15-DIENE-1-CARBONYL-COA; MetaCyc:DCHTHAUERA-MONOMER;
    MetaCyc:G-17821; MetaCyc:G-17823; MetaCyc:G-240; MetaCyc:G-241; MetaCyc:G-242;
    MetaCyc:G-243; MetaCyc:G-244; MetaCyc:G-245; MetaCyc:G-246; MetaCyc:G-545; MetaCyc:G-546;
    MetaCyc:G-547; MetaCyc:G-548; MetaCyc:GLUTARYL-COA; MetaCyc:HADTHAUERA-MONOMER;
    MetaCyc:MONOMER-18320; MetaCyc:MONOMER-18322; MetaCyc:MONOMER-888; MetaCyc:MONOMER-889;
    MetaCyc:MONOMER-890; MetaCyc:MONOMER-891; MetaCyc:NAD; MetaCyc:NADH; MetaCyc:OAHTHAUERA-MONOMER;
    MetaCyc:PROTON; MetaCyc:Pi; MetaCyc:WATER; UniProtKB:O87876; UniProtKB:O87875;
    UniProtKB:O87874; UniProtKB:O87877; UniProtKB:O87871; UniProtKB:O87872; UniProtKB:O87873;
    UniProtKB:O07460; UniProtKB:O07461; UniProtKB:O07462; UniProtKB:O07463; UniProtKB:Q2LXU6;
    UniProtKB:Q2LXU2; PMID:8575453; PMID:9108255; PMID:12081970; PMID:9177244; PMID:10903310;
    PMID:9738901; PMID:10406950; PMID:17122342; PMID:18312395; DOI:10.1111/1462-2920.14601;
    NCBIProtein:WP_011418919.1
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The BamA2008 full Methods were inaccessible; tag and hexamer claims remain
    explicit source assertions. The Dch indexed erratum contents were not read. Had
    historical sequence boundaries and the Oah possible copurifying hydratase remain
    unresolved. Selected supplementary reading is not complete supplement coverage.
    No complete pathway flux, native carrier partner or interspecies transfer of catalyst
    specificity is established.
  accessed_at: '2026-12-13T05:38:31Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml; pages/records/MetaCyc_CENTBENZCOA-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T05:38:31Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 87 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/benzoyl-coa-anaerobic-ii-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T05:38:31Z'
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
  summary: Eleven reciprocal native gene/product links resolve issuing UniProt entries
    without assigning a complete assayed fusion sequence. The historical BadDEFG entries
    require Rhodopseudomonas palustris species scope, separately from CGA009. Dch
    and Oah gene objects lack the direct UniProt crosslink required for the added
    encoding edges; shared AJ224959 sequence accession and similar names alone were
    not used as exact identity proof.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Eight reactions, including the auxiliary Oah net reaction, retain 36 material
    roles and six exact pathway handoffs. All equations balance independently by elements
    and charge. Native ferredoxin coefficients count two single-cluster redox units;
    the Rhea two-cluster carrier convention is compared explicitly without replacing
    the native endpoint. Net Oah catalysis does not assign either formal constituent
    reaction to an isolated enzyme.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Original BCR purification and selected later stoichiometry experiments
    distinguish early estimates from two ATP per two-electron reduction. Three-cluster
    EPR evidence remains abstract-only. Full Dch and Had/Oah publisher text extractions
    support preparation-specific dimer/tetramer estimates, reversible Dch hydration
    and the negative saturated-substrate Had result. Original BamR Methods establish
    a C-terminal His fusion and recombinant tetramer. Selected original BamQ supplement
    pages resolve primers, vector and nickel purification but not the complete fusion
    sequence.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: All 76 baseline edges and 25 original reference objects remain traceable.
    Eleven encoding edges yield 87 edges. Original native source fields, both complete
    baseline projections, all draft changes and exact chemical roles were inspected.
    Lower dehydrogenase and strain-specific thiolase assignments remain unresolved;
    the graph is improved but not scientifically complete.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Eleven reciprocal native gene/product links resolve issuing UniProt entries
      without assigning a complete assayed fusion sequence. The historical BadDEFG
      entries require Rhodopseudomonas palustris species scope, separately from CGA009.
      Dch and Oah gene objects lack the direct UniProt crosslink required for the
      added encoding edges; shared AJ224959 sequence accession and similar names alone
      were not used as exact identity proof.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Eight reactions, including the auxiliary Oah net reaction, retain 36 material
      roles and six exact pathway handoffs. All equations balance independently by
      elements and charge. Native ferredoxin coefficients count two single-cluster
      redox units; the Rhea two-cluster carrier convention is compared explicitly
      without replacing the native endpoint. Net Oah catalysis does not assign either
      formal constituent reaction to an isolated enzyme.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 76 baseline edges and 25 original reference objects remain traceable.
      Eleven encoding edges yield 87 edges. Original native source fields, both complete
      baseline projections, all draft changes and exact chemical roles were inspected.
      Lower dehydrogenase and strain-specific thiolase assignments remain unresolved;
      the graph is improved but not scientifically complete.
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
  - MetaCyc:CENTBENZCOA-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The BamA2008 full Methods were inaccessible; tag and hexamer claims remain
    explicit source assertions. The Dch indexed erratum contents were not read. Had
    historical sequence boundaries and the Oah possible copurifying hydratase remain
    unresolved. Selected supplementary reading is not complete supplement coverage.
    No complete pathway flux, native carrier partner or interspecies transfer of catalyst
    specificity is established.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - projection
findings:
- finding_id: lower-catalyst-gap
  issue_key: centbenzcoa-20261212-lower-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Lower anaerobic route lacks complete organism-specific catalyst support
  description: The lower 3-hydroxypimeloyl-CoA dehydrogenase and strain-specific thiolase
    lack inspected causal enzyme assignments. Oah net activity does not close individual
    formal substeps. This is an evidence gap, not evidence that these activities are
    absent.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  field_paths:
  - reactions
  - mechanistic_edges
  evidence_ids:
  - native
  - primary
  - boundaries
  normalization_reason: Balanced chemistry and source pathway membership do not establish
    organism-specific enzyme causality.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    role: maintained pathway record
actions:
- action_id: resolve-lower-catalysts
  description: Inspect organism- and preparation-specific primary studies for each
    unresolved lower activity, preserving current source assertions and limitations
    until direct evidence closes the assignment.
  finding_ids:
  - lower-catalyst-gap
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme identity, taxon or strain, construct, reaction substrates/products
    and direct biochemical or genetic evidence.
  - Preserve prediction versus measurement and cross-species distinctions; save supported
    changes through native history with a successor scientific review.
limitations:
- Agent self-review, not independent or human approval.
- The BamA2008 full Methods were inaccessible; tag and hexamer claims remain explicit
  source assertions. The Dch indexed erratum contents were not read. Had historical
  sequence boundaries and the Oah possible copurifying hydratase remain unresolved.
  Selected supplementary reading is not complete supplement coverage. No complete
  pathway flux, native carrier partner or interspecies transfer of catalyst specificity
  is established.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 199 edges include
  82 material roles and 14 handoffs across 18 independently balanced reactions. Twenty-three
  reciprocal encoding links and 13 original gene authority pages preserve issuing
  identities. Native BCR/Dch/Had/Oah and recombinant BamR evidence is strengthened;
  original supplementary protocols resolve bounded BadM/BadL and BamQ details. Lower-route
  catalysts and physiological ligand/partner assignments remain evidence-limited.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
