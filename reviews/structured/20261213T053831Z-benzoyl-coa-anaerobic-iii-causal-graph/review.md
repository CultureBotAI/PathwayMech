# Scientific self-review of Microbial anaerobic benzoyl-CoA degradation III

- Review: 20261213T053831Z-benzoyl-coa-anaerobic-iii-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T04:55:30Z
- Finished UTC: 2026-12-13T05:38:31Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

112 evidence-scoped edges retain verified chemistry and native gene identities; lower catalyst assignments remain unresolved.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 188bc7adb94436ce7ed2e7171fe301f7a90114a8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:P321-PWY | data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml | maintained | benzoyl-CoA degradation III (anaerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:P321-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:P321-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:P321-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:P321-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:P321-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:P321-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2552.47s (0:42:32) =========== |
| just lint | passed | True | MetaCyc:P321-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:P321-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:P321-PWY | Neither record declares a source mapping. All existing parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch82/kgx | passed | True | MetaCyc:P321-PWY | All 112 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:P321-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:P321-PWY.

Twelve native gene/product links are verified by reciprocal source relations, issuing primary accessions, taxon scope and matching gene names/locus aliases or reciprocal BioCyc crosslinks. PimF/PimB issuing entries retain sequence version1 despite updated locus names; four extra Pim gene nodes are deferred because supported authority ingestion is unavailable. Original species-level Bad proteins are separated from CGA009 Pim entries and Syntrophus or heterologous homolog preparations.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:P321-PWY.

Ten reactions, including the auxiliary homolog acetylation, retain 46 material roles and eight exact pathway handoffs. Independent atom/charge and carrier-scaffold balances pass. All three PubChem CoA species already have the correct anionic states and match native InChIs. PubChem90657525 specifies E geometry and is not replaced by stereochemically broader ChEBI57359. ETF-bound flavin is not free FAD; consumed NAD is a soluble redox cosubstrate.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:P321-PWY.

The original2018 protocol and all three supplementary tables resolve C-terminal His6/TEV BadM, N-terminal His6/TEV BadL homologs and reported cleavage plus second nickel depletion. Complete final sequences remain unresolved. Nominal10mM EMSA effects retain precipitation, order-of-addition and pre-glycerol concentration limits; they do not identify a physiological ligand or affinity. Homolog endpoint TLC is distinct from native BadL chemistry. Native BadI134kDa/34.7kDa masses support the preparation-specific tetramer.

### Source and graph coverage

completeness: unknown. Targets: MetaCyc:P321-PWY.

All100 baseline edges and64 original reference objects remain traceable. Twelve encoding edges yield112 edges; only preparation qualifiers directly resolved by the newly inspected supplement are replaced. PimCD/F/B remain predictions, and the lower hydroxyacyl-CoA dehydrogenase catalyst is not identified. Operon deletion phenotypes and formal balance do not close these enzyme assignments.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:P321-PWY.

The physiological ETF partner and coupling remain unresolved. PimA purification does not establish PimCD/F/B catalysis; partial operon growth defects do not prove an exclusive route. BadM/BadL processed scars, exact assayed sequences and endogenous ligand identity remain unknown. The inspected historical BadR mutant revision is retained, and genetic epistasis does not establish direct BadL-BadM binding.

### Native and generated agreement

representation: supported. Targets: MetaCyc:P321-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### lower-catalyst-gap: Lower anaerobic route lacks complete organism-specific catalyst support

major / open / confirmed; issue key: p321-20261212-lower-catalysts.

PimCD/F/B are source and sequence predictions rather than independently characterized catalysts, and the lower hydroxyacyl-CoA dehydrogenase remains unassigned. Partial operon deletion phenotypes and putative ETF chemistry do not close the lower route. This is an evidence gap, not evidence that these activities are absent.

## Recommended Actions And Acceptance Checks

### resolve-lower-catalysts

Inspect organism- and preparation-specific primary studies for each unresolved lower activity, preserving current source assertions and limitations until direct evidence closes the assignment.

- Verify enzyme identity, taxon or strain, construct, reaction substrates/products and direct biochemical or genetic evidence.
- Preserve prediction versus measurement and cross-species distinctions; save supported changes through native history with a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:P321-PWY; MetaCyc:1.3.99.15-RXN; MetaCyc:R265-RXN; MetaCyc:R266-RXN; MetaCyc:R267-RXN; MetaCyc:R268-RXN; MetaCyc:1.3.1.62-RXN; MetaCyc:RXN-8031; MetaCyc:1.1.1.259-RXN; MetaCyc:RXN-8032; MetaCyc:ENZRXN-1102; PMID:9177244; MetaCyc:ENZRXN-1821; MetaCyc:ENZRXN-22280; PMID:23667239; MetaCyc:ENZRXN-1144; MetaCyc:ENZRXN-1104; PMID:10781543; MetaCyc:ENZRXN-1103; PMID:9573182; MetaCyc:ENZRXN-26771; PMID:15758219; MetaCyc:ENZRXN-26772; MetaCyc:ENZRXN-26773; MetaCyc:CPLX-1341; MetaCyc:CPLX-8778; MetaCyc:CPLX-883; MetaCyc:CPLX-884; MetaCyc:CPLX-885; MetaCyc:CPLX-926; MetaCyc:CPLX-9349; PMID:25888170; PMID:17041049; PMID:10094687; PMID:30327443; UniProtKB:O87876; UniProtKB:O87875; UniProtKB:O87874; UniProtKB:O87877; UniProtKB:O07460; UniProtKB:O07461; UniProtKB:O07462; UniProtKB:O07463; UniProtKB:O07456; UniProtKB:O07457; UniProtKB:O07453; UniProtKB:Q2LQN9; UniProtKB:Q6N3I0; UniProtKB:Q6N3I1; UniProtKB:Q6N3H7; UniProtKB:Q6N3H9; UniProtKB:Q01980; UniProtKB:O07458; UniProtKB:O07465; UniProtKB:G3XCQ2; PMID:9108255; PMID:12081970; PMID:10903310; PubChem:6971; PubChem:48847; PubChem:19266; RHEA:28551; UniProtKB:Q2W1S9; UniProtKB:Q39TU9; MetaCyc:3-HYDROXYPIMELYL-COA; MetaCyc:3-OXOPIMELOYL-COA; MetaCyc:6-CARBOXYHEX-2-ENOYL-COA; MetaCyc:ACETYL-COA; MetaCyc:ADP; MetaCyc:ATP; MetaCyc:BCRATHAUERA-MONOMER; MetaCyc:BCRBTHAUERA-MONOMER; MetaCyc:BCRCTHAUER-MONOMER; MetaCyc:BCRDTHAUERA-MONOMER; MetaCyc:BENZOYLCOA; MetaCyc:CO-A; MetaCyc:CPD-533; MetaCyc:CPD-537; MetaCyc:CPD-554; MetaCyc:CPD-558; MetaCyc:CYCLOHEXA-15-DIENE-1-CARBONYL-COA; MetaCyc:G-17820; MetaCyc:G-242; MetaCyc:G-243; MetaCyc:G-244; MetaCyc:G-245; MetaCyc:G-545; MetaCyc:G-546; MetaCyc:G-547; MetaCyc:G-548; MetaCyc:G-549; MetaCyc:G-550; MetaCyc:G-58823; MetaCyc:G-58824; MetaCyc:G-58825; MetaCyc:G-58826; MetaCyc:G-815; MetaCyc:GLUTARYL-COA; MetaCyc:MONOMER-18319; MetaCyc:MONOMER-20676; MetaCyc:MONOMER-20677; MetaCyc:MONOMER-20678; MetaCyc:MONOMER-20679; MetaCyc:MONOMER-888; MetaCyc:MONOMER-889; MetaCyc:MONOMER-890; MetaCyc:MONOMER-891; MetaCyc:MONOMER-892; MetaCyc:MONOMER-893; MetaCyc:MONOMER-943; MetaCyc:NAD; MetaCyc:NADH; MetaCyc:PROTON; MetaCyc:Pi; MetaCyc:WATER; PubChem:90657525; PubChem:90657894; PubChem:90658738; DOI:10.1128/mbio.01895-18; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Ten reactions, including the auxiliary homolog acetylation, retain 46 material roles and eight exact pathway handoffs. Independent atom/charge and carrier-scaffold balances pass. All three PubChem CoA species already have the correct anionic states and match native InChIs. PubChem90657525 specifies E geometry and is not replaced by stereochemically broader ChEBI57359. ETF-bound flavin is not free FAD; consumed NAD is a soluble redox cosubstrate. |
| identity | MetaCyc:P321-PWY; MetaCyc:1.3.99.15-RXN; MetaCyc:R265-RXN; MetaCyc:R266-RXN; MetaCyc:R267-RXN; MetaCyc:R268-RXN; MetaCyc:1.3.1.62-RXN; MetaCyc:RXN-8031; MetaCyc:1.1.1.259-RXN; MetaCyc:RXN-8032; MetaCyc:ENZRXN-1102; PMID:9177244; MetaCyc:ENZRXN-1821; MetaCyc:ENZRXN-22280; PMID:23667239; MetaCyc:ENZRXN-1144; MetaCyc:ENZRXN-1104; PMID:10781543; MetaCyc:ENZRXN-1103; PMID:9573182; MetaCyc:ENZRXN-26771; PMID:15758219; MetaCyc:ENZRXN-26772; MetaCyc:ENZRXN-26773; MetaCyc:CPLX-1341; MetaCyc:CPLX-8778; MetaCyc:CPLX-883; MetaCyc:CPLX-884; MetaCyc:CPLX-885; MetaCyc:CPLX-926; MetaCyc:CPLX-9349; PMID:25888170; PMID:17041049; PMID:10094687; PMID:30327443; UniProtKB:O87876; UniProtKB:O87875; UniProtKB:O87874; UniProtKB:O87877; UniProtKB:O07460; UniProtKB:O07461; UniProtKB:O07462; UniProtKB:O07463; UniProtKB:O07456; UniProtKB:O07457; UniProtKB:O07453; UniProtKB:Q2LQN9; UniProtKB:Q6N3I0; UniProtKB:Q6N3I1; UniProtKB:Q6N3H7; UniProtKB:Q6N3H9; UniProtKB:Q01980; UniProtKB:O07458; UniProtKB:O07465; UniProtKB:G3XCQ2; PMID:9108255; PMID:12081970; PMID:10903310; PubChem:6971; PubChem:48847; PubChem:19266; RHEA:28551; UniProtKB:Q2W1S9; UniProtKB:Q39TU9; MetaCyc:3-HYDROXYPIMELYL-COA; MetaCyc:3-OXOPIMELOYL-COA; MetaCyc:6-CARBOXYHEX-2-ENOYL-COA; MetaCyc:ACETYL-COA; MetaCyc:ADP; MetaCyc:ATP; MetaCyc:BCRATHAUERA-MONOMER; MetaCyc:BCRBTHAUERA-MONOMER; MetaCyc:BCRCTHAUER-MONOMER; MetaCyc:BCRDTHAUERA-MONOMER; MetaCyc:BENZOYLCOA; MetaCyc:CO-A; MetaCyc:CPD-533; MetaCyc:CPD-537; MetaCyc:CPD-554; MetaCyc:CPD-558; MetaCyc:CYCLOHEXA-15-DIENE-1-CARBONYL-COA; MetaCyc:G-17820; MetaCyc:G-242; MetaCyc:G-243; MetaCyc:G-244; MetaCyc:G-245; MetaCyc:G-545; MetaCyc:G-546; MetaCyc:G-547; MetaCyc:G-548; MetaCyc:G-549; MetaCyc:G-550; MetaCyc:G-58823; MetaCyc:G-58824; MetaCyc:G-58825; MetaCyc:G-58826; MetaCyc:G-815; MetaCyc:GLUTARYL-COA; MetaCyc:MONOMER-18319; MetaCyc:MONOMER-20676; MetaCyc:MONOMER-20677; MetaCyc:MONOMER-20678; MetaCyc:MONOMER-20679; MetaCyc:MONOMER-888; MetaCyc:MONOMER-889; MetaCyc:MONOMER-890; MetaCyc:MONOMER-891; MetaCyc:MONOMER-892; MetaCyc:MONOMER-893; MetaCyc:MONOMER-943; MetaCyc:NAD; MetaCyc:NADH; MetaCyc:PROTON; MetaCyc:Pi; MetaCyc:WATER; PubChem:90657525; PubChem:90657894; PubChem:90658738; DOI:10.1128/mbio.01895-18; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Twelve native gene/product links are verified by reciprocal source relations, issuing primary accessions, taxon scope and matching gene names/locus aliases or reciprocal BioCyc crosslinks. PimF/PimB issuing entries retain sequence version1 despite updated locus names; four extra Pim gene nodes are deferred because supported authority ingestion is unavailable. Original species-level Bad proteins are separated from CGA009 Pim entries and Syntrophus or heterologous homolog preparations. |
| primary | MetaCyc:P321-PWY; MetaCyc:1.3.99.15-RXN; MetaCyc:R265-RXN; MetaCyc:R266-RXN; MetaCyc:R267-RXN; MetaCyc:R268-RXN; MetaCyc:1.3.1.62-RXN; MetaCyc:RXN-8031; MetaCyc:1.1.1.259-RXN; MetaCyc:RXN-8032; MetaCyc:ENZRXN-1102; PMID:9177244; MetaCyc:ENZRXN-1821; MetaCyc:ENZRXN-22280; PMID:23667239; MetaCyc:ENZRXN-1144; MetaCyc:ENZRXN-1104; PMID:10781543; MetaCyc:ENZRXN-1103; PMID:9573182; MetaCyc:ENZRXN-26771; PMID:15758219; MetaCyc:ENZRXN-26772; MetaCyc:ENZRXN-26773; MetaCyc:CPLX-1341; MetaCyc:CPLX-8778; MetaCyc:CPLX-883; MetaCyc:CPLX-884; MetaCyc:CPLX-885; MetaCyc:CPLX-926; MetaCyc:CPLX-9349; PMID:25888170; PMID:17041049; PMID:10094687; PMID:30327443; UniProtKB:O87876; UniProtKB:O87875; UniProtKB:O87874; UniProtKB:O87877; UniProtKB:O07460; UniProtKB:O07461; UniProtKB:O07462; UniProtKB:O07463; UniProtKB:O07456; UniProtKB:O07457; UniProtKB:O07453; UniProtKB:Q2LQN9; UniProtKB:Q6N3I0; UniProtKB:Q6N3I1; UniProtKB:Q6N3H7; UniProtKB:Q6N3H9; UniProtKB:Q01980; UniProtKB:O07458; UniProtKB:O07465; UniProtKB:G3XCQ2; PMID:9108255; PMID:12081970; PMID:10903310; PubChem:6971; PubChem:48847; PubChem:19266; RHEA:28551; UniProtKB:Q2W1S9; UniProtKB:Q39TU9; MetaCyc:3-HYDROXYPIMELYL-COA; MetaCyc:3-OXOPIMELOYL-COA; MetaCyc:6-CARBOXYHEX-2-ENOYL-COA; MetaCyc:ACETYL-COA; MetaCyc:ADP; MetaCyc:ATP; MetaCyc:BCRATHAUERA-MONOMER; MetaCyc:BCRBTHAUERA-MONOMER; MetaCyc:BCRCTHAUER-MONOMER; MetaCyc:BCRDTHAUERA-MONOMER; MetaCyc:BENZOYLCOA; MetaCyc:CO-A; MetaCyc:CPD-533; MetaCyc:CPD-537; MetaCyc:CPD-554; MetaCyc:CPD-558; MetaCyc:CYCLOHEXA-15-DIENE-1-CARBONYL-COA; MetaCyc:G-17820; MetaCyc:G-242; MetaCyc:G-243; MetaCyc:G-244; MetaCyc:G-245; MetaCyc:G-545; MetaCyc:G-546; MetaCyc:G-547; MetaCyc:G-548; MetaCyc:G-549; MetaCyc:G-550; MetaCyc:G-58823; MetaCyc:G-58824; MetaCyc:G-58825; MetaCyc:G-58826; MetaCyc:G-815; MetaCyc:GLUTARYL-COA; MetaCyc:MONOMER-18319; MetaCyc:MONOMER-20676; MetaCyc:MONOMER-20677; MetaCyc:MONOMER-20678; MetaCyc:MONOMER-20679; MetaCyc:MONOMER-888; MetaCyc:MONOMER-889; MetaCyc:MONOMER-890; MetaCyc:MONOMER-891; MetaCyc:MONOMER-892; MetaCyc:MONOMER-893; MetaCyc:MONOMER-943; MetaCyc:NAD; MetaCyc:NADH; MetaCyc:PROTON; MetaCyc:Pi; MetaCyc:WATER; PubChem:90657525; PubChem:90657894; PubChem:90658738; DOI:10.1128/mbio.01895-18; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The original2018 protocol and all three supplementary tables resolve C-terminal His6/TEV BadM, N-terminal His6/TEV BadL homologs and reported cleavage plus second nickel depletion. Complete final sequences remain unresolved. Nominal10mM EMSA effects retain precipitation, order-of-addition and pre-glycerol concentration limits; they do not identify a physiological ligand or affinity. Homolog endpoint TLC is distinct from native BadL chemistry. Native BadI134kDa/34.7kDa masses support the preparation-specific tetramer. |
| boundaries | MetaCyc:P321-PWY; MetaCyc:1.3.99.15-RXN; MetaCyc:R265-RXN; MetaCyc:R266-RXN; MetaCyc:R267-RXN; MetaCyc:R268-RXN; MetaCyc:1.3.1.62-RXN; MetaCyc:RXN-8031; MetaCyc:1.1.1.259-RXN; MetaCyc:RXN-8032; MetaCyc:ENZRXN-1102; PMID:9177244; MetaCyc:ENZRXN-1821; MetaCyc:ENZRXN-22280; PMID:23667239; MetaCyc:ENZRXN-1144; MetaCyc:ENZRXN-1104; PMID:10781543; MetaCyc:ENZRXN-1103; PMID:9573182; MetaCyc:ENZRXN-26771; PMID:15758219; MetaCyc:ENZRXN-26772; MetaCyc:ENZRXN-26773; MetaCyc:CPLX-1341; MetaCyc:CPLX-8778; MetaCyc:CPLX-883; MetaCyc:CPLX-884; MetaCyc:CPLX-885; MetaCyc:CPLX-926; MetaCyc:CPLX-9349; PMID:25888170; PMID:17041049; PMID:10094687; PMID:30327443; UniProtKB:O87876; UniProtKB:O87875; UniProtKB:O87874; UniProtKB:O87877; UniProtKB:O07460; UniProtKB:O07461; UniProtKB:O07462; UniProtKB:O07463; UniProtKB:O07456; UniProtKB:O07457; UniProtKB:O07453; UniProtKB:Q2LQN9; UniProtKB:Q6N3I0; UniProtKB:Q6N3I1; UniProtKB:Q6N3H7; UniProtKB:Q6N3H9; UniProtKB:Q01980; UniProtKB:O07458; UniProtKB:O07465; UniProtKB:G3XCQ2; PMID:9108255; PMID:12081970; PMID:10903310; PubChem:6971; PubChem:48847; PubChem:19266; RHEA:28551; UniProtKB:Q2W1S9; UniProtKB:Q39TU9; MetaCyc:3-HYDROXYPIMELYL-COA; MetaCyc:3-OXOPIMELOYL-COA; MetaCyc:6-CARBOXYHEX-2-ENOYL-COA; MetaCyc:ACETYL-COA; MetaCyc:ADP; MetaCyc:ATP; MetaCyc:BCRATHAUERA-MONOMER; MetaCyc:BCRBTHAUERA-MONOMER; MetaCyc:BCRCTHAUER-MONOMER; MetaCyc:BCRDTHAUERA-MONOMER; MetaCyc:BENZOYLCOA; MetaCyc:CO-A; MetaCyc:CPD-533; MetaCyc:CPD-537; MetaCyc:CPD-554; MetaCyc:CPD-558; MetaCyc:CYCLOHEXA-15-DIENE-1-CARBONYL-COA; MetaCyc:G-17820; MetaCyc:G-242; MetaCyc:G-243; MetaCyc:G-244; MetaCyc:G-245; MetaCyc:G-545; MetaCyc:G-546; MetaCyc:G-547; MetaCyc:G-548; MetaCyc:G-549; MetaCyc:G-550; MetaCyc:G-58823; MetaCyc:G-58824; MetaCyc:G-58825; MetaCyc:G-58826; MetaCyc:G-815; MetaCyc:GLUTARYL-COA; MetaCyc:MONOMER-18319; MetaCyc:MONOMER-20676; MetaCyc:MONOMER-20677; MetaCyc:MONOMER-20678; MetaCyc:MONOMER-20679; MetaCyc:MONOMER-888; MetaCyc:MONOMER-889; MetaCyc:MONOMER-890; MetaCyc:MONOMER-891; MetaCyc:MONOMER-892; MetaCyc:MONOMER-893; MetaCyc:MONOMER-943; MetaCyc:NAD; MetaCyc:NADH; MetaCyc:PROTON; MetaCyc:Pi; MetaCyc:WATER; PubChem:90657525; PubChem:90657894; PubChem:90658738; DOI:10.1128/mbio.01895-18; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The physiological ETF partner and coupling remain unresolved. PimA purification does not establish PimCD/F/B catalysis; partial operon growth defects do not prove an exclusive route. BadM/BadL processed scars, exact assayed sequences and endogenous ligand identity remain unknown. The inspected historical BadR mutant revision is retained, and genetic epistasis does not establish direct BadL-BadM binding. |
| projection | data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml; pages/records/MetaCyc_P321-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 112 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/benzoyl-coa-anaerobic-iii-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The physiological ETF partner and coupling remain unresolved. PimA purification does not establish PimCD/F/B catalysis; partial operon growth defects do not prove an exclusive route. BadM/BadL processed scars, exact assayed sequences and endogenous ligand identity remain unknown. The inspected historical BadR mutant revision is retained, and genetic epistasis does not establish direct BadL-BadM binding.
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
review_id: 20261213T053831Z-benzoyl-coa-anaerobic-iii-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Microbial anaerobic benzoyl-CoA degradation III
started_at: '2026-12-13T04:55:30Z'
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
summary: 112 evidence-scoped edges retain verified chemistry and native gene identities;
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
  - path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    sha256: fef92011c9778d3aa39178655f64235ad46ff0636906ac1e5e671ef574054c39
    role: target
  - path: research/causal_graphs/2026-12-10/benzoyl-coa-anaerobic-iii-sources.json
    sha256: e0832b4ec47bb4d23df1751dad41b48618574bd030cac00efacf3206a669b7ec
    role: context
  - path: research/causal_graphs/2026-12-10/eighty-second-batch-authority-additions.json
    sha256: 6eaf6e8873cf0e7941c9a57f68d39b749116a17f667d32d56b7ff73f0b9c19dc
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:P321-PWY
  path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
  label: benzoyl-CoA degradation III (anaerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:P321-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2552.47s (0:42:32) ===========
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Neither record declares a source mapping. All existing parsed export rows
    remain unchanged.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch82/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch82/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 112 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:P321-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:P321-PWY; MetaCyc:1.3.99.15-RXN; MetaCyc:R265-RXN; MetaCyc:R266-RXN;
    MetaCyc:R267-RXN; MetaCyc:R268-RXN; MetaCyc:1.3.1.62-RXN; MetaCyc:RXN-8031; MetaCyc:1.1.1.259-RXN;
    MetaCyc:RXN-8032; MetaCyc:ENZRXN-1102; PMID:9177244; MetaCyc:ENZRXN-1821; MetaCyc:ENZRXN-22280;
    PMID:23667239; MetaCyc:ENZRXN-1144; MetaCyc:ENZRXN-1104; PMID:10781543; MetaCyc:ENZRXN-1103;
    PMID:9573182; MetaCyc:ENZRXN-26771; PMID:15758219; MetaCyc:ENZRXN-26772; MetaCyc:ENZRXN-26773;
    MetaCyc:CPLX-1341; MetaCyc:CPLX-8778; MetaCyc:CPLX-883; MetaCyc:CPLX-884; MetaCyc:CPLX-885;
    MetaCyc:CPLX-926; MetaCyc:CPLX-9349; PMID:25888170; PMID:17041049; PMID:10094687;
    PMID:30327443; UniProtKB:O87876; UniProtKB:O87875; UniProtKB:O87874; UniProtKB:O87877;
    UniProtKB:O07460; UniProtKB:O07461; UniProtKB:O07462; UniProtKB:O07463; UniProtKB:O07456;
    UniProtKB:O07457; UniProtKB:O07453; UniProtKB:Q2LQN9; UniProtKB:Q6N3I0; UniProtKB:Q6N3I1;
    UniProtKB:Q6N3H7; UniProtKB:Q6N3H9; UniProtKB:Q01980; UniProtKB:O07458; UniProtKB:O07465;
    UniProtKB:G3XCQ2; PMID:9108255; PMID:12081970; PMID:10903310; PubChem:6971; PubChem:48847;
    PubChem:19266; RHEA:28551; UniProtKB:Q2W1S9; UniProtKB:Q39TU9; MetaCyc:3-HYDROXYPIMELYL-COA;
    MetaCyc:3-OXOPIMELOYL-COA; MetaCyc:6-CARBOXYHEX-2-ENOYL-COA; MetaCyc:ACETYL-COA;
    MetaCyc:ADP; MetaCyc:ATP; MetaCyc:BCRATHAUERA-MONOMER; MetaCyc:BCRBTHAUERA-MONOMER;
    MetaCyc:BCRCTHAUER-MONOMER; MetaCyc:BCRDTHAUERA-MONOMER; MetaCyc:BENZOYLCOA; MetaCyc:CO-A;
    MetaCyc:CPD-533; MetaCyc:CPD-537; MetaCyc:CPD-554; MetaCyc:CPD-558; MetaCyc:CYCLOHEXA-15-DIENE-1-CARBONYL-COA;
    MetaCyc:G-17820; MetaCyc:G-242; MetaCyc:G-243; MetaCyc:G-244; MetaCyc:G-245; MetaCyc:G-545;
    MetaCyc:G-546; MetaCyc:G-547; MetaCyc:G-548; MetaCyc:G-549; MetaCyc:G-550; MetaCyc:G-58823;
    MetaCyc:G-58824; MetaCyc:G-58825; MetaCyc:G-58826; MetaCyc:G-815; MetaCyc:GLUTARYL-COA;
    MetaCyc:MONOMER-18319; MetaCyc:MONOMER-20676; MetaCyc:MONOMER-20677; MetaCyc:MONOMER-20678;
    MetaCyc:MONOMER-20679; MetaCyc:MONOMER-888; MetaCyc:MONOMER-889; MetaCyc:MONOMER-890;
    MetaCyc:MONOMER-891; MetaCyc:MONOMER-892; MetaCyc:MONOMER-893; MetaCyc:MONOMER-943;
    MetaCyc:NAD; MetaCyc:NADH; MetaCyc:PROTON; MetaCyc:Pi; MetaCyc:WATER; PubChem:90657525;
    PubChem:90657894; PubChem:90658738; DOI:10.1128/mbio.01895-18
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Ten reactions, including the auxiliary homolog acetylation, retain 46 material
    roles and eight exact pathway handoffs. Independent atom/charge and carrier-scaffold
    balances pass. All three PubChem CoA species already have the correct anionic
    states and match native InChIs. PubChem90657525 specifies E geometry and is not
    replaced by stereochemically broader ChEBI57359. ETF-bound flavin is not free
    FAD; consumed NAD is a soluble redox cosubstrate.
  accessed_at: '2026-12-13T05:38:31Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:P321-PWY; MetaCyc:1.3.99.15-RXN; MetaCyc:R265-RXN; MetaCyc:R266-RXN;
    MetaCyc:R267-RXN; MetaCyc:R268-RXN; MetaCyc:1.3.1.62-RXN; MetaCyc:RXN-8031; MetaCyc:1.1.1.259-RXN;
    MetaCyc:RXN-8032; MetaCyc:ENZRXN-1102; PMID:9177244; MetaCyc:ENZRXN-1821; MetaCyc:ENZRXN-22280;
    PMID:23667239; MetaCyc:ENZRXN-1144; MetaCyc:ENZRXN-1104; PMID:10781543; MetaCyc:ENZRXN-1103;
    PMID:9573182; MetaCyc:ENZRXN-26771; PMID:15758219; MetaCyc:ENZRXN-26772; MetaCyc:ENZRXN-26773;
    MetaCyc:CPLX-1341; MetaCyc:CPLX-8778; MetaCyc:CPLX-883; MetaCyc:CPLX-884; MetaCyc:CPLX-885;
    MetaCyc:CPLX-926; MetaCyc:CPLX-9349; PMID:25888170; PMID:17041049; PMID:10094687;
    PMID:30327443; UniProtKB:O87876; UniProtKB:O87875; UniProtKB:O87874; UniProtKB:O87877;
    UniProtKB:O07460; UniProtKB:O07461; UniProtKB:O07462; UniProtKB:O07463; UniProtKB:O07456;
    UniProtKB:O07457; UniProtKB:O07453; UniProtKB:Q2LQN9; UniProtKB:Q6N3I0; UniProtKB:Q6N3I1;
    UniProtKB:Q6N3H7; UniProtKB:Q6N3H9; UniProtKB:Q01980; UniProtKB:O07458; UniProtKB:O07465;
    UniProtKB:G3XCQ2; PMID:9108255; PMID:12081970; PMID:10903310; PubChem:6971; PubChem:48847;
    PubChem:19266; RHEA:28551; UniProtKB:Q2W1S9; UniProtKB:Q39TU9; MetaCyc:3-HYDROXYPIMELYL-COA;
    MetaCyc:3-OXOPIMELOYL-COA; MetaCyc:6-CARBOXYHEX-2-ENOYL-COA; MetaCyc:ACETYL-COA;
    MetaCyc:ADP; MetaCyc:ATP; MetaCyc:BCRATHAUERA-MONOMER; MetaCyc:BCRBTHAUERA-MONOMER;
    MetaCyc:BCRCTHAUER-MONOMER; MetaCyc:BCRDTHAUERA-MONOMER; MetaCyc:BENZOYLCOA; MetaCyc:CO-A;
    MetaCyc:CPD-533; MetaCyc:CPD-537; MetaCyc:CPD-554; MetaCyc:CPD-558; MetaCyc:CYCLOHEXA-15-DIENE-1-CARBONYL-COA;
    MetaCyc:G-17820; MetaCyc:G-242; MetaCyc:G-243; MetaCyc:G-244; MetaCyc:G-245; MetaCyc:G-545;
    MetaCyc:G-546; MetaCyc:G-547; MetaCyc:G-548; MetaCyc:G-549; MetaCyc:G-550; MetaCyc:G-58823;
    MetaCyc:G-58824; MetaCyc:G-58825; MetaCyc:G-58826; MetaCyc:G-815; MetaCyc:GLUTARYL-COA;
    MetaCyc:MONOMER-18319; MetaCyc:MONOMER-20676; MetaCyc:MONOMER-20677; MetaCyc:MONOMER-20678;
    MetaCyc:MONOMER-20679; MetaCyc:MONOMER-888; MetaCyc:MONOMER-889; MetaCyc:MONOMER-890;
    MetaCyc:MONOMER-891; MetaCyc:MONOMER-892; MetaCyc:MONOMER-893; MetaCyc:MONOMER-943;
    MetaCyc:NAD; MetaCyc:NADH; MetaCyc:PROTON; MetaCyc:Pi; MetaCyc:WATER; PubChem:90657525;
    PubChem:90657894; PubChem:90658738; DOI:10.1128/mbio.01895-18
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Twelve native gene/product links are verified by reciprocal source relations,
    issuing primary accessions, taxon scope and matching gene names/locus aliases
    or reciprocal BioCyc crosslinks. PimF/PimB issuing entries retain sequence version1
    despite updated locus names; four extra Pim gene nodes are deferred because supported
    authority ingestion is unavailable. Original species-level Bad proteins are separated
    from CGA009 Pim entries and Syntrophus or heterologous homolog preparations.
  accessed_at: '2026-12-13T05:38:31Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:P321-PWY; MetaCyc:1.3.99.15-RXN; MetaCyc:R265-RXN; MetaCyc:R266-RXN;
    MetaCyc:R267-RXN; MetaCyc:R268-RXN; MetaCyc:1.3.1.62-RXN; MetaCyc:RXN-8031; MetaCyc:1.1.1.259-RXN;
    MetaCyc:RXN-8032; MetaCyc:ENZRXN-1102; PMID:9177244; MetaCyc:ENZRXN-1821; MetaCyc:ENZRXN-22280;
    PMID:23667239; MetaCyc:ENZRXN-1144; MetaCyc:ENZRXN-1104; PMID:10781543; MetaCyc:ENZRXN-1103;
    PMID:9573182; MetaCyc:ENZRXN-26771; PMID:15758219; MetaCyc:ENZRXN-26772; MetaCyc:ENZRXN-26773;
    MetaCyc:CPLX-1341; MetaCyc:CPLX-8778; MetaCyc:CPLX-883; MetaCyc:CPLX-884; MetaCyc:CPLX-885;
    MetaCyc:CPLX-926; MetaCyc:CPLX-9349; PMID:25888170; PMID:17041049; PMID:10094687;
    PMID:30327443; UniProtKB:O87876; UniProtKB:O87875; UniProtKB:O87874; UniProtKB:O87877;
    UniProtKB:O07460; UniProtKB:O07461; UniProtKB:O07462; UniProtKB:O07463; UniProtKB:O07456;
    UniProtKB:O07457; UniProtKB:O07453; UniProtKB:Q2LQN9; UniProtKB:Q6N3I0; UniProtKB:Q6N3I1;
    UniProtKB:Q6N3H7; UniProtKB:Q6N3H9; UniProtKB:Q01980; UniProtKB:O07458; UniProtKB:O07465;
    UniProtKB:G3XCQ2; PMID:9108255; PMID:12081970; PMID:10903310; PubChem:6971; PubChem:48847;
    PubChem:19266; RHEA:28551; UniProtKB:Q2W1S9; UniProtKB:Q39TU9; MetaCyc:3-HYDROXYPIMELYL-COA;
    MetaCyc:3-OXOPIMELOYL-COA; MetaCyc:6-CARBOXYHEX-2-ENOYL-COA; MetaCyc:ACETYL-COA;
    MetaCyc:ADP; MetaCyc:ATP; MetaCyc:BCRATHAUERA-MONOMER; MetaCyc:BCRBTHAUERA-MONOMER;
    MetaCyc:BCRCTHAUER-MONOMER; MetaCyc:BCRDTHAUERA-MONOMER; MetaCyc:BENZOYLCOA; MetaCyc:CO-A;
    MetaCyc:CPD-533; MetaCyc:CPD-537; MetaCyc:CPD-554; MetaCyc:CPD-558; MetaCyc:CYCLOHEXA-15-DIENE-1-CARBONYL-COA;
    MetaCyc:G-17820; MetaCyc:G-242; MetaCyc:G-243; MetaCyc:G-244; MetaCyc:G-245; MetaCyc:G-545;
    MetaCyc:G-546; MetaCyc:G-547; MetaCyc:G-548; MetaCyc:G-549; MetaCyc:G-550; MetaCyc:G-58823;
    MetaCyc:G-58824; MetaCyc:G-58825; MetaCyc:G-58826; MetaCyc:G-815; MetaCyc:GLUTARYL-COA;
    MetaCyc:MONOMER-18319; MetaCyc:MONOMER-20676; MetaCyc:MONOMER-20677; MetaCyc:MONOMER-20678;
    MetaCyc:MONOMER-20679; MetaCyc:MONOMER-888; MetaCyc:MONOMER-889; MetaCyc:MONOMER-890;
    MetaCyc:MONOMER-891; MetaCyc:MONOMER-892; MetaCyc:MONOMER-893; MetaCyc:MONOMER-943;
    MetaCyc:NAD; MetaCyc:NADH; MetaCyc:PROTON; MetaCyc:Pi; MetaCyc:WATER; PubChem:90657525;
    PubChem:90657894; PubChem:90658738; DOI:10.1128/mbio.01895-18
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The original2018 protocol and all three supplementary tables resolve C-terminal
    His6/TEV BadM, N-terminal His6/TEV BadL homologs and reported cleavage plus second
    nickel depletion. Complete final sequences remain unresolved. Nominal10mM EMSA
    effects retain precipitation, order-of-addition and pre-glycerol concentration
    limits; they do not identify a physiological ligand or affinity. Homolog endpoint
    TLC is distinct from native BadL chemistry. Native BadI134kDa/34.7kDa masses support
    the preparation-specific tetramer.
  accessed_at: '2026-12-13T05:38:31Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:P321-PWY; MetaCyc:1.3.99.15-RXN; MetaCyc:R265-RXN; MetaCyc:R266-RXN;
    MetaCyc:R267-RXN; MetaCyc:R268-RXN; MetaCyc:1.3.1.62-RXN; MetaCyc:RXN-8031; MetaCyc:1.1.1.259-RXN;
    MetaCyc:RXN-8032; MetaCyc:ENZRXN-1102; PMID:9177244; MetaCyc:ENZRXN-1821; MetaCyc:ENZRXN-22280;
    PMID:23667239; MetaCyc:ENZRXN-1144; MetaCyc:ENZRXN-1104; PMID:10781543; MetaCyc:ENZRXN-1103;
    PMID:9573182; MetaCyc:ENZRXN-26771; PMID:15758219; MetaCyc:ENZRXN-26772; MetaCyc:ENZRXN-26773;
    MetaCyc:CPLX-1341; MetaCyc:CPLX-8778; MetaCyc:CPLX-883; MetaCyc:CPLX-884; MetaCyc:CPLX-885;
    MetaCyc:CPLX-926; MetaCyc:CPLX-9349; PMID:25888170; PMID:17041049; PMID:10094687;
    PMID:30327443; UniProtKB:O87876; UniProtKB:O87875; UniProtKB:O87874; UniProtKB:O87877;
    UniProtKB:O07460; UniProtKB:O07461; UniProtKB:O07462; UniProtKB:O07463; UniProtKB:O07456;
    UniProtKB:O07457; UniProtKB:O07453; UniProtKB:Q2LQN9; UniProtKB:Q6N3I0; UniProtKB:Q6N3I1;
    UniProtKB:Q6N3H7; UniProtKB:Q6N3H9; UniProtKB:Q01980; UniProtKB:O07458; UniProtKB:O07465;
    UniProtKB:G3XCQ2; PMID:9108255; PMID:12081970; PMID:10903310; PubChem:6971; PubChem:48847;
    PubChem:19266; RHEA:28551; UniProtKB:Q2W1S9; UniProtKB:Q39TU9; MetaCyc:3-HYDROXYPIMELYL-COA;
    MetaCyc:3-OXOPIMELOYL-COA; MetaCyc:6-CARBOXYHEX-2-ENOYL-COA; MetaCyc:ACETYL-COA;
    MetaCyc:ADP; MetaCyc:ATP; MetaCyc:BCRATHAUERA-MONOMER; MetaCyc:BCRBTHAUERA-MONOMER;
    MetaCyc:BCRCTHAUER-MONOMER; MetaCyc:BCRDTHAUERA-MONOMER; MetaCyc:BENZOYLCOA; MetaCyc:CO-A;
    MetaCyc:CPD-533; MetaCyc:CPD-537; MetaCyc:CPD-554; MetaCyc:CPD-558; MetaCyc:CYCLOHEXA-15-DIENE-1-CARBONYL-COA;
    MetaCyc:G-17820; MetaCyc:G-242; MetaCyc:G-243; MetaCyc:G-244; MetaCyc:G-245; MetaCyc:G-545;
    MetaCyc:G-546; MetaCyc:G-547; MetaCyc:G-548; MetaCyc:G-549; MetaCyc:G-550; MetaCyc:G-58823;
    MetaCyc:G-58824; MetaCyc:G-58825; MetaCyc:G-58826; MetaCyc:G-815; MetaCyc:GLUTARYL-COA;
    MetaCyc:MONOMER-18319; MetaCyc:MONOMER-20676; MetaCyc:MONOMER-20677; MetaCyc:MONOMER-20678;
    MetaCyc:MONOMER-20679; MetaCyc:MONOMER-888; MetaCyc:MONOMER-889; MetaCyc:MONOMER-890;
    MetaCyc:MONOMER-891; MetaCyc:MONOMER-892; MetaCyc:MONOMER-893; MetaCyc:MONOMER-943;
    MetaCyc:NAD; MetaCyc:NADH; MetaCyc:PROTON; MetaCyc:Pi; MetaCyc:WATER; PubChem:90657525;
    PubChem:90657894; PubChem:90658738; DOI:10.1128/mbio.01895-18
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The physiological ETF partner and coupling remain unresolved. PimA purification
    does not establish PimCD/F/B catalysis; partial operon growth defects do not prove
    an exclusive route. BadM/BadL processed scars, exact assayed sequences and endogenous
    ligand identity remain unknown. The inspected historical BadR mutant revision
    is retained, and genetic epistasis does not establish direct BadL-BadM binding.
  accessed_at: '2026-12-13T05:38:31Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml; pages/records/MetaCyc_P321-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T05:38:31Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 112 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/benzoyl-coa-anaerobic-iii-sources.json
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
  summary: Twelve native gene/product links are verified by reciprocal source relations,
    issuing primary accessions, taxon scope and matching gene names/locus aliases
    or reciprocal BioCyc crosslinks. PimF/PimB issuing entries retain sequence version1
    despite updated locus names; four extra Pim gene nodes are deferred because supported
    authority ingestion is unavailable. Original species-level Bad proteins are separated
    from CGA009 Pim entries and Syntrophus or heterologous homolog preparations.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:P321-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Ten reactions, including the auxiliary homolog acetylation, retain 46 material
    roles and eight exact pathway handoffs. Independent atom/charge and carrier-scaffold
    balances pass. All three PubChem CoA species already have the correct anionic
    states and match native InChIs. PubChem90657525 specifies E geometry and is not
    replaced by stereochemically broader ChEBI57359. ETF-bound flavin is not free
    FAD; consumed NAD is a soluble redox cosubstrate.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:P321-PWY
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: The original2018 protocol and all three supplementary tables resolve C-terminal
    His6/TEV BadM, N-terminal His6/TEV BadL homologs and reported cleavage plus second
    nickel depletion. Complete final sequences remain unresolved. Nominal10mM EMSA
    effects retain precipitation, order-of-addition and pre-glycerol concentration
    limits; they do not identify a physiological ligand or affinity. Homolog endpoint
    TLC is distinct from native BadL chemistry. Native BadI134kDa/34.7kDa masses support
    the preparation-specific tetramer.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:P321-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: All100 baseline edges and64 original reference objects remain traceable.
    Twelve encoding edges yield112 edges; only preparation qualifiers directly resolved
    by the newly inspected supplement are replaced. PimCD/F/B remain predictions,
    and the lower hydroxyacyl-CoA dehydrogenase catalyst is not identified. Operon
    deletion phenotypes and formal balance do not close these enzyme assignments.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Twelve native gene/product links are verified by reciprocal source relations,
      issuing primary accessions, taxon scope and matching gene names/locus aliases
      or reciprocal BioCyc crosslinks. PimF/PimB issuing entries retain sequence version1
      despite updated locus names; four extra Pim gene nodes are deferred because
      supported authority ingestion is unavailable. Original species-level Bad proteins
      are separated from CGA009 Pim entries and Syntrophus or heterologous homolog
      preparations.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Ten reactions, including the auxiliary homolog acetylation, retain 46 material
      roles and eight exact pathway handoffs. Independent atom/charge and carrier-scaffold
      balances pass. All three PubChem CoA species already have the correct anionic
      states and match native InChIs. PubChem90657525 specifies E geometry and is
      not replaced by stereochemically broader ChEBI57359. ETF-bound flavin is not
      free FAD; consumed NAD is a soluble redox cosubstrate.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All100 baseline edges and64 original reference objects remain traceable.
      Twelve encoding edges yield112 edges; only preparation qualifiers directly resolved
      by the newly inspected supplement are replaced. PimCD/F/B remain predictions,
      and the lower hydroxyacyl-CoA dehydrogenase catalyst is not identified. Operon
      deletion phenotypes and formal balance do not close these enzyme assignments.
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
  - MetaCyc:P321-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The physiological ETF partner and coupling remain unresolved. PimA purification
    does not establish PimCD/F/B catalysis; partial operon growth defects do not prove
    an exclusive route. BadM/BadL processed scars, exact assayed sequences and endogenous
    ligand identity remain unknown. The inspected historical BadR mutant revision
    is retained, and genetic epistasis does not establish direct BadL-BadM binding.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:P321-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:P321-PWY
  evidence_ids:
  - projection
findings:
- finding_id: lower-catalyst-gap
  issue_key: p321-20261212-lower-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Lower anaerobic route lacks complete organism-specific catalyst support
  description: PimCD/F/B are source and sequence predictions rather than independently
    characterized catalysts, and the lower hydroxyacyl-CoA dehydrogenase remains unassigned.
    Partial operon deletion phenotypes and putative ETF chemistry do not close the
    lower route. This is an evidence gap, not evidence that these activities are absent.
  target_ids:
  - MetaCyc:P321-PWY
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
    path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    role: maintained pathway record
actions:
- action_id: resolve-lower-catalysts
  description: Inspect organism- and preparation-specific primary studies for each
    unresolved lower activity, preserving current source assertions and limitations
    until direct evidence closes the assignment.
  finding_ids:
  - lower-catalyst-gap
  target_ids:
  - MetaCyc:P321-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme identity, taxon or strain, construct, reaction substrates/products
    and direct biochemical or genetic evidence.
  - Preserve prediction versus measurement and cross-species distinctions; save supported
    changes through native history with a successor scientific review.
limitations:
- Agent self-review, not independent or human approval.
- The physiological ETF partner and coupling remain unresolved. PimA purification
  does not establish PimCD/F/B catalysis; partial operon growth defects do not prove
  an exclusive route. BadM/BadL processed scars, exact assayed sequences and endogenous
  ligand identity remain unknown. The inspected historical BadR mutant revision is
  retained, and genetic epistasis does not establish direct BadL-BadM binding.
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
