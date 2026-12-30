# Scientific self-review of E. coli diaminopimelate lysine biosynthesis

- Review: 20261212T030825Z-lysine-dap-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T02:15:01Z
- Finished UTC: 2026-12-12T03:08:25Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

110 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 62ebe82d5944b1aafdb6098687657caaba3593be.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:DAPLYSINESYN-PWY | data/pathways/l-lysine-biosynthesis-i.yaml | maintained | L-lysine biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:DAPLYSINESYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:DAPLYSINESYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:DAPLYSINESYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:DAPLYSINESYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:DAPLYSINESYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:DAPLYSINESYN-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2897.29s (0:48:17) =========== |
| just lint | passed | True | MetaCyc:DAPLYSINESYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:DAPLYSINESYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:DAPLYSINESYN-PWY | Sixteen original mapping pairs retained with refreshed native locators. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch53/kgx | passed | True | MetaCyc:DAPLYSINESYN-PWY | All 110 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:DAPLYSINESYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:DAPLYSINESYN-PWY.

Eleven original exact K-12 protein mappings are preserved. Native MetL dimer versus reviewed tetramer and DapD historical dimer versus ortholog-inferred trimer remain conflicts without forced assembly assignments. LysC active dimer is distinguished from the paper inactive T-state tetramer and current PDB2J0X dimer annotation. DapA tetramer, DapB source tetramer, DapE dimer-containing populations, DapF concentration-dependent dimer and predominantly dimeric LysA retain separate evidence grades and constructs.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:DAPLYSINESYN-PWY.

Nine native steps expand to ten independently balanced donor-specific equations with46 material roles. Native DapB RXN-14014 specifies generic NAD(P)H/NAD(P)+ with alternatives; both NADH and NADPH equations are represented, although its sole native Rhea link is NADPH-specific. DapA lacks a native Rhea cross-reference and is grounded through exact chemistry and reviewed protein annotation. Ten exact handoffs and ten memberships preserve these alternatives without claiming both donors are simultaneously required.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:DAPLYSINESYN-PWY.

Complete original DapF2010/2013, LysA1965 and aminotransferase2014 papers and their figures/tables were read. The2016 LysA body, tables and captions were read through derived web extractions; figure pixels were unavailable. Four deposited structures were checked through original RCSB identity, sequence and assembly responses. DapB1995 abstract supports dual-coenzyme kinetics, not tetramer measurement; the2010 abstract supports dehydratase interpretation without naming the exact normalized ionic product. AstC/SerC rescue and reverse assays retain their distinct genetic and preparation contexts.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:DAPLYSINESYN-PWY.

All90 baseline edges have explicit dispositions, producing110 scoped edges. Added ten native memberships, eight assembly memberships and two alternative SDAP aminotransferase activities. Native threonine regulation of ThrA is refined to inhibition with primary abstract and native regulator support. All69 baseline material roles across both records are rechecked against exact donor-specific balance; the pair totals69 roles and169 edges. Original mapping identity is unchanged and source locators are refreshed.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:DAPLYSINESYN-PWY.

Historical Asd, DapD and DapE full Methods and the2015 LysA expression protocol remain inaccessible. LysA1965 used E. coli W/ATCC9637, not K-12; its internal0.17/1.7mM Km conflict is explicit. The2016 E. coli dimer has no measured dissociation constant; Vibrio mutants and Kd are not transferred. DapF Y268A retains concentration-dependent activity and crystallographic dimers; the simulation mechanism is hypothetical. AstC alone supports DAP cell-wall needs without full lysine rescue; SerC rescue is slow. Cofactor counts, ThrA catalytic inference from an ortholog, donor alternatives and native oligomer populations retain their source limits.

### Native and generated agreement

representation: supported. Targets: MetaCyc:DAPLYSINESYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:DAPLYSINESYN-PWY; RHEA:23776; RHEA:23777; RHEA:24284; RHEA:24286; RHEA:34171; RHEA:34172; RHEA:35323; RHEA:35325; RHEA:35331; RHEA:35333; RHEA:17325; RHEA:17326; RHEA:11960; RHEA:11962; RHEA:22608; RHEA:22609; RHEA:15393; RHEA:15394; RHEA:15101; RHEA:15102; UniProtKB:P00561; UniProtKB:P00562; UniProtKB:P00861; UniProtKB:P04036; UniProtKB:P08660; UniProtKB:P0A6K1; UniProtKB:P0A6L2; UniProtKB:P0A9D8; UniProtKB:P0A9Q9; UniProtKB:P0AED7; UniProtKB:P18335; MetaCyc:ASPARTATEKIN-RXN; MetaCyc:RXN-14014; MetaCyc:DIAMINOPIMEPIM-RXN; MetaCyc:SUCCDIAMINOPIMDESUCC-RXN; MetaCyc:DIAMINOPIMDECARB-RXN; MetaCyc:DIHYDRODIPICSYN-RXN; MetaCyc:TETHYDPICSUCC-RXN; MetaCyc:SUCCINYLDIAMINOPIMTRANS-RXN; MetaCyc:ASPARTATE-SEMIALDEHYDE-DEHYDROGENASE-RXN; PMID:25243376; PMID:20503968; PMID:16905770; PMID:6365916; PMID:3276674; PMID:7893644; PMID:18556019; PMID:9048556; PMID:11368768; PMID:23426375; PMID:20057066; PMID:14343156; PMID:26921318; PMID:25986217; MetaCyc:ASPKINIHOMOSERDEHYDROGI-CPLX; MetaCyc:ASPKINIHOMOSERDEHYDROGI-MONOMER; MetaCyc:ASPARTATEKINI-ENZRXN; MetaCyc:ASPKINIII-CPLX; MetaCyc:ASPKINIII-MONOMER; MetaCyc:ASPARTATEKINIII-ENZRXN; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-CPLX; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-MONOMER; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-ENZRXN; MetaCyc:DIHYDRODIPICSYN-CPLX; MetaCyc:DIHYDRODIPICSYN-MONOMER; MetaCyc:DIHYDRODIPICSYN-ENZRXN; MetaCyc:DIHYDROPICRED-CPLX; MetaCyc:DIHYDROPICRED-MONOMER; MetaCyc:DIHYDROPICRED-ENZRXN; MetaCyc:CPLX0-3161; MetaCyc:MONOMER0-1981; MetaCyc:SUCCDIAMINOPIMDESUCC-ENZRXN; MetaCyc:CPLX0-7997; MetaCyc:DIAMINOPIMEPIM-MONOMER; MetaCyc:DIAMINOPIMEPIM-ENZRXN; MetaCyc:DIAMINOPIMDECARB-CPLX; MetaCyc:DIAMINOPIMDECARB-MONOMER; MetaCyc:DIAMINOPIMDECARB-ENZRXN; MetaCyc:ASPARTATEKINII-ENZRXN; MetaCyc:ASPKINIIHOMOSERDEHYDROGII-CPLX; MetaCyc:ASPKINIIHOMOSERDEHYDROGII-MONOMER; MetaCyc:REG0-8977; DOI:10.2210/pdb2J0W/pdb; DOI:10.2210/pdb2J0X/pdb; MetaCyc:TETHYDPICSUCC-ENZRXN; MetaCyc:CPLX0-3181; MetaCyc:MONOMER0-2001; MetaCyc:SUCCINYLDIAMINOPIMTRANS-ENZRXN; UniProtKB:P77581; UniProtKB:P23721; DOI:10.2210/pdb4IJZ/pdb; DOI:10.2210/pdb4IK0/pdb; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Nine native steps expand to ten independently balanced donor-specific equations with46 material roles. Native DapB RXN-14014 specifies generic NAD(P)H/NAD(P)+ with alternatives; both NADH and NADPH equations are represented, although its sole native Rhea link is NADPH-specific. DapA lacks a native Rhea cross-reference and is grounded through exact chemistry and reviewed protein annotation. Ten exact handoffs and ten memberships preserve these alternatives without claiming both donors are simultaneously required. |
| identity | MetaCyc:DAPLYSINESYN-PWY; RHEA:23776; RHEA:23777; RHEA:24284; RHEA:24286; RHEA:34171; RHEA:34172; RHEA:35323; RHEA:35325; RHEA:35331; RHEA:35333; RHEA:17325; RHEA:17326; RHEA:11960; RHEA:11962; RHEA:22608; RHEA:22609; RHEA:15393; RHEA:15394; RHEA:15101; RHEA:15102; UniProtKB:P00561; UniProtKB:P00562; UniProtKB:P00861; UniProtKB:P04036; UniProtKB:P08660; UniProtKB:P0A6K1; UniProtKB:P0A6L2; UniProtKB:P0A9D8; UniProtKB:P0A9Q9; UniProtKB:P0AED7; UniProtKB:P18335; MetaCyc:ASPARTATEKIN-RXN; MetaCyc:RXN-14014; MetaCyc:DIAMINOPIMEPIM-RXN; MetaCyc:SUCCDIAMINOPIMDESUCC-RXN; MetaCyc:DIAMINOPIMDECARB-RXN; MetaCyc:DIHYDRODIPICSYN-RXN; MetaCyc:TETHYDPICSUCC-RXN; MetaCyc:SUCCINYLDIAMINOPIMTRANS-RXN; MetaCyc:ASPARTATE-SEMIALDEHYDE-DEHYDROGENASE-RXN; PMID:25243376; PMID:20503968; PMID:16905770; PMID:6365916; PMID:3276674; PMID:7893644; PMID:18556019; PMID:9048556; PMID:11368768; PMID:23426375; PMID:20057066; PMID:14343156; PMID:26921318; PMID:25986217; MetaCyc:ASPKINIHOMOSERDEHYDROGI-CPLX; MetaCyc:ASPKINIHOMOSERDEHYDROGI-MONOMER; MetaCyc:ASPARTATEKINI-ENZRXN; MetaCyc:ASPKINIII-CPLX; MetaCyc:ASPKINIII-MONOMER; MetaCyc:ASPARTATEKINIII-ENZRXN; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-CPLX; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-MONOMER; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-ENZRXN; MetaCyc:DIHYDRODIPICSYN-CPLX; MetaCyc:DIHYDRODIPICSYN-MONOMER; MetaCyc:DIHYDRODIPICSYN-ENZRXN; MetaCyc:DIHYDROPICRED-CPLX; MetaCyc:DIHYDROPICRED-MONOMER; MetaCyc:DIHYDROPICRED-ENZRXN; MetaCyc:CPLX0-3161; MetaCyc:MONOMER0-1981; MetaCyc:SUCCDIAMINOPIMDESUCC-ENZRXN; MetaCyc:CPLX0-7997; MetaCyc:DIAMINOPIMEPIM-MONOMER; MetaCyc:DIAMINOPIMEPIM-ENZRXN; MetaCyc:DIAMINOPIMDECARB-CPLX; MetaCyc:DIAMINOPIMDECARB-MONOMER; MetaCyc:DIAMINOPIMDECARB-ENZRXN; MetaCyc:ASPARTATEKINII-ENZRXN; MetaCyc:ASPKINIIHOMOSERDEHYDROGII-CPLX; MetaCyc:ASPKINIIHOMOSERDEHYDROGII-MONOMER; MetaCyc:REG0-8977; DOI:10.2210/pdb2J0W/pdb; DOI:10.2210/pdb2J0X/pdb; MetaCyc:TETHYDPICSUCC-ENZRXN; MetaCyc:CPLX0-3181; MetaCyc:MONOMER0-2001; MetaCyc:SUCCINYLDIAMINOPIMTRANS-ENZRXN; UniProtKB:P77581; UniProtKB:P23721; DOI:10.2210/pdb4IJZ/pdb; DOI:10.2210/pdb4IK0/pdb; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Eleven original exact K-12 protein mappings are preserved. Native MetL dimer versus reviewed tetramer and DapD historical dimer versus ortholog-inferred trimer remain conflicts without forced assembly assignments. LysC active dimer is distinguished from the paper inactive T-state tetramer and current PDB2J0X dimer annotation. DapA tetramer, DapB source tetramer, DapE dimer-containing populations, DapF concentration-dependent dimer and predominantly dimeric LysA retain separate evidence grades and constructs. |
| primary | MetaCyc:DAPLYSINESYN-PWY; RHEA:23776; RHEA:23777; RHEA:24284; RHEA:24286; RHEA:34171; RHEA:34172; RHEA:35323; RHEA:35325; RHEA:35331; RHEA:35333; RHEA:17325; RHEA:17326; RHEA:11960; RHEA:11962; RHEA:22608; RHEA:22609; RHEA:15393; RHEA:15394; RHEA:15101; RHEA:15102; UniProtKB:P00561; UniProtKB:P00562; UniProtKB:P00861; UniProtKB:P04036; UniProtKB:P08660; UniProtKB:P0A6K1; UniProtKB:P0A6L2; UniProtKB:P0A9D8; UniProtKB:P0A9Q9; UniProtKB:P0AED7; UniProtKB:P18335; MetaCyc:ASPARTATEKIN-RXN; MetaCyc:RXN-14014; MetaCyc:DIAMINOPIMEPIM-RXN; MetaCyc:SUCCDIAMINOPIMDESUCC-RXN; MetaCyc:DIAMINOPIMDECARB-RXN; MetaCyc:DIHYDRODIPICSYN-RXN; MetaCyc:TETHYDPICSUCC-RXN; MetaCyc:SUCCINYLDIAMINOPIMTRANS-RXN; MetaCyc:ASPARTATE-SEMIALDEHYDE-DEHYDROGENASE-RXN; PMID:25243376; PMID:20503968; PMID:16905770; PMID:6365916; PMID:3276674; PMID:7893644; PMID:18556019; PMID:9048556; PMID:11368768; PMID:23426375; PMID:20057066; PMID:14343156; PMID:26921318; PMID:25986217; MetaCyc:ASPKINIHOMOSERDEHYDROGI-CPLX; MetaCyc:ASPKINIHOMOSERDEHYDROGI-MONOMER; MetaCyc:ASPARTATEKINI-ENZRXN; MetaCyc:ASPKINIII-CPLX; MetaCyc:ASPKINIII-MONOMER; MetaCyc:ASPARTATEKINIII-ENZRXN; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-CPLX; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-MONOMER; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-ENZRXN; MetaCyc:DIHYDRODIPICSYN-CPLX; MetaCyc:DIHYDRODIPICSYN-MONOMER; MetaCyc:DIHYDRODIPICSYN-ENZRXN; MetaCyc:DIHYDROPICRED-CPLX; MetaCyc:DIHYDROPICRED-MONOMER; MetaCyc:DIHYDROPICRED-ENZRXN; MetaCyc:CPLX0-3161; MetaCyc:MONOMER0-1981; MetaCyc:SUCCDIAMINOPIMDESUCC-ENZRXN; MetaCyc:CPLX0-7997; MetaCyc:DIAMINOPIMEPIM-MONOMER; MetaCyc:DIAMINOPIMEPIM-ENZRXN; MetaCyc:DIAMINOPIMDECARB-CPLX; MetaCyc:DIAMINOPIMDECARB-MONOMER; MetaCyc:DIAMINOPIMDECARB-ENZRXN; MetaCyc:ASPARTATEKINII-ENZRXN; MetaCyc:ASPKINIIHOMOSERDEHYDROGII-CPLX; MetaCyc:ASPKINIIHOMOSERDEHYDROGII-MONOMER; MetaCyc:REG0-8977; DOI:10.2210/pdb2J0W/pdb; DOI:10.2210/pdb2J0X/pdb; MetaCyc:TETHYDPICSUCC-ENZRXN; MetaCyc:CPLX0-3181; MetaCyc:MONOMER0-2001; MetaCyc:SUCCINYLDIAMINOPIMTRANS-ENZRXN; UniProtKB:P77581; UniProtKB:P23721; DOI:10.2210/pdb4IJZ/pdb; DOI:10.2210/pdb4IK0/pdb; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete original DapF2010/2013, LysA1965 and aminotransferase2014 papers and their figures/tables were read. The2016 LysA body, tables and captions were read through derived web extractions; figure pixels were unavailable. Four deposited structures were checked through original RCSB identity, sequence and assembly responses. DapB1995 abstract supports dual-coenzyme kinetics, not tetramer measurement; the2010 abstract supports dehydratase interpretation without naming the exact normalized ionic product. AstC/SerC rescue and reverse assays retain their distinct genetic and preparation contexts. |
| boundaries | MetaCyc:DAPLYSINESYN-PWY; RHEA:23776; RHEA:23777; RHEA:24284; RHEA:24286; RHEA:34171; RHEA:34172; RHEA:35323; RHEA:35325; RHEA:35331; RHEA:35333; RHEA:17325; RHEA:17326; RHEA:11960; RHEA:11962; RHEA:22608; RHEA:22609; RHEA:15393; RHEA:15394; RHEA:15101; RHEA:15102; UniProtKB:P00561; UniProtKB:P00562; UniProtKB:P00861; UniProtKB:P04036; UniProtKB:P08660; UniProtKB:P0A6K1; UniProtKB:P0A6L2; UniProtKB:P0A9D8; UniProtKB:P0A9Q9; UniProtKB:P0AED7; UniProtKB:P18335; MetaCyc:ASPARTATEKIN-RXN; MetaCyc:RXN-14014; MetaCyc:DIAMINOPIMEPIM-RXN; MetaCyc:SUCCDIAMINOPIMDESUCC-RXN; MetaCyc:DIAMINOPIMDECARB-RXN; MetaCyc:DIHYDRODIPICSYN-RXN; MetaCyc:TETHYDPICSUCC-RXN; MetaCyc:SUCCINYLDIAMINOPIMTRANS-RXN; MetaCyc:ASPARTATE-SEMIALDEHYDE-DEHYDROGENASE-RXN; PMID:25243376; PMID:20503968; PMID:16905770; PMID:6365916; PMID:3276674; PMID:7893644; PMID:18556019; PMID:9048556; PMID:11368768; PMID:23426375; PMID:20057066; PMID:14343156; PMID:26921318; PMID:25986217; MetaCyc:ASPKINIHOMOSERDEHYDROGI-CPLX; MetaCyc:ASPKINIHOMOSERDEHYDROGI-MONOMER; MetaCyc:ASPARTATEKINI-ENZRXN; MetaCyc:ASPKINIII-CPLX; MetaCyc:ASPKINIII-MONOMER; MetaCyc:ASPARTATEKINIII-ENZRXN; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-CPLX; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-MONOMER; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-ENZRXN; MetaCyc:DIHYDRODIPICSYN-CPLX; MetaCyc:DIHYDRODIPICSYN-MONOMER; MetaCyc:DIHYDRODIPICSYN-ENZRXN; MetaCyc:DIHYDROPICRED-CPLX; MetaCyc:DIHYDROPICRED-MONOMER; MetaCyc:DIHYDROPICRED-ENZRXN; MetaCyc:CPLX0-3161; MetaCyc:MONOMER0-1981; MetaCyc:SUCCDIAMINOPIMDESUCC-ENZRXN; MetaCyc:CPLX0-7997; MetaCyc:DIAMINOPIMEPIM-MONOMER; MetaCyc:DIAMINOPIMEPIM-ENZRXN; MetaCyc:DIAMINOPIMDECARB-CPLX; MetaCyc:DIAMINOPIMDECARB-MONOMER; MetaCyc:DIAMINOPIMDECARB-ENZRXN; MetaCyc:ASPARTATEKINII-ENZRXN; MetaCyc:ASPKINIIHOMOSERDEHYDROGII-CPLX; MetaCyc:ASPKINIIHOMOSERDEHYDROGII-MONOMER; MetaCyc:REG0-8977; DOI:10.2210/pdb2J0W/pdb; DOI:10.2210/pdb2J0X/pdb; MetaCyc:TETHYDPICSUCC-ENZRXN; MetaCyc:CPLX0-3181; MetaCyc:MONOMER0-2001; MetaCyc:SUCCINYLDIAMINOPIMTRANS-ENZRXN; UniProtKB:P77581; UniProtKB:P23721; DOI:10.2210/pdb4IJZ/pdb; DOI:10.2210/pdb4IK0/pdb; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Historical Asd, DapD and DapE full Methods and the2015 LysA expression protocol remain inaccessible. LysA1965 used E. coli W/ATCC9637, not K-12; its internal0.17/1.7mM Km conflict is explicit. The2016 E. coli dimer has no measured dissociation constant; Vibrio mutants and Kd are not transferred. DapF Y268A retains concentration-dependent activity and crystallographic dimers; the simulation mechanism is hypothetical. AstC alone supports DAP cell-wall needs without full lysine rescue; SerC rescue is slow. Cofactor counts, ThrA catalytic inference from an ortholog, donor alternatives and native oligomer populations retain their source limits. |
| projection | data/pathways/l-lysine-biosynthesis-i.yaml; pages/records/MetaCyc_DAPLYSINESYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 110 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/lysine-dap-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Historical Asd, DapD and DapE full Methods and the2015 LysA expression protocol remain inaccessible. LysA1965 used E. coli W/ATCC9637, not K-12; its internal0.17/1.7mM Km conflict is explicit. The2016 E. coli dimer has no measured dissociation constant; Vibrio mutants and Kd are not transferred. DapF Y268A retains concentration-dependent activity and crystallographic dimers; the simulation mechanism is hypothetical. AstC alone supports DAP cell-wall needs without full lysine rescue; SerC rescue is slow. Cofactor counts, ThrA catalytic inference from an ortholog, donor alternatives and native oligomer populations retain their source limits.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All137 baseline edges have explicit dispositions, producing169 scoped edges. Fifteen donor-specific equations across fourteen native steps and69 material roles independently balance; fourteen handoffs, eleven assembly coefficients and fifteen native memberships are supported. Original primary evidence, abstract-only statements and reviewed-source inferences remain separate. Native assembly conflicts, DapB donor alternatives and source-specific experimental constructs are explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T030825Z-lysine-dap-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli diaminopimelate lysine biosynthesis
started_at: '2026-12-12T02:15:01Z'
finished_at: '2026-12-12T03:08:25Z'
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
summary: 110 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit.
source:
  git_revision: 62ebe82d5944b1aafdb6098687657caaba3593be
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: f26c2f7bc2e258a64b2b6f84c5b4993e941ce029853649de7bb52298ba9966c6
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 660ae82fc62445fb6cca93a861913b13f03294617146da36b6ed7c41bc718182
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c39a98e5e9f758db217c64b34ba6ba25f21366616f3e3c352f1142be0ab72967
    role: context
  - path: data/pathways/l-lysine-biosynthesis-i.yaml
    sha256: b83910c17049dcd85c5fdfdd3b4a5e10e1b3629e7c3aa3f90a3f8c0ecb80a6d2
    role: target
  - path: research/causal_graphs/2026-12-10/fifty-third-batch-authority-additions.json
    sha256: 7232b0b5de590d64f7b7b365ae39cc8e784121435f927da1463614a8d6a94518
    role: context
  - path: research/causal_graphs/2026-12-10/lysine-dap-sources.json
    sha256: c979c39d67cb31bf4df3d071f6c37fbfb68ea4fa6bc532178d8fd2f311a60ae7
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:DAPLYSINESYN-PWY
  path: data/pathways/l-lysine-biosynthesis-i.yaml
  label: L-lysine biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lysine-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2897.29s (0:48:17) ===========
  target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Sixteen original mapping pairs retained with refreshed native locators.
    All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch53/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch53/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 110 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:DAPLYSINESYN-PWY; RHEA:23776; RHEA:23777; RHEA:24284; RHEA:24286;
    RHEA:34171; RHEA:34172; RHEA:35323; RHEA:35325; RHEA:35331; RHEA:35333; RHEA:17325;
    RHEA:17326; RHEA:11960; RHEA:11962; RHEA:22608; RHEA:22609; RHEA:15393; RHEA:15394;
    RHEA:15101; RHEA:15102; UniProtKB:P00561; UniProtKB:P00562; UniProtKB:P00861;
    UniProtKB:P04036; UniProtKB:P08660; UniProtKB:P0A6K1; UniProtKB:P0A6L2; UniProtKB:P0A9D8;
    UniProtKB:P0A9Q9; UniProtKB:P0AED7; UniProtKB:P18335; MetaCyc:ASPARTATEKIN-RXN;
    MetaCyc:RXN-14014; MetaCyc:DIAMINOPIMEPIM-RXN; MetaCyc:SUCCDIAMINOPIMDESUCC-RXN;
    MetaCyc:DIAMINOPIMDECARB-RXN; MetaCyc:DIHYDRODIPICSYN-RXN; MetaCyc:TETHYDPICSUCC-RXN;
    MetaCyc:SUCCINYLDIAMINOPIMTRANS-RXN; MetaCyc:ASPARTATE-SEMIALDEHYDE-DEHYDROGENASE-RXN;
    PMID:25243376; PMID:20503968; PMID:16905770; PMID:6365916; PMID:3276674; PMID:7893644;
    PMID:18556019; PMID:9048556; PMID:11368768; PMID:23426375; PMID:20057066; PMID:14343156;
    PMID:26921318; PMID:25986217; MetaCyc:ASPKINIHOMOSERDEHYDROGI-CPLX; MetaCyc:ASPKINIHOMOSERDEHYDROGI-MONOMER;
    MetaCyc:ASPARTATEKINI-ENZRXN; MetaCyc:ASPKINIII-CPLX; MetaCyc:ASPKINIII-MONOMER;
    MetaCyc:ASPARTATEKINIII-ENZRXN; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-CPLX; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-MONOMER;
    MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-ENZRXN; MetaCyc:DIHYDRODIPICSYN-CPLX; MetaCyc:DIHYDRODIPICSYN-MONOMER;
    MetaCyc:DIHYDRODIPICSYN-ENZRXN; MetaCyc:DIHYDROPICRED-CPLX; MetaCyc:DIHYDROPICRED-MONOMER;
    MetaCyc:DIHYDROPICRED-ENZRXN; MetaCyc:CPLX0-3161; MetaCyc:MONOMER0-1981; MetaCyc:SUCCDIAMINOPIMDESUCC-ENZRXN;
    MetaCyc:CPLX0-7997; MetaCyc:DIAMINOPIMEPIM-MONOMER; MetaCyc:DIAMINOPIMEPIM-ENZRXN;
    MetaCyc:DIAMINOPIMDECARB-CPLX; MetaCyc:DIAMINOPIMDECARB-MONOMER; MetaCyc:DIAMINOPIMDECARB-ENZRXN;
    MetaCyc:ASPARTATEKINII-ENZRXN; MetaCyc:ASPKINIIHOMOSERDEHYDROGII-CPLX; MetaCyc:ASPKINIIHOMOSERDEHYDROGII-MONOMER;
    MetaCyc:REG0-8977; DOI:10.2210/pdb2J0W/pdb; DOI:10.2210/pdb2J0X/pdb; MetaCyc:TETHYDPICSUCC-ENZRXN;
    MetaCyc:CPLX0-3181; MetaCyc:MONOMER0-2001; MetaCyc:SUCCINYLDIAMINOPIMTRANS-ENZRXN;
    UniProtKB:P77581; UniProtKB:P23721; DOI:10.2210/pdb4IJZ/pdb; DOI:10.2210/pdb4IK0/pdb
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Nine native steps expand to ten independently balanced donor-specific equations
    with46 material roles. Native DapB RXN-14014 specifies generic NAD(P)H/NAD(P)+
    with alternatives; both NADH and NADPH equations are represented, although its
    sole native Rhea link is NADPH-specific. DapA lacks a native Rhea cross-reference
    and is grounded through exact chemistry and reviewed protein annotation. Ten exact
    handoffs and ten memberships preserve these alternatives without claiming both
    donors are simultaneously required.
  accessed_at: '2026-12-12T03:08:25Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:DAPLYSINESYN-PWY; RHEA:23776; RHEA:23777; RHEA:24284; RHEA:24286;
    RHEA:34171; RHEA:34172; RHEA:35323; RHEA:35325; RHEA:35331; RHEA:35333; RHEA:17325;
    RHEA:17326; RHEA:11960; RHEA:11962; RHEA:22608; RHEA:22609; RHEA:15393; RHEA:15394;
    RHEA:15101; RHEA:15102; UniProtKB:P00561; UniProtKB:P00562; UniProtKB:P00861;
    UniProtKB:P04036; UniProtKB:P08660; UniProtKB:P0A6K1; UniProtKB:P0A6L2; UniProtKB:P0A9D8;
    UniProtKB:P0A9Q9; UniProtKB:P0AED7; UniProtKB:P18335; MetaCyc:ASPARTATEKIN-RXN;
    MetaCyc:RXN-14014; MetaCyc:DIAMINOPIMEPIM-RXN; MetaCyc:SUCCDIAMINOPIMDESUCC-RXN;
    MetaCyc:DIAMINOPIMDECARB-RXN; MetaCyc:DIHYDRODIPICSYN-RXN; MetaCyc:TETHYDPICSUCC-RXN;
    MetaCyc:SUCCINYLDIAMINOPIMTRANS-RXN; MetaCyc:ASPARTATE-SEMIALDEHYDE-DEHYDROGENASE-RXN;
    PMID:25243376; PMID:20503968; PMID:16905770; PMID:6365916; PMID:3276674; PMID:7893644;
    PMID:18556019; PMID:9048556; PMID:11368768; PMID:23426375; PMID:20057066; PMID:14343156;
    PMID:26921318; PMID:25986217; MetaCyc:ASPKINIHOMOSERDEHYDROGI-CPLX; MetaCyc:ASPKINIHOMOSERDEHYDROGI-MONOMER;
    MetaCyc:ASPARTATEKINI-ENZRXN; MetaCyc:ASPKINIII-CPLX; MetaCyc:ASPKINIII-MONOMER;
    MetaCyc:ASPARTATEKINIII-ENZRXN; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-CPLX; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-MONOMER;
    MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-ENZRXN; MetaCyc:DIHYDRODIPICSYN-CPLX; MetaCyc:DIHYDRODIPICSYN-MONOMER;
    MetaCyc:DIHYDRODIPICSYN-ENZRXN; MetaCyc:DIHYDROPICRED-CPLX; MetaCyc:DIHYDROPICRED-MONOMER;
    MetaCyc:DIHYDROPICRED-ENZRXN; MetaCyc:CPLX0-3161; MetaCyc:MONOMER0-1981; MetaCyc:SUCCDIAMINOPIMDESUCC-ENZRXN;
    MetaCyc:CPLX0-7997; MetaCyc:DIAMINOPIMEPIM-MONOMER; MetaCyc:DIAMINOPIMEPIM-ENZRXN;
    MetaCyc:DIAMINOPIMDECARB-CPLX; MetaCyc:DIAMINOPIMDECARB-MONOMER; MetaCyc:DIAMINOPIMDECARB-ENZRXN;
    MetaCyc:ASPARTATEKINII-ENZRXN; MetaCyc:ASPKINIIHOMOSERDEHYDROGII-CPLX; MetaCyc:ASPKINIIHOMOSERDEHYDROGII-MONOMER;
    MetaCyc:REG0-8977; DOI:10.2210/pdb2J0W/pdb; DOI:10.2210/pdb2J0X/pdb; MetaCyc:TETHYDPICSUCC-ENZRXN;
    MetaCyc:CPLX0-3181; MetaCyc:MONOMER0-2001; MetaCyc:SUCCINYLDIAMINOPIMTRANS-ENZRXN;
    UniProtKB:P77581; UniProtKB:P23721; DOI:10.2210/pdb4IJZ/pdb; DOI:10.2210/pdb4IK0/pdb
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Eleven original exact K-12 protein mappings are preserved. Native MetL
    dimer versus reviewed tetramer and DapD historical dimer versus ortholog-inferred
    trimer remain conflicts without forced assembly assignments. LysC active dimer
    is distinguished from the paper inactive T-state tetramer and current PDB2J0X
    dimer annotation. DapA tetramer, DapB source tetramer, DapE dimer-containing populations,
    DapF concentration-dependent dimer and predominantly dimeric LysA retain separate
    evidence grades and constructs.
  accessed_at: '2026-12-12T03:08:25Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:DAPLYSINESYN-PWY; RHEA:23776; RHEA:23777; RHEA:24284; RHEA:24286;
    RHEA:34171; RHEA:34172; RHEA:35323; RHEA:35325; RHEA:35331; RHEA:35333; RHEA:17325;
    RHEA:17326; RHEA:11960; RHEA:11962; RHEA:22608; RHEA:22609; RHEA:15393; RHEA:15394;
    RHEA:15101; RHEA:15102; UniProtKB:P00561; UniProtKB:P00562; UniProtKB:P00861;
    UniProtKB:P04036; UniProtKB:P08660; UniProtKB:P0A6K1; UniProtKB:P0A6L2; UniProtKB:P0A9D8;
    UniProtKB:P0A9Q9; UniProtKB:P0AED7; UniProtKB:P18335; MetaCyc:ASPARTATEKIN-RXN;
    MetaCyc:RXN-14014; MetaCyc:DIAMINOPIMEPIM-RXN; MetaCyc:SUCCDIAMINOPIMDESUCC-RXN;
    MetaCyc:DIAMINOPIMDECARB-RXN; MetaCyc:DIHYDRODIPICSYN-RXN; MetaCyc:TETHYDPICSUCC-RXN;
    MetaCyc:SUCCINYLDIAMINOPIMTRANS-RXN; MetaCyc:ASPARTATE-SEMIALDEHYDE-DEHYDROGENASE-RXN;
    PMID:25243376; PMID:20503968; PMID:16905770; PMID:6365916; PMID:3276674; PMID:7893644;
    PMID:18556019; PMID:9048556; PMID:11368768; PMID:23426375; PMID:20057066; PMID:14343156;
    PMID:26921318; PMID:25986217; MetaCyc:ASPKINIHOMOSERDEHYDROGI-CPLX; MetaCyc:ASPKINIHOMOSERDEHYDROGI-MONOMER;
    MetaCyc:ASPARTATEKINI-ENZRXN; MetaCyc:ASPKINIII-CPLX; MetaCyc:ASPKINIII-MONOMER;
    MetaCyc:ASPARTATEKINIII-ENZRXN; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-CPLX; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-MONOMER;
    MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-ENZRXN; MetaCyc:DIHYDRODIPICSYN-CPLX; MetaCyc:DIHYDRODIPICSYN-MONOMER;
    MetaCyc:DIHYDRODIPICSYN-ENZRXN; MetaCyc:DIHYDROPICRED-CPLX; MetaCyc:DIHYDROPICRED-MONOMER;
    MetaCyc:DIHYDROPICRED-ENZRXN; MetaCyc:CPLX0-3161; MetaCyc:MONOMER0-1981; MetaCyc:SUCCDIAMINOPIMDESUCC-ENZRXN;
    MetaCyc:CPLX0-7997; MetaCyc:DIAMINOPIMEPIM-MONOMER; MetaCyc:DIAMINOPIMEPIM-ENZRXN;
    MetaCyc:DIAMINOPIMDECARB-CPLX; MetaCyc:DIAMINOPIMDECARB-MONOMER; MetaCyc:DIAMINOPIMDECARB-ENZRXN;
    MetaCyc:ASPARTATEKINII-ENZRXN; MetaCyc:ASPKINIIHOMOSERDEHYDROGII-CPLX; MetaCyc:ASPKINIIHOMOSERDEHYDROGII-MONOMER;
    MetaCyc:REG0-8977; DOI:10.2210/pdb2J0W/pdb; DOI:10.2210/pdb2J0X/pdb; MetaCyc:TETHYDPICSUCC-ENZRXN;
    MetaCyc:CPLX0-3181; MetaCyc:MONOMER0-2001; MetaCyc:SUCCINYLDIAMINOPIMTRANS-ENZRXN;
    UniProtKB:P77581; UniProtKB:P23721; DOI:10.2210/pdb4IJZ/pdb; DOI:10.2210/pdb4IK0/pdb
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete original DapF2010/2013, LysA1965 and aminotransferase2014 papers
    and their figures/tables were read. The2016 LysA body, tables and captions were
    read through derived web extractions; figure pixels were unavailable. Four deposited
    structures were checked through original RCSB identity, sequence and assembly
    responses. DapB1995 abstract supports dual-coenzyme kinetics, not tetramer measurement;
    the2010 abstract supports dehydratase interpretation without naming the exact
    normalized ionic product. AstC/SerC rescue and reverse assays retain their distinct
    genetic and preparation contexts.
  accessed_at: '2026-12-12T03:08:25Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:DAPLYSINESYN-PWY; RHEA:23776; RHEA:23777; RHEA:24284; RHEA:24286;
    RHEA:34171; RHEA:34172; RHEA:35323; RHEA:35325; RHEA:35331; RHEA:35333; RHEA:17325;
    RHEA:17326; RHEA:11960; RHEA:11962; RHEA:22608; RHEA:22609; RHEA:15393; RHEA:15394;
    RHEA:15101; RHEA:15102; UniProtKB:P00561; UniProtKB:P00562; UniProtKB:P00861;
    UniProtKB:P04036; UniProtKB:P08660; UniProtKB:P0A6K1; UniProtKB:P0A6L2; UniProtKB:P0A9D8;
    UniProtKB:P0A9Q9; UniProtKB:P0AED7; UniProtKB:P18335; MetaCyc:ASPARTATEKIN-RXN;
    MetaCyc:RXN-14014; MetaCyc:DIAMINOPIMEPIM-RXN; MetaCyc:SUCCDIAMINOPIMDESUCC-RXN;
    MetaCyc:DIAMINOPIMDECARB-RXN; MetaCyc:DIHYDRODIPICSYN-RXN; MetaCyc:TETHYDPICSUCC-RXN;
    MetaCyc:SUCCINYLDIAMINOPIMTRANS-RXN; MetaCyc:ASPARTATE-SEMIALDEHYDE-DEHYDROGENASE-RXN;
    PMID:25243376; PMID:20503968; PMID:16905770; PMID:6365916; PMID:3276674; PMID:7893644;
    PMID:18556019; PMID:9048556; PMID:11368768; PMID:23426375; PMID:20057066; PMID:14343156;
    PMID:26921318; PMID:25986217; MetaCyc:ASPKINIHOMOSERDEHYDROGI-CPLX; MetaCyc:ASPKINIHOMOSERDEHYDROGI-MONOMER;
    MetaCyc:ASPARTATEKINI-ENZRXN; MetaCyc:ASPKINIII-CPLX; MetaCyc:ASPKINIII-MONOMER;
    MetaCyc:ASPARTATEKINIII-ENZRXN; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-CPLX; MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-MONOMER;
    MetaCyc:ASP-SEMIALDEHYDE-DEHYDROGENASE-ENZRXN; MetaCyc:DIHYDRODIPICSYN-CPLX; MetaCyc:DIHYDRODIPICSYN-MONOMER;
    MetaCyc:DIHYDRODIPICSYN-ENZRXN; MetaCyc:DIHYDROPICRED-CPLX; MetaCyc:DIHYDROPICRED-MONOMER;
    MetaCyc:DIHYDROPICRED-ENZRXN; MetaCyc:CPLX0-3161; MetaCyc:MONOMER0-1981; MetaCyc:SUCCDIAMINOPIMDESUCC-ENZRXN;
    MetaCyc:CPLX0-7997; MetaCyc:DIAMINOPIMEPIM-MONOMER; MetaCyc:DIAMINOPIMEPIM-ENZRXN;
    MetaCyc:DIAMINOPIMDECARB-CPLX; MetaCyc:DIAMINOPIMDECARB-MONOMER; MetaCyc:DIAMINOPIMDECARB-ENZRXN;
    MetaCyc:ASPARTATEKINII-ENZRXN; MetaCyc:ASPKINIIHOMOSERDEHYDROGII-CPLX; MetaCyc:ASPKINIIHOMOSERDEHYDROGII-MONOMER;
    MetaCyc:REG0-8977; DOI:10.2210/pdb2J0W/pdb; DOI:10.2210/pdb2J0X/pdb; MetaCyc:TETHYDPICSUCC-ENZRXN;
    MetaCyc:CPLX0-3181; MetaCyc:MONOMER0-2001; MetaCyc:SUCCINYLDIAMINOPIMTRANS-ENZRXN;
    UniProtKB:P77581; UniProtKB:P23721; DOI:10.2210/pdb4IJZ/pdb; DOI:10.2210/pdb4IK0/pdb
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Historical Asd, DapD and DapE full Methods and the2015 LysA expression
    protocol remain inaccessible. LysA1965 used E. coli W/ATCC9637, not K-12; its
    internal0.17/1.7mM Km conflict is explicit. The2016 E. coli dimer has no measured
    dissociation constant; Vibrio mutants and Kd are not transferred. DapF Y268A retains
    concentration-dependent activity and crystallographic dimers; the simulation mechanism
    is hypothetical. AstC alone supports DAP cell-wall needs without full lysine rescue;
    SerC rescue is slow. Cofactor counts, ThrA catalytic inference from an ortholog,
    donor alternatives and native oligomer populations retain their source limits.
  accessed_at: '2026-12-12T03:08:25Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-lysine-biosynthesis-i.yaml; pages/records/MetaCyc_DAPLYSINESYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T03:08:25Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 110 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/lysine-dap-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T03:08:25Z'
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
  summary: Eleven original exact K-12 protein mappings are preserved. Native MetL
    dimer versus reviewed tetramer and DapD historical dimer versus ortholog-inferred
    trimer remain conflicts without forced assembly assignments. LysC active dimer
    is distinguished from the paper inactive T-state tetramer and current PDB2J0X
    dimer annotation. DapA tetramer, DapB source tetramer, DapE dimer-containing populations,
    DapF concentration-dependent dimer and predominantly dimeric LysA retain separate
    evidence grades and constructs.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Nine native steps expand to ten independently balanced donor-specific equations
    with46 material roles. Native DapB RXN-14014 specifies generic NAD(P)H/NAD(P)+
    with alternatives; both NADH and NADPH equations are represented, although its
    sole native Rhea link is NADPH-specific. DapA lacks a native Rhea cross-reference
    and is grounded through exact chemistry and reviewed protein annotation. Ten exact
    handoffs and ten memberships preserve these alternatives without claiming both
    donors are simultaneously required.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Complete original DapF2010/2013, LysA1965 and aminotransferase2014 papers
    and their figures/tables were read. The2016 LysA body, tables and captions were
    read through derived web extractions; figure pixels were unavailable. Four deposited
    structures were checked through original RCSB identity, sequence and assembly
    responses. DapB1995 abstract supports dual-coenzyme kinetics, not tetramer measurement;
    the2010 abstract supports dehydratase interpretation without naming the exact
    normalized ionic product. AstC/SerC rescue and reverse assays retain their distinct
    genetic and preparation contexts.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All90 baseline edges have explicit dispositions, producing110 scoped edges.
    Added ten native memberships, eight assembly memberships and two alternative SDAP
    aminotransferase activities. Native threonine regulation of ThrA is refined to
    inhibition with primary abstract and native regulator support. All69 baseline
    material roles across both records are rechecked against exact donor-specific
    balance; the pair totals69 roles and169 edges. Original mapping identity is unchanged
    and source locators are refreshed.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Eleven original exact K-12 protein mappings are preserved. Native MetL
      dimer versus reviewed tetramer and DapD historical dimer versus ortholog-inferred
      trimer remain conflicts without forced assembly assignments. LysC active dimer
      is distinguished from the paper inactive T-state tetramer and current PDB2J0X
      dimer annotation. DapA tetramer, DapB source tetramer, DapE dimer-containing
      populations, DapF concentration-dependent dimer and predominantly dimeric LysA
      retain separate evidence grades and constructs.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Nine native steps expand to ten independently balanced donor-specific equations
      with46 material roles. Native DapB RXN-14014 specifies generic NAD(P)H/NAD(P)+
      with alternatives; both NADH and NADPH equations are represented, although its
      sole native Rhea link is NADPH-specific. DapA lacks a native Rhea cross-reference
      and is grounded through exact chemistry and reviewed protein annotation. Ten
      exact handoffs and ten memberships preserve these alternatives without claiming
      both donors are simultaneously required.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All90 baseline edges have explicit dispositions, producing110 scoped edges.
      Added ten native memberships, eight assembly memberships and two alternative
      SDAP aminotransferase activities. Native threonine regulation of ThrA is refined
      to inhibition with primary abstract and native regulator support. All69 baseline
      material roles across both records are rechecked against exact donor-specific
      balance; the pair totals69 roles and169 edges. Original mapping identity is
      unchanged and source locators are refreshed.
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
  - MetaCyc:DAPLYSINESYN-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Historical Asd, DapD and DapE full Methods and the2015 LysA expression
    protocol remain inaccessible. LysA1965 used E. coli W/ATCC9637, not K-12; its
    internal0.17/1.7mM Km conflict is explicit. The2016 E. coli dimer has no measured
    dissociation constant; Vibrio mutants and Kd are not transferred. DapF Y268A retains
    concentration-dependent activity and crystallographic dimers; the simulation mechanism
    is hypothetical. AstC alone supports DAP cell-wall needs without full lysine rescue;
    SerC rescue is slow. Cofactor counts, ThrA catalytic inference from an ortholog,
    donor alternatives and native oligomer populations retain their source limits.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:DAPLYSINESYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Historical Asd, DapD and DapE full Methods and the2015 LysA expression protocol
  remain inaccessible. LysA1965 used E. coli W/ATCC9637, not K-12; its internal0.17/1.7mM
  Km conflict is explicit. The2016 E. coli dimer has no measured dissociation constant;
  Vibrio mutants and Kd are not transferred. DapF Y268A retains concentration-dependent
  activity and crystallographic dimers; the simulation mechanism is hypothetical.
  AstC alone supports DAP cell-wall needs without full lysine rescue; SerC rescue
  is slow. Cofactor counts, ThrA catalytic inference from an ortholog, donor alternatives
  and native oligomer populations retain their source limits.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All137 baseline
  edges have explicit dispositions, producing169 scoped edges. Fifteen donor-specific
  equations across fourteen native steps and69 material roles independently balance;
  fourteen handoffs, eleven assembly coefficients and fifteen native memberships are
  supported. Original primary evidence, abstract-only statements and reviewed-source
  inferences remain separate. Native assembly conflicts, DapB donor alternatives and
  source-specific experimental constructs are explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
