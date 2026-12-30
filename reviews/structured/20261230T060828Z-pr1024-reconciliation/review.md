# PR 1024 evidence and implementation reconciliation

- Review: 20261230T060828Z-pr1024-reconciliation
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-30T05:27:38Z
- Finished UTC: 2026-12-30T06:08:28Z
- Reviewer: Codex worker 1 (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: false

## Summary

The 22 record reports and two special reports contained 400 leads. Corrections affect 395 edges, one participant, six references and one record description in 76 records. Issues 1025–1091 document the triage. Twenty items still need source or ownership decisions, including three with partial fixes.

## Scope And Provenance

Verification against the committed PR evidence and corrected files.

Selection: All expected packets and the affected implementation and authority inputs.
Coverage: full; 308 reviewed / 308 in the declared population.
Source: working_tree at Git base 3026a2e737e4d8278896712f138ff1c1d9706c61.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| l-lysine-biosynthesis-iv | data/pathways/l-lysine-biosynthesis-iv.yaml | maintained | l-lysine-biosynthesis-iv.yaml |
| l-methionine-biosynthesis-i | data/pathways/l-methionine-biosynthesis-i.yaml | maintained | l-methionine-biosynthesis-i.yaml |
| adenine-and-adenosine-salvage-iii | data/pathways/adenine-and-adenosine-salvage-iii.yaml | maintained | adenine-and-adenosine-salvage-iii.yaml |
| d-glucarate-degradation-i | data/pathways/d-glucarate-degradation-i.yaml | maintained | d-glucarate-degradation-i.yaml |
| fructoselysine-and-psicoselysine-degradation | data/pathways/fructoselysine-and-psicoselysine-degradation.yaml | maintained | fructoselysine-and-psicoselysine-degradation.yaml |
| trehalose-biosynthesis-i-escherichia-coli | data/pathways/trehalose-biosynthesis-i-escherichia-coli.yaml | maintained | trehalose-biosynthesis-i-escherichia-coli.yaml |
| l-serine-biosynthesis-i | data/pathways/l-serine-biosynthesis-i.yaml | maintained | l-serine-biosynthesis-i.yaml |
| spermine-biosynthesis | data/pathways/spermine-biosynthesis.yaml | maintained | spermine-biosynthesis.yaml |
| sulfoquinovose-degradation-ii | data/pathways/sulfoquinovose-degradation-ii.yaml | maintained | sulfoquinovose-degradation-ii.yaml |
| staphyloferrin-a-biosynthesis | data/pathways/staphyloferrin-a-biosynthesis.yaml | maintained | staphyloferrin-a-biosynthesis.yaml |
| citrate-lyase-activation | data/pathways/citrate-lyase-activation.yaml | maintained | citrate-lyase-activation.yaml |
| fatty-acid-oxidation-pathway | data/pathways/fatty-acid-oxidation-pathway.yaml | maintained | fatty-acid-oxidation-pathway.yaml |
| ethylene-glycol-degradation | data/pathways/ethylene-glycol-degradation.yaml | maintained | ethylene-glycol-degradation.yaml |
| galactose-degradation | data/pathways/galactose-degradation.yaml | maintained | galactose-degradation.yaml |
| nad-de-novo-biosynthesis-i-from-aspartate | data/pathways/nad-de-novo-biosynthesis-i-from-aspartate.yaml | maintained | nad-de-novo-biosynthesis-i-from-aspartate.yaml |
| phosphatidylethanolamine-biosynthesis-i | data/pathways/phosphatidylethanolamine-biosynthesis-i.yaml | maintained | phosphatidylethanolamine-biosynthesis-i.yaml |
| l-asparagine-biosynthesis-i | data/pathways/l-asparagine-biosynthesis-i.yaml | maintained | l-asparagine-biosynthesis-i.yaml |
| phenylalanine-biosynthesis | data/pathways/phenylalanine-biosynthesis.yaml | maintained | phenylalanine-biosynthesis.yaml |
| pyrimidine-deoxyribonucleosides-degradation | data/pathways/pyrimidine-deoxyribonucleosides-degradation.yaml | maintained | pyrimidine-deoxyribonucleosides-degradation.yaml |
| adenine-and-adenosine-salvage-i | data/pathways/adenine-and-adenosine-salvage-i.yaml | maintained | adenine-and-adenosine-salvage-i.yaml |
| l-cysteine-biosynthesis-i | data/pathways/l-cysteine-biosynthesis-i.yaml | maintained | l-cysteine-biosynthesis-i.yaml |
| l-threonine-biosynthesis | data/pathways/l-threonine-biosynthesis.yaml | maintained | l-threonine-biosynthesis.yaml |
| sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster | data/pathways/sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster.yaml | maintained | sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster.yaml |
| sphingolipid-biosynthesis-yeast | data/pathways/sphingolipid-biosynthesis-yeast.yaml | maintained | sphingolipid-biosynthesis-yeast.yaml |
| myxochelin-a-and-b-biosynthesis | data/pathways/myxochelin-a-and-b-biosynthesis.yaml | maintained | myxochelin-a-and-b-biosynthesis.yaml |
| phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway | data/pathways/phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway.yaml | maintained | phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway.yaml |
| ethylmalonyl-coa-pathway | data/pathways/ethylmalonyl-coa-pathway.yaml | maintained | ethylmalonyl-coa-pathway.yaml |
| nad-salvage-pathway-v | data/pathways/nad-salvage-pathway-v.yaml | maintained | nad-salvage-pathway-v.yaml |
| glyoxylate-cycle | data/pathways/glyoxylate-cycle.yaml | maintained | glyoxylate-cycle.yaml |
| phospholipid-biosynthesis-ii-kennedy-pathway | data/pathways/phospholipid-biosynthesis-ii-kennedy-pathway.yaml | maintained | phospholipid-biosynthesis-ii-kennedy-pathway.yaml |
| homocysteine-and-cysteine-interconversion | data/pathways/homocysteine-and-cysteine-interconversion.yaml | maintained | homocysteine-and-cysteine-interconversion.yaml |
| protocatechuate-meta-cleavage | data/pathways/protocatechuate-meta-cleavage.yaml | maintained | protocatechuate-meta-cleavage.yaml |
| ergothioneine-biosynthesis-i | data/pathways/ergothioneine-biosynthesis-i.yaml | maintained | ergothioneine-biosynthesis-i.yaml |
| mycothiol-catabolism | data/pathways/mycothiol-catabolism.yaml | maintained | mycothiol-catabolism.yaml |
| adp-l-glycero-beta-d-manno-heptose-biosynthesis | data/pathways/adp-l-glycero-beta-d-manno-heptose-biosynthesis.yaml | maintained | adp-l-glycero-beta-d-manno-heptose-biosynthesis.yaml |
| cyanate-degradation | data/pathways/cyanate-degradation.yaml | maintained | cyanate-degradation.yaml |
| salvage-pathways-of-pyrimidine-ribonucleotides | data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml | maintained | salvage-pathways-of-pyrimidine-ribonucleotides.yaml |
| mevalonate-pathway | data/pathways/mevalonate-pathway.yaml | maintained | mevalonate-pathway.yaml |
| fatty-acid-elongation | data/pathways/fatty-acid-elongation.yaml | maintained | fatty-acid-elongation.yaml |
| inosine-5-phosphate-biosynthesis-i | data/pathways/inosine-5-phosphate-biosynthesis-i.yaml | maintained | inosine-5-phosphate-biosynthesis-i.yaml |
| glyoxylate-assimilation | data/pathways/glyoxylate-assimilation.yaml | maintained | glyoxylate-assimilation.yaml |
| quinate-degradation-i | data/pathways/quinate-degradation-i.yaml | maintained | quinate-degradation-i.yaml |
| glycine-cleavage | data/pathways/glycine-cleavage.yaml | maintained | glycine-cleavage.yaml |
| catechol-degradation-ii | data/pathways/catechol-degradation-ii.yaml | maintained | catechol-degradation-ii.yaml |
| 4-aminobenzoate-biosynthesis-i | data/pathways/4-aminobenzoate-biosynthesis-i.yaml | maintained | 4-aminobenzoate-biosynthesis-i.yaml |
| tetrahydrofolate-biosynthesis | data/pathways/tetrahydrofolate-biosynthesis.yaml | maintained | tetrahydrofolate-biosynthesis.yaml |
| 2-aminoethylphosphonate-catabolic-process | data/pathways/2-aminoethylphosphonate-catabolic-process.yaml | maintained | 2-aminoethylphosphonate-catabolic-process.yaml |
| palmitoleate-biosynthesis | data/pathways/palmitoleate-biosynthesis.yaml | maintained | palmitoleate-biosynthesis.yaml |
| thiamine-biosynthesis | data/pathways/thiamine-biosynthesis.yaml | maintained | thiamine-biosynthesis.yaml |
| sedoheptulose-bisphosphate-bypass | data/pathways/sedoheptulose-bisphosphate-bypass.yaml | maintained | sedoheptulose-bisphosphate-bypass.yaml |
| catechol-degradation-to-beta-ketoadipate | data/pathways/catechol-degradation-to-beta-ketoadipate.yaml | maintained | catechol-degradation-to-beta-ketoadipate.yaml |
| gentisate-degradation-i | data/pathways/gentisate-degradation-i.yaml | maintained | gentisate-degradation-i.yaml |
| flavin-biosynthesis-i | data/pathways/flavin-biosynthesis-i.yaml | maintained | flavin-biosynthesis-i.yaml |
| adenosine-ribonucleotides-de-novo-biosynthesis | data/pathways/adenosine-ribonucleotides-de-novo-biosynthesis.yaml | maintained | adenosine-ribonucleotides-de-novo-biosynthesis.yaml |
| superpathway-of-menaquinol-8-biosynthesis-i | data/pathways/superpathway-of-menaquinol-8-biosynthesis-i.yaml | maintained | superpathway-of-menaquinol-8-biosynthesis-i.yaml |
| trans-trans-farnesyl-diphosphate-biosynthesis | data/pathways/trans-trans-farnesyl-diphosphate-biosynthesis.yaml | maintained | trans-trans-farnesyl-diphosphate-biosynthesis.yaml |
| glutathione-biosynthesis | data/pathways/glutathione-biosynthesis.yaml | maintained | glutathione-biosynthesis.yaml |
| phenylethylamine-degradation-ii | data/pathways/phenylethylamine-degradation-ii.yaml | maintained | phenylethylamine-degradation-ii.yaml |
| aerobactin-biosynthesis | data/pathways/aerobactin-biosynthesis.yaml | maintained | aerobactin-biosynthesis.yaml |
| 5-prime-deoxyadenosine-degradation-i | data/pathways/5-prime-deoxyadenosine-degradation-i.yaml | maintained | 5-prime-deoxyadenosine-degradation-i.yaml |
| ubiquinol-6-biosynthesis-from-4-hydroxybenzoate | data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml | maintained | ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml |
| hydroxypropionate-hydroxybutyrate-cycle | data/pathways/hydroxypropionate-hydroxybutyrate-cycle.yaml | maintained | hydroxypropionate-hydroxybutyrate-cycle.yaml |
| l-tryptophan-biosynthesis | data/pathways/l-tryptophan-biosynthesis.yaml | maintained | l-tryptophan-biosynthesis.yaml |
| quinate-degradation-ii | data/pathways/quinate-degradation-ii.yaml | maintained | quinate-degradation-ii.yaml |
| utp-and-ctp-de-novo-biosynthesis | data/pathways/utp-and-ctp-de-novo-biosynthesis.yaml | maintained | utp-and-ctp-de-novo-biosynthesis.yaml |
| 2-methylcitrate-cycle-i | data/pathways/2-methylcitrate-cycle-i.yaml | maintained | 2-methylcitrate-cycle-i.yaml |
| carbon-fixation-by-3-hydroxypropionate-cycle | data/pathways/carbon-fixation-by-3-hydroxypropionate-cycle.yaml | maintained | carbon-fixation-by-3-hydroxypropionate-cycle.yaml |
| 2-3-dihydroxybenzoate-biosynthesis | data/pathways/2-3-dihydroxybenzoate-biosynthesis.yaml | maintained | 2-3-dihydroxybenzoate-biosynthesis.yaml |
| l-arginine-degradation-v | data/pathways/l-arginine-degradation-v.yaml | maintained | l-arginine-degradation-v.yaml |
| spermidine-biosynthesis-i | data/pathways/spermidine-biosynthesis-i.yaml | maintained | spermidine-biosynthesis-i.yaml |
| oxalate-catabolic-process | data/pathways/oxalate-catabolic-process.yaml | maintained | oxalate-catabolic-process.yaml |
| curcumin-degradation | data/pathways/curcumin-degradation.yaml | maintained | curcumin-degradation.yaml |
| gallate-degradation-i | data/pathways/gallate-degradation-i.yaml | maintained | gallate-degradation-i.yaml |
| l-tyrosine-degradation-iii | data/pathways/l-tyrosine-degradation-iii.yaml | maintained | l-tyrosine-degradation-iii.yaml |
| l-arginine-biosynthesis-i | data/pathways/l-arginine-biosynthesis-i.yaml | maintained | l-arginine-biosynthesis-i.yaml |
| pyochelin-biosynthesis | data/pathways/pyochelin-biosynthesis.yaml | maintained | pyochelin-biosynthesis.yaml |
| 5-aminoimidazole-ribonucleotide-biosynthesis-i | data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-i.yaml | maintained | 5-aminoimidazole-ribonucleotide-biosynthesis-i.yaml |
| formaldehyde-oxidation-ii-glutathione-dependent | data/pathways/formaldehyde-oxidation-ii-glutathione-dependent.yaml | maintained | formaldehyde-oxidation-ii-glutathione-dependent.yaml |
| nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde | data/pathways/nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde.yaml | maintained | nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde.yaml |
| guanine-and-guanosine-salvage-escherichia-coli | data/pathways/guanine-and-guanosine-salvage-escherichia-coli.yaml | maintained | guanine-and-guanosine-salvage-escherichia-coli.yaml |
| pentose-phosphate-pathway-non-oxidative-branch-i | data/pathways/pentose-phosphate-pathway-non-oxidative-branch-i.yaml | maintained | pentose-phosphate-pathway-non-oxidative-branch-i.yaml |
| shikimate-degradation-ii | data/pathways/shikimate-degradation-ii.yaml | maintained | shikimate-degradation-ii.yaml |
| l-homocysteine-biosynthesis | data/pathways/l-homocysteine-biosynthesis.yaml | maintained | l-homocysteine-biosynthesis.yaml |
| l-ara4n-modified-lipid-a-biosynthesis | data/pathways/l-ara4n-modified-lipid-a-biosynthesis.yaml | maintained | l-ara4n-modified-lipid-a-biosynthesis.yaml |
| allantoin-degradation-to-glyoxylate-i | data/pathways/allantoin-degradation-to-glyoxylate-i.yaml | maintained | allantoin-degradation-to-glyoxylate-i.yaml |
| protocatechuate-para-cleavage | data/pathways/protocatechuate-para-cleavage.yaml | maintained | protocatechuate-para-cleavage.yaml |
| valine-degradation | data/pathways/valine-degradation.yaml | maintained | valine-degradation.yaml |
| benzoyl-coa-degradation-i-aerobic | data/pathways/benzoyl-coa-degradation-i-aerobic.yaml | maintained | benzoyl-coa-degradation-i-aerobic.yaml |
| cysteine-biosynthesis-from-serine-escherichia-coli | data/pathways/cysteine-biosynthesis-from-serine-escherichia-coli.yaml | maintained | cysteine-biosynthesis-from-serine-escherichia-coli.yaml |
| purine-deoxyribonucleosides-degradation | data/pathways/purine-deoxyribonucleosides-degradation.yaml | maintained | purine-deoxyribonucleosides-degradation.yaml |
| chorismate-biosynthesis-i | data/pathways/chorismate-biosynthesis-i.yaml | maintained | chorismate-biosynthesis-i.yaml |
| pyrimidine-deoxyribonucleotide-salvage | data/pathways/pyrimidine-deoxyribonucleotide-salvage.yaml | maintained | pyrimidine-deoxyribonucleotide-salvage.yaml |
| allantoin-degradation-to-glyoxylate-iii | data/pathways/allantoin-degradation-to-glyoxylate-iii.yaml | maintained | allantoin-degradation-to-glyoxylate-iii.yaml |
| thioredoxin-pathway | data/pathways/thioredoxin-pathway.yaml | maintained | thioredoxin-pathway.yaml |
| catechol-degradation-iii | data/pathways/catechol-degradation-iii.yaml | maintained | catechol-degradation-iii.yaml |
| pentose-phosphate-pathway-oxidative-branch-i | data/pathways/pentose-phosphate-pathway-oxidative-branch-i.yaml | maintained | pentose-phosphate-pathway-oxidative-branch-i.yaml |
| baesr-two-component-signal-transduction | data/pathways/baesr-two-component-signal-transduction.yaml | maintained | baesr-two-component-signal-transduction.yaml |
| oleate-biosynthesis | data/pathways/oleate-biosynthesis.yaml | maintained | oleate-biosynthesis.yaml |
| tryptophan-degradation | data/pathways/tryptophan-degradation.yaml | maintained | tryptophan-degradation.yaml |
| phospholipid-biosynthesis | data/pathways/phospholipid-biosynthesis.yaml | maintained | phospholipid-biosynthesis.yaml |
| protocatechuate-ortho-cleavage | data/pathways/protocatechuate-ortho-cleavage.yaml | maintained | protocatechuate-ortho-cleavage.yaml |
| adenine-and-adenosine-salvage-i-escherichia-coli | data/pathways/adenine-and-adenosine-salvage-i-escherichia-coli.yaml | maintained | adenine-and-adenosine-salvage-i-escherichia-coli.yaml |
| mycobacterium-cysteine-synthesis-from-o-acetylserine | data/pathways/mycobacterium-cysteine-synthesis-from-o-acetylserine.yaml | maintained | mycobacterium-cysteine-synthesis-from-o-acetylserine.yaml |
| dolichyl-phosphate-d-mannose-biosynthesis | data/pathways/dolichyl-phosphate-d-mannose-biosynthesis.yaml | maintained | dolichyl-phosphate-d-mannose-biosynthesis.yaml |
| nitrate-reduction-i-denitrification | data/pathways/nitrate-reduction-i-denitrification.yaml | maintained | nitrate-reduction-i-denitrification.yaml |
| heme-biosynthesis-i-aerobic | data/pathways/heme-biosynthesis-i-aerobic.yaml | maintained | heme-biosynthesis-i-aerobic.yaml |
| molybdenum-cofactor-biosynthesis | data/pathways/molybdenum-cofactor-biosynthesis.yaml | maintained | molybdenum-cofactor-biosynthesis.yaml |
| d-galactonate-degradation | data/pathways/d-galactonate-degradation.yaml | maintained | d-galactonate-degradation.yaml |
| lipoate-biosynthesis-and-incorporation-i | data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml | maintained | lipoate-biosynthesis-and-incorporation-i.yaml |
| catechol-degradation-i | data/pathways/catechol-degradation-i.yaml | maintained | catechol-degradation-i.yaml |
| actinorhodin-biosynthetic-gene-cluster | data/pathways/actinorhodin-biosynthetic-gene-cluster.yaml | maintained | actinorhodin-biosynthetic-gene-cluster.yaml |
| leucine-degradation | data/pathways/leucine-degradation.yaml | maintained | leucine-degradation.yaml |
| isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli | data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml | maintained | isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml |
| threonine-biosynthesis-from-aspartate-escherichia-coli | data/pathways/threonine-biosynthesis-from-aspartate-escherichia-coli.yaml | maintained | threonine-biosynthesis-from-aspartate-escherichia-coli.yaml |
| l-ascorbate-degradation-i | data/pathways/l-ascorbate-degradation-i.yaml | maintained | l-ascorbate-degradation-i.yaml |
| dolichyl-glucosyl-phosphate-biosynthesis | data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml | maintained | dolichyl-glucosyl-phosphate-biosynthesis.yaml |
| putrescine-degradation-ii | data/pathways/putrescine-degradation-ii.yaml | maintained | putrescine-degradation-ii.yaml |
| desferrioxamine-b-biosynthesis | data/pathways/desferrioxamine-b-biosynthesis.yaml | maintained | desferrioxamine-b-biosynthesis.yaml |
| chitin-biosynthesis | data/pathways/chitin-biosynthesis.yaml | maintained | chitin-biosynthesis.yaml |
| staphyloferrin-b-biosynthesis | data/pathways/staphyloferrin-b-biosynthesis.yaml | maintained | staphyloferrin-b-biosynthesis.yaml |
| glutamate-degradation-i | data/pathways/glutamate-degradation-i.yaml | maintained | glutamate-degradation-i.yaml |
| adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i | data/pathways/adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i.yaml | maintained | adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i.yaml |
| lipid-iva-biosynthesis | data/pathways/lipid-iva-biosynthesis.yaml | maintained | lipid-iva-biosynthesis.yaml |
| methanogenesis-from-h2-and-co2 | data/pathways/methanogenesis-from-h2-and-co2.yaml | maintained | methanogenesis-from-h2-and-co2.yaml |
| ethanol-degradation | data/pathways/ethanol-degradation.yaml | maintained | ethanol-degradation.yaml |
| amino-sugar-superpathway | data/pathways/amino-sugar-superpathway.yaml | maintained | amino-sugar-superpathway.yaml |
| calvin-cycle | data/pathways/calvin-cycle.yaml | maintained | calvin-cycle.yaml |
| ergosterol-biosynthesis-i | data/pathways/ergosterol-biosynthesis-i.yaml | maintained | ergosterol-biosynthesis-i.yaml |
| adenine-and-adenosine-salvage-ii | data/pathways/adenine-and-adenosine-salvage-ii.yaml | maintained | adenine-and-adenosine-salvage-ii.yaml |
| d-galacturonate-degradation-i | data/pathways/d-galacturonate-degradation-i.yaml | maintained | d-galacturonate-degradation-i.yaml |
| adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii | data/pathways/adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii.yaml | maintained | adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii.yaml |
| pyridoxal-5-phosphate-biosynthesis-i | data/pathways/pyridoxal-5-phosphate-biosynthesis-i.yaml | maintained | pyridoxal-5-phosphate-biosynthesis-i.yaml |
| 4-aminobutyrate-degradation | data/pathways/4-aminobutyrate-degradation.yaml | maintained | 4-aminobutyrate-degradation.yaml |
| n-acetylglucosamine-degradation-i | data/pathways/n-acetylglucosamine-degradation-i.yaml | maintained | n-acetylglucosamine-degradation-i.yaml |
| benzoate-degradation-i-aerobic | data/pathways/benzoate-degradation-i-aerobic.yaml | maintained | benzoate-degradation-i-aerobic.yaml |
| d-xylose-degradation-i | data/pathways/d-xylose-degradation-i.yaml | maintained | d-xylose-degradation-i.yaml |
| acetogenesis | data/pathways/acetogenesis.yaml | maintained | acetogenesis.yaml |
| spermidine-biosynthesis-and-metabolism-escherichia-coli | data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml | maintained | spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml |
| l-arginine-biosynthesis-ii-acetyl-cycle | data/pathways/l-arginine-biosynthesis-ii-acetyl-cycle.yaml | maintained | l-arginine-biosynthesis-ii-acetyl-cycle.yaml |
| mannosylglycerate-degradation | data/pathways/mannosylglycerate-degradation.yaml | maintained | mannosylglycerate-degradation.yaml |
| glycerol-biosynthesis | data/pathways/glycerol-biosynthesis.yaml | maintained | glycerol-biosynthesis.yaml |
| glutathione-glutaredoxin-redox-reaction | data/pathways/glutathione-glutaredoxin-redox-reaction.yaml | maintained | glutathione-glutaredoxin-redox-reaction.yaml |
| nad-salvage-pathway-i-pnc-vi-cycle | data/pathways/nad-salvage-pathway-i-pnc-vi-cycle.yaml | maintained | nad-salvage-pathway-i-pnc-vi-cycle.yaml |
| gallate-degradation-ii | data/pathways/gallate-degradation-ii.yaml | maintained | gallate-degradation-ii.yaml |
| sulfoquinovose-degradation-i | data/pathways/sulfoquinovose-degradation-i.yaml | maintained | sulfoquinovose-degradation-i.yaml |
| l-rhamnose-degradation-i | data/pathways/l-rhamnose-degradation-i.yaml | maintained | l-rhamnose-degradation-i.yaml |
| threonine-degradation | data/pathways/threonine-degradation.yaml | maintained | threonine-degradation.yaml |
| dtdp-l-rhamnose-biosynthesis | data/pathways/dtdp-l-rhamnose-biosynthesis.yaml | maintained | dtdp-l-rhamnose-biosynthesis.yaml |
| allantoin-degradation-to-ureidoglycolate-i | data/pathways/allantoin-degradation-to-ureidoglycolate-i.yaml | maintained | allantoin-degradation-to-ureidoglycolate-i.yaml |
| carnitine-shuttle | data/pathways/carnitine-shuttle.yaml | maintained | carnitine-shuttle.yaml |
| thiamin-diphosphate-biosynthesis-escherichia-coli | data/pathways/thiamin-diphosphate-biosynthesis-escherichia-coli.yaml | maintained | thiamin-diphosphate-biosynthesis-escherichia-coli.yaml |
| phenylacetate-degradation-i-aerobic | data/pathways/phenylacetate-degradation-i-aerobic.yaml | maintained | phenylacetate-degradation-i-aerobic.yaml |
| l-leucine-biosynthesis | data/pathways/l-leucine-biosynthesis.yaml | maintained | l-leucine-biosynthesis.yaml |
| l-lyxose-degradation | data/pathways/l-lyxose-degradation.yaml | maintained | l-lyxose-degradation.yaml |
| l-asparagine-degradation | data/pathways/l-asparagine-degradation.yaml | maintained | l-asparagine-degradation.yaml |
| tyrosine-biosynthesis | data/pathways/tyrosine-biosynthesis.yaml | maintained | tyrosine-biosynthesis.yaml |
| shikimate-degradation-i | data/pathways/shikimate-degradation-i.yaml | maintained | shikimate-degradation-i.yaml |
| l-arginine-degradation-iv | data/pathways/l-arginine-degradation-iv.yaml | maintained | l-arginine-degradation-iv.yaml |
| pseudouridine-degradation | data/pathways/pseudouridine-degradation.yaml | maintained | pseudouridine-degradation.yaml |
| homogentisate-degradation | data/pathways/homogentisate-degradation.yaml | maintained | homogentisate-degradation.yaml |
| acetate-and-atp-formation-from-acetyl-coa-i | data/pathways/acetate-and-atp-formation-from-acetyl-coa-i.yaml | maintained | acetate-and-atp-formation-from-acetyl-coa-i.yaml |
| isoleucine-degradation | data/pathways/isoleucine-degradation.yaml | maintained | isoleucine-degradation.yaml |
| inosine-5-phosphate-biosynthesis-ii | data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml | maintained | inosine-5-phosphate-biosynthesis-ii.yaml |
| epoxysqualene-biosynthesis | data/pathways/epoxysqualene-biosynthesis.yaml | maintained | epoxysqualene-biosynthesis.yaml |
| nitrate-reduction-viii | data/pathways/nitrate-reduction-viii.yaml | maintained | nitrate-reduction-viii.yaml |
| glycolysis-i-from-glucose-6-phosphate | data/pathways/glycolysis-i-from-glucose-6-phosphate.yaml | maintained | glycolysis-i-from-glucose-6-phosphate.yaml |
| uracil-degradation-iii | data/pathways/uracil-degradation-iii.yaml | maintained | uracil-degradation-iii.yaml |
| bacillibactin-biosynthesis | data/pathways/bacillibactin-biosynthesis.yaml | maintained | bacillibactin-biosynthesis.yaml |
| ectoine-biosynthesis | data/pathways/ectoine-biosynthesis.yaml | maintained | ectoine-biosynthesis.yaml |
| triglyceride-biosynthesis | data/pathways/triglyceride-biosynthesis.yaml | maintained | triglyceride-biosynthesis.yaml |
| nad-salvage-pathway-iv-from-nicotinamide-riboside | data/pathways/nad-salvage-pathway-iv-from-nicotinamide-riboside.yaml | maintained | nad-salvage-pathway-iv-from-nicotinamide-riboside.yaml |
| 7-cyano-7-deazaguanine-biosynthesis | data/pathways/7-cyano-7-deazaguanine-biosynthesis.yaml | maintained | 7-cyano-7-deazaguanine-biosynthesis.yaml |
| polyhydroxybutanoate-biosynthesis | data/pathways/polyhydroxybutanoate-biosynthesis.yaml | maintained | polyhydroxybutanoate-biosynthesis.yaml |
| methylphosphonate-degradation-i | data/pathways/methylphosphonate-degradation-i.yaml | maintained | methylphosphonate-degradation-i.yaml |
| methylglyoxal-degradation-iii | data/pathways/methylglyoxal-degradation-iii.yaml | maintained | methylglyoxal-degradation-iii.yaml |
| phosphatidylinositol-phosphate-biosynthesis | data/pathways/phosphatidylinositol-phosphate-biosynthesis.yaml | maintained | phosphatidylinositol-phosphate-biosynthesis.yaml |
| folate-interconversions | data/pathways/folate-interconversions.yaml | maintained | folate-interconversions.yaml |
| methylerythritol-phosphate-pathway-i | data/pathways/methylerythritol-phosphate-pathway-i.yaml | maintained | methylerythritol-phosphate-pathway-i.yaml |
| methionine-salvage-pathway | data/pathways/methionine-salvage-pathway.yaml | maintained | methionine-salvage-pathway.yaml |
| l-arginine-degradation-ii-ast-pathway | data/pathways/l-arginine-degradation-ii-ast-pathway.yaml | maintained | l-arginine-degradation-ii-ast-pathway.yaml |
| superoxide-radicals-degradation | data/pathways/superoxide-radicals-degradation.yaml | maintained | superoxide-radicals-degradation.yaml |
| thiazole-biosynthesis-i-escherichia-coli | data/pathways/thiazole-biosynthesis-i-escherichia-coli.yaml | maintained | thiazole-biosynthesis-i-escherichia-coli.yaml |
| 2-phenylethanol-biosynthesis | data/pathways/2-phenylethanol-biosynthesis.yaml | maintained | 2-phenylethanol-biosynthesis.yaml |
| tetrapyrrole-biosynthesis | data/pathways/tetrapyrrole-biosynthesis.yaml | maintained | tetrapyrrole-biosynthesis.yaml |
| phenylpropanoate-and-hydroxyphenylpropanoate-degradation | data/pathways/phenylpropanoate-and-hydroxyphenylpropanoate-degradation.yaml | maintained | phenylpropanoate-and-hydroxyphenylpropanoate-degradation.yaml |
| mycobacterium-cysteine-synthesis-from-o-phosphoserine | data/pathways/mycobacterium-cysteine-synthesis-from-o-phosphoserine.yaml | maintained | mycobacterium-cysteine-synthesis-from-o-phosphoserine.yaml |
| urea-degradation-i | data/pathways/urea-degradation-i.yaml | maintained | urea-degradation-i.yaml |
| sulfate-activation-for-sulfonation | data/pathways/sulfate-activation-for-sulfonation.yaml | maintained | sulfate-activation-for-sulfonation.yaml |
| adenosylcobinamide-gdp-salvage-i | data/pathways/adenosylcobinamide-gdp-salvage-i.yaml | maintained | adenosylcobinamide-gdp-salvage-i.yaml |
| pyruvate-fermentation-to-acetoin-iii | data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml | maintained | pyruvate-fermentation-to-acetoin-iii.yaml |
| l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde | data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml | maintained | l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml |
| dicarboxylate-hydroxybutyrate-cycle | data/pathways/dicarboxylate-hydroxybutyrate-cycle.yaml | maintained | dicarboxylate-hydroxybutyrate-cycle.yaml |
| guanosine-ribonucleotides-de-novo-biosynthesis | data/pathways/guanosine-ribonucleotides-de-novo-biosynthesis.yaml | maintained | guanosine-ribonucleotides-de-novo-biosynthesis.yaml |
| ump-biosynthesis-i | data/pathways/ump-biosynthesis-i.yaml | maintained | ump-biosynthesis-i.yaml |
| very-long-chain-fatty-acid-biosynthesis | data/pathways/very-long-chain-fatty-acid-biosynthesis.yaml | maintained | very-long-chain-fatty-acid-biosynthesis.yaml |
| assimilatory-sulfate-reduction | data/pathways/assimilatory-sulfate-reduction.yaml | maintained | assimilatory-sulfate-reduction.yaml |
| phosphatidylcholine-biosynthesis-i | data/pathways/phosphatidylcholine-biosynthesis-i.yaml | maintained | phosphatidylcholine-biosynthesis-i.yaml |
| citrulline-biosynthesis | data/pathways/citrulline-biosynthesis.yaml | maintained | citrulline-biosynthesis.yaml |
| trehalose-biosynthesis-i | data/pathways/trehalose-biosynthesis-i.yaml | maintained | trehalose-biosynthesis-i.yaml |
| l-phenylalanine-biosynthesis-i | data/pathways/l-phenylalanine-biosynthesis-i.yaml | maintained | l-phenylalanine-biosynthesis-i.yaml |
| siroheme-biosynthesis | data/pathways/siroheme-biosynthesis.yaml | maintained | siroheme-biosynthesis.yaml |
| glycogen-catabolism | data/pathways/glycogen-catabolism.yaml | maintained | glycogen-catabolism.yaml |
| glycerol-degradation-v | data/pathways/glycerol-degradation-v.yaml | maintained | glycerol-degradation-v.yaml |
| zymosterol-biosynthesis | data/pathways/zymosterol-biosynthesis.yaml | maintained | zymosterol-biosynthesis.yaml |
| benzoyl-coa-degradation-ii-anaerobic | data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml | maintained | benzoyl-coa-degradation-ii-anaerobic.yaml |
| l-histidine-biosynthesis | data/pathways/l-histidine-biosynthesis.yaml | maintained | l-histidine-biosynthesis.yaml |
| ethanolamine-utilization | data/pathways/ethanolamine-utilization.yaml | maintained | ethanolamine-utilization.yaml |
| 5-aminoimidazole-ribonucleotide-biosynthesis-ii | data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-ii.yaml | maintained | 5-aminoimidazole-ribonucleotide-biosynthesis-ii.yaml |
| ribose-phosphorylation | data/pathways/ribose-phosphorylation.yaml | maintained | ribose-phosphorylation.yaml |
| ppgpp-metabolism | data/pathways/ppgpp-metabolism.yaml | maintained | ppgpp-metabolism.yaml |
| petrobactin-biosynthesis | data/pathways/petrobactin-biosynthesis.yaml | maintained | petrobactin-biosynthesis.yaml |
| tetrahydromonapterin-biosynthesis | data/pathways/tetrahydromonapterin-biosynthesis.yaml | maintained | tetrahydromonapterin-biosynthesis.yaml |
| d-galactarate-degradation-i | data/pathways/d-galactarate-degradation-i.yaml | maintained | d-galactarate-degradation-i.yaml |
| xylose-metabolism | data/pathways/xylose-metabolism.yaml | maintained | xylose-metabolism.yaml |
| methylglyoxal-degradation-iii-escherichia-coli | data/pathways/methylglyoxal-degradation-iii-escherichia-coli.yaml | maintained | methylglyoxal-degradation-iii-escherichia-coli.yaml |
| methylglyoxal-degradation-i | data/pathways/methylglyoxal-degradation-i.yaml | maintained | methylglyoxal-degradation-i.yaml |
| l-carnitine-degradation-i | data/pathways/l-carnitine-degradation-i.yaml | maintained | l-carnitine-degradation-i.yaml |
| adenosine-nucleotides-degradation-ii | data/pathways/adenosine-nucleotides-degradation-ii.yaml | maintained | adenosine-nucleotides-degradation-ii.yaml |
| inositol-phosphate-biosynthesis | data/pathways/inositol-phosphate-biosynthesis.yaml | maintained | inositol-phosphate-biosynthesis.yaml |
| l-isoleucine-biosynthesis-i-from-threonine | data/pathways/l-isoleucine-biosynthesis-i-from-threonine.yaml | maintained | l-isoleucine-biosynthesis-i-from-threonine.yaml |
| mycothiol-biosynthesis | data/pathways/mycothiol-biosynthesis.yaml | maintained | mycothiol-biosynthesis.yaml |
| pyrimidine-ribonucleosides-degradation | data/pathways/pyrimidine-ribonucleosides-degradation.yaml | maintained | pyrimidine-ribonucleosides-degradation.yaml |
| phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway | data/pathways/phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway.yaml | maintained | phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway.yaml |
| allantoin-degradation-iv-anaerobic | data/pathways/allantoin-degradation-iv-anaerobic.yaml | maintained | allantoin-degradation-iv-anaerobic.yaml |
| 3-oxoadipate-degradation | data/pathways/3-oxoadipate-degradation.yaml | maintained | 3-oxoadipate-degradation.yaml |
| myo-inositol-biosynthesis | data/pathways/myo-inositol-biosynthesis.yaml | maintained | myo-inositol-biosynthesis.yaml |
| phenylethylamine-degradation-i | data/pathways/phenylethylamine-degradation-i.yaml | maintained | phenylethylamine-degradation-i.yaml |
| entner-doudoroff-pathway | data/pathways/entner-doudoroff-pathway.yaml | maintained | entner-doudoroff-pathway.yaml |
| fructoselysine-catabolic-process | data/pathways/fructoselysine-catabolic-process.yaml | maintained | fructoselysine-catabolic-process.yaml |
| l-cysteine-biosynthesis-iii-from-l-homocysteine | data/pathways/l-cysteine-biosynthesis-iii-from-l-homocysteine.yaml | maintained | l-cysteine-biosynthesis-iii-from-l-homocysteine.yaml |
| d-arabinose-degradation-i | data/pathways/d-arabinose-degradation-i.yaml | maintained | d-arabinose-degradation-i.yaml |
| mannose-degradation | data/pathways/mannose-degradation.yaml | maintained | mannose-degradation.yaml |
| nad-phosphorylation-and-dephosphorylation | data/pathways/nad-phosphorylation-and-dephosphorylation.yaml | maintained | nad-phosphorylation-and-dephosphorylation.yaml |
| tca-cycle-detailed | data/pathways/tca-cycle-detailed.yaml | maintained | tca-cycle-detailed.yaml |
| glutaryl-coa-degradation | data/pathways/glutaryl-coa-degradation.yaml | maintained | glutaryl-coa-degradation.yaml |
| pyruvate-decarboxylation-to-acetyl-coa | data/pathways/pyruvate-decarboxylation-to-acetyl-coa.yaml | maintained | pyruvate-decarboxylation-to-acetyl-coa.yaml |
| udp-n-acetylglucosamine-biosynthesis | data/pathways/udp-n-acetylglucosamine-biosynthesis.yaml | maintained | udp-n-acetylglucosamine-biosynthesis.yaml |
| coenzyme-a-biosynthesis-i-prokaryotic | data/pathways/coenzyme-a-biosynthesis-i-prokaryotic.yaml | maintained | coenzyme-a-biosynthesis-i-prokaryotic.yaml |
| tetrahydromonapterin-biosynthesis-escherichia-coli | data/pathways/tetrahydromonapterin-biosynthesis-escherichia-coli.yaml | maintained | tetrahydromonapterin-biosynthesis-escherichia-coli.yaml |
| l-homoserine-biosynthesis | data/pathways/l-homoserine-biosynthesis.yaml | maintained | l-homoserine-biosynthesis.yaml |
| l-proline-biosynthesis-i-from-l-glutamate | data/pathways/l-proline-biosynthesis-i-from-l-glutamate.yaml | maintained | l-proline-biosynthesis-i-from-l-glutamate.yaml |
| l-arabinose-degradation-i | data/pathways/l-arabinose-degradation-i.yaml | maintained | l-arabinose-degradation-i.yaml |
| acetoacetate-degradation | data/pathways/acetoacetate-degradation.yaml | maintained | acetoacetate-degradation.yaml |
| methylthiopropanoate-degradation-i | data/pathways/methylthiopropanoate-degradation-i.yaml | maintained | methylthiopropanoate-degradation-i.yaml |
| phospholipids-degradation | data/pathways/phospholipids-degradation.yaml | maintained | phospholipids-degradation.yaml |
| peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways | data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml | maintained | peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml |
| benzoyl-coa-degradation-iii-anaerobic | data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml | maintained | benzoyl-coa-degradation-iii-anaerobic.yaml |
| nicotine-degradation-ii | data/pathways/nicotine-degradation-ii.yaml | maintained | nicotine-degradation-ii.yaml |
| pentose-phosphate-pathway-non-oxidative-branch-ii | data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml | maintained | pentose-phosphate-pathway-non-oxidative-branch-ii.yaml |
| s-adenosyl-l-methionine-cycle-ii | data/pathways/s-adenosyl-l-methionine-cycle-ii.yaml | maintained | s-adenosyl-l-methionine-cycle-ii.yaml |
| hexaprenyl-diphosphate-biosynthesis | data/pathways/hexaprenyl-diphosphate-biosynthesis.yaml | maintained | hexaprenyl-diphosphate-biosynthesis.yaml |
| pyridoxal-5-phosphate-salvage-i | data/pathways/pyridoxal-5-phosphate-salvage-i.yaml | maintained | pyridoxal-5-phosphate-salvage-i.yaml |
| conversion-of-succinate-to-propanoate-escherichia-coli | data/pathways/conversion-of-succinate-to-propanoate-escherichia-coli.yaml | maintained | conversion-of-succinate-to-propanoate-escherichia-coli.yaml |
| riboneogenesis | data/pathways/riboneogenesis.yaml | maintained | riboneogenesis.yaml |
| l-tyrosine-biosynthesis-i | data/pathways/l-tyrosine-biosynthesis-i.yaml | maintained | l-tyrosine-biosynthesis-i.yaml |
| aerobic-glycerol-degradation | data/pathways/aerobic-glycerol-degradation.yaml | maintained | aerobic-glycerol-degradation.yaml |
| pyruvate-to-cytochrome-bd-oxidase-electron-transfer | data/pathways/pyruvate-to-cytochrome-bd-oxidase-electron-transfer.yaml | maintained | pyruvate-to-cytochrome-bd-oxidase-electron-transfer.yaml |
| mycobacterium-sulfate-assimilation | data/pathways/mycobacterium-sulfate-assimilation.yaml | maintained | mycobacterium-sulfate-assimilation.yaml |
| methanogenesis-from-acetate | data/pathways/methanogenesis-from-acetate.yaml | maintained | methanogenesis-from-acetate.yaml |
| l-threonine-degradation-iii | data/pathways/l-threonine-degradation-iii.yaml | maintained | l-threonine-degradation-iii.yaml |
| thiamine-diphosphate-biosynthesis-i | data/pathways/thiamine-diphosphate-biosynthesis-i.yaml | maintained | thiamine-diphosphate-biosynthesis-i.yaml |
| gluconeogenesis-i | data/pathways/gluconeogenesis-i.yaml | maintained | gluconeogenesis-i.yaml |
| fructoselysine-and-psicoselysine-degradation-escherichia-coli | data/pathways/fructoselysine-and-psicoselysine-degradation-escherichia-coli.yaml | maintained | fructoselysine-and-psicoselysine-degradation-escherichia-coli.yaml |
| s-adenosyl-l-methionine-cycle-i | data/pathways/s-adenosyl-l-methionine-cycle-i.yaml | maintained | s-adenosyl-l-methionine-cycle-i.yaml |
| aspartate-biosynthesis | data/pathways/aspartate-biosynthesis.yaml | maintained | aspartate-biosynthesis.yaml |
| guanine-and-guanosine-salvage | data/pathways/guanine-and-guanosine-salvage.yaml | maintained | guanine-and-guanosine-salvage.yaml |
| l-proline-degradation | data/pathways/l-proline-degradation.yaml | maintained | l-proline-degradation.yaml |
| succinate-to-propanoate | data/pathways/succinate-to-propanoate.yaml | maintained | succinate-to-propanoate.yaml |
| beta-alanine-biosynthesis-iv | data/pathways/beta-alanine-biosynthesis-iv.yaml | maintained | beta-alanine-biosynthesis-iv.yaml |
| periplasmic-nad-degradation | data/pathways/periplasmic-nad-degradation.yaml | maintained | periplasmic-nad-degradation.yaml |
| curcumin-degradation-escherichia-coli | data/pathways/curcumin-degradation-escherichia-coli.yaml | maintained | curcumin-degradation-escherichia-coli.yaml |
| linearmycin-biosynthetic-gene-cluster | data/pathways/linearmycin-biosynthetic-gene-cluster.yaml | maintained | linearmycin-biosynthetic-gene-cluster.yaml |
| 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i | data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml | maintained | 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml |
| biotin-biosynthesis-i | data/pathways/biotin-biosynthesis-i.yaml | maintained | biotin-biosynthesis-i.yaml |
| l-lysine-biosynthesis-i | data/pathways/l-lysine-biosynthesis-i.yaml | maintained | l-lysine-biosynthesis-i.yaml |
| l-valine-biosynthesis | data/pathways/l-valine-biosynthesis.yaml | maintained | l-valine-biosynthesis.yaml |
| l-ornithine-biosynthesis-i | data/pathways/l-ornithine-biosynthesis-i.yaml | maintained | l-ornithine-biosynthesis-i.yaml |
| phosphopantothenate-biosynthesis-i | data/pathways/phosphopantothenate-biosynthesis-i.yaml | maintained | phosphopantothenate-biosynthesis-i.yaml |
| s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii | data/pathways/s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii.yaml | maintained | s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii.yaml |
| glutathione-degradation | data/pathways/glutathione-degradation.yaml | maintained | glutathione-degradation.yaml |
| 5-prime-deoxyadenosine-degradation-ii | data/pathways/5-prime-deoxyadenosine-degradation-ii.yaml | maintained | 5-prime-deoxyadenosine-degradation-ii.yaml |
| methylglyoxal-catabolism | data/pathways/methylglyoxal-catabolism.yaml | maintained | methylglyoxal-catabolism.yaml |
| l-fucose-degradation-i | data/pathways/l-fucose-degradation-i.yaml | maintained | l-fucose-degradation-i.yaml |
| mycobacterium-trehalose-biosynthesis | data/pathways/mycobacterium-trehalose-biosynthesis.yaml | maintained | mycobacterium-trehalose-biosynthesis.yaml |
| chromobacterium-violaceum-violacein-biosynthetic-gene-cluster | data/pathways/chromobacterium-violaceum-violacein-biosynthetic-gene-cluster.yaml | maintained | chromobacterium-violaceum-violacein-biosynthetic-gene-cluster.yaml |
| data/identifier_authorities/ontology.json | data/identifier_authorities/ontology.json | source | ontology.json |
| data/identifier_authorities/sources.json | data/identifier_authorities/sources.json | source | sources.json |
| docs/CAUSAL_GRAPHS.md | docs/CAUSAL_GRAPHS.md | maintained | CAUSAL_GRAPHS.md |
| docs/IDENTIFIERS.md | docs/IDENTIFIERS.md | maintained | IDENTIFIERS.md |
| research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json | research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json | source | acetoacetate-bacteria-curation.json |
| scripts/build_source_identifier_snapshot.py | scripts/build_source_identifier_snapshot.py | maintained | build_source_identifier_snapshot.py |
| src/pathwaymech/assets/pathway-network.css | src/pathwaymech/assets/pathway-network.css | maintained | pathway-network.css |
| src/pathwaymech/assets/pathway-network.js | src/pathwaymech/assets/pathway-network.js | maintained | pathway-network.js |
| src/pathwaymech/biocyc_aceto_activity.py | src/pathwaymech/biocyc_aceto_activity.py | maintained | biocyc_aceto_activity.py |
| src/pathwaymech/cli.py | src/pathwaymech/cli.py | maintained | cli.py |
| src/pathwaymech/graph_view.py | src/pathwaymech/graph_view.py | maintained | graph_view.py |
| src/pathwaymech/kgx.py | src/pathwaymech/kgx.py | maintained | kgx.py |
| src/pathwaymech/reaction_mechanisms.py | src/pathwaymech/reaction_mechanisms.py | maintained | reaction_mechanisms.py |
| src/pathwaymech/schema.py | src/pathwaymech/schema.py | maintained | schema.py |
| src/pathwaymech/schema/pathwaymech.yaml | src/pathwaymech/schema/pathwaymech.yaml | maintained | pathwaymech.yaml |
| tests/graph_interaction_harness.cjs | tests/graph_interaction_harness.cjs | maintained | graph_interaction_harness.cjs |
| tests/test_aceto_activity_authority.py | tests/test_aceto_activity_authority.py | maintained | test_aceto_activity_authority.py |
| tests/test_ecocyc_identifier_authority.py | tests/test_ecocyc_identifier_authority.py | maintained | test_ecocyc_identifier_authority.py |
| tests/test_folate_inositol_chemistry.py | tests/test_folate_inositol_chemistry.py | maintained | test_folate_inositol_chemistry.py |
| tests/test_kgx_export.py | tests/test_kgx_export.py | maintained | test_kgx_export.py |
| tests/test_linkml_schema.py | tests/test_linkml_schema.py | maintained | test_linkml_schema.py |
| tests/test_mechanism_quantity_changes.py | tests/test_mechanism_quantity_changes.py | maintained | test_mechanism_quantity_changes.py |
| tests/test_ncbi_gene_identifier_authority.py | tests/test_ncbi_gene_identifier_authority.py | maintained | test_ncbi_gene_identifier_authority.py |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| pytest | passed | True | l-lysine-biosynthesis-iv, l-methionine-biosynthesis-i, adenine-and-adenosine-salvage-iii, d-glucarate-degradation-i, fructoselysine-and-psicoselysine-degradation, trehalose-biosynthesis-i-escherichia-coli, l-serine-biosynthesis-i, spermine-biosynthesis, sulfoquinovose-degradation-ii, staphyloferrin-a-biosynthesis, citrate-lyase-activation, fatty-acid-oxidation-pathway, ethylene-glycol-degradation, galactose-degradation, nad-de-novo-biosynthesis-i-from-aspartate, phosphatidylethanolamine-biosynthesis-i, l-asparagine-biosynthesis-i, phenylalanine-biosynthesis, pyrimidine-deoxyribonucleosides-degradation, adenine-and-adenosine-salvage-i, l-cysteine-biosynthesis-i, l-threonine-biosynthesis, sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster, sphingolipid-biosynthesis-yeast, myxochelin-a-and-b-biosynthesis, phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway, ethylmalonyl-coa-pathway, nad-salvage-pathway-v, glyoxylate-cycle, phospholipid-biosynthesis-ii-kennedy-pathway, homocysteine-and-cysteine-interconversion, protocatechuate-meta-cleavage, ergothioneine-biosynthesis-i, mycothiol-catabolism, adp-l-glycero-beta-d-manno-heptose-biosynthesis, cyanate-degradation, salvage-pathways-of-pyrimidine-ribonucleotides, mevalonate-pathway, fatty-acid-elongation, inosine-5-phosphate-biosynthesis-i, glyoxylate-assimilation, quinate-degradation-i, glycine-cleavage, catechol-degradation-ii, 4-aminobenzoate-biosynthesis-i, tetrahydrofolate-biosynthesis, 2-aminoethylphosphonate-catabolic-process, palmitoleate-biosynthesis, thiamine-biosynthesis, sedoheptulose-bisphosphate-bypass, catechol-degradation-to-beta-ketoadipate, gentisate-degradation-i, flavin-biosynthesis-i, adenosine-ribonucleotides-de-novo-biosynthesis, superpathway-of-menaquinol-8-biosynthesis-i, trans-trans-farnesyl-diphosphate-biosynthesis, glutathione-biosynthesis, phenylethylamine-degradation-ii, aerobactin-biosynthesis, 5-prime-deoxyadenosine-degradation-i, ubiquinol-6-biosynthesis-from-4-hydroxybenzoate, hydroxypropionate-hydroxybutyrate-cycle, l-tryptophan-biosynthesis, quinate-degradation-ii, utp-and-ctp-de-novo-biosynthesis, 2-methylcitrate-cycle-i, carbon-fixation-by-3-hydroxypropionate-cycle, 2-3-dihydroxybenzoate-biosynthesis, l-arginine-degradation-v, spermidine-biosynthesis-i, oxalate-catabolic-process, curcumin-degradation, gallate-degradation-i, l-tyrosine-degradation-iii, l-arginine-biosynthesis-i, pyochelin-biosynthesis, 5-aminoimidazole-ribonucleotide-biosynthesis-i, formaldehyde-oxidation-ii-glutathione-dependent, nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde, guanine-and-guanosine-salvage-escherichia-coli, pentose-phosphate-pathway-non-oxidative-branch-i, shikimate-degradation-ii, l-homocysteine-biosynthesis, l-ara4n-modified-lipid-a-biosynthesis, allantoin-degradation-to-glyoxylate-i, protocatechuate-para-cleavage, valine-degradation, benzoyl-coa-degradation-i-aerobic, cysteine-biosynthesis-from-serine-escherichia-coli, purine-deoxyribonucleosides-degradation, chorismate-biosynthesis-i, pyrimidine-deoxyribonucleotide-salvage, allantoin-degradation-to-glyoxylate-iii, thioredoxin-pathway, catechol-degradation-iii, pentose-phosphate-pathway-oxidative-branch-i, baesr-two-component-signal-transduction, oleate-biosynthesis, tryptophan-degradation, phospholipid-biosynthesis, protocatechuate-ortho-cleavage, adenine-and-adenosine-salvage-i-escherichia-coli, mycobacterium-cysteine-synthesis-from-o-acetylserine, dolichyl-phosphate-d-mannose-biosynthesis, nitrate-reduction-i-denitrification, heme-biosynthesis-i-aerobic, molybdenum-cofactor-biosynthesis, d-galactonate-degradation, lipoate-biosynthesis-and-incorporation-i, catechol-degradation-i, actinorhodin-biosynthetic-gene-cluster, leucine-degradation, isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli, threonine-biosynthesis-from-aspartate-escherichia-coli, l-ascorbate-degradation-i, dolichyl-glucosyl-phosphate-biosynthesis, putrescine-degradation-ii, desferrioxamine-b-biosynthesis, chitin-biosynthesis, staphyloferrin-b-biosynthesis, glutamate-degradation-i, adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i, lipid-iva-biosynthesis, methanogenesis-from-h2-and-co2, ethanol-degradation, amino-sugar-superpathway, calvin-cycle, ergosterol-biosynthesis-i, adenine-and-adenosine-salvage-ii, d-galacturonate-degradation-i, adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii, pyridoxal-5-phosphate-biosynthesis-i, 4-aminobutyrate-degradation, n-acetylglucosamine-degradation-i, benzoate-degradation-i-aerobic, d-xylose-degradation-i, acetogenesis, spermidine-biosynthesis-and-metabolism-escherichia-coli, l-arginine-biosynthesis-ii-acetyl-cycle, mannosylglycerate-degradation, glycerol-biosynthesis, glutathione-glutaredoxin-redox-reaction, nad-salvage-pathway-i-pnc-vi-cycle, gallate-degradation-ii, sulfoquinovose-degradation-i, l-rhamnose-degradation-i, threonine-degradation, dtdp-l-rhamnose-biosynthesis, allantoin-degradation-to-ureidoglycolate-i, carnitine-shuttle, thiamin-diphosphate-biosynthesis-escherichia-coli, phenylacetate-degradation-i-aerobic, l-leucine-biosynthesis, l-lyxose-degradation, l-asparagine-degradation, tyrosine-biosynthesis, shikimate-degradation-i, l-arginine-degradation-iv, pseudouridine-degradation, homogentisate-degradation, acetate-and-atp-formation-from-acetyl-coa-i, isoleucine-degradation, inosine-5-phosphate-biosynthesis-ii, epoxysqualene-biosynthesis, nitrate-reduction-viii, glycolysis-i-from-glucose-6-phosphate, uracil-degradation-iii, bacillibactin-biosynthesis, ectoine-biosynthesis, triglyceride-biosynthesis, nad-salvage-pathway-iv-from-nicotinamide-riboside, 7-cyano-7-deazaguanine-biosynthesis, polyhydroxybutanoate-biosynthesis, methylphosphonate-degradation-i, methylglyoxal-degradation-iii, phosphatidylinositol-phosphate-biosynthesis, folate-interconversions, methylerythritol-phosphate-pathway-i, methionine-salvage-pathway, l-arginine-degradation-ii-ast-pathway, superoxide-radicals-degradation, thiazole-biosynthesis-i-escherichia-coli, 2-phenylethanol-biosynthesis, tetrapyrrole-biosynthesis, phenylpropanoate-and-hydroxyphenylpropanoate-degradation, mycobacterium-cysteine-synthesis-from-o-phosphoserine, urea-degradation-i, sulfate-activation-for-sulfonation, adenosylcobinamide-gdp-salvage-i, pyruvate-fermentation-to-acetoin-iii, l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde, dicarboxylate-hydroxybutyrate-cycle, guanosine-ribonucleotides-de-novo-biosynthesis, ump-biosynthesis-i, very-long-chain-fatty-acid-biosynthesis, assimilatory-sulfate-reduction, phosphatidylcholine-biosynthesis-i, citrulline-biosynthesis, trehalose-biosynthesis-i, l-phenylalanine-biosynthesis-i, siroheme-biosynthesis, glycogen-catabolism, glycerol-degradation-v, zymosterol-biosynthesis, benzoyl-coa-degradation-ii-anaerobic, l-histidine-biosynthesis, ethanolamine-utilization, 5-aminoimidazole-ribonucleotide-biosynthesis-ii, ribose-phosphorylation, ppgpp-metabolism, petrobactin-biosynthesis, tetrahydromonapterin-biosynthesis, d-galactarate-degradation-i, xylose-metabolism, methylglyoxal-degradation-iii-escherichia-coli, methylglyoxal-degradation-i, l-carnitine-degradation-i, adenosine-nucleotides-degradation-ii, inositol-phosphate-biosynthesis, l-isoleucine-biosynthesis-i-from-threonine, mycothiol-biosynthesis, pyrimidine-ribonucleosides-degradation, phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway, allantoin-degradation-iv-anaerobic, 3-oxoadipate-degradation, myo-inositol-biosynthesis, phenylethylamine-degradation-i, entner-doudoroff-pathway, fructoselysine-catabolic-process, l-cysteine-biosynthesis-iii-from-l-homocysteine, d-arabinose-degradation-i, mannose-degradation, nad-phosphorylation-and-dephosphorylation, tca-cycle-detailed, glutaryl-coa-degradation, pyruvate-decarboxylation-to-acetyl-coa, udp-n-acetylglucosamine-biosynthesis, coenzyme-a-biosynthesis-i-prokaryotic, tetrahydromonapterin-biosynthesis-escherichia-coli, l-homoserine-biosynthesis, l-proline-biosynthesis-i-from-l-glutamate, l-arabinose-degradation-i, acetoacetate-degradation, methylthiopropanoate-degradation-i, phospholipids-degradation, peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways, benzoyl-coa-degradation-iii-anaerobic, nicotine-degradation-ii, pentose-phosphate-pathway-non-oxidative-branch-ii, s-adenosyl-l-methionine-cycle-ii, hexaprenyl-diphosphate-biosynthesis, pyridoxal-5-phosphate-salvage-i, conversion-of-succinate-to-propanoate-escherichia-coli, riboneogenesis, l-tyrosine-biosynthesis-i, aerobic-glycerol-degradation, pyruvate-to-cytochrome-bd-oxidase-electron-transfer, mycobacterium-sulfate-assimilation, methanogenesis-from-acetate, l-threonine-degradation-iii, thiamine-diphosphate-biosynthesis-i, gluconeogenesis-i, fructoselysine-and-psicoselysine-degradation-escherichia-coli, s-adenosyl-l-methionine-cycle-i, aspartate-biosynthesis, guanine-and-guanosine-salvage, l-proline-degradation, succinate-to-propanoate, beta-alanine-biosynthesis-iv, periplasmic-nad-degradation, curcumin-degradation-escherichia-coli, linearmycin-biosynthetic-gene-cluster, 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i, biotin-biosynthesis-i, l-lysine-biosynthesis-i, l-valine-biosynthesis, l-ornithine-biosynthesis-i, phosphopantothenate-biosynthesis-i, s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii, glutathione-degradation, 5-prime-deoxyadenosine-degradation-ii, methylglyoxal-catabolism, l-fucose-degradation-i, mycobacterium-trehalose-biosynthesis, chromobacterium-violaceum-violacein-biosynthetic-gene-cluster, data/identifier_authorities/ontology.json, data/identifier_authorities/sources.json, docs/CAUSAL_GRAPHS.md, docs/IDENTIFIERS.md, research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json, scripts/build_source_identifier_snapshot.py, src/pathwaymech/assets/pathway-network.css, src/pathwaymech/assets/pathway-network.js, src/pathwaymech/biocyc_aceto_activity.py, src/pathwaymech/cli.py, src/pathwaymech/graph_view.py, src/pathwaymech/kgx.py, src/pathwaymech/reaction_mechanisms.py, src/pathwaymech/schema.py, src/pathwaymech/schema/pathwaymech.yaml, tests/graph_interaction_harness.cjs, tests/test_aceto_activity_authority.py, tests/test_ecocyc_identifier_authority.py, tests/test_folate_inositol_chemistry.py, tests/test_kgx_export.py, tests/test_linkml_schema.py, tests/test_mechanism_quantity_changes.py, tests/test_ncbi_gene_identifier_authority.py | All 8,528 collected tests accounted for. 8,525 passed, three skipped, zero failures. |
| validate | passed | True | l-lysine-biosynthesis-iv, l-methionine-biosynthesis-i, adenine-and-adenosine-salvage-iii, d-glucarate-degradation-i, fructoselysine-and-psicoselysine-degradation, trehalose-biosynthesis-i-escherichia-coli, l-serine-biosynthesis-i, spermine-biosynthesis, sulfoquinovose-degradation-ii, staphyloferrin-a-biosynthesis, citrate-lyase-activation, fatty-acid-oxidation-pathway, ethylene-glycol-degradation, galactose-degradation, nad-de-novo-biosynthesis-i-from-aspartate, phosphatidylethanolamine-biosynthesis-i, l-asparagine-biosynthesis-i, phenylalanine-biosynthesis, pyrimidine-deoxyribonucleosides-degradation, adenine-and-adenosine-salvage-i, l-cysteine-biosynthesis-i, l-threonine-biosynthesis, sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster, sphingolipid-biosynthesis-yeast, myxochelin-a-and-b-biosynthesis, phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway, ethylmalonyl-coa-pathway, nad-salvage-pathway-v, glyoxylate-cycle, phospholipid-biosynthesis-ii-kennedy-pathway, homocysteine-and-cysteine-interconversion, protocatechuate-meta-cleavage, ergothioneine-biosynthesis-i, mycothiol-catabolism, adp-l-glycero-beta-d-manno-heptose-biosynthesis, cyanate-degradation, salvage-pathways-of-pyrimidine-ribonucleotides, mevalonate-pathway, fatty-acid-elongation, inosine-5-phosphate-biosynthesis-i, glyoxylate-assimilation, quinate-degradation-i, glycine-cleavage, catechol-degradation-ii, 4-aminobenzoate-biosynthesis-i, tetrahydrofolate-biosynthesis, 2-aminoethylphosphonate-catabolic-process, palmitoleate-biosynthesis, thiamine-biosynthesis, sedoheptulose-bisphosphate-bypass, catechol-degradation-to-beta-ketoadipate, gentisate-degradation-i, flavin-biosynthesis-i, adenosine-ribonucleotides-de-novo-biosynthesis, superpathway-of-menaquinol-8-biosynthesis-i, trans-trans-farnesyl-diphosphate-biosynthesis, glutathione-biosynthesis, phenylethylamine-degradation-ii, aerobactin-biosynthesis, 5-prime-deoxyadenosine-degradation-i, ubiquinol-6-biosynthesis-from-4-hydroxybenzoate, hydroxypropionate-hydroxybutyrate-cycle, l-tryptophan-biosynthesis, quinate-degradation-ii, utp-and-ctp-de-novo-biosynthesis, 2-methylcitrate-cycle-i, carbon-fixation-by-3-hydroxypropionate-cycle, 2-3-dihydroxybenzoate-biosynthesis, l-arginine-degradation-v, spermidine-biosynthesis-i, oxalate-catabolic-process, curcumin-degradation, gallate-degradation-i, l-tyrosine-degradation-iii, l-arginine-biosynthesis-i, pyochelin-biosynthesis, 5-aminoimidazole-ribonucleotide-biosynthesis-i, formaldehyde-oxidation-ii-glutathione-dependent, nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde, guanine-and-guanosine-salvage-escherichia-coli, pentose-phosphate-pathway-non-oxidative-branch-i, shikimate-degradation-ii, l-homocysteine-biosynthesis, l-ara4n-modified-lipid-a-biosynthesis, allantoin-degradation-to-glyoxylate-i, protocatechuate-para-cleavage, valine-degradation, benzoyl-coa-degradation-i-aerobic, cysteine-biosynthesis-from-serine-escherichia-coli, purine-deoxyribonucleosides-degradation, chorismate-biosynthesis-i, pyrimidine-deoxyribonucleotide-salvage, allantoin-degradation-to-glyoxylate-iii, thioredoxin-pathway, catechol-degradation-iii, pentose-phosphate-pathway-oxidative-branch-i, baesr-two-component-signal-transduction, oleate-biosynthesis, tryptophan-degradation, phospholipid-biosynthesis, protocatechuate-ortho-cleavage, adenine-and-adenosine-salvage-i-escherichia-coli, mycobacterium-cysteine-synthesis-from-o-acetylserine, dolichyl-phosphate-d-mannose-biosynthesis, nitrate-reduction-i-denitrification, heme-biosynthesis-i-aerobic, molybdenum-cofactor-biosynthesis, d-galactonate-degradation, lipoate-biosynthesis-and-incorporation-i, catechol-degradation-i, actinorhodin-biosynthetic-gene-cluster, leucine-degradation, isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli, threonine-biosynthesis-from-aspartate-escherichia-coli, l-ascorbate-degradation-i, dolichyl-glucosyl-phosphate-biosynthesis, putrescine-degradation-ii, desferrioxamine-b-biosynthesis, chitin-biosynthesis, staphyloferrin-b-biosynthesis, glutamate-degradation-i, adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i, lipid-iva-biosynthesis, methanogenesis-from-h2-and-co2, ethanol-degradation, amino-sugar-superpathway, calvin-cycle, ergosterol-biosynthesis-i, adenine-and-adenosine-salvage-ii, d-galacturonate-degradation-i, adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii, pyridoxal-5-phosphate-biosynthesis-i, 4-aminobutyrate-degradation, n-acetylglucosamine-degradation-i, benzoate-degradation-i-aerobic, d-xylose-degradation-i, acetogenesis, spermidine-biosynthesis-and-metabolism-escherichia-coli, l-arginine-biosynthesis-ii-acetyl-cycle, mannosylglycerate-degradation, glycerol-biosynthesis, glutathione-glutaredoxin-redox-reaction, nad-salvage-pathway-i-pnc-vi-cycle, gallate-degradation-ii, sulfoquinovose-degradation-i, l-rhamnose-degradation-i, threonine-degradation, dtdp-l-rhamnose-biosynthesis, allantoin-degradation-to-ureidoglycolate-i, carnitine-shuttle, thiamin-diphosphate-biosynthesis-escherichia-coli, phenylacetate-degradation-i-aerobic, l-leucine-biosynthesis, l-lyxose-degradation, l-asparagine-degradation, tyrosine-biosynthesis, shikimate-degradation-i, l-arginine-degradation-iv, pseudouridine-degradation, homogentisate-degradation, acetate-and-atp-formation-from-acetyl-coa-i, isoleucine-degradation, inosine-5-phosphate-biosynthesis-ii, epoxysqualene-biosynthesis, nitrate-reduction-viii, glycolysis-i-from-glucose-6-phosphate, uracil-degradation-iii, bacillibactin-biosynthesis, ectoine-biosynthesis, triglyceride-biosynthesis, nad-salvage-pathway-iv-from-nicotinamide-riboside, 7-cyano-7-deazaguanine-biosynthesis, polyhydroxybutanoate-biosynthesis, methylphosphonate-degradation-i, methylglyoxal-degradation-iii, phosphatidylinositol-phosphate-biosynthesis, folate-interconversions, methylerythritol-phosphate-pathway-i, methionine-salvage-pathway, l-arginine-degradation-ii-ast-pathway, superoxide-radicals-degradation, thiazole-biosynthesis-i-escherichia-coli, 2-phenylethanol-biosynthesis, tetrapyrrole-biosynthesis, phenylpropanoate-and-hydroxyphenylpropanoate-degradation, mycobacterium-cysteine-synthesis-from-o-phosphoserine, urea-degradation-i, sulfate-activation-for-sulfonation, adenosylcobinamide-gdp-salvage-i, pyruvate-fermentation-to-acetoin-iii, l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde, dicarboxylate-hydroxybutyrate-cycle, guanosine-ribonucleotides-de-novo-biosynthesis, ump-biosynthesis-i, very-long-chain-fatty-acid-biosynthesis, assimilatory-sulfate-reduction, phosphatidylcholine-biosynthesis-i, citrulline-biosynthesis, trehalose-biosynthesis-i, l-phenylalanine-biosynthesis-i, siroheme-biosynthesis, glycogen-catabolism, glycerol-degradation-v, zymosterol-biosynthesis, benzoyl-coa-degradation-ii-anaerobic, l-histidine-biosynthesis, ethanolamine-utilization, 5-aminoimidazole-ribonucleotide-biosynthesis-ii, ribose-phosphorylation, ppgpp-metabolism, petrobactin-biosynthesis, tetrahydromonapterin-biosynthesis, d-galactarate-degradation-i, xylose-metabolism, methylglyoxal-degradation-iii-escherichia-coli, methylglyoxal-degradation-i, l-carnitine-degradation-i, adenosine-nucleotides-degradation-ii, inositol-phosphate-biosynthesis, l-isoleucine-biosynthesis-i-from-threonine, mycothiol-biosynthesis, pyrimidine-ribonucleosides-degradation, phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway, allantoin-degradation-iv-anaerobic, 3-oxoadipate-degradation, myo-inositol-biosynthesis, phenylethylamine-degradation-i, entner-doudoroff-pathway, fructoselysine-catabolic-process, l-cysteine-biosynthesis-iii-from-l-homocysteine, d-arabinose-degradation-i, mannose-degradation, nad-phosphorylation-and-dephosphorylation, tca-cycle-detailed, glutaryl-coa-degradation, pyruvate-decarboxylation-to-acetyl-coa, udp-n-acetylglucosamine-biosynthesis, coenzyme-a-biosynthesis-i-prokaryotic, tetrahydromonapterin-biosynthesis-escherichia-coli, l-homoserine-biosynthesis, l-proline-biosynthesis-i-from-l-glutamate, l-arabinose-degradation-i, acetoacetate-degradation, methylthiopropanoate-degradation-i, phospholipids-degradation, peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways, benzoyl-coa-degradation-iii-anaerobic, nicotine-degradation-ii, pentose-phosphate-pathway-non-oxidative-branch-ii, s-adenosyl-l-methionine-cycle-ii, hexaprenyl-diphosphate-biosynthesis, pyridoxal-5-phosphate-salvage-i, conversion-of-succinate-to-propanoate-escherichia-coli, riboneogenesis, l-tyrosine-biosynthesis-i, aerobic-glycerol-degradation, pyruvate-to-cytochrome-bd-oxidase-electron-transfer, mycobacterium-sulfate-assimilation, methanogenesis-from-acetate, l-threonine-degradation-iii, thiamine-diphosphate-biosynthesis-i, gluconeogenesis-i, fructoselysine-and-psicoselysine-degradation-escherichia-coli, s-adenosyl-l-methionine-cycle-i, aspartate-biosynthesis, guanine-and-guanosine-salvage, l-proline-degradation, succinate-to-propanoate, beta-alanine-biosynthesis-iv, periplasmic-nad-degradation, curcumin-degradation-escherichia-coli, linearmycin-biosynthetic-gene-cluster, 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i, biotin-biosynthesis-i, l-lysine-biosynthesis-i, l-valine-biosynthesis, l-ornithine-biosynthesis-i, phosphopantothenate-biosynthesis-i, s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii, glutathione-degradation, 5-prime-deoxyadenosine-degradation-ii, methylglyoxal-catabolism, l-fucose-degradation-i, mycobacterium-trehalose-biosynthesis, chromobacterium-violaceum-violacein-biosynthetic-gene-cluster, data/identifier_authorities/ontology.json, data/identifier_authorities/sources.json, docs/CAUSAL_GRAPHS.md, docs/IDENTIFIERS.md, research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json, scripts/build_source_identifier_snapshot.py, src/pathwaymech/assets/pathway-network.css, src/pathwaymech/assets/pathway-network.js, src/pathwaymech/biocyc_aceto_activity.py, src/pathwaymech/cli.py, src/pathwaymech/graph_view.py, src/pathwaymech/kgx.py, src/pathwaymech/reaction_mechanisms.py, src/pathwaymech/schema.py, src/pathwaymech/schema/pathwaymech.yaml, tests/graph_interaction_harness.cjs, tests/test_aceto_activity_authority.py, tests/test_ecocyc_identifier_authority.py, tests/test_folate_inositol_chemistry.py, tests/test_kgx_export.py, tests/test_linkml_schema.py, tests/test_mechanism_quantity_changes.py, tests/test_ncbi_gene_identifier_authority.py | 330 records passed, including identifier and page checks. Checked 72,017 evidence blocks and 1,800 history records. |
| lint | passed | True | l-lysine-biosynthesis-iv, l-methionine-biosynthesis-i, adenine-and-adenosine-salvage-iii, d-glucarate-degradation-i, fructoselysine-and-psicoselysine-degradation, trehalose-biosynthesis-i-escherichia-coli, l-serine-biosynthesis-i, spermine-biosynthesis, sulfoquinovose-degradation-ii, staphyloferrin-a-biosynthesis, citrate-lyase-activation, fatty-acid-oxidation-pathway, ethylene-glycol-degradation, galactose-degradation, nad-de-novo-biosynthesis-i-from-aspartate, phosphatidylethanolamine-biosynthesis-i, l-asparagine-biosynthesis-i, phenylalanine-biosynthesis, pyrimidine-deoxyribonucleosides-degradation, adenine-and-adenosine-salvage-i, l-cysteine-biosynthesis-i, l-threonine-biosynthesis, sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster, sphingolipid-biosynthesis-yeast, myxochelin-a-and-b-biosynthesis, phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway, ethylmalonyl-coa-pathway, nad-salvage-pathway-v, glyoxylate-cycle, phospholipid-biosynthesis-ii-kennedy-pathway, homocysteine-and-cysteine-interconversion, protocatechuate-meta-cleavage, ergothioneine-biosynthesis-i, mycothiol-catabolism, adp-l-glycero-beta-d-manno-heptose-biosynthesis, cyanate-degradation, salvage-pathways-of-pyrimidine-ribonucleotides, mevalonate-pathway, fatty-acid-elongation, inosine-5-phosphate-biosynthesis-i, glyoxylate-assimilation, quinate-degradation-i, glycine-cleavage, catechol-degradation-ii, 4-aminobenzoate-biosynthesis-i, tetrahydrofolate-biosynthesis, 2-aminoethylphosphonate-catabolic-process, palmitoleate-biosynthesis, thiamine-biosynthesis, sedoheptulose-bisphosphate-bypass, catechol-degradation-to-beta-ketoadipate, gentisate-degradation-i, flavin-biosynthesis-i, adenosine-ribonucleotides-de-novo-biosynthesis, superpathway-of-menaquinol-8-biosynthesis-i, trans-trans-farnesyl-diphosphate-biosynthesis, glutathione-biosynthesis, phenylethylamine-degradation-ii, aerobactin-biosynthesis, 5-prime-deoxyadenosine-degradation-i, ubiquinol-6-biosynthesis-from-4-hydroxybenzoate, hydroxypropionate-hydroxybutyrate-cycle, l-tryptophan-biosynthesis, quinate-degradation-ii, utp-and-ctp-de-novo-biosynthesis, 2-methylcitrate-cycle-i, carbon-fixation-by-3-hydroxypropionate-cycle, 2-3-dihydroxybenzoate-biosynthesis, l-arginine-degradation-v, spermidine-biosynthesis-i, oxalate-catabolic-process, curcumin-degradation, gallate-degradation-i, l-tyrosine-degradation-iii, l-arginine-biosynthesis-i, pyochelin-biosynthesis, 5-aminoimidazole-ribonucleotide-biosynthesis-i, formaldehyde-oxidation-ii-glutathione-dependent, nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde, guanine-and-guanosine-salvage-escherichia-coli, pentose-phosphate-pathway-non-oxidative-branch-i, shikimate-degradation-ii, l-homocysteine-biosynthesis, l-ara4n-modified-lipid-a-biosynthesis, allantoin-degradation-to-glyoxylate-i, protocatechuate-para-cleavage, valine-degradation, benzoyl-coa-degradation-i-aerobic, cysteine-biosynthesis-from-serine-escherichia-coli, purine-deoxyribonucleosides-degradation, chorismate-biosynthesis-i, pyrimidine-deoxyribonucleotide-salvage, allantoin-degradation-to-glyoxylate-iii, thioredoxin-pathway, catechol-degradation-iii, pentose-phosphate-pathway-oxidative-branch-i, baesr-two-component-signal-transduction, oleate-biosynthesis, tryptophan-degradation, phospholipid-biosynthesis, protocatechuate-ortho-cleavage, adenine-and-adenosine-salvage-i-escherichia-coli, mycobacterium-cysteine-synthesis-from-o-acetylserine, dolichyl-phosphate-d-mannose-biosynthesis, nitrate-reduction-i-denitrification, heme-biosynthesis-i-aerobic, molybdenum-cofactor-biosynthesis, d-galactonate-degradation, lipoate-biosynthesis-and-incorporation-i, catechol-degradation-i, actinorhodin-biosynthetic-gene-cluster, leucine-degradation, isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli, threonine-biosynthesis-from-aspartate-escherichia-coli, l-ascorbate-degradation-i, dolichyl-glucosyl-phosphate-biosynthesis, putrescine-degradation-ii, desferrioxamine-b-biosynthesis, chitin-biosynthesis, staphyloferrin-b-biosynthesis, glutamate-degradation-i, adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i, lipid-iva-biosynthesis, methanogenesis-from-h2-and-co2, ethanol-degradation, amino-sugar-superpathway, calvin-cycle, ergosterol-biosynthesis-i, adenine-and-adenosine-salvage-ii, d-galacturonate-degradation-i, adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii, pyridoxal-5-phosphate-biosynthesis-i, 4-aminobutyrate-degradation, n-acetylglucosamine-degradation-i, benzoate-degradation-i-aerobic, d-xylose-degradation-i, acetogenesis, spermidine-biosynthesis-and-metabolism-escherichia-coli, l-arginine-biosynthesis-ii-acetyl-cycle, mannosylglycerate-degradation, glycerol-biosynthesis, glutathione-glutaredoxin-redox-reaction, nad-salvage-pathway-i-pnc-vi-cycle, gallate-degradation-ii, sulfoquinovose-degradation-i, l-rhamnose-degradation-i, threonine-degradation, dtdp-l-rhamnose-biosynthesis, allantoin-degradation-to-ureidoglycolate-i, carnitine-shuttle, thiamin-diphosphate-biosynthesis-escherichia-coli, phenylacetate-degradation-i-aerobic, l-leucine-biosynthesis, l-lyxose-degradation, l-asparagine-degradation, tyrosine-biosynthesis, shikimate-degradation-i, l-arginine-degradation-iv, pseudouridine-degradation, homogentisate-degradation, acetate-and-atp-formation-from-acetyl-coa-i, isoleucine-degradation, inosine-5-phosphate-biosynthesis-ii, epoxysqualene-biosynthesis, nitrate-reduction-viii, glycolysis-i-from-glucose-6-phosphate, uracil-degradation-iii, bacillibactin-biosynthesis, ectoine-biosynthesis, triglyceride-biosynthesis, nad-salvage-pathway-iv-from-nicotinamide-riboside, 7-cyano-7-deazaguanine-biosynthesis, polyhydroxybutanoate-biosynthesis, methylphosphonate-degradation-i, methylglyoxal-degradation-iii, phosphatidylinositol-phosphate-biosynthesis, folate-interconversions, methylerythritol-phosphate-pathway-i, methionine-salvage-pathway, l-arginine-degradation-ii-ast-pathway, superoxide-radicals-degradation, thiazole-biosynthesis-i-escherichia-coli, 2-phenylethanol-biosynthesis, tetrapyrrole-biosynthesis, phenylpropanoate-and-hydroxyphenylpropanoate-degradation, mycobacterium-cysteine-synthesis-from-o-phosphoserine, urea-degradation-i, sulfate-activation-for-sulfonation, adenosylcobinamide-gdp-salvage-i, pyruvate-fermentation-to-acetoin-iii, l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde, dicarboxylate-hydroxybutyrate-cycle, guanosine-ribonucleotides-de-novo-biosynthesis, ump-biosynthesis-i, very-long-chain-fatty-acid-biosynthesis, assimilatory-sulfate-reduction, phosphatidylcholine-biosynthesis-i, citrulline-biosynthesis, trehalose-biosynthesis-i, l-phenylalanine-biosynthesis-i, siroheme-biosynthesis, glycogen-catabolism, glycerol-degradation-v, zymosterol-biosynthesis, benzoyl-coa-degradation-ii-anaerobic, l-histidine-biosynthesis, ethanolamine-utilization, 5-aminoimidazole-ribonucleotide-biosynthesis-ii, ribose-phosphorylation, ppgpp-metabolism, petrobactin-biosynthesis, tetrahydromonapterin-biosynthesis, d-galactarate-degradation-i, xylose-metabolism, methylglyoxal-degradation-iii-escherichia-coli, methylglyoxal-degradation-i, l-carnitine-degradation-i, adenosine-nucleotides-degradation-ii, inositol-phosphate-biosynthesis, l-isoleucine-biosynthesis-i-from-threonine, mycothiol-biosynthesis, pyrimidine-ribonucleosides-degradation, phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway, allantoin-degradation-iv-anaerobic, 3-oxoadipate-degradation, myo-inositol-biosynthesis, phenylethylamine-degradation-i, entner-doudoroff-pathway, fructoselysine-catabolic-process, l-cysteine-biosynthesis-iii-from-l-homocysteine, d-arabinose-degradation-i, mannose-degradation, nad-phosphorylation-and-dephosphorylation, tca-cycle-detailed, glutaryl-coa-degradation, pyruvate-decarboxylation-to-acetyl-coa, udp-n-acetylglucosamine-biosynthesis, coenzyme-a-biosynthesis-i-prokaryotic, tetrahydromonapterin-biosynthesis-escherichia-coli, l-homoserine-biosynthesis, l-proline-biosynthesis-i-from-l-glutamate, l-arabinose-degradation-i, acetoacetate-degradation, methylthiopropanoate-degradation-i, phospholipids-degradation, peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways, benzoyl-coa-degradation-iii-anaerobic, nicotine-degradation-ii, pentose-phosphate-pathway-non-oxidative-branch-ii, s-adenosyl-l-methionine-cycle-ii, hexaprenyl-diphosphate-biosynthesis, pyridoxal-5-phosphate-salvage-i, conversion-of-succinate-to-propanoate-escherichia-coli, riboneogenesis, l-tyrosine-biosynthesis-i, aerobic-glycerol-degradation, pyruvate-to-cytochrome-bd-oxidase-electron-transfer, mycobacterium-sulfate-assimilation, methanogenesis-from-acetate, l-threonine-degradation-iii, thiamine-diphosphate-biosynthesis-i, gluconeogenesis-i, fructoselysine-and-psicoselysine-degradation-escherichia-coli, s-adenosyl-l-methionine-cycle-i, aspartate-biosynthesis, guanine-and-guanosine-salvage, l-proline-degradation, succinate-to-propanoate, beta-alanine-biosynthesis-iv, periplasmic-nad-degradation, curcumin-degradation-escherichia-coli, linearmycin-biosynthetic-gene-cluster, 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i, biotin-biosynthesis-i, l-lysine-biosynthesis-i, l-valine-biosynthesis, l-ornithine-biosynthesis-i, phosphopantothenate-biosynthesis-i, s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii, glutathione-degradation, 5-prime-deoxyadenosine-degradation-ii, methylglyoxal-catabolism, l-fucose-degradation-i, mycobacterium-trehalose-biosynthesis, chromobacterium-violaceum-violacein-biosynthetic-gene-cluster, data/identifier_authorities/ontology.json, data/identifier_authorities/sources.json, docs/CAUSAL_GRAPHS.md, docs/IDENTIFIERS.md, research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json, scripts/build_source_identifier_snapshot.py, src/pathwaymech/assets/pathway-network.css, src/pathwaymech/assets/pathway-network.js, src/pathwaymech/biocyc_aceto_activity.py, src/pathwaymech/cli.py, src/pathwaymech/graph_view.py, src/pathwaymech/kgx.py, src/pathwaymech/reaction_mechanisms.py, src/pathwaymech/schema.py, src/pathwaymech/schema/pathwaymech.yaml, tests/graph_interaction_harness.cjs, tests/test_aceto_activity_authority.py, tests/test_ecocyc_identifier_authority.py, tests/test_folate_inositol_chemistry.py, tests/test_kgx_export.py, tests/test_linkml_schema.py, tests/test_mechanism_quantity_changes.py, tests/test_ncbi_gene_identifier_authority.py | Repository Ruff check passed. |
| diff-check | passed | True | l-lysine-biosynthesis-iv, l-methionine-biosynthesis-i, adenine-and-adenosine-salvage-iii, d-glucarate-degradation-i, fructoselysine-and-psicoselysine-degradation, trehalose-biosynthesis-i-escherichia-coli, l-serine-biosynthesis-i, spermine-biosynthesis, sulfoquinovose-degradation-ii, staphyloferrin-a-biosynthesis, citrate-lyase-activation, fatty-acid-oxidation-pathway, ethylene-glycol-degradation, galactose-degradation, nad-de-novo-biosynthesis-i-from-aspartate, phosphatidylethanolamine-biosynthesis-i, l-asparagine-biosynthesis-i, phenylalanine-biosynthesis, pyrimidine-deoxyribonucleosides-degradation, adenine-and-adenosine-salvage-i, l-cysteine-biosynthesis-i, l-threonine-biosynthesis, sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster, sphingolipid-biosynthesis-yeast, myxochelin-a-and-b-biosynthesis, phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway, ethylmalonyl-coa-pathway, nad-salvage-pathway-v, glyoxylate-cycle, phospholipid-biosynthesis-ii-kennedy-pathway, homocysteine-and-cysteine-interconversion, protocatechuate-meta-cleavage, ergothioneine-biosynthesis-i, mycothiol-catabolism, adp-l-glycero-beta-d-manno-heptose-biosynthesis, cyanate-degradation, salvage-pathways-of-pyrimidine-ribonucleotides, mevalonate-pathway, fatty-acid-elongation, inosine-5-phosphate-biosynthesis-i, glyoxylate-assimilation, quinate-degradation-i, glycine-cleavage, catechol-degradation-ii, 4-aminobenzoate-biosynthesis-i, tetrahydrofolate-biosynthesis, 2-aminoethylphosphonate-catabolic-process, palmitoleate-biosynthesis, thiamine-biosynthesis, sedoheptulose-bisphosphate-bypass, catechol-degradation-to-beta-ketoadipate, gentisate-degradation-i, flavin-biosynthesis-i, adenosine-ribonucleotides-de-novo-biosynthesis, superpathway-of-menaquinol-8-biosynthesis-i, trans-trans-farnesyl-diphosphate-biosynthesis, glutathione-biosynthesis, phenylethylamine-degradation-ii, aerobactin-biosynthesis, 5-prime-deoxyadenosine-degradation-i, ubiquinol-6-biosynthesis-from-4-hydroxybenzoate, hydroxypropionate-hydroxybutyrate-cycle, l-tryptophan-biosynthesis, quinate-degradation-ii, utp-and-ctp-de-novo-biosynthesis, 2-methylcitrate-cycle-i, carbon-fixation-by-3-hydroxypropionate-cycle, 2-3-dihydroxybenzoate-biosynthesis, l-arginine-degradation-v, spermidine-biosynthesis-i, oxalate-catabolic-process, curcumin-degradation, gallate-degradation-i, l-tyrosine-degradation-iii, l-arginine-biosynthesis-i, pyochelin-biosynthesis, 5-aminoimidazole-ribonucleotide-biosynthesis-i, formaldehyde-oxidation-ii-glutathione-dependent, nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde, guanine-and-guanosine-salvage-escherichia-coli, pentose-phosphate-pathway-non-oxidative-branch-i, shikimate-degradation-ii, l-homocysteine-biosynthesis, l-ara4n-modified-lipid-a-biosynthesis, allantoin-degradation-to-glyoxylate-i, protocatechuate-para-cleavage, valine-degradation, benzoyl-coa-degradation-i-aerobic, cysteine-biosynthesis-from-serine-escherichia-coli, purine-deoxyribonucleosides-degradation, chorismate-biosynthesis-i, pyrimidine-deoxyribonucleotide-salvage, allantoin-degradation-to-glyoxylate-iii, thioredoxin-pathway, catechol-degradation-iii, pentose-phosphate-pathway-oxidative-branch-i, baesr-two-component-signal-transduction, oleate-biosynthesis, tryptophan-degradation, phospholipid-biosynthesis, protocatechuate-ortho-cleavage, adenine-and-adenosine-salvage-i-escherichia-coli, mycobacterium-cysteine-synthesis-from-o-acetylserine, dolichyl-phosphate-d-mannose-biosynthesis, nitrate-reduction-i-denitrification, heme-biosynthesis-i-aerobic, molybdenum-cofactor-biosynthesis, d-galactonate-degradation, lipoate-biosynthesis-and-incorporation-i, catechol-degradation-i, actinorhodin-biosynthetic-gene-cluster, leucine-degradation, isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli, threonine-biosynthesis-from-aspartate-escherichia-coli, l-ascorbate-degradation-i, dolichyl-glucosyl-phosphate-biosynthesis, putrescine-degradation-ii, desferrioxamine-b-biosynthesis, chitin-biosynthesis, staphyloferrin-b-biosynthesis, glutamate-degradation-i, adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i, lipid-iva-biosynthesis, methanogenesis-from-h2-and-co2, ethanol-degradation, amino-sugar-superpathway, calvin-cycle, ergosterol-biosynthesis-i, adenine-and-adenosine-salvage-ii, d-galacturonate-degradation-i, adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii, pyridoxal-5-phosphate-biosynthesis-i, 4-aminobutyrate-degradation, n-acetylglucosamine-degradation-i, benzoate-degradation-i-aerobic, d-xylose-degradation-i, acetogenesis, spermidine-biosynthesis-and-metabolism-escherichia-coli, l-arginine-biosynthesis-ii-acetyl-cycle, mannosylglycerate-degradation, glycerol-biosynthesis, glutathione-glutaredoxin-redox-reaction, nad-salvage-pathway-i-pnc-vi-cycle, gallate-degradation-ii, sulfoquinovose-degradation-i, l-rhamnose-degradation-i, threonine-degradation, dtdp-l-rhamnose-biosynthesis, allantoin-degradation-to-ureidoglycolate-i, carnitine-shuttle, thiamin-diphosphate-biosynthesis-escherichia-coli, phenylacetate-degradation-i-aerobic, l-leucine-biosynthesis, l-lyxose-degradation, l-asparagine-degradation, tyrosine-biosynthesis, shikimate-degradation-i, l-arginine-degradation-iv, pseudouridine-degradation, homogentisate-degradation, acetate-and-atp-formation-from-acetyl-coa-i, isoleucine-degradation, inosine-5-phosphate-biosynthesis-ii, epoxysqualene-biosynthesis, nitrate-reduction-viii, glycolysis-i-from-glucose-6-phosphate, uracil-degradation-iii, bacillibactin-biosynthesis, ectoine-biosynthesis, triglyceride-biosynthesis, nad-salvage-pathway-iv-from-nicotinamide-riboside, 7-cyano-7-deazaguanine-biosynthesis, polyhydroxybutanoate-biosynthesis, methylphosphonate-degradation-i, methylglyoxal-degradation-iii, phosphatidylinositol-phosphate-biosynthesis, folate-interconversions, methylerythritol-phosphate-pathway-i, methionine-salvage-pathway, l-arginine-degradation-ii-ast-pathway, superoxide-radicals-degradation, thiazole-biosynthesis-i-escherichia-coli, 2-phenylethanol-biosynthesis, tetrapyrrole-biosynthesis, phenylpropanoate-and-hydroxyphenylpropanoate-degradation, mycobacterium-cysteine-synthesis-from-o-phosphoserine, urea-degradation-i, sulfate-activation-for-sulfonation, adenosylcobinamide-gdp-salvage-i, pyruvate-fermentation-to-acetoin-iii, l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde, dicarboxylate-hydroxybutyrate-cycle, guanosine-ribonucleotides-de-novo-biosynthesis, ump-biosynthesis-i, very-long-chain-fatty-acid-biosynthesis, assimilatory-sulfate-reduction, phosphatidylcholine-biosynthesis-i, citrulline-biosynthesis, trehalose-biosynthesis-i, l-phenylalanine-biosynthesis-i, siroheme-biosynthesis, glycogen-catabolism, glycerol-degradation-v, zymosterol-biosynthesis, benzoyl-coa-degradation-ii-anaerobic, l-histidine-biosynthesis, ethanolamine-utilization, 5-aminoimidazole-ribonucleotide-biosynthesis-ii, ribose-phosphorylation, ppgpp-metabolism, petrobactin-biosynthesis, tetrahydromonapterin-biosynthesis, d-galactarate-degradation-i, xylose-metabolism, methylglyoxal-degradation-iii-escherichia-coli, methylglyoxal-degradation-i, l-carnitine-degradation-i, adenosine-nucleotides-degradation-ii, inositol-phosphate-biosynthesis, l-isoleucine-biosynthesis-i-from-threonine, mycothiol-biosynthesis, pyrimidine-ribonucleosides-degradation, phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway, allantoin-degradation-iv-anaerobic, 3-oxoadipate-degradation, myo-inositol-biosynthesis, phenylethylamine-degradation-i, entner-doudoroff-pathway, fructoselysine-catabolic-process, l-cysteine-biosynthesis-iii-from-l-homocysteine, d-arabinose-degradation-i, mannose-degradation, nad-phosphorylation-and-dephosphorylation, tca-cycle-detailed, glutaryl-coa-degradation, pyruvate-decarboxylation-to-acetyl-coa, udp-n-acetylglucosamine-biosynthesis, coenzyme-a-biosynthesis-i-prokaryotic, tetrahydromonapterin-biosynthesis-escherichia-coli, l-homoserine-biosynthesis, l-proline-biosynthesis-i-from-l-glutamate, l-arabinose-degradation-i, acetoacetate-degradation, methylthiopropanoate-degradation-i, phospholipids-degradation, peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways, benzoyl-coa-degradation-iii-anaerobic, nicotine-degradation-ii, pentose-phosphate-pathway-non-oxidative-branch-ii, s-adenosyl-l-methionine-cycle-ii, hexaprenyl-diphosphate-biosynthesis, pyridoxal-5-phosphate-salvage-i, conversion-of-succinate-to-propanoate-escherichia-coli, riboneogenesis, l-tyrosine-biosynthesis-i, aerobic-glycerol-degradation, pyruvate-to-cytochrome-bd-oxidase-electron-transfer, mycobacterium-sulfate-assimilation, methanogenesis-from-acetate, l-threonine-degradation-iii, thiamine-diphosphate-biosynthesis-i, gluconeogenesis-i, fructoselysine-and-psicoselysine-degradation-escherichia-coli, s-adenosyl-l-methionine-cycle-i, aspartate-biosynthesis, guanine-and-guanosine-salvage, l-proline-degradation, succinate-to-propanoate, beta-alanine-biosynthesis-iv, periplasmic-nad-degradation, curcumin-degradation-escherichia-coli, linearmycin-biosynthetic-gene-cluster, 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i, biotin-biosynthesis-i, l-lysine-biosynthesis-i, l-valine-biosynthesis, l-ornithine-biosynthesis-i, phosphopantothenate-biosynthesis-i, s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii, glutathione-degradation, 5-prime-deoxyadenosine-degradation-ii, methylglyoxal-catabolism, l-fucose-degradation-i, mycobacterium-trehalose-biosynthesis, chromobacterium-violaceum-violacein-biosynthetic-gene-cluster, data/identifier_authorities/ontology.json, data/identifier_authorities/sources.json, docs/CAUSAL_GRAPHS.md, docs/IDENTIFIERS.md, research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json, scripts/build_source_identifier_snapshot.py, src/pathwaymech/assets/pathway-network.css, src/pathwaymech/assets/pathway-network.js, src/pathwaymech/biocyc_aceto_activity.py, src/pathwaymech/cli.py, src/pathwaymech/graph_view.py, src/pathwaymech/kgx.py, src/pathwaymech/reaction_mechanisms.py, src/pathwaymech/schema.py, src/pathwaymech/schema/pathwaymech.yaml, tests/graph_interaction_harness.cjs, tests/test_aceto_activity_authority.py, tests/test_ecocyc_identifier_authority.py, tests/test_folate_inositol_chemistry.py, tests/test_kgx_export.py, tests/test_linkml_schema.py, tests/test_mechanism_quantity_changes.py, tests/test_ncbi_gene_identifier_authority.py | No whitespace errors in tracked corrections. |
| final-focus | passed | True | 7-cyano-7-deazaguanine-biosynthesis, acetogenesis, actinorhodin-biosynthetic-gene-cluster, adenine-and-adenosine-salvage-ii, adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii, adenosine-ribonucleotides-de-novo-biosynthesis, adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i, aerobic-glycerol-degradation, amino-sugar-superpathway, assimilatory-sulfate-reduction, calvin-cycle, catechol-degradation-to-beta-ketoadipate, chitin-biosynthesis, citrulline-biosynthesis, d-galacturonate-degradation-i, d-xylose-degradation-i, desferrioxamine-b-biosynthesis, dolichyl-glucosyl-phosphate-biosynthesis, ethanolamine-utilization, ethylmalonyl-coa-pathway, fructoselysine-and-psicoselysine-degradation-escherichia-coli, gentisate-degradation-i, gluconeogenesis-i, glutamate-degradation-i, glutathione-biosynthesis, glycerol-biosynthesis, guanosine-ribonucleotides-de-novo-biosynthesis, inositol-phosphate-biosynthesis, isoleucine-degradation, isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli, l-arginine-biosynthesis-i, l-arginine-biosynthesis-ii-acetyl-cycle, l-ascorbate-degradation-i, l-histidine-biosynthesis, l-homocysteine-biosynthesis, l-lysine-biosynthesis-i, l-lyxose-degradation, l-ornithine-biosynthesis-i, l-tryptophan-biosynthesis, l-tyrosine-biosynthesis-i, lipid-iva-biosynthesis, lipoate-biosynthesis-and-incorporation-i, methylerythritol-phosphate-pathway-i, methylglyoxal-catabolism, methylglyoxal-degradation-iii, methylglyoxal-degradation-iii-escherichia-coli, mycobacterium-cysteine-synthesis-from-o-phosphoserine, mycobacterium-trehalose-biosynthesis, mycothiol-biosynthesis, nad-salvage-pathway-v, nitrate-reduction-i-denitrification, oleate-biosynthesis, peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways, periplasmic-nad-degradation, phenylethylamine-degradation-ii, phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway, phosphatidylinositol-phosphate-biosynthesis, phospholipid-biosynthesis, putrescine-degradation-ii, pyochelin-biosynthesis, pyridoxal-5-phosphate-biosynthesis-i, s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii, sedoheptulose-bisphosphate-bypass, shikimate-degradation-i, shikimate-degradation-ii, staphyloferrin-b-biosynthesis, superoxide-radicals-degradation, superpathway-of-menaquinol-8-biosynthesis-i, thiamin-diphosphate-biosynthesis-escherichia-coli, thiamine-biosynthesis, thiamine-diphosphate-biosynthesis-i, thiazole-biosynthesis-i-escherichia-coli, threonine-biosynthesis-from-aspartate-escherichia-coli, trans-trans-farnesyl-diphosphate-biosynthesis, tyrosine-biosynthesis, valine-degradation | 275 passed after processing parts 09 and 10. |
| final-pages | passed | True | 7-cyano-7-deazaguanine-biosynthesis, acetogenesis, actinorhodin-biosynthetic-gene-cluster, adenine-and-adenosine-salvage-ii, adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii, adenosine-ribonucleotides-de-novo-biosynthesis, adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i, aerobic-glycerol-degradation, amino-sugar-superpathway, assimilatory-sulfate-reduction, calvin-cycle, catechol-degradation-to-beta-ketoadipate, chitin-biosynthesis, citrulline-biosynthesis, d-galacturonate-degradation-i, d-xylose-degradation-i, desferrioxamine-b-biosynthesis, dolichyl-glucosyl-phosphate-biosynthesis, ethanolamine-utilization, ethylmalonyl-coa-pathway, fructoselysine-and-psicoselysine-degradation-escherichia-coli, gentisate-degradation-i, gluconeogenesis-i, glutamate-degradation-i, glutathione-biosynthesis, glycerol-biosynthesis, guanosine-ribonucleotides-de-novo-biosynthesis, inositol-phosphate-biosynthesis, isoleucine-degradation, isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli, l-arginine-biosynthesis-i, l-arginine-biosynthesis-ii-acetyl-cycle, l-ascorbate-degradation-i, l-histidine-biosynthesis, l-homocysteine-biosynthesis, l-lysine-biosynthesis-i, l-lyxose-degradation, l-ornithine-biosynthesis-i, l-tryptophan-biosynthesis, l-tyrosine-biosynthesis-i, lipid-iva-biosynthesis, lipoate-biosynthesis-and-incorporation-i, methylerythritol-phosphate-pathway-i, methylglyoxal-catabolism, methylglyoxal-degradation-iii, methylglyoxal-degradation-iii-escherichia-coli, mycobacterium-cysteine-synthesis-from-o-phosphoserine, mycobacterium-trehalose-biosynthesis, mycothiol-biosynthesis, nad-salvage-pathway-v, nitrate-reduction-i-denitrification, oleate-biosynthesis, peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways, periplasmic-nad-degradation, phenylethylamine-degradation-ii, phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway, phosphatidylinositol-phosphate-biosynthesis, phospholipid-biosynthesis, putrescine-degradation-ii, pyochelin-biosynthesis, pyridoxal-5-phosphate-biosynthesis-i, s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii, sedoheptulose-bisphosphate-bypass, shikimate-degradation-i, shikimate-degradation-ii, staphyloferrin-b-biosynthesis, superoxide-radicals-degradation, superpathway-of-menaquinol-8-biosynthesis-i, thiamin-diphosphate-biosynthesis-escherichia-coli, thiamine-biosynthesis, thiamine-diphosphate-biosynthesis-i, thiazole-biosynthesis-i-escherichia-coli, threonine-biosynthesis-from-aspartate-escherichia-coli, trans-trans-farnesyl-diphosphate-biosynthesis, tyrosine-biosynthesis, valine-degradation | 69 page and history tests passed on the final records. |

## Scientific And Domain Assessments

### Reconciled packet boundaries

scope: supported. Targets: l-lysine-biosynthesis-iv, l-methionine-biosynthesis-i, adenine-and-adenosine-salvage-iii, d-glucarate-degradation-i, fructoselysine-and-psicoselysine-degradation, trehalose-biosynthesis-i-escherichia-coli, l-serine-biosynthesis-i, spermine-biosynthesis, sulfoquinovose-degradation-ii, staphyloferrin-a-biosynthesis, citrate-lyase-activation, fatty-acid-oxidation-pathway, ethylene-glycol-degradation, galactose-degradation, nad-de-novo-biosynthesis-i-from-aspartate, phosphatidylethanolamine-biosynthesis-i, l-asparagine-biosynthesis-i, phenylalanine-biosynthesis, pyrimidine-deoxyribonucleosides-degradation, adenine-and-adenosine-salvage-i, l-cysteine-biosynthesis-i, l-threonine-biosynthesis, sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster, sphingolipid-biosynthesis-yeast, myxochelin-a-and-b-biosynthesis, phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway, ethylmalonyl-coa-pathway, nad-salvage-pathway-v, glyoxylate-cycle, phospholipid-biosynthesis-ii-kennedy-pathway, homocysteine-and-cysteine-interconversion, protocatechuate-meta-cleavage, ergothioneine-biosynthesis-i, mycothiol-catabolism, adp-l-glycero-beta-d-manno-heptose-biosynthesis, cyanate-degradation, salvage-pathways-of-pyrimidine-ribonucleotides, mevalonate-pathway, fatty-acid-elongation, inosine-5-phosphate-biosynthesis-i, glyoxylate-assimilation, quinate-degradation-i, glycine-cleavage, catechol-degradation-ii, 4-aminobenzoate-biosynthesis-i, tetrahydrofolate-biosynthesis, 2-aminoethylphosphonate-catabolic-process, palmitoleate-biosynthesis, thiamine-biosynthesis, sedoheptulose-bisphosphate-bypass, catechol-degradation-to-beta-ketoadipate, gentisate-degradation-i, flavin-biosynthesis-i, adenosine-ribonucleotides-de-novo-biosynthesis, superpathway-of-menaquinol-8-biosynthesis-i, trans-trans-farnesyl-diphosphate-biosynthesis, glutathione-biosynthesis, phenylethylamine-degradation-ii, aerobactin-biosynthesis, 5-prime-deoxyadenosine-degradation-i, ubiquinol-6-biosynthesis-from-4-hydroxybenzoate, hydroxypropionate-hydroxybutyrate-cycle, l-tryptophan-biosynthesis, quinate-degradation-ii, utp-and-ctp-de-novo-biosynthesis, 2-methylcitrate-cycle-i, carbon-fixation-by-3-hydroxypropionate-cycle, 2-3-dihydroxybenzoate-biosynthesis, l-arginine-degradation-v, spermidine-biosynthesis-i, oxalate-catabolic-process, curcumin-degradation, gallate-degradation-i, l-tyrosine-degradation-iii, l-arginine-biosynthesis-i, pyochelin-biosynthesis, 5-aminoimidazole-ribonucleotide-biosynthesis-i, formaldehyde-oxidation-ii-glutathione-dependent, nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde, guanine-and-guanosine-salvage-escherichia-coli, pentose-phosphate-pathway-non-oxidative-branch-i, shikimate-degradation-ii, l-homocysteine-biosynthesis, l-ara4n-modified-lipid-a-biosynthesis, allantoin-degradation-to-glyoxylate-i, protocatechuate-para-cleavage, valine-degradation, benzoyl-coa-degradation-i-aerobic, cysteine-biosynthesis-from-serine-escherichia-coli, purine-deoxyribonucleosides-degradation, chorismate-biosynthesis-i, pyrimidine-deoxyribonucleotide-salvage, allantoin-degradation-to-glyoxylate-iii, thioredoxin-pathway, catechol-degradation-iii, pentose-phosphate-pathway-oxidative-branch-i, baesr-two-component-signal-transduction, oleate-biosynthesis, tryptophan-degradation, phospholipid-biosynthesis, protocatechuate-ortho-cleavage, adenine-and-adenosine-salvage-i-escherichia-coli, mycobacterium-cysteine-synthesis-from-o-acetylserine, dolichyl-phosphate-d-mannose-biosynthesis, nitrate-reduction-i-denitrification, heme-biosynthesis-i-aerobic, molybdenum-cofactor-biosynthesis, d-galactonate-degradation, lipoate-biosynthesis-and-incorporation-i, catechol-degradation-i, actinorhodin-biosynthetic-gene-cluster, leucine-degradation, isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli, threonine-biosynthesis-from-aspartate-escherichia-coli, l-ascorbate-degradation-i, dolichyl-glucosyl-phosphate-biosynthesis, putrescine-degradation-ii, desferrioxamine-b-biosynthesis, chitin-biosynthesis, staphyloferrin-b-biosynthesis, glutamate-degradation-i, adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i, lipid-iva-biosynthesis, methanogenesis-from-h2-and-co2, ethanol-degradation, amino-sugar-superpathway, calvin-cycle, ergosterol-biosynthesis-i, adenine-and-adenosine-salvage-ii, d-galacturonate-degradation-i, adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii, pyridoxal-5-phosphate-biosynthesis-i, 4-aminobutyrate-degradation, n-acetylglucosamine-degradation-i, benzoate-degradation-i-aerobic, d-xylose-degradation-i, acetogenesis, spermidine-biosynthesis-and-metabolism-escherichia-coli, l-arginine-biosynthesis-ii-acetyl-cycle, mannosylglycerate-degradation, glycerol-biosynthesis, glutathione-glutaredoxin-redox-reaction, nad-salvage-pathway-i-pnc-vi-cycle, gallate-degradation-ii, sulfoquinovose-degradation-i, l-rhamnose-degradation-i, threonine-degradation, dtdp-l-rhamnose-biosynthesis, allantoin-degradation-to-ureidoglycolate-i, carnitine-shuttle, thiamin-diphosphate-biosynthesis-escherichia-coli, phenylacetate-degradation-i-aerobic, l-leucine-biosynthesis, l-lyxose-degradation, l-asparagine-degradation, tyrosine-biosynthesis, shikimate-degradation-i, l-arginine-degradation-iv, pseudouridine-degradation, homogentisate-degradation, acetate-and-atp-formation-from-acetyl-coa-i, isoleucine-degradation, inosine-5-phosphate-biosynthesis-ii, epoxysqualene-biosynthesis, nitrate-reduction-viii, glycolysis-i-from-glucose-6-phosphate, uracil-degradation-iii, bacillibactin-biosynthesis, ectoine-biosynthesis, triglyceride-biosynthesis, nad-salvage-pathway-iv-from-nicotinamide-riboside, 7-cyano-7-deazaguanine-biosynthesis, polyhydroxybutanoate-biosynthesis, methylphosphonate-degradation-i, methylglyoxal-degradation-iii, phosphatidylinositol-phosphate-biosynthesis, folate-interconversions, methylerythritol-phosphate-pathway-i, methionine-salvage-pathway, l-arginine-degradation-ii-ast-pathway, superoxide-radicals-degradation, thiazole-biosynthesis-i-escherichia-coli, 2-phenylethanol-biosynthesis, tetrapyrrole-biosynthesis, phenylpropanoate-and-hydroxyphenylpropanoate-degradation, mycobacterium-cysteine-synthesis-from-o-phosphoserine, urea-degradation-i, sulfate-activation-for-sulfonation, adenosylcobinamide-gdp-salvage-i, pyruvate-fermentation-to-acetoin-iii, l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde, dicarboxylate-hydroxybutyrate-cycle, guanosine-ribonucleotides-de-novo-biosynthesis, ump-biosynthesis-i, very-long-chain-fatty-acid-biosynthesis, assimilatory-sulfate-reduction, phosphatidylcholine-biosynthesis-i, citrulline-biosynthesis, trehalose-biosynthesis-i, l-phenylalanine-biosynthesis-i, siroheme-biosynthesis, glycogen-catabolism, glycerol-degradation-v, zymosterol-biosynthesis, benzoyl-coa-degradation-ii-anaerobic, l-histidine-biosynthesis, ethanolamine-utilization, 5-aminoimidazole-ribonucleotide-biosynthesis-ii, ribose-phosphorylation, ppgpp-metabolism, petrobactin-biosynthesis, tetrahydromonapterin-biosynthesis, d-galactarate-degradation-i, xylose-metabolism, methylglyoxal-degradation-iii-escherichia-coli, methylglyoxal-degradation-i, l-carnitine-degradation-i, adenosine-nucleotides-degradation-ii, inositol-phosphate-biosynthesis, l-isoleucine-biosynthesis-i-from-threonine, mycothiol-biosynthesis, pyrimidine-ribonucleosides-degradation, phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway, allantoin-degradation-iv-anaerobic, 3-oxoadipate-degradation, myo-inositol-biosynthesis, phenylethylamine-degradation-i, entner-doudoroff-pathway, fructoselysine-catabolic-process, l-cysteine-biosynthesis-iii-from-l-homocysteine, d-arabinose-degradation-i, mannose-degradation, nad-phosphorylation-and-dephosphorylation, tca-cycle-detailed, glutaryl-coa-degradation, pyruvate-decarboxylation-to-acetyl-coa, udp-n-acetylglucosamine-biosynthesis, coenzyme-a-biosynthesis-i-prokaryotic, tetrahydromonapterin-biosynthesis-escherichia-coli, l-homoserine-biosynthesis, l-proline-biosynthesis-i-from-l-glutamate, l-arabinose-degradation-i, acetoacetate-degradation, methylthiopropanoate-degradation-i, phospholipids-degradation, peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways, benzoyl-coa-degradation-iii-anaerobic, nicotine-degradation-ii, pentose-phosphate-pathway-non-oxidative-branch-ii, s-adenosyl-l-methionine-cycle-ii, hexaprenyl-diphosphate-biosynthesis, pyridoxal-5-phosphate-salvage-i, conversion-of-succinate-to-propanoate-escherichia-coli, riboneogenesis, l-tyrosine-biosynthesis-i, aerobic-glycerol-degradation, pyruvate-to-cytochrome-bd-oxidase-electron-transfer, mycobacterium-sulfate-assimilation, methanogenesis-from-acetate, l-threonine-degradation-iii, thiamine-diphosphate-biosynthesis-i, gluconeogenesis-i, fructoselysine-and-psicoselysine-degradation-escherichia-coli, s-adenosyl-l-methionine-cycle-i, aspartate-biosynthesis, guanine-and-guanosine-salvage, l-proline-degradation, succinate-to-propanoate, beta-alanine-biosynthesis-iv, periplasmic-nad-degradation, curcumin-degradation-escherichia-coli, linearmycin-biosynthetic-gene-cluster, 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i, biotin-biosynthesis-i, l-lysine-biosynthesis-i, l-valine-biosynthesis, l-ornithine-biosynthesis-i, phosphopantothenate-biosynthesis-i, s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii, glutathione-degradation, 5-prime-deoxyadenosine-degradation-ii, methylglyoxal-catabolism, l-fucose-degradation-i, mycobacterium-trehalose-biosynthesis, chromobacterium-violaceum-violacein-biosynthetic-gene-cluster.

285 records checked against the original head. The review includes unchanged records for coverage only. The seven concurrent M5 records were excluded from edits.

### phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway

consistency: supported. Targets: phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[edge-017] (endpoint_qualifiers, evidence)

### ethylmalonyl-coa-pathway

consistency: supported. Targets: ethylmalonyl-coa-pathway.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[emc-095] (endpoint_qualifiers) &#124; mechanistic_edges[emc-096] (description) &#124; mechanistic_edges[emc-097] (endpoint_qualifiers) &#124; mechanistic_edges[emc-098] (endpoint_qualifiers) &#124; mechanistic_edges[emc-099] (endpoint_qualifiers) &#124; mechanistic_edges[emc-101] (endpoint_qualifiers) &#124; mechanistic_edges[emc-102] (endpoint_qualifiers) &#124; mechanistic_edges[emc-103] (endpoint_qualifiers) &#124; mechanistic_edges[emc-104] (endpoint_qualifiers)

### nad-salvage-pathway-v

consistency: supported. Targets: nad-salvage-pathway-v.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[causal-review-36] (knowledge_level) &#124; mechanistic_edges[causal-review-37] (knowledge_level)

### thiamine-biosynthesis

consistency: supported. Targets: thiamine-biosynthesis.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[edge-067] (endpoint_qualifiers) &#124; mechanistic_edges[snz3-has-input-28938] (coefficient) &#124; mechanistic_edges[snz3-has-input-58273] (coefficient) &#124; mechanistic_edges[snz3-has-input-59776] (coefficient) &#124; mechanistic_edges[snz3-has-output-15377] (coefficient) &#124; mechanistic_edges[snz3-has-output-15378] (coefficient) &#124; mechanistic_edges[snz3-has-output-43474] (coefficient) &#124; mechanistic_edges[snz3-has-output-597326] (coefficient) &#124; mechanistic_edges[thiamine-thdp-hydrolysis-15377] (coefficient) &#124; mechanistic_edges[thiamine-thdp-hydrolysis-15378] (coefficient) &#124; mechanistic_edges[thiamine-thdp-hydrolysis-37575] (coefficient) &#124; mechanistic_edges[thiamine-thdp-hydrolysis-43474] (coefficient) &#124; mechanistic_edges[thiamine-thdp-hydrolysis-58937] (coefficient)

### sedoheptulose-bisphosphate-bypass

consistency: supported. Targets: sedoheptulose-bisphosphate-bypass.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[sbp-032] (description) &#124; mechanistic_edges[sbp-033] (description) &#124; mechanistic_edges[sbp-034] (description) &#124; mechanistic_edges[sbp-035] (description) &#124; mechanistic_edges[sbp-036] (description) &#124; mechanistic_edges[sbp-056] (description, knowledge_level) &#124; mechanistic_edges[sbp-058] (knowledge_level) &#124; mechanistic_edges[sbp-059] (knowledge_level) &#124; references[PMID:21272324] (source_version)

### catechol-degradation-to-beta-ketoadipate

consistency: supported. Targets: catechol-degradation-to-beta-ketoadipate.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[cat-021] (endpoint_qualifiers)

### gentisate-degradation-i

consistency: supported. Targets: gentisate-degradation-i.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[gentisate-curated-005] (endpoint_qualifiers, knowledge_level) &#124; mechanistic_edges[gentisate-curated-006] (endpoint_qualifiers, knowledge_level) &#124; mechanistic_edges[gentisate-curated-007] (endpoint_qualifiers, knowledge_level)

### adenosine-ribonucleotides-de-novo-biosynthesis

consistency: supported. Targets: adenosine-ribonucleotides-de-novo-biosynthesis.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[amp-curated-003] (knowledge_level) &#124; mechanistic_edges[amp-curated-004] (endpoint_qualifiers) &#124; mechanistic_edges[amp-curated-005] (endpoint_qualifiers) &#124; mechanistic_edges[edge-004] (endpoint_qualifiers) &#124; mechanistic_edges[edge-010] (endpoint_qualifiers)

### superpathway-of-menaquinol-8-biosynthesis-i

consistency: supported. Targets: superpathway-of-menaquinol-8-biosynthesis-i.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[menaquinol-edge-047] (description, evidence)

### trans-trans-farnesyl-diphosphate-biosynthesis

consistency: supported. Targets: trans-trans-farnesyl-diphosphate-biosynthesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[cofactor-73954f3c0fc0] (endpoint_qualifiers, evidence, knowledge_level) &#124; mechanistic_edges[edge-001] (endpoint_qualifiers) &#124; mechanistic_edges[edge-003] (endpoint_qualifiers) &#124; mechanistic_edges[edge-008] (endpoint_qualifiers)

### glutathione-biosynthesis

consistency: supported. Targets: glutathione-biosynthesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[gsh-curated-035] (knowledge_level)

### phenylethylamine-degradation-ii

consistency: supported. Targets: phenylethylamine-degradation-ii.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[phenethylamine-ii-edge-013] (endpoint_qualifiers) &#124; mechanistic_edges[phenethylamine-ii-edge-014] (endpoint_qualifiers)

### l-tryptophan-biosynthesis

consistency: supported. Targets: l-tryptophan-biosynthesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[edge-038] (knowledge_level)

### l-arginine-biosynthesis-i

consistency: supported. Targets: l-arginine-biosynthesis-i.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[arginine-curated-013] (endpoint_qualifiers) &#124; mechanistic_edges[arginine-curated-014] (endpoint_qualifiers) &#124; mechanistic_edges[edge-068] (description) &#124; mechanistic_edges[edge-070] (description)

### pyochelin-biosynthesis

consistency: supported. Targets: pyochelin-biosynthesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[pch-edge-055] (description) &#124; mechanistic_edges[pch-edge-056] (description) &#124; mechanistic_edges[pch-edge-057] (description) &#124; mechanistic_edges[pch-edge-058] (description) &#124; mechanistic_edges[pch-edge-059] (description) &#124; mechanistic_edges[pch-edge-060] (description) &#124; mechanistic_edges[pch-edge-062] (description) &#124; mechanistic_edges[pch-edge-063] (description) &#124; mechanistic_edges[pch-edge-064] (description) &#124; mechanistic_edges[pch-edge-065] (description) &#124; mechanistic_edges[pch-edge-066] (description)

### shikimate-degradation-ii

consistency: supported. Targets: shikimate-degradation-ii.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[shikimate-ii-015] (description, evidence)

### l-homocysteine-biosynthesis

consistency: supported. Targets: l-homocysteine-biosynthesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[curated-023] (description) &#124; mechanistic_edges[curated-024] (endpoint_qualifiers) &#124; mechanistic_edges[curated-025] (description) &#124; mechanistic_edges[curated-028] (knowledge_level)

### valine-degradation

consistency: supported. Targets: valine-degradation.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[cofactor-43ef6e61857d] (knowledge_level)

### oleate-biosynthesis

consistency: supported. Targets: oleate-biosynthesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[cofactor-896cc10c6831] (knowledge_level)

### phospholipid-biosynthesis

consistency: supported. Targets: phospholipid-biosynthesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[cofactor-4f48b265fa2b] (description)

### nitrate-reduction-i-denitrification

consistency: supported. Targets: nitrate-reduction-i-denitrification.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[denitrification-edge-002] (description, evidence) &#124; mechanistic_edges[denitrification-edge-046] (evidence) &#124; mechanistic_edges[denitrification-edge-047] (evidence)

### lipoate-biosynthesis-and-incorporation-i

consistency: supported. Targets: lipoate-biosynthesis-and-incorporation-i.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[lipoate-edge-019] (endpoint_qualifiers)

### actinorhodin-biosynthetic-gene-cluster

consistency: supported. Targets: actinorhodin-biosynthetic-gene-cluster.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[actVA-component-3] (endpoint_qualifiers, evidence) &#124; mechanistic_edges[actVA-component-4] (endpoint_qualifiers, evidence)

### isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli

consistency: supported. Targets: isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[isph-his6-flda-fpr-dmapp] (predicate) &#124; mechanistic_edges[isph-his6-flda-fpr-ipp] (predicate) &#124; mechanistic_edges[smp0000991-edge-033] (description) &#124; mechanistic_edges[smp0000991-edge-060] (knowledge_level) &#124; mechanistic_edges[smp0000991-edge-061] (description) &#124; mechanistic_edges[smp0000991-edge-063] (description) &#124; mechanistic_edges[smp0000991-edge-065] (description) &#124; mechanistic_edges[smp0000991-edge-069] (description) &#124; mechanistic_edges[smp0000991-edge-071] (description)

### threonine-biosynthesis-from-aspartate-escherichia-coli

consistency: supported. Targets: threonine-biosynthesis-from-aspartate-escherichia-coli.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[smp0000992-edge-031] (description) &#124; mechanistic_edges[smp0000992-edge-037] (knowledge_level) &#124; mechanistic_edges[smp0000992-edge-038] (knowledge_level)

### l-ascorbate-degradation-i

consistency: supported. Targets: l-ascorbate-degradation-i.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[ascorbate-014] (description) &#124; mechanistic_edges[ascorbate-015] (description) &#124; mechanistic_edges[ascorbate-016] (description) &#124; mechanistic_edges[ascorbate-017] (description) &#124; mechanistic_edges[ascorbate-018] (description) &#124; mechanistic_edges[ascorbate-019] (description) &#124; mechanistic_edges[ascorbate-020] (description) &#124; mechanistic_edges[ascorbate-023] (description) &#124; mechanistic_edges[ascorbate-024] (description) &#124; mechanistic_edges[ascorbate-038] (knowledge_level) &#124; mechanistic_edges[ascorbate-053] (description, evidence) &#124; mechanistic_edges[ascorbate-054] (evidence)

### dolichyl-glucosyl-phosphate-biosynthesis

consistency: supported. Targets: dolichyl-glucosyl-phosphate-biosynthesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[cofactor-ad9ff5447ab5] (knowledge_level)

### putrescine-degradation-ii

consistency: supported. Targets: putrescine-degradation-ii.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[putrescine-edge-024] (endpoint_qualifiers) &#124; mechanistic_edges[putrescine-edge-025] (endpoint_qualifiers) &#124; mechanistic_edges[putrescine-edge-026] (endpoint_qualifiers)

### desferrioxamine-b-biosynthesis

consistency: supported. Targets: desferrioxamine-b-biosynthesis.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[dfoB-edge-049] (knowledge_level)

### chitin-biosynthesis

consistency: supported. Targets: chitin-biosynthesis.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[edge-003] (endpoint_qualifiers) &#124; mechanistic_edges[edge-005] (endpoint_qualifiers) &#124; mechanistic_edges[edge-027] (endpoint_qualifiers)

### staphyloferrin-b-biosynthesis

consistency: supported. Targets: staphyloferrin-b-biosynthesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[sbn-edge-051] (endpoint_qualifiers) &#124; mechanistic_edges[sbn-edge-052] (endpoint_qualifiers) &#124; mechanistic_edges[sbn-edge-054] (endpoint_qualifiers)

### glutamate-degradation-i

consistency: supported. Targets: glutamate-degradation-i.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[cofactor-fcb2daae135a] (knowledge_level)

### adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i

consistency: supported. Targets: adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[nla-edge-017] (knowledge_level) &#124; mechanistic_edges[nla-edge-018] (knowledge_level) &#124; mechanistic_edges[nla-edge-019] (knowledge_level)

### lipid-iva-biosynthesis

consistency: supported. Targets: lipid-iva-biosynthesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[cofactor-3a4351d53560] (knowledge_level)

### amino-sugar-superpathway

consistency: supported. Targets: amino-sugar-superpathway.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[amino-050] (evidence) &#124; mechanistic_edges[amino-051] (evidence) &#124; mechanistic_edges[amino-052] (evidence) &#124; mechanistic_edges[amino-053] (evidence) &#124; mechanistic_edges[amino-054] (evidence) &#124; mechanistic_edges[amino-055] (evidence) &#124; mechanistic_edges[amino-056] (evidence) &#124; mechanistic_edges[amino-057] (evidence) &#124; mechanistic_edges[amino-058] (evidence) &#124; mechanistic_edges[amino-060] (evidence) &#124; mechanistic_edges[amino-069] (knowledge_level) &#124; mechanistic_edges[amino-085] (evidence)

### calvin-cycle

consistency: supported. Targets: calvin-cycle.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[calvin-edge-106] (knowledge_level) &#124; mechanistic_edges[calvin-edge-107] (knowledge_level)

### adenine-and-adenosine-salvage-ii

consistency: supported. Targets: adenine-and-adenosine-salvage-ii.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[aas2-019] (description)

### d-galacturonate-degradation-i

consistency: supported. Targets: d-galacturonate-degradation-i.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[galacturonate-curated-011] (endpoint_qualifiers)

### adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii

consistency: supported. Targets: adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[edge-012] (knowledge_level)

### pyridoxal-5-phosphate-biosynthesis-i

consistency: supported. Targets: pyridoxal-5-phosphate-biosynthesis-i.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[edge-049] (endpoint_qualifiers) &#124; mechanistic_edges[edge-062] (endpoint_qualifiers) &#124; mechanistic_edges[pdxB-bound-nad] (endpoint_qualifiers) &#124; mechanistic_edges[pdxB-regeneration-enables] (knowledge_level) &#124; mechanistic_edges[pdxB-regeneration-output-15801] (knowledge_level)

### d-xylose-degradation-i

consistency: supported. Targets: d-xylose-degradation-i.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[edge-013] (knowledge_level)

### acetogenesis

consistency: supported. Targets: acetogenesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[pool-hyd-rnf] (knowledge_level) &#124; mechanistic_edges[rnf-a-46801] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-a-46802] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-a-fes] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-b-46801] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-b-46802] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-b-sf4] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-c-46801] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-c-46802] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-c-fmn] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-c-sf4] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-d-46801] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-d-46802] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-d-fmn] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-d-rbf] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-e-46801] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-e-46802] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-e-fes] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-g-46801] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-g-46802] (endpoint_qualifiers) &#124; mechanistic_edges[rnf-g-fmn] (endpoint_qualifiers)

### l-arginine-biosynthesis-ii-acetyl-cycle

consistency: supported. Targets: l-arginine-biosynthesis-ii-acetyl-cycle.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[curated-handoff-001] (description) &#124; mechanistic_edges[curated-handoff-002] (description) &#124; mechanistic_edges[curated-handoff-003] (description) &#124; mechanistic_edges[curated-handoff-004] (description) &#124; mechanistic_edges[curated-handoff-006] (description) &#124; mechanistic_edges[curated-handoff-007] (description) &#124; mechanistic_edges[curated-handoff-008] (description)

### glycerol-biosynthesis

consistency: supported. Targets: glycerol-biosynthesis.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[edge-013] (endpoint_qualifiers, evidence)

### thiamin-diphosphate-biosynthesis-escherichia-coli

consistency: supported. Targets: thiamin-diphosphate-biosynthesis-escherichia-coli.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[smp0002042-edge-001] (description) &#124; mechanistic_edges[smp0002042-edge-002] (description) &#124; mechanistic_edges[smp0002042-edge-003] (description) &#124; mechanistic_edges[smp0002042-edge-004] (description) &#124; mechanistic_edges[smp0002042-edge-005] (description) &#124; mechanistic_edges[smp0002042-edge-006] (description) &#124; mechanistic_edges[smp0002042-edge-007] (description) &#124; mechanistic_edges[smp0002042-edge-008] (description) &#124; mechanistic_edges[smp0002042-edge-009] (description) &#124; mechanistic_edges[smp0002042-edge-010] (description) &#124; mechanistic_edges[smp0002042-edge-011] (description) &#124; mechanistic_edges[smp0002042-edge-012] (description) &#124; mechanistic_edges[smp0002042-edge-013] (description) &#124; mechanistic_edges[smp0002042-edge-014] (description) &#124; mechanistic_edges[smp0002042-edge-015] (description) &#124; mechanistic_edges[smp0002042-edge-016] (description) &#124; mechanistic_edges[smp0002042-edge-017] (description) &#124; mechanistic_edges[smp0002042-edge-018] (description) &#124; mechanistic_edges[smp0002042-edge-019] (description) &#124; mechanistic_edges[smp0002042-edge-020] (description) &#124; mechanistic_edges[smp0002042-edge-021] (description) &#124; mechanistic_edges[smp0002042-edge-022] (description) &#124; mechanistic_edges[smp0002042-edge-023] (description) &#124; mechanistic_edges[smp0002042-edge-024] (description) &#124; mechanistic_edges[smp0002042-edge-025] (description) &#124; mechanistic_edges[smp0002042-edge-026] (description) &#124; mechanistic_edges[smp0002042-edge-027] (description) &#124; mechanistic_edges[smp0002042-edge-028] (description) &#124; mechanistic_edges[smp0002042-edge-029] (description) &#124; mechanistic_edges[smp0002042-edge-030] (description) &#124; mechanistic_edges[smp0002042-edge-031] (description) &#124; mechanistic_edges[smp0002042-edge-032] (description) &#124; mechanistic_edges[smp0002042-edge-033] (description) &#124; mechanistic_edges[smp0002042-edge-034] (description) &#124; mechanistic_edges[smp0002042-edge-035] (description) &#124; mechanistic_edges[smp0002042-edge-036] (description) &#124; mechanistic_edges[smp0002042-edge-037] (description) &#124; mechanistic_edges[smp0002042-edge-038] (description) &#124; mechanistic_edges[smp0002042-edge-039] (description) &#124; mechanistic_edges[smp0002042-edge-040] (description) &#124; mechanistic_edges[smp0002042-edge-041] (description) &#124; mechanistic_edges[smp0002042-edge-042] (description) &#124; mechanistic_edges[smp0002042-edge-043] (description) &#124; mechanistic_edges[smp0002042-edge-044] (description) &#124; mechanistic_edges[smp0002042-edge-045] (description) &#124; mechanistic_edges[smp0002042-edge-046] (description) &#124; mechanistic_edges[smp0002042-edge-047] (description) &#124; mechanistic_edges[smp0002042-edge-048] (description) &#124; mechanistic_edges[smp0002042-edge-049] (description) &#124; mechanistic_edges[smp0002042-edge-050] (description) &#124; mechanistic_edges[smp0002042-edge-051] (description) &#124; mechanistic_edges[smp0002042-edge-052] (description) &#124; mechanistic_edges[smp0002042-edge-053] (description) &#124; mechanistic_edges[smp0002042-edge-054] (description) &#124; mechanistic_edges[smp0002042-edge-055] (description) &#124; mechanistic_edges[smp0002042-edge-056] (description) &#124; mechanistic_edges[smp0002042-edge-057] (description) &#124; mechanistic_edges[smp0002042-edge-058] (description) &#124; mechanistic_edges[smp0002042-edge-059] (description) &#124; mechanistic_edges[smp0002042-edge-060] (description) &#124; mechanistic_edges[smp0002042-edge-061] (description) &#124; mechanistic_edges[smp0002042-edge-062] (description)

### l-lyxose-degradation

consistency: supported. Targets: l-lyxose-degradation.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[lyxose-029] (knowledge_level)

### tyrosine-biosynthesis

consistency: supported. Targets: tyrosine-biosynthesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[curated-043] (description) &#124; mechanistic_edges[curated-045] (description) &#124; mechanistic_edges[curated-046] (description) &#124; mechanistic_edges[curated-049] (knowledge_level) &#124; mechanistic_edges[curated-050] (knowledge_level)

### shikimate-degradation-i

consistency: supported. Targets: shikimate-degradation-i.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

references[RHEA:24848] (source_version) &#124; references[RHEA:24849] (source_version)

### isoleucine-degradation

consistency: supported. Targets: isoleucine-degradation.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[cofactor-43ef6e61857d] (knowledge_level)

### 7-cyano-7-deazaguanine-biosynthesis

consistency: supported. Targets: 7-cyano-7-deazaguanine-biosynthesis.

Compared the corrected fields with their source record and validated the result.

record (description) &#124; references[UniProtKB:P64554] (source_version) &#124; references[UniProtKB:P65870] (source_version) &#124; references[UniProtKB:P77756] (source_version)

### methylglyoxal-degradation-iii

consistency: supported. Targets: methylglyoxal-degradation-iii.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[mg3-edge-019] (knowledge_level) &#124; mechanistic_edges[mg3-edge-020] (knowledge_level)

### phosphatidylinositol-phosphate-biosynthesis

consistency: supported. Targets: phosphatidylinositol-phosphate-biosynthesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[location-8aa8513cd905] (description)

### methylerythritol-phosphate-pathway-i

consistency: supported. Targets: methylerythritol-phosphate-pathway-i.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[edge-033] (description) &#124; mechanistic_edges[mep-curated-012] (endpoint_qualifiers)

### superoxide-radicals-degradation

consistency: supported. Targets: superoxide-radicals-degradation.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[cofactor-24d56d9c917e] (description)

### thiazole-biosynthesis-i-escherichia-coli

consistency: supported. Targets: thiazole-biosynthesis-i-escherichia-coli.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[smp0002055-edge-001] (description) &#124; mechanistic_edges[smp0002055-edge-002] (description) &#124; mechanistic_edges[smp0002055-edge-003] (description) &#124; mechanistic_edges[smp0002055-edge-004] (description) &#124; mechanistic_edges[smp0002055-edge-005] (description) &#124; mechanistic_edges[smp0002055-edge-006] (description) &#124; mechanistic_edges[smp0002055-edge-007] (description) &#124; mechanistic_edges[smp0002055-edge-008] (description) &#124; mechanistic_edges[smp0002055-edge-009] (description) &#124; mechanistic_edges[smp0002055-edge-010] (description) &#124; mechanistic_edges[smp0002055-edge-011] (description) &#124; mechanistic_edges[smp0002055-edge-012] (description) &#124; mechanistic_edges[smp0002055-edge-013] (description)

### mycobacterium-cysteine-synthesis-from-o-phosphoserine

consistency: supported. Targets: mycobacterium-cysteine-synthesis-from-o-phosphoserine.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[biopax-edge-14] (description) &#124; mechanistic_edges[biopax-edge-18] (description) &#124; mechanistic_edges[biopax-edge-19] (description) &#124; mechanistic_edges[biopax-edge-20] (description) &#124; mechanistic_edges[biopax-edge-21] (description) &#124; mechanistic_edges[biopax-edge-23] (description) &#124; mechanistic_edges[biopax-edge-25] (description) &#124; mechanistic_edges[biopax-edge-26] (description) &#124; mechanistic_edges[biopax-edge-29] (description) &#124; mechanistic_edges[biopax-edge-30] (description) &#124; mechanistic_edges[biopax-edge-31] (description) &#124; mechanistic_edges[biopax-edge-33] (description) &#124; mechanistic_edges[biopax-edge-34] (description) &#124; mechanistic_edges[biopax-edge-9] (description)

### guanosine-ribonucleotides-de-novo-biosynthesis

consistency: supported. Targets: guanosine-ribonucleotides-de-novo-biosynthesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[gmp-curated-007] (description) &#124; mechanistic_edges[gmp-curated-008] (description, knowledge_level)

### assimilatory-sulfate-reduction

consistency: supported. Targets: assimilatory-sulfate-reduction.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[cofactor-4193d639ed35] (knowledge_level) &#124; mechanistic_edges[cofactor-5c1742e090c6] (knowledge_level)

### citrulline-biosynthesis

consistency: supported. Targets: citrulline-biosynthesis.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[cofactor-39cceffa6749] (knowledge_level) &#124; mechanistic_edges[cofactor-9da6898b0c4d] (knowledge_level)

### l-histidine-biosynthesis

consistency: supported. Targets: l-histidine-biosynthesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[edge-075] (description) &#124; mechanistic_edges[edge-081] (description)

### ethanolamine-utilization

consistency: supported. Targets: ethanolamine-utilization.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[option-gtp-ENZRXN-26156] (description) &#124; mechanistic_edges[option-gtp-ENZRXN-26157] (description)

### methylglyoxal-degradation-iii-escherichia-coli

consistency: supported. Targets: methylglyoxal-degradation-iii-escherichia-coli.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[smp0002091-edge-002] (evidence) &#124; mechanistic_edges[smp0002091-edge-007] (evidence) &#124; mechanistic_edges[smp0002091-edge-019] (knowledge_level) &#124; mechanistic_edges[smp0002091-edge-020] (knowledge_level)

### inositol-phosphate-biosynthesis

consistency: supported. Targets: inositol-phosphate-biosynthesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[edge-024] (description) &#124; mechanistic_edges[edge-040] (description) &#124; mechanistic_edges[edge-050] (description) &#124; mechanistic_edges[edge-062] (description) &#124; mechanistic_edges[inositol-curated-013] (description) &#124; mechanistic_edges[inositol-curated-014] (description)

### mycothiol-biosynthesis

consistency: supported. Targets: mycothiol-biosynthesis.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[causal-review-12] (description) &#124; mechanistic_edges[causal-review-13] (description) &#124; mechanistic_edges[causal-review-14] (description) &#124; mechanistic_edges[causal-review-1] (description) &#124; mechanistic_edges[causal-review-20] (description) &#124; mechanistic_edges[causal-review-21] (description) &#124; mechanistic_edges[causal-review-22] (description) &#124; mechanistic_edges[causal-review-23] (description) &#124; mechanistic_edges[causal-review-24] (description) &#124; mechanistic_edges[causal-review-25] (description) &#124; mechanistic_edges[causal-review-26] (description) &#124; mechanistic_edges[causal-review-27] (description) &#124; mechanistic_edges[causal-review-28] (description) &#124; mechanistic_edges[causal-review-29] (description) &#124; mechanistic_edges[causal-review-2] (description) &#124; mechanistic_edges[causal-review-30] (description) &#124; mechanistic_edges[causal-review-31] (description) &#124; mechanistic_edges[causal-review-32] (description) &#124; mechanistic_edges[causal-review-33] (description) &#124; mechanistic_edges[causal-review-34] (description) &#124; mechanistic_edges[causal-review-35] (description) &#124; mechanistic_edges[causal-review-36] (description) &#124; mechanistic_edges[causal-review-37] (description) &#124; mechanistic_edges[causal-review-38] (description) &#124; mechanistic_edges[causal-review-39] (description) &#124; mechanistic_edges[causal-review-40] (description) &#124; mechanistic_edges[causal-review-41] (description) &#124; mechanistic_edges[causal-review-44] (description) &#124; mechanistic_edges[causal-review-47] (description)

### peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways

consistency: supported. Targets: peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[pg-location-P07862-0005737] (description) &#124; mechanistic_edges[pg-location-P08373-0005737] (description) &#124; mechanistic_edges[pg-location-P0A749-0005737] (description) &#124; mechanistic_edges[pg-location-P0ACC7-0005737] (description) &#124; mechanistic_edges[pg-location-P11880-0005737] (description) &#124; mechanistic_edges[pg-location-P13016-0005737] (description) &#124; mechanistic_edges[pg-location-P14900-0005737] (description) &#124; mechanistic_edges[pg-location-P17169-0005737] (description) &#124; mechanistic_edges[pg-location-P17952-0005737] (description) &#124; mechanistic_edges[pg-location-P22188-0005737] (description) &#124; mechanistic_edges[pg-location-P75949-0005737] (description) &#124; mechanistic_edges[pg-location-P76008-0005737] (description)

### l-tyrosine-biosynthesis-i

consistency: supported. Targets: l-tyrosine-biosynthesis-i.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[edge-017] (description) &#124; mechanistic_edges[edge-018] (description)

### aerobic-glycerol-degradation

consistency: supported. Targets: aerobic-glycerol-degradation.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[edge-001] (description) &#124; mechanistic_edges[edge-004] (description) &#124; mechanistic_edges[edge-007] (description) &#124; mechanistic_edges[edge-009] (description) &#124; mechanistic_edges[edge-013] (description)

### thiamine-diphosphate-biosynthesis-i

consistency: supported. Targets: thiamine-diphosphate-biosynthesis-i.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[thiamin-curated-007] (description) &#124; mechanistic_edges[thiamin-curated-008] (description) &#124; mechanistic_edges[thiamin-curated-011] (description) &#124; mechanistic_edges[thiamin-curated-012] (description) &#124; mechanistic_edges[thiamin-curated-013] (description) &#124; mechanistic_edges[thiamin-curated-014] (description) &#124; mechanistic_edges[thiamine-edge-018] (description) &#124; mechanistic_edges[thiamine-edge-019] (description) &#124; mechanistic_edges[thiamine-edge-020] (description) &#124; mechanistic_edges[thiamine-edge-021] (description) &#124; mechanistic_edges[thiamine-edge-022] (description) &#124; mechanistic_edges[thiamine-edge-023] (description) &#124; mechanistic_edges[thiamine-edge-024] (description) &#124; mechanistic_edges[thiamine-edge-025] (description) &#124; mechanistic_edges[thiamine-edge-026] (description) &#124; mechanistic_edges[thiamine-edge-027] (description) &#124; mechanistic_edges[thiamine-edge-028] (description) &#124; mechanistic_edges[thiamine-edge-029] (description) &#124; mechanistic_edges[thiamine-edge-030] (description) &#124; mechanistic_edges[thiamine-edge-038] (description) &#124; mechanistic_edges[thiamine-edge-039] (description) &#124; mechanistic_edges[thiamine-edge-040] (description) &#124; mechanistic_edges[thiamine-edge-041] (description) &#124; mechanistic_edges[thiamine-edge-042] (description) &#124; mechanistic_edges[thiamine-edge-043] (description) &#124; mechanistic_edges[thiamine-edge-044] (description) &#124; mechanistic_edges[thiamine-edge-045] (description) &#124; mechanistic_edges[thiamine-edge-046] (description) &#124; mechanistic_edges[thiamine-edge-047] (description) &#124; mechanistic_edges[thiamine-edge-048] (description) &#124; mechanistic_edges[thiamine-edge-049] (description) &#124; mechanistic_edges[thiamine-edge-050] (description) &#124; mechanistic_edges[thiamine-edge-051] (description) &#124; mechanistic_edges[thiamine-edge-052] (description) &#124; mechanistic_edges[thiamine-edge-053] (description) &#124; mechanistic_edges[thiamine-edge-054] (description) &#124; mechanistic_edges[thiamine-edge-055] (description) &#124; mechanistic_edges[thiamine-edge-056] (description) &#124; mechanistic_edges[thiamine-edge-057] (description) &#124; mechanistic_edges[thiamine-edge-058] (description) &#124; mechanistic_edges[thiamine-edge-059] (description)

### gluconeogenesis-i

consistency: supported. Targets: gluconeogenesis-i.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[edge-059] (knowledge_level)

### fructoselysine-and-psicoselysine-degradation-escherichia-coli

consistency: supported. Targets: fructoselysine-and-psicoselysine-degradation-escherichia-coli.

Compared the corrected fields with their source record and validated the result.

mechanistic_edges[fructoselysine-curated-001] (description) &#124; mechanistic_edges[fructoselysine-curated-002] (description)

### periplasmic-nad-degradation

consistency: supported. Targets: periplasmic-nad-degradation.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[cofactor-2796f5bbf4d9] (knowledge_level) &#124; mechanistic_edges[cofactor-c9b4e60918e0] (knowledge_level) &#124; mechanistic_edges[edge-011] (knowledge_level)

### l-lysine-biosynthesis-i

consistency: supported. Targets: l-lysine-biosynthesis-i.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[edge-090] (knowledge_level)

### l-ornithine-biosynthesis-i

consistency: supported. Targets: l-ornithine-biosynthesis-i.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[edge-047] (knowledge_level)

### s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii

consistency: supported. Targets: s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[oah-plp] (knowledge_level)

### methylglyoxal-catabolism

consistency: supported. Targets: methylglyoxal-catabolism.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

mechanistic_edges[cofactor-3263ffaee847] (knowledge_level) &#124; mechanistic_edges[cofactor-33012249bd91] (knowledge_level) &#124; mechanistic_edges[cofactor-701d2ba34569] (knowledge_level)

### mycobacterium-trehalose-biosynthesis

consistency: supported. Targets: mycobacterium-trehalose-biosynthesis.

Compared the corrected fields with their source record and validated the result. Further evidence checks remain open.

participants[Reactome:R-ALL-868632] (category)

### Schema, authority producer, graph and export changes

schema: supported. Targets: data/identifier_authorities/ontology.json, data/identifier_authorities/sources.json, docs/CAUSAL_GRAPHS.md, docs/IDENTIFIERS.md, research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json, scripts/build_source_identifier_snapshot.py, src/pathwaymech/assets/pathway-network.css, src/pathwaymech/assets/pathway-network.js, src/pathwaymech/biocyc_aceto_activity.py, src/pathwaymech/cli.py, src/pathwaymech/graph_view.py, src/pathwaymech/kgx.py, src/pathwaymech/reaction_mechanisms.py, src/pathwaymech/schema.py, src/pathwaymech/schema/pathwaymech.yaml, tests/graph_interaction_harness.cjs, tests/test_aceto_activity_authority.py, tests/test_ecocyc_identifier_authority.py, tests/test_folate_inositol_chemistry.py, tests/test_kgx_export.py, tests/test_linkml_schema.py, tests/test_mechanism_quantity_changes.py, tests/test_ncbi_gene_identifier_authority.py.

Issues 1026–1035, 1038 and 1040 cover nested evidence fields, explicit coefficients, accessible prediction labels, KGX column order, source context and request identity. Tests exercise the production paths and rendered outputs.

### Indirect assignments and evidence scope

evidence: supported. Targets: 7-cyano-7-deazaguanine-biosynthesis, acetogenesis, actinorhodin-biosynthetic-gene-cluster, adenine-and-adenosine-salvage-ii, adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii, adenosine-ribonucleotides-de-novo-biosynthesis, adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i, aerobic-glycerol-degradation, amino-sugar-superpathway, assimilatory-sulfate-reduction, calvin-cycle, catechol-degradation-to-beta-ketoadipate, chitin-biosynthesis, citrulline-biosynthesis, d-galacturonate-degradation-i, d-xylose-degradation-i, desferrioxamine-b-biosynthesis, dolichyl-glucosyl-phosphate-biosynthesis, ethanolamine-utilization, ethylmalonyl-coa-pathway, fructoselysine-and-psicoselysine-degradation-escherichia-coli, gentisate-degradation-i, gluconeogenesis-i, glutamate-degradation-i, glutathione-biosynthesis, glycerol-biosynthesis, guanosine-ribonucleotides-de-novo-biosynthesis, inositol-phosphate-biosynthesis, isoleucine-degradation, isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli, l-arginine-biosynthesis-i, l-arginine-biosynthesis-ii-acetyl-cycle, l-ascorbate-degradation-i, l-histidine-biosynthesis, l-homocysteine-biosynthesis, l-lysine-biosynthesis-i, l-lyxose-degradation, l-ornithine-biosynthesis-i, l-tryptophan-biosynthesis, l-tyrosine-biosynthesis-i, lipid-iva-biosynthesis, lipoate-biosynthesis-and-incorporation-i, methylerythritol-phosphate-pathway-i, methylglyoxal-catabolism, methylglyoxal-degradation-iii, methylglyoxal-degradation-iii-escherichia-coli, mycobacterium-cysteine-synthesis-from-o-phosphoserine, mycobacterium-trehalose-biosynthesis, mycothiol-biosynthesis, nad-salvage-pathway-v, nitrate-reduction-i-denitrification, oleate-biosynthesis, peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways, periplasmic-nad-degradation, phenylethylamine-degradation-ii, phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway, phosphatidylinositol-phosphate-biosynthesis, phospholipid-biosynthesis, putrescine-degradation-ii, pyochelin-biosynthesis, pyridoxal-5-phosphate-biosynthesis-i, s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii, sedoheptulose-bisphosphate-bypass, shikimate-degradation-i, shikimate-degradation-ii, staphyloferrin-b-biosynthesis, superoxide-radicals-degradation, superpathway-of-menaquinol-8-biosynthesis-i, thiamin-diphosphate-biosynthesis-escherichia-coli, thiamine-biosynthesis, thiamine-diphosphate-biosynthesis-i, thiazole-biosynthesis-i-escherichia-coli, threonine-biosynthesis-from-aspartate-escherichia-coli, trans-trans-farnesyl-diphosphate-biosynthesis, tyrosine-biosynthesis, valine-degradation, hydroxypropionate-hydroxybutyrate-cycle.

Issues 1042–1082 track corrections to assay attribution, locators, copied text, qualifiers, coefficients, reaction roles and 57 knowledge levels. For issue 1048, hphb-edge-132 was already a prediction at the pinned revision. No change was needed there. Source-specific uncertainty stays in the descriptions.

### Claims retained after checking their context

graph: supported. Targets: methanogenesis-from-h2-and-co2, adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii, adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i.

Pathway interfaces can link steps without a shared explicit material. A negative control or a phenotype can qualify an otherwise supported edge. For example, native-ne053 keeps the conflicting cofactor assertions. The MtrA qualifier explicitly describes the subunit within the intact complex. The nuclear Rnr2 and Rnr4 assignments separate normal localization from redistribution. The model supplies the coefficient on nla-edge-016 independently of the similarity annotation.

## Findings

### issue-1025: Remove personal home-directory prefixes from portable research and review provenance (PR #1024)

major / open / confirmed; issue key: pr1024-1025.

The tracked tree at 3026a2e737 contains a personal home-directory prefix in 1,086 files, up from 612 on main at 400368900a. Counting files with git grep -Il for the specific home prefix gives 713 research files, 369 review files, three reports and one skill at the PR head. The increase is in research and reviews. This exposes local account information and makes evidence locators machine-specific.

### issue-1036: Review embedded BioCyc originals and personal data before release (PR #1024)

blocker / open / confirmed; issue key: pr1024-1036.

Six new authority records include original_base64 XML and projected metadata in data/identifier_authorities/sources.json. The two causal89 EcoCyc activities and glutaryl269 META G1G01-166, G-44560, G-44561 and G-80394 have outstanding redistribution notes. At least one projection includes personal contact data. Assess redistribution and privacy before merge or publication, including compressed fixtures. Reconcile any change with the complete-original verification contracts and hashes. Do not paste original payloads into this issue.

### issue-1037: Restore replay inputs for 29 authority source keys missing from the manifest (PR #1024)

major / open / confirmed; issue key: pr1024-1037.

Comparing sources.json keys with conf/identifier_sources.json leaves PathBank-SMP0000957-PW000940-2019, uniprot-P25906-2026-12-10-causal and 27 metacyc keys ending in 2026-12-10-causal. Recover exact acquisition paths, parser kinds, versions and original artifact digests before replay. Verify the MetaCyc projections against the original native frames. Do not guess request metadata.

### issue-1039: Align ontology replay with the causal authority additions (PR #1024)

major / open / confirmed; issue key: pr1024-1039.

data/identifier_authorities/ontology.json cites two additional QuickGO responses for GO:0005476 and GO:0032153 and Rhea 142 terms outside conf/rhea_identifier_updates.json. Check the incremental research ledgers against the original artifacts and ensure that rebuilding from the documented inputs reproduces every added term and label. The current producer alone cannot replay the QuickGO sources.

### issue-1041: Reconcile acetogenesis UniProt synonyms with the authority producer (PR #1024)

major / open / confirmed; issue key: pr1024-1041.

H6LBX7, H6LBX8, H6LBX9 and H6LFG7 have gene or locus aliases in sources.json that uniprot_terms does not extract. H6LBX7 also includes rnfC although the record identifies rnfC2 at Awo_c09290 and separately represents H6LC32. Verify the raw gene lists and document an exact supported projection before relying on the extra aliases.

### issue-1042: Keep the RpoS expression inference distinct from the fbaA promoter test (PR #1024)

major / open / confirmed; issue key: pr1024-1042.

sedoheptulose-bisphosphate-bypass sbp-056 cites a negative immediate-promoter result. The record separately supports a condition-specific expression association. Mark the inference and keep the promoter limit. M5 should inspect PMID 19838295 for the signed expression contrast before asserting activation as established. The local correction is in place. The original passage still needs checking.

### issue-1055: Remove duplicate QsuD evidence and unsupported kinetic precision (PR #1024)

major / open / confirmed; issue key: pr1024-1055.

shikimate-degradation-ii shikimate-ii-015 repeats MetaCyc:ENZRXN-17383 but lost the specific Km assertion from the earlier release. Keep the supported comparative statement. Verify 46.6 mM against the 22.5 original before restoring the numerical value. The local correction is in place. The original passage still needs checking.

### issue-1056: Supply evidence for the nuclear Qns1-GFP observation (PR #1024)

major / open / confirmed; issue key: pr1024-1056.

nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde curated-051 repeats the cytosol token from curated-050 despite targeting the nucleus. The descriptions mention both compartments. M5 should inspect PMID 12898714 Results and Figure 5 before replacing the excerpt. A token referring to another compartment is insufficient.

### issue-1067: Separate preparation-specific Tat1 blot evidence from the mitochondrial assignment (PR #1024)

major / open / confirmed; issue key: pr1024-1067.

l-tyrosine-degradation-iii and tryptophan-degradation each copy the tat1-plasma-membrane qualifier onto tat1-mitochondrial-membrane-candidate. M5 should check the specific mitochondrial fractionation evidence and constructs before assigning the preparation to that endpoint.

### issue-1075: Check GlcNAc pathway evidence against the actual substrate in the primary text

major / open / confirmed; issue key: pr1024-1075.

In #1024 amino-sugar-superpathway, amino-071, amino-072 and amino-087 use a ManNAc token from PMID:9864311. Their reaction is the GlcNAc PTS route. The token alone cannot establish GlcNAc uptake or supply to NagA, especially on amino-087 where it is the sole evidence. M5 should verify the specific passages and retain the distinction between the two substrates. Do not promote the earlier paraphrase to a quotation.

### issue-1082: Correct gene and product wording on the ascorbate annotation edges

major / open / confirmed; issue key: pr1024-1082.

In #1024 l-ascorbate-degradation-i, ascorbate-053 and ascorbate-054 say a protein record encodes ulaG or ulaA. Correct the UniProt assertion using the paired Entrez mapping. The uptake token on ascorbate-053 alone cannot demonstrate lactonase activity. Preserve the outcome boundary and check the primary text for a better excerpt in M5. The local correction is in place. The original passage still needs checking.

### issue-1083: Recover the protein XML provenance for curated-homoserine-077

major / open / confirmed; issue key: pr1024-1083.

In #1024 threonine-biosynthesis-from-aspartate-escherichia-coli, curated-homoserine-077 uses MetaCyc:HOMOSERSYN-PWY with a locator into the separate ASPKINIHOMOSERDEHYDROGI-MONOMER file. M5 should check the original bytes and supply the corresponding frame and digest before changing the reference.

### issue-1084: Clarify which version of the SbnB thesis evidence was inspected

major / open / confirmed; issue key: pr1024-1084.

In #1024 staphyloferrin-b-biosynthesis, sbn-edge-049, -050 and -058 lost support from DOI:10.14288/1.0228113 recorded on main. The current description says the thesis was unrecovered. The earlier digest alone cannot authenticate a fresh extraction. M5 should locate the archived source and explain the disposition or restore supported evidence.

### issue-1085: Keep the secondary BRENDA annotation distinct from the underlying paper identifier

major / open / confirmed; issue key: pr1024-1085.

In #1024 leucine-degradation, adh67-nadph-material-1 through -5, leucine-aldehyde-to-nadph-1 and yim1-nadph-reduction cite the journal DOI for BRENDA literature 763285. The title, locator and source version disclose the secondary origin, but a DOI resolver will return the article. Select and verify a stable secondary reference identifier with authority coverage. M5 should separately check the underlying donor-specific claims.

### issue-1086: Verify clipped primary excerpts against their claim and source location

major / open / provisional; issue key: pr1024-1086.

The named edges retain one to four word quotations flagged as stubs in the #1024 review. At least some are single labels without a relationship, such as the ManNAc example in #1075. M5 should reopen the cited passages, retain exact text and precise locators, and supply context only where the actual passage warrants it. Shortness alone does not invalidate an excerpt. Preserve independently supported structured assertions. The linked inventory identifies 131 records with edge coordinates.

### issue-1087: Check curator qualifications attributed verbatim to primary sources

major / open / provisional; issue key: pr1024-1087.

Each listed edge in #1024 has a source assertion identical to a qualifier description containing language about scope, access, external references or uncertainty. The reader cannot reliably separate observed facts from reviewer judgments. M5 should verify the attribution from the cited source and retain the limitation in the qualifier when it is the curator’s interpretation. Avoid treating a repeated factual statement as a defect by itself. The linked inventory identifies 32 records with edge coordinates.

### issue-1088: Recover specific support behind generic UniProt assertions

major / open / provisional; issue key: pr1024-1088.

These #1024 edges retain generic reviewed-entry text. Verify specific fields, evidence codes, cross-references and releases from the cited UniProt versions before restoring any omitted detail. The older assertion may describe another release. Distinguish direct localization or cofactor evidence from contextual inference. The linked inventory identifies 10 records with edge coordinates.

### issue-1089: Reconcile replay locations with the records identified by their references

major / open / provisional; issue key: pr1024-1089.

The #1024 reports identify local replay paths, cross-file pointers and internal annotations on these edges. M5 should match the referenced artifact and version to the locator and recover a reproducible original field or document coordinate. Check the archived source before substituting a new identifier or digest. The linked inventory identifies 11 records with edge coordinates.

### issue-1090: Check whether each cited assay supports the stated participant and reaction direction

major / open / provisional; issue key: pr1024-1090.

The #1024 records below pair edge-specific claims with evidence involving another substrate, preparation, species, reaction direction or assay target. Check the cited results to distinguish direct support from comparison or boundary evidence. Preserve explicit negative controls and reversible reactions. A contrast in an assay does not by itself refute a claim. The linked inventory identifies 23 records with edge coordinates.

### issue-1091: Check which construct and preparation each endpoint qualifier actually describes

major / open / provisional; issue key: pr1024-1091.

The #1024 review raised mixed or incomplete experimental scope on these edges. Check reported preparations against the endpoint, the assay and the explicitly described limitations. M5 should verify any missing details in the source before splitting a qualifier or changing an assignment. Preserve caveats where they correctly limit a source. The linked inventory identifies 58 records with edge coordinates.

## Recommended Actions And Acceptance Checks

### follow-1025

Remove personal home-directory prefixes from portable research and review provenance (PR #1024)

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1036

Review embedded BioCyc originals and personal data before release (PR #1024)

- Record privacy and redistribution decisions before publishing originals.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1037

Restore replay inputs for 29 authority source keys missing from the manifest (PR #1024)

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1039

Align ontology replay with the causal authority additions (PR #1024)

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1041

Reconcile acetogenesis UniProt synonyms with the authority producer (PR #1024)

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1042

Keep the RpoS expression inference distinct from the fbaA promoter test (PR #1024)

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1055

Remove duplicate QsuD evidence and unsupported kinetic precision (PR #1024)

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1056

Supply evidence for the nuclear Qns1-GFP observation (PR #1024)

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1067

Separate preparation-specific Tat1 blot evidence from the mitochondrial assignment (PR #1024)

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1075

Check GlcNAc pathway evidence against the actual substrate in the primary text

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1082

Correct gene and product wording on the ascorbate annotation edges

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1083

Recover the protein XML provenance for curated-homoserine-077

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1084

Clarify which version of the SbnB thesis evidence was inspected

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1085

Keep the secondary BRENDA annotation distinct from the underlying paper identifier

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1086

Verify clipped primary excerpts against their claim and source location

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1087

Check curator qualifications attributed verbatim to primary sources

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1088

Recover specific support behind generic UniProt assertions

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1089

Reconcile replay locations with the records identified by their references

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1090

Check whether each cited assay supports the stated participant and reaction direction

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

### follow-1091

Check which construct and preparation each endpoint qualifier actually describes

- Verify the retained original and document a reproducible source locator.
- Validate any correction and preserve historical evidence and review lineage.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| comparison | CultureBotAI/PathwayMech at 3026a2e737e4d8278896712f138ff1c1d9706c61; data/pathways and scripts/adhoc/reconcile_1024.py compare | supports | The field index compares each maintained YAML with its pinned blob. Every surviving quotation and reference pair occurred together in that same original record. |
| gates | PR 1024 worker gate logs | supports | The full suite ran in 125 parts. A one-test queue canary wrote a nonempty log and return-code file. Final supplemental tests covered the last packet edits, export, history, LinkML and rendering. The three skips were empty command-file parameters. |
| packet-00 | pr1024-agy-review-20261230/findings-part-00.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 19 reported items as leads against 3026a2e737. |
| packet-01 | pr1024-agy-review-20261230/findings-part-01.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 14 reported items as leads against 3026a2e737. |
| packet-02 | pr1024-agy-review-20261230/findings-part-02.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 14 reported items as leads against 3026a2e737. |
| packet-03 | pr1024-agy-review-20261230/findings-part-03.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 14 reported items as leads against 3026a2e737. |
| packet-04 | pr1024-agy-review-20261230/findings-part-04.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 18 reported items as leads against 3026a2e737. |
| packet-05 | pr1024-agy-review-20261230/findings-part-05.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 15 reported items as leads against 3026a2e737. |
| packet-06 | pr1024-agy-review-20261230/findings-part-06.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 17 reported items as leads against 3026a2e737. |
| packet-07 | pr1024-agy-review-20261230/findings-part-07.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 15 reported items as leads against 3026a2e737. |
| packet-08 | pr1024-agy-review-20261230/findings-part-08.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 16 reported items as leads against 3026a2e737. |
| packet-09 | pr1024-agy-review-20261230/findings-part-09.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 18 reported items as leads against 3026a2e737. |
| packet-10 | pr1024-agy-review-20261230/findings-part-10.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 18 reported items as leads against 3026a2e737. |
| packet-11 | pr1024-agy-review-20261230/findings-part-11.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 18 reported items as leads against 3026a2e737. |
| packet-12 | pr1024-agy-review-20261230/findings-part-12.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 16 reported items as leads against 3026a2e737. |
| packet-13 | pr1024-agy-review-20261230/findings-part-13.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 22 reported items as leads against 3026a2e737. |
| packet-14 | pr1024-agy-review-20261230/findings-part-14.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 18 reported items as leads against 3026a2e737. |
| packet-15 | pr1024-agy-review-20261230/findings-part-15.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 15 reported items as leads against 3026a2e737. |
| packet-16 | pr1024-agy-review-20261230/findings-part-16.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 19 reported items as leads against 3026a2e737. |
| packet-17 | pr1024-agy-review-20261230/findings-part-17.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 21 reported items as leads against 3026a2e737. |
| packet-18 | pr1024-agy-review-20261230/findings-part-18.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 16 reported items as leads against 3026a2e737. |
| packet-19 | pr1024-agy-review-20261230/findings-part-19.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 21 reported items as leads against 3026a2e737. |
| packet-20 | pr1024-agy-review-20261230/findings-part-20.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 20 reported items as leads against 3026a2e737. |
| packet-21 | pr1024-agy-review-20261230/findings-part-21.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 15 reported items as leads against 3026a2e737. |
| packet-code | pr1024-agy-review-20261230/findings-code.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 11 reported items as leads against 3026a2e737. |
| packet-merge | pr1024-agy-review-20261230/findings-merge.txt; Numbered FINDING blocks and COVERAGE lines | supports | Reviewed 10 reported items as leads against 3026a2e737. |
| coverage | pr1024-agy-review-20261230/expected.tsv; Record, last evidence number and part checked by scripts/adhoc/audit_1024.py | supports | All 285 names and final evidence numbers agree across the 22 packet reports. All 22 footer counts match the parsed findings. |
| issue-1025 | https://github.com/CultureBotAI/PathwayMech/issues/1025; Issue body and affected record or source identifiers | supports | Remove personal home-directory prefixes from portable research and review provenance (PR #1024) |
| issue-1036 | https://github.com/CultureBotAI/PathwayMech/issues/1036; Issue body and affected record or source identifiers | supports | Review embedded BioCyc originals and personal data before release (PR #1024) |
| issue-1037 | https://github.com/CultureBotAI/PathwayMech/issues/1037; Issue body and affected record or source identifiers | supports | Restore replay inputs for 29 authority source keys missing from the manifest (PR #1024) |
| issue-1039 | https://github.com/CultureBotAI/PathwayMech/issues/1039; Issue body and affected record or source identifiers | supports | Align ontology replay with the causal authority additions (PR #1024) |
| issue-1041 | https://github.com/CultureBotAI/PathwayMech/issues/1041; Issue body and affected record or source identifiers | supports | Reconcile acetogenesis UniProt synonyms with the authority producer (PR #1024) |
| issue-1042 | https://github.com/CultureBotAI/PathwayMech/issues/1042; Issue body and affected record or source identifiers | supports | Keep the RpoS expression inference distinct from the fbaA promoter test (PR #1024) |
| issue-1055 | https://github.com/CultureBotAI/PathwayMech/issues/1055; Issue body and affected record or source identifiers | supports | Remove duplicate QsuD evidence and unsupported kinetic precision (PR #1024) |
| issue-1056 | https://github.com/CultureBotAI/PathwayMech/issues/1056; Issue body and affected record or source identifiers | supports | Supply evidence for the nuclear Qns1-GFP observation (PR #1024) |
| issue-1067 | https://github.com/CultureBotAI/PathwayMech/issues/1067; Issue body and affected record or source identifiers | supports | Separate preparation-specific Tat1 blot evidence from the mitochondrial assignment (PR #1024) |
| issue-1075 | https://github.com/CultureBotAI/PathwayMech/issues/1075; Issue body and affected record or source identifiers | supports | Check GlcNAc pathway evidence against the actual substrate in the primary text |
| issue-1082 | https://github.com/CultureBotAI/PathwayMech/issues/1082; Issue body and affected record or source identifiers | supports | Correct gene and product wording on the ascorbate annotation edges |
| issue-1083 | https://github.com/CultureBotAI/PathwayMech/issues/1083; Issue body and affected record or source identifiers | supports | Recover the protein XML provenance for curated-homoserine-077 |
| issue-1084 | https://github.com/CultureBotAI/PathwayMech/issues/1084; Issue body and affected record or source identifiers | supports | Clarify which version of the SbnB thesis evidence was inspected |
| issue-1085 | https://github.com/CultureBotAI/PathwayMech/issues/1085; Issue body and affected record or source identifiers | supports | Keep the secondary BRENDA annotation distinct from the underlying paper identifier |
| issue-1086 | https://github.com/CultureBotAI/PathwayMech/issues/1086; Issue body and affected record or source identifiers | supports | Verify clipped primary excerpts against their claim and source location |
| issue-1087 | https://github.com/CultureBotAI/PathwayMech/issues/1087; Issue body and affected record or source identifiers | supports | Check curator qualifications attributed verbatim to primary sources |
| issue-1088 | https://github.com/CultureBotAI/PathwayMech/issues/1088; Issue body and affected record or source identifiers | supports | Recover specific support behind generic UniProt assertions |
| issue-1089 | https://github.com/CultureBotAI/PathwayMech/issues/1089; Issue body and affected record or source identifiers | supports | Reconcile replay locations with the records identified by their references |
| issue-1090 | https://github.com/CultureBotAI/PathwayMech/issues/1090; Issue body and affected record or source identifiers | supports | Check whether each cited assay supports the stated participant and reaction direction |
| issue-1091 | https://github.com/CultureBotAI/PathwayMech/issues/1091; Issue body and affected record or source identifiers | supports | Check which construct and preparation each endpoint qualifier actually describes |

## Limits And Additional Notes

- No fresh primary literature review or scientific status renewal. Source-dependent findings require verification before changing the remaining claims.
- The code and merge reports end with specialized coverage lines for 57 files and five records. Neither has a REVIEWED footer. They were assessed separately.
- The existing 846 reviews passed the shared checker. An ignored-file-inclusive search found no competing pr1024 keys. The prose reports have no structured predecessors.
- The first vendored check rejected the disabled push URL. Its retry and remote CI are separate release checks outside this observation.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
repository: CultureBotAI/PathwayMech
source:
  git_revision: 3026a2e737e4d8278896712f138ff1c1d9706c61
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 4ad6200062fc37c33e1392bcdb515e39ebb5b8f1f34ee2949fb8c1072b78e7c4
    role: context
  - path: conf/record_review.yaml
    sha256: a2d6578719a7d080eadc9520695ea7203618b0a7b274ee78fb25dbc17794876b
    role: context
  - path: conf/rhea_identifier_updates.json
    sha256: ea9aa6fc83d4aa5e1a9b71b0fe99991103e5fa95cce29e77a1ebf9fed0df91fd
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: c50bb7a33a14d5988f32621860c128631a916a518f1aa15a3178993872c42566
    role: target
  - path: data/identifier_authorities/sources.json
    sha256: 5d530a8a1431ab3b2364b3663f573eff95aca9184dfb97b32b5af48c6fd4cef9
    role: target
  - path: data/pathways/2-3-dihydroxybenzoate-biosynthesis.yaml
    sha256: e45b69ff668c28531c8d7ea919adc09f09443a29cd2cfbb483330ec49c21a7c6
    role: target
  - path: data/pathways/2-aminoethylphosphonate-catabolic-process.yaml
    sha256: e281a1f662ace5134504035a775b872fc53fe10bd875c54714dd21f31edf88b7
    role: target
  - path: data/pathways/2-methylcitrate-cycle-i.yaml
    sha256: b376800fe777d021295bfc687bdeb3ba9480b34cbc97b65d2d950baec5f73080
    role: target
  - path: data/pathways/2-phenylethanol-biosynthesis.yaml
    sha256: 2be12877c875bb52b9ad51d9496fc904bd28b16b97fb583970e0a4af96888b22
    role: target
  - path: data/pathways/3-oxoadipate-degradation.yaml
    sha256: 71dc171c2683797fd76c984193cd8e972ceeca176f391ea641193bc72f5077cf
    role: target
  - path: data/pathways/4-aminobenzoate-biosynthesis-i.yaml
    sha256: 04bc95c8e66456da547d2c0903686c9b015b528f9d0bed603abf3599e08ed0bf
    role: target
  - path: data/pathways/4-aminobutyrate-degradation.yaml
    sha256: a77fe2d4ecb87f4e35f8e16d4cf8ae25aec6431ef037d0a74ccef6684ddb4a07
    role: target
  - path: data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-i.yaml
    sha256: d62c9290af99bbb95334d9572eb114be531a5f8732438774824c953ad8cc95b2
    role: target
  - path: data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-ii.yaml
    sha256: fc188b61e70f911dbac719f43e7f74d0ebc71088a28c25cbde361c4c4a3f5a9b
    role: target
  - path: data/pathways/5-prime-deoxyadenosine-degradation-i.yaml
    sha256: 32e481c6d1e6d19cc8039f7105fe6ff9de7d1d60bdb24b1fb5950d0d62af044c
    role: target
  - path: data/pathways/5-prime-deoxyadenosine-degradation-ii.yaml
    sha256: 47c417ff27dc68d4cf48d001bbcbfae6a08fa6a70d1c9e7cd59143eefa468328
    role: target
  - path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    sha256: 87e306a56854032138dfbb75bb013874e71f75a84b9221212d76f33407a9de93
    role: target
  - path: data/pathways/7-cyano-7-deazaguanine-biosynthesis.yaml
    sha256: 16afa08ae188d5eeebf76338f72a15779f5123a4642ffb9ac490bef04657d446
    role: target
  - path: data/pathways/acetate-and-atp-formation-from-acetyl-coa-i.yaml
    sha256: 34801074326dd0af906cbe2f757b5db2d16030dd653efdeb75313eee03a3d892
    role: target
  - path: data/pathways/acetoacetate-degradation.yaml
    sha256: 83710aeeb3787f9e912fb8af1e40ec25592685d9152a31bfff985baa6ce85a0e
    role: target
  - path: data/pathways/acetogenesis.yaml
    sha256: 410df9c7370b4afe2949501b748d1a65b66954bd51c0e81f859b80832787f045
    role: target
  - path: data/pathways/actinorhodin-biosynthetic-gene-cluster.yaml
    sha256: 7cc97edb7d7b1153d3b760bdea291035acf0f4cd143dd6628f28685c0c184c09
    role: target
  - path: data/pathways/adenine-and-adenosine-salvage-i-escherichia-coli.yaml
    sha256: c73ce9c0b04c0983b3f0e90b143639e6f5e8e6a251d103d9883882410ffd10f1
    role: target
  - path: data/pathways/adenine-and-adenosine-salvage-i.yaml
    sha256: 68dd08fbec696c5c4e8d98d57d649b9cdd6c8693de0b6a335158d8e0db6f804b
    role: target
  - path: data/pathways/adenine-and-adenosine-salvage-ii.yaml
    sha256: 41c86a00384993d9522f80711681714cd0c05a5505321c6174f8abb2a799846b
    role: target
  - path: data/pathways/adenine-and-adenosine-salvage-iii.yaml
    sha256: 66fd695ad4bdac6c40543267f185021f3ec5d4c1d563985a86abf887e86fe98e
    role: target
  - path: data/pathways/adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii.yaml
    sha256: eab2079a3e42dfc687b53edde8650e707e3cddfd001db96857b92b942d7a03b5
    role: target
  - path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    sha256: 529863e00363a0a89e32efbe419c813cedec13e3bb86ea0d5e16e9158ba3fd43
    role: target
  - path: data/pathways/adenosine-ribonucleotides-de-novo-biosynthesis.yaml
    sha256: af0ad891f204ebad6d7be19dc2b7f5ad54f04612c55c92d2f692760029023163
    role: target
  - path: data/pathways/adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i.yaml
    sha256: 6450626d3d3cacda9ce5138c8cd9c7a36f37b4ed57e45a4f1eafcd83cb35c11f
    role: target
  - path: data/pathways/adenosylcobinamide-gdp-salvage-i.yaml
    sha256: 51785ab4e0ad1693c7459fe24e2b516914ad06d051595adfa7f19f4141d87407
    role: target
  - path: data/pathways/adp-l-glycero-beta-d-manno-heptose-biosynthesis.yaml
    sha256: 98120bdb5d8fbf4b5fc7f51c3c2eaa5d99dd02f2978f13495fd0ce744b167606
    role: target
  - path: data/pathways/aerobactin-biosynthesis.yaml
    sha256: 774f05e13d18f04e1d5be597dc90438806f2c0ce4842b3c1d8b60b494dc718d0
    role: target
  - path: data/pathways/aerobic-glycerol-degradation.yaml
    sha256: cb722edd0b9a6bb04e3353d5e83db8e7dbe8024180f5a660f88ff709890dd177
    role: target
  - path: data/pathways/allantoin-degradation-iv-anaerobic.yaml
    sha256: 2863fcea0434a3fc1448abfd015554635eef0456c2888c890f1763ffde17a5ac
    role: target
  - path: data/pathways/allantoin-degradation-to-glyoxylate-i.yaml
    sha256: 0a6d9123746946addd782015049a7f3d22c71010473f9c1760e336061ad3d6f9
    role: target
  - path: data/pathways/allantoin-degradation-to-glyoxylate-iii.yaml
    sha256: 561d063f3961d51dbb6519d8c582280f790c053e871af5344170c1cc963608f5
    role: target
  - path: data/pathways/allantoin-degradation-to-ureidoglycolate-i.yaml
    sha256: b3f137a76f8b30c0be86d92a48ddd106980dad1c105aca30fbf6c4445de3958c
    role: target
  - path: data/pathways/amino-sugar-superpathway.yaml
    sha256: 751e07067b246f7f0cc16e928cb29f6ad359c1566dad76a4c8fc82d154236b0e
    role: target
  - path: data/pathways/aspartate-biosynthesis.yaml
    sha256: b691ef23673c1b84bffd21ec41b2c4c2998ab69c7381a39c35e41a7a27db1b20
    role: target
  - path: data/pathways/assimilatory-sulfate-reduction.yaml
    sha256: ed7a787cce7ed55a5850eb23ee3fe1167783b36b3783b854b046e556f6ce443e
    role: target
  - path: data/pathways/bacillibactin-biosynthesis.yaml
    sha256: 493561be17ed5af81af31c07bc32d1178ce1fc153b6ea22077adb9e7cdcccbe5
    role: target
  - path: data/pathways/baesr-two-component-signal-transduction.yaml
    sha256: 519df0567484be27e1a52db08b1806a557b5272dfe65ec4a187b4473f6a2f88f
    role: target
  - path: data/pathways/benzoate-degradation-i-aerobic.yaml
    sha256: 9629a4032292350c7315cba3a9e5e8b608777eb5328185180addf94a923cd921
    role: target
  - path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    sha256: a90ed8a6d69c79eaf2fde536648dbc4c89b346c18dcf5df1fe40f609bd308c5d
    role: target
  - path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    sha256: f0be021ce1e9514e06e49d05670240329d7562612a682b8f40bdd0986c214001
    role: target
  - path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    sha256: 3af0049f04436381fb8e834fc4b3a3f80e19a62351117f1fe089f3429efb94bf
    role: target
  - path: data/pathways/beta-alanine-biosynthesis-iv.yaml
    sha256: 62a2eb7ee25ab949af6661b33c8f27c26dc8fea09ea4cfd247307f5db421f4a3
    role: target
  - path: data/pathways/biotin-biosynthesis-i.yaml
    sha256: 0dbdcc7f20da25425ca48eec81ee7afe4277d0aa3224ddc844d1a8c222ed8410
    role: target
  - path: data/pathways/calvin-cycle.yaml
    sha256: cf983eaf60a75fb5b10e520afdbb0c3a3866e000aba04538307bc10f90240255
    role: target
  - path: data/pathways/carbon-fixation-by-3-hydroxypropionate-cycle.yaml
    sha256: 635d69b91adaa9017b5a84198750160d3944f4a0e1b185406cf078a9515c6623
    role: target
  - path: data/pathways/carnitine-shuttle.yaml
    sha256: a380d6f95984478b8a0c57e2c86b0b48990b70cd111f47f3e5d2f1da7befb0f0
    role: target
  - path: data/pathways/catechol-degradation-i.yaml
    sha256: adea0d4467c4a26f776f0591649d0b1763ede4e4a489a6d26b06f50474a6c50b
    role: target
  - path: data/pathways/catechol-degradation-ii.yaml
    sha256: 4801dd67ba9345ca9739b44821ffbe79d25d91164446bd0ea3d0ea56985b757f
    role: target
  - path: data/pathways/catechol-degradation-iii.yaml
    sha256: ab5e0c63197763f62967620d685ed0b88f187dafcb56fb758e4154cc6c323b55
    role: target
  - path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    sha256: e357641ce6266f4ebb69168830c82323bf07576916d61dc24fd14a95884debc2
    role: target
  - path: data/pathways/chitin-biosynthesis.yaml
    sha256: 63b667a035f25825eac7ff27737653035bce9c1fcae303c92cf9a02d32737b7d
    role: target
  - path: data/pathways/chorismate-biosynthesis-i.yaml
    sha256: 2971aa7cc234aace616a7454cded3ce2208149b697a2cd28839c8e761b677707
    role: target
  - path: data/pathways/chromobacterium-violaceum-violacein-biosynthetic-gene-cluster.yaml
    sha256: eda6f7e927e4a0536ba1156e900b73b35a96da33e1095715f0bf84e8721bdc3c
    role: target
  - path: data/pathways/citrate-lyase-activation.yaml
    sha256: 3dd0572a2565aa00002557ce8606dc356af17ebd4f8356b1eab34db5c2d8b584
    role: target
  - path: data/pathways/citrulline-biosynthesis.yaml
    sha256: f2c8b479be1b64f96f8ba1704892be8d0b0b8f874f1e76d5955b510feb04b772
    role: target
  - path: data/pathways/coenzyme-a-biosynthesis-i-prokaryotic.yaml
    sha256: 9443fd27c462113ba2c10ccbf1c20fe71ea58622db27508e58b3d56197b5daa4
    role: target
  - path: data/pathways/conversion-of-succinate-to-propanoate-escherichia-coli.yaml
    sha256: b8c90160f371a87e7093d61ea848584f7db749bfd53b2ed3b4e25ca57f858afb
    role: target
  - path: data/pathways/curcumin-degradation-escherichia-coli.yaml
    sha256: ace97626a38f4a93c75c56794e79bca2235e30c644a5c2d1dcbff6314a484680
    role: target
  - path: data/pathways/curcumin-degradation.yaml
    sha256: ca40a854c1ab86ed4ec57c4f99e9240f4459163681b86cfbaa6c9719f5c304a9
    role: target
  - path: data/pathways/cyanate-degradation.yaml
    sha256: 871a8f30ec8b758d535de67259fb648f882951e119b1d05e993859be3e4a17f8
    role: target
  - path: data/pathways/cysteine-biosynthesis-from-serine-escherichia-coli.yaml
    sha256: efbca6ae7d47370f692f4fabc4b6f954db1265943a52a6f8fe5bc5a24f25a9ac
    role: target
  - path: data/pathways/d-arabinose-degradation-i.yaml
    sha256: 46b7ba57cfdd33694013f6641e34d1437246b080811ee4d94fc968616c200186
    role: target
  - path: data/pathways/d-galactarate-degradation-i.yaml
    sha256: b1c8c49269b816a5a597f879374661b8e66414cf09bd71cf4bb428696789d261
    role: target
  - path: data/pathways/d-galactonate-degradation.yaml
    sha256: eff2f6045363ae6c0d86f69f7013062c803108e3fffca05b438740616e4c0320
    role: target
  - path: data/pathways/d-galacturonate-degradation-i.yaml
    sha256: 9e74639328944f3352376718656ea9141f3595c1c06b845fa643ab68554f8333
    role: target
  - path: data/pathways/d-glucarate-degradation-i.yaml
    sha256: a16907f2bbdb3c28641a7b7d755d57766a9e56b76bf435396438f12d4735dbd6
    role: target
  - path: data/pathways/d-xylose-degradation-i.yaml
    sha256: 548493faf3697a4ebfb741064476d69f84f8ae3ce0344fc611e0b8d346029dbf
    role: target
  - path: data/pathways/desferrioxamine-b-biosynthesis.yaml
    sha256: db63c1145b39226994d6adc12528914695edb5465d16afadeca33b8df0c0d1e0
    role: target
  - path: data/pathways/dicarboxylate-hydroxybutyrate-cycle.yaml
    sha256: fec9a988b91f9f1badf8f3fe6e3b8c7ad1df7a6c056e8e7a03b4f85fe10555a2
    role: target
  - path: data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml
    sha256: a3e648880797403922a33a063723b3ef9d92142da2923e0a5baba231a7a96f47
    role: target
  - path: data/pathways/dolichyl-phosphate-d-mannose-biosynthesis.yaml
    sha256: e32b0b23bfd7108c0b7ee336038d43526fb05437555bb413dd7d6470923c64e7
    role: target
  - path: data/pathways/dtdp-l-rhamnose-biosynthesis.yaml
    sha256: 1b3cf3d3e268b7356f2641b6d1e0415dfc2b71d36727b62daaa27ca1559a2b79
    role: target
  - path: data/pathways/ectoine-biosynthesis.yaml
    sha256: 1b59ed50421ecb8d25f20155f55416e6305ef6b2acd612864175d2e05c90cfde
    role: target
  - path: data/pathways/entner-doudoroff-pathway.yaml
    sha256: 0ed8fca3c4045314a04eddb7ba114ad80d7125829145e06e588ba2ee06928fee
    role: target
  - path: data/pathways/epoxysqualene-biosynthesis.yaml
    sha256: b34154c07fa0b0f67f2c1425589617506ad963514ee0796aae3f0a9c506ea877
    role: target
  - path: data/pathways/ergosterol-biosynthesis-i.yaml
    sha256: 86b17c7be13350bc315f8e54df5bbe535a2544fefa886572799ccf4d7144d8d6
    role: target
  - path: data/pathways/ergothioneine-biosynthesis-i.yaml
    sha256: 5d0c94efd9697251268c57db64e297a41ffcdcdc34d87cd9c993a6004dc9f900
    role: target
  - path: data/pathways/ethanol-degradation.yaml
    sha256: 61bd06415a2937dc6f41042de6cb7070d4be774612d9921b88dacba5565f3507
    role: target
  - path: data/pathways/ethanolamine-utilization.yaml
    sha256: 2f2ff5fabfca48b5693a1bc17cbc7b4d19464ce1ca9bb2fc7c0b4dca871465e5
    role: target
  - path: data/pathways/ethylene-glycol-degradation.yaml
    sha256: 2769f83b1f43da846c145a56e35a7027ab9eb21a7313994002456df7bb068172
    role: target
  - path: data/pathways/ethylmalonyl-coa-pathway.yaml
    sha256: 98794c04c914276dfbf954c15670ded3d9ab17a2b974bfaf19c899cbc5e88493
    role: target
  - path: data/pathways/fatty-acid-elongation.yaml
    sha256: 920449459b08d984b5bd5bbcd2739ab870f6838a430ee3196cb65a769c1671b3
    role: target
  - path: data/pathways/fatty-acid-oxidation-pathway.yaml
    sha256: e075d75a8acd621bdb0b5f0c859a0d1acf197987ea5017fad76d73f9f571be23
    role: target
  - path: data/pathways/flavin-biosynthesis-i.yaml
    sha256: d86c99e04e11a93769119a96f8089747eeedc36369412e025dcb7fb54971790e
    role: target
  - path: data/pathways/folate-interconversions.yaml
    sha256: 2e5deb7ea1e8a5a7713f8df170f6289792bb280540d6a4a4bee29920d2537fff
    role: target
  - path: data/pathways/formaldehyde-oxidation-ii-glutathione-dependent.yaml
    sha256: faf19a6e652fb5903367fd204cff564dc5cf22d754bfc42a788f1264be620296
    role: target
  - path: data/pathways/fructoselysine-and-psicoselysine-degradation-escherichia-coli.yaml
    sha256: 5f09f17031862934ad14acb668db7af1f858c79094a04b21593f9bb40eeb770c
    role: target
  - path: data/pathways/fructoselysine-and-psicoselysine-degradation.yaml
    sha256: cd7facef197920c30c73d4d3ef6ec52dd24f3c1996f0b4da8603a6b2525b0cc6
    role: target
  - path: data/pathways/fructoselysine-catabolic-process.yaml
    sha256: cb2a4e5e899a5d4513f2fa4d4076310e30d9cff8a7db011ed9dbde3242daf996
    role: target
  - path: data/pathways/galactose-degradation.yaml
    sha256: b30173222e5d02add840f4c4430ba33942da62461f77c1002077840d584efa89
    role: target
  - path: data/pathways/gallate-degradation-i.yaml
    sha256: 78935eb25d4c2163bb9bde33a593f9362b14016ed507e46eae5c81dade2f8515
    role: target
  - path: data/pathways/gallate-degradation-ii.yaml
    sha256: 165f6b54e37a0b5f2a936de131109e9d508bcc2466841571b367ff05dcab7ad0
    role: target
  - path: data/pathways/gentisate-degradation-i.yaml
    sha256: b5ceac83954baa950bd55248700f1ec6f6974f3f4d20e80afa23fb6e946208cd
    role: target
  - path: data/pathways/gluconeogenesis-i.yaml
    sha256: e8a40e952a5dc36e6dff36d5bd71ea2f3e6d2ca599a5d054a137c68368f623f8
    role: target
  - path: data/pathways/glutamate-degradation-i.yaml
    sha256: 0605cb0b4e78500a0c4a61aa89902475e2d35e73c914955a52eb89c7962db712
    role: target
  - path: data/pathways/glutaryl-coa-degradation.yaml
    sha256: d1fac1ea35e97129af184e606f942700e3781c43954d8ea153f5bbaf9b9bed3d
    role: target
  - path: data/pathways/glutathione-biosynthesis.yaml
    sha256: 1f1e667b4ef31405d4f04dd3247526b300e064543c4bd04537cd828fbd10e5bc
    role: target
  - path: data/pathways/glutathione-degradation.yaml
    sha256: 873274c12c8154bb13e686459f4e9f23f19c8e847d53db604bd1ca14b854f89c
    role: target
  - path: data/pathways/glutathione-glutaredoxin-redox-reaction.yaml
    sha256: 4639bddfbb29226da2bde48109346b491948958cbfff983de81f624b6faf1363
    role: target
  - path: data/pathways/glycerol-biosynthesis.yaml
    sha256: 41ba4c82c2f73e5cf5ba02a64b70f4fa43a8f78358c60ea03289468a2e26ed0e
    role: target
  - path: data/pathways/glycerol-degradation-v.yaml
    sha256: 9d4ead78b69df1bfdd6cfc93412b4ff578587a8e664fb6cccab5186237d29930
    role: target
  - path: data/pathways/glycine-cleavage.yaml
    sha256: b953860ea32fa19fa5b7ba5d390ea6c52d2a9998d83b8f9b0a719ebb91b68139
    role: target
  - path: data/pathways/glycogen-catabolism.yaml
    sha256: ebcdb96c025ef1cbdee8b841d54908ff137222dd5ab2d8bb4587a37691bfba0b
    role: target
  - path: data/pathways/glycolysis-i-from-glucose-6-phosphate.yaml
    sha256: c06a720fc73d811919dd1cdcbf2a06f83e93ef0326c023e9d28ad243c0b9f2c5
    role: target
  - path: data/pathways/glyoxylate-assimilation.yaml
    sha256: 043fb325e0f5b8b9ed58d99dfca70ff320fb328afb74c98c697343082f0ffe8c
    role: target
  - path: data/pathways/glyoxylate-cycle.yaml
    sha256: 718ed6d165226c3bace46c7ac3df35ea1ffcbc709b73f33b4b4c29d035052671
    role: target
  - path: data/pathways/guanine-and-guanosine-salvage-escherichia-coli.yaml
    sha256: 260d3fa22b6f95f4495d6f6f94ac7370c2a3128896bbecbb0578db5f7e8eee17
    role: target
  - path: data/pathways/guanine-and-guanosine-salvage.yaml
    sha256: 6d9b6879a89c76d2e39c829dab0bf034be5f356915ae27f9c51bc1ba9e37268c
    role: target
  - path: data/pathways/guanosine-ribonucleotides-de-novo-biosynthesis.yaml
    sha256: dd3415d74df2d653d7bcb072f736d89f0dc88c5cd8a06cd415c42c8beb978e4d
    role: target
  - path: data/pathways/heme-biosynthesis-i-aerobic.yaml
    sha256: aedaa722b38dd95cca1b617cea03d88ed0e6ed265facb5560d7d0c1d35ab10b4
    role: target
  - path: data/pathways/hexaprenyl-diphosphate-biosynthesis.yaml
    sha256: 78fbab7cd310642923faccc29b6b27b1592764c57d943f288c5df725c0e5b399
    role: target
  - path: data/pathways/homocysteine-and-cysteine-interconversion.yaml
    sha256: 17d669feaa59a86c5306395ddb343d71d9847e54f908de195e98c7b2d7c00214
    role: target
  - path: data/pathways/homogentisate-degradation.yaml
    sha256: 5e35c4b8706f3344eac10611e676644fbec1aee41765bca30817204275febbd4
    role: target
  - path: data/pathways/hydroxypropionate-hydroxybutyrate-cycle.yaml
    sha256: a518b8d961c733613ef37910810790443471ab21445ee901cf0ffab0c768e14d
    role: target
  - path: data/pathways/inosine-5-phosphate-biosynthesis-i.yaml
    sha256: b83eb7584737acca9cdafbe2336b54989ea8431c68c901a2c3bbcadc6917114c
    role: target
  - path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    sha256: 577868a4e7b0287d67ecdd62a4b9740e06586e2bc8ccbc648961392306e9826f
    role: target
  - path: data/pathways/inositol-phosphate-biosynthesis.yaml
    sha256: 6e293beff50865c97c013d3b3032dfe165617922e0b085c463319f5a4a1a7620
    role: target
  - path: data/pathways/isoleucine-degradation.yaml
    sha256: 0c1337e4546e2c4e66ee97f40e833722ab9bd379653a7a68d1866b2ac73e3b5d
    role: target
  - path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
    sha256: 2d89468d4dc1934f190e3c17e022c2e89dd2a77625928927c315f74ce418b4a8
    role: target
  - path: data/pathways/l-ara4n-modified-lipid-a-biosynthesis.yaml
    sha256: ef30ed230dafee5e588d0e4a6a69b51444fca0a389f5b9bbeb6fd9aa6bc99a2b
    role: target
  - path: data/pathways/l-arabinose-degradation-i.yaml
    sha256: 0e32f28e87d6f576e91902042f3058d431eb04431f6fc34ce72039472a096ced
    role: target
  - path: data/pathways/l-arginine-biosynthesis-i.yaml
    sha256: 936c49ea03262c7145ef708e08a46123fc24b73d28ba9dc1044536cd052988b2
    role: target
  - path: data/pathways/l-arginine-biosynthesis-ii-acetyl-cycle.yaml
    sha256: 058cd5befacdd41826e0ba7ececa63563cdae6c6efa7eee567cc9ba57de69e6a
    role: target
  - path: data/pathways/l-arginine-degradation-ii-ast-pathway.yaml
    sha256: d5fad40bd970b7303d41627e54bac5a617a5452955f205f9b998562beff38952
    role: target
  - path: data/pathways/l-arginine-degradation-iv.yaml
    sha256: 117c91b6ef715b2498c8e2dbba50db3a682273ef42e003ec86fdb66bd0dd7a2d
    role: target
  - path: data/pathways/l-arginine-degradation-v.yaml
    sha256: 645dd39607d17e33bdd29a9f8429ba6328527ba3847400afad53b974a93dc6d8
    role: target
  - path: data/pathways/l-ascorbate-degradation-i.yaml
    sha256: 104f3a0ed59a1b62f5af8753c830e1811dd32c7ca894af6446e48243115fa88c
    role: target
  - path: data/pathways/l-asparagine-biosynthesis-i.yaml
    sha256: 0908a69095f73a49a9120041f63e67aa6ed0c7da4805b7ad7b6c6ecdf2784b02
    role: target
  - path: data/pathways/l-asparagine-degradation.yaml
    sha256: b80327d5817ec17b56f6aa65686730c6a691d39fa7714f64090a22b667615fa2
    role: target
  - path: data/pathways/l-carnitine-degradation-i.yaml
    sha256: 916c986abe1dee531a0b3fdb0e5ba55e5143cf130cffaa822dc5de1cd0ff7f95
    role: target
  - path: data/pathways/l-cysteine-biosynthesis-i.yaml
    sha256: b612c5089c52789a7e9677dd8bdbe8467a382d77a298b2863ff08df0103393b3
    role: target
  - path: data/pathways/l-cysteine-biosynthesis-iii-from-l-homocysteine.yaml
    sha256: a8f4249fe6dc4f352effa5b4ff1c6b66efa2f178c2465f3c718b31f8b1c450d3
    role: target
  - path: data/pathways/l-fucose-degradation-i.yaml
    sha256: 9b2cf5449f126f3b40ccd0f16d056960665393844c930da7b2f3f9bac1122fb8
    role: target
  - path: data/pathways/l-histidine-biosynthesis.yaml
    sha256: da25ab19b17e1b7c5f348fe72beaf7d9bc989020e9fbe8365bf6ed7bffa2ea65
    role: target
  - path: data/pathways/l-homocysteine-biosynthesis.yaml
    sha256: 261bc6290dda19e7aa5fe96682fc8d4fd67dd59edda95bc4abdf09e9125945b3
    role: target
  - path: data/pathways/l-homoserine-biosynthesis.yaml
    sha256: 8b33234df3b696c0eee8c92006083ccf3ab37dea4141b3e08d17a59c6d5125e5
    role: target
  - path: data/pathways/l-isoleucine-biosynthesis-i-from-threonine.yaml
    sha256: d05a629a62fb654080eccc41e4ce2a806fbecb4f012350d887196ae72c5066a7
    role: target
  - path: data/pathways/l-leucine-biosynthesis.yaml
    sha256: d9f02a98511b0be21a8c8f51d6c9ced74a52d9dcc638f3427457e450d15b5456
    role: target
  - path: data/pathways/l-lysine-biosynthesis-i.yaml
    sha256: 6d2855d92eae9bb51fe4bd72d225ad4158b214e0caa4330eac92077d0dffa556
    role: target
  - path: data/pathways/l-lysine-biosynthesis-iv.yaml
    sha256: c3aca3b6b28151e11c79738b603253d3d75a9b5fea66dbd5fc866d6c5dc5bd01
    role: target
  - path: data/pathways/l-lyxose-degradation.yaml
    sha256: 71bc2b643c4d3b8ad00151a7c8350ac0be0c4a45082d122cb01c6669b093160a
    role: target
  - path: data/pathways/l-methionine-biosynthesis-i.yaml
    sha256: 8cc39c772b0858e0ff17661296337ca3f920abadac1712c37c9c9aba52fe6d30
    role: target
  - path: data/pathways/l-ornithine-biosynthesis-i.yaml
    sha256: 2459cba4e7286d6ae937c6be4d7a65bda4379a1c9e7144f5610409d600b1cdd2
    role: target
  - path: data/pathways/l-phenylalanine-biosynthesis-i.yaml
    sha256: 7243cf8ac4deef71c3f291858788fef18ec19bfd7f3523c37aee6a865c132988
    role: target
  - path: data/pathways/l-proline-biosynthesis-i-from-l-glutamate.yaml
    sha256: c12051f91e4a07502081df25c333b6d0eaefe1182b02150dd8ce5cc530177074
    role: target
  - path: data/pathways/l-proline-degradation.yaml
    sha256: 84c2e2ca1a4d945472b90ccd1b33fea8ecd28f31cbf009fc708e3d68d45a0995
    role: target
  - path: data/pathways/l-rhamnose-degradation-i.yaml
    sha256: 6237cc9257452a703c7d0d101c685bfec0cec265cfe1850a77c022e4af51fe7d
    role: target
  - path: data/pathways/l-serine-biosynthesis-i.yaml
    sha256: 256beb0e1be5538724e5c6d48f56396995aa32c790f4458eb5f207102521e6f0
    role: target
  - path: data/pathways/l-threonine-biosynthesis.yaml
    sha256: 91c12a180166ec0494f3662cf878f54f9adb6582c610962d8f60c2ef1bdc4ecb
    role: target
  - path: data/pathways/l-threonine-degradation-iii.yaml
    sha256: 60deca35209287dcedb483679929c306237468363e0b41b62cd82cd8784d1c45
    role: target
  - path: data/pathways/l-tryptophan-biosynthesis.yaml
    sha256: 88e2c792ef98bf62e66e32e208fc64cf34d42cb4d4f82dc7d0ccef7add5a78bc
    role: target
  - path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    sha256: 56b7a6d48b941b44a0fc7a5b66be43f5f2680341cad37eb8054c1c5081fb99a9
    role: target
  - path: data/pathways/l-tyrosine-biosynthesis-i.yaml
    sha256: d7670586d4da3997bf6f8f8bde96476fce96714cf34448d401cc4fa689c499d8
    role: target
  - path: data/pathways/l-tyrosine-degradation-iii.yaml
    sha256: 3eab4f988c9d75be52a3eb8ac20055603139e3e2610755aa02865b3aab2745e3
    role: target
  - path: data/pathways/l-valine-biosynthesis.yaml
    sha256: b0a6897dbe32f6090099303d0df7c4ca17adb8089e670c86e2888338ba2f7b7c
    role: target
  - path: data/pathways/leucine-degradation.yaml
    sha256: f74059edb1f059cbdb28e3b2be97e735fa33fd36c9541e85692cee12b1fa4077
    role: target
  - path: data/pathways/linearmycin-biosynthetic-gene-cluster.yaml
    sha256: 58c1a0a77b05b066c211b0a27503546ab7fecfefb94bc9e8b10f22c65aa8d500
    role: target
  - path: data/pathways/lipid-iva-biosynthesis.yaml
    sha256: 4c9bc7fd546d3b9db33798e6b2756203418ab70f86332fe511b18c78ae0ca4da
    role: target
  - path: data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml
    sha256: d9e74d6d0cbf492a84499980ea7f17877130b8f97b22ca67ed1739e058bfb7f3
    role: target
  - path: data/pathways/mannose-degradation.yaml
    sha256: 475e085eff7316c15997880fc3a380ff4067936d0d40136a633fd1769f2531bd
    role: target
  - path: data/pathways/mannosylglycerate-degradation.yaml
    sha256: 1f2f1d3de9e13662e01dda986658ad5108ed33ceb38b81e5692bc6bf69647162
    role: target
  - path: data/pathways/methanogenesis-from-acetate.yaml
    sha256: 5688e3fd620592fed11e870582eb6464469e2598bd308e8ac29d2faf847f4350
    role: target
  - path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    sha256: 5eff56189ac95768f3ecf5c9248d895c76781a1975ad4225ec95385d48a1e244
    role: target
  - path: data/pathways/methionine-salvage-pathway.yaml
    sha256: 8ddad822537a5ebcfa3ef2347ed363ef144e0ecd997c214d457f32038cb37dbd
    role: target
  - path: data/pathways/methylerythritol-phosphate-pathway-i.yaml
    sha256: 48a00e8e93aeec2c672192e4108fe83b124db3730d38f4db8625c80f23d04bf7
    role: target
  - path: data/pathways/methylglyoxal-catabolism.yaml
    sha256: 0f774c99a243c7de31e095973129247e2e13d7411f0fd6d582816f6ff614ae9d
    role: target
  - path: data/pathways/methylglyoxal-degradation-i.yaml
    sha256: 540e21e45bf4d4f058dd432521bf4c433845df3bdb9b2a9809d5086df9357e23
    role: target
  - path: data/pathways/methylglyoxal-degradation-iii-escherichia-coli.yaml
    sha256: f466e68a6290d6bdc242cfd170d535548915644ad0281027a8de6fca87c48a4a
    role: target
  - path: data/pathways/methylglyoxal-degradation-iii.yaml
    sha256: 8a63cbb8d7cc2b089da911f0a3e7c257d4b9975051de84165a758b80955c6f32
    role: target
  - path: data/pathways/methylphosphonate-degradation-i.yaml
    sha256: a78ce489c64262772d11c2f8b61f69b9de6d35d0bbfec1a2fbbaefc0354add4b
    role: target
  - path: data/pathways/methylthiopropanoate-degradation-i.yaml
    sha256: a4925b7a1388936cd46262e9e5c41e7a5f07a2f55a03f32fe80ef3caf2d9a80d
    role: target
  - path: data/pathways/mevalonate-pathway.yaml
    sha256: b25b97a6d8b2c8f51c42657a709ca63d9a820c4498f8733853fdcc28c2d6290a
    role: target
  - path: data/pathways/molybdenum-cofactor-biosynthesis.yaml
    sha256: aa8a634bbd7a56417dc720ee8d830bea4438e99d3bfa3288eb01c17c08cdb18e
    role: target
  - path: data/pathways/mycobacterium-cysteine-synthesis-from-o-acetylserine.yaml
    sha256: c5449ea5164a93e64757e3050a721fc54a7387ea509817a20940f394b9e07389
    role: target
  - path: data/pathways/mycobacterium-cysteine-synthesis-from-o-phosphoserine.yaml
    sha256: 67c3e1f58446c39f2b3ea24bc1db3dad6562e5f0764f8b7eb3dc6177646d8d40
    role: target
  - path: data/pathways/mycobacterium-sulfate-assimilation.yaml
    sha256: 9de1736627f8a27b75928661f309177e5fa6978e25ba9e238e4a8527c496bc10
    role: target
  - path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
    sha256: 513c2268398781436f14ea57b11fd5651c2edb73d33e138fc5d3180a7e0b861d
    role: target
  - path: data/pathways/mycothiol-biosynthesis.yaml
    sha256: cf1a1f99cfd6e4561ddd3c49610ca2916b6bcbd4bab16c41f5621a7dbabfc130
    role: target
  - path: data/pathways/mycothiol-catabolism.yaml
    sha256: 441b2661368cfd0ccc0643a2d8bc0ee28ec0ccc4835e804a4b3f54b5983c89d7
    role: target
  - path: data/pathways/myo-inositol-biosynthesis.yaml
    sha256: 966c161e749082ea8c926c4e4c293a4c253dba84461ab59c4ad372740f40c7c2
    role: target
  - path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
    sha256: 9d13abebef44b4b9ed527922e5a6f410eb1f6e5e713a6d8d6fd83f50f1bdf202
    role: target
  - path: data/pathways/n-acetylglucosamine-degradation-i.yaml
    sha256: 02b90f15f9fb3d1aeb1d4d4fdc7a97b952f9e6434c2d19c6ad65c54c5540813e
    role: target
  - path: data/pathways/nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde.yaml
    sha256: 77d9d516c3ef065acbf1425df89a101db1c2e8093c88c205edf78418c97f9b4a
    role: target
  - path: data/pathways/nad-de-novo-biosynthesis-i-from-aspartate.yaml
    sha256: 6c0b89aeb49e3270f1925c960af06e2c09dc4b5a1b11546f2f594e0390eeaf6d
    role: target
  - path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
    sha256: 0353c0e1dadf2ddf4a0da32594d27167f662db610a0d141cf0356fc48b5eb610
    role: target
  - path: data/pathways/nad-salvage-pathway-i-pnc-vi-cycle.yaml
    sha256: 5b5f7498696ee3f673ceba29692b3fbe070dd87bc87032a2b8ee9923455cc824
    role: target
  - path: data/pathways/nad-salvage-pathway-iv-from-nicotinamide-riboside.yaml
    sha256: f32d58462bb131a9a581addfd963e82c3b69870e48f01a3dbae530d0f92148d3
    role: target
  - path: data/pathways/nad-salvage-pathway-v.yaml
    sha256: 41e2bac86225a3dadbef7e2f182ab0679facd16cd073590e31f5b09badc7bb2d
    role: target
  - path: data/pathways/nicotine-degradation-ii.yaml
    sha256: 899a49666acccc76fed7476f123ba466914166af179f635acb7ab37fb68f4577
    role: target
  - path: data/pathways/nitrate-reduction-i-denitrification.yaml
    sha256: 2a77635638b3934d90aa5fb0e5c0449100c5c7f5f736e25e899860cd0c05f22d
    role: target
  - path: data/pathways/nitrate-reduction-viii.yaml
    sha256: 28036ee7398772999e4167569a44f5dd54540f8e4504869ac08b4e07556b6446
    role: target
  - path: data/pathways/oleate-biosynthesis.yaml
    sha256: 885545b54622f602d356c55b367943dc5d7519e242231d3013b9338c6f2b42fe
    role: target
  - path: data/pathways/oxalate-catabolic-process.yaml
    sha256: bb04fe28f4b2c64ec116b1cf19b28bae31283581c563e93811b6f38c59ba5cd9
    role: target
  - path: data/pathways/palmitoleate-biosynthesis.yaml
    sha256: 07470d944d5365bf03325de80cac35037fec0ce3568285f1b6c9859d41483fbd
    role: target
  - path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-i.yaml
    sha256: 191e1f767d01b95172e6452625f3e9bdab46391b9142855f1162134d91aa50bd
    role: target
  - path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml
    sha256: 3965d9fbac242371f93502e18899e59fd5ac916d797ab597177ceb60d0583f82
    role: target
  - path: data/pathways/pentose-phosphate-pathway-oxidative-branch-i.yaml
    sha256: 6b45e88bdcee7fece7bc350c4fc5d9adccf424410e45a1d15d4ac29b04335e53
    role: target
  - path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    sha256: f5b0c6bf4e704740f5d61c18245c4a57be0649c79769b0866b9e7d521efcab09
    role: target
  - path: data/pathways/periplasmic-nad-degradation.yaml
    sha256: 58fa5e99ec9bc8209fa6161f8d819682e4468f84df161b31e27fd2089901be8b
    role: target
  - path: data/pathways/petrobactin-biosynthesis.yaml
    sha256: 1e70e476786917f937e7be89e528ad8f37a59c95bea99936af98f4679822eea0
    role: target
  - path: data/pathways/phenylacetate-degradation-i-aerobic.yaml
    sha256: e483c5178db13b1106880fa75693863e4e63bdb0440399f86d426dcd4d4d009f
    role: target
  - path: data/pathways/phenylalanine-biosynthesis.yaml
    sha256: 40a49a60cad4f738d0ecb1b65b94f4980d05718df884ec142959d09f20e2609f
    role: target
  - path: data/pathways/phenylethylamine-degradation-i.yaml
    sha256: 81bb76dd46d56245ee81acd2563284d6bf781c1c87c99750e24e7c2bb5c7ac67
    role: target
  - path: data/pathways/phenylethylamine-degradation-ii.yaml
    sha256: 35da9f19d87a42b170596754baeed1b8ed7ac79351a1eeb9f7f182d6726212f8
    role: target
  - path: data/pathways/phenylpropanoate-and-hydroxyphenylpropanoate-degradation.yaml
    sha256: d9e3d27baca9898e9b9fe510c695937cc8e35fc31e7ffafdc9647490d4b90466
    role: target
  - path: data/pathways/phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway.yaml
    sha256: 35b2662bd1d5d5d15767d8e8f08e2e96d2c1bfdfa45536fb0339a5bdfb37b116
    role: target
  - path: data/pathways/phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway.yaml
    sha256: fdb6b51863de477517c9c9fe0676e3fcb4eac3de68e8756fafea9532c58654dc
    role: target
  - path: data/pathways/phosphatidylcholine-biosynthesis-i.yaml
    sha256: 4b986374c4447492537617bf397546d9895a766ea21f62d5c74cb41217736c15
    role: target
  - path: data/pathways/phosphatidylethanolamine-biosynthesis-i.yaml
    sha256: a644582a37b7d09d0a8d9252673f38e455bafb625983c714b9eb0365d17bd712
    role: target
  - path: data/pathways/phosphatidylinositol-phosphate-biosynthesis.yaml
    sha256: 9507f061702c9b4de82aee70cc2931ccea47f29c9d73623310d8cf625eb307e8
    role: target
  - path: data/pathways/phospholipid-biosynthesis-ii-kennedy-pathway.yaml
    sha256: c0412c607f8dbf81303f4bdf73685db0bdca1925be6fa1238aa2e95f0bccb1a7
    role: target
  - path: data/pathways/phospholipid-biosynthesis.yaml
    sha256: 8cfa70cfa6cbf6fbb0d12c5c58c81afb1eb68fa96eedb9d46f8b0a8f4e4ac5fd
    role: target
  - path: data/pathways/phospholipids-degradation.yaml
    sha256: b4cdfa6984226ef33c1039517c1e665d5ed895e8411436253b9910b852a802e3
    role: target
  - path: data/pathways/phosphopantothenate-biosynthesis-i.yaml
    sha256: deed7e368cfb043eb1a0a19537cd1659750300e6f49f1b265ef8af6bde2a9d1b
    role: target
  - path: data/pathways/polyhydroxybutanoate-biosynthesis.yaml
    sha256: db0e81129f88ca27b4af5c17a2dba9ea2be285c27b00719eb0054f2fcb7623e1
    role: target
  - path: data/pathways/ppgpp-metabolism.yaml
    sha256: a268b721dcb48627e85f7eaf10e3694c12bdd2fa15095f9d73ffc645f85d1d78
    role: target
  - path: data/pathways/protocatechuate-meta-cleavage.yaml
    sha256: e6cd2feda8f3b0cc16d170745a7ceb742e9393203f3cd7aaa98e4045ad116ebb
    role: target
  - path: data/pathways/protocatechuate-ortho-cleavage.yaml
    sha256: 8d881a5bb43aef94e5f7a0cbf728b543ee883b0936f7bcd740354e6a75bf7936
    role: target
  - path: data/pathways/protocatechuate-para-cleavage.yaml
    sha256: 5c1d78a323aee9c9c1178844287f5c54428409a524da574564bc265fdee520d1
    role: target
  - path: data/pathways/pseudouridine-degradation.yaml
    sha256: e6b6654e14cd93cb720fce81f26a47db453f785c7a30d70ad48c001020608074
    role: target
  - path: data/pathways/purine-deoxyribonucleosides-degradation.yaml
    sha256: 89d93044cb980efa6ab59c0ae0653900ace21e7c482acea6e8a88a639a4dc9cb
    role: target
  - path: data/pathways/putrescine-degradation-ii.yaml
    sha256: 25df7529bf4198946271381ba2fab702b946535bd4dd1310cc3a5baf855ca522
    role: target
  - path: data/pathways/pyochelin-biosynthesis.yaml
    sha256: 3338d415ceefd52ba300cced9af35c43836a93ddcd508eab6e38641559316f78
    role: target
  - path: data/pathways/pyridoxal-5-phosphate-biosynthesis-i.yaml
    sha256: df862ccad63422c4f163e22b8ecc0d2b97b4b7b53460f52ff7780810155b085c
    role: target
  - path: data/pathways/pyridoxal-5-phosphate-salvage-i.yaml
    sha256: 230a7c8dee5ebde896b098394eeac6cf7f14d09becdfbd5760c8ecd66533dbf5
    role: target
  - path: data/pathways/pyrimidine-deoxyribonucleosides-degradation.yaml
    sha256: 40cc6ccc975ba049c4a7844b678c4ed7ea68e21d7b3e209c8fb8c3366ad90182
    role: target
  - path: data/pathways/pyrimidine-deoxyribonucleotide-salvage.yaml
    sha256: f72c10aad43a326bb2c8403ec3f91296af8603a6a593cc0e68c2d49034979536
    role: target
  - path: data/pathways/pyrimidine-ribonucleosides-degradation.yaml
    sha256: 8994fbeaa271905d82de17d242f82c0d91022b60a88a5f9277ee06dd91eb8665
    role: target
  - path: data/pathways/pyruvate-decarboxylation-to-acetyl-coa.yaml
    sha256: b364790c2317924d59102bf7ce3f5c9f28d1e3a753e98cd2c0bf9754ad75159c
    role: target
  - path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    sha256: 5a33e392ebfca83bc32573c67092910fdf0b12d6ee3659c9ebfb8f6360184e8a
    role: target
  - path: data/pathways/pyruvate-to-cytochrome-bd-oxidase-electron-transfer.yaml
    sha256: b2d82e762dfef57dede859847b8e4f8e4284e050addf6363f0d714e42c3eb65a
    role: target
  - path: data/pathways/quinate-degradation-i.yaml
    sha256: 137f675e590aa8904a0e029645ac30d68fadc8444831138730b2dd0df6458ced
    role: target
  - path: data/pathways/quinate-degradation-ii.yaml
    sha256: 4d67b196e137d2b2ef0216b06dab81d8233cd3f079e2678ec676a7f4ef8403f8
    role: target
  - path: data/pathways/riboneogenesis.yaml
    sha256: d052672f44853fbd49a957ba944526da48ac7d1aa8125eecb95b4366ddd0259f
    role: target
  - path: data/pathways/ribose-phosphorylation.yaml
    sha256: ec690c8ff84d3e8bcc484d0ffcf30e2e885e8b47084540194c849f3129993035
    role: target
  - path: data/pathways/s-adenosyl-l-methionine-cycle-i.yaml
    sha256: 42d98fd36283468131a2231aa5dc1fd598ac069c5fb0fda2654a6b294c70aa86
    role: target
  - path: data/pathways/s-adenosyl-l-methionine-cycle-ii.yaml
    sha256: cad07ff706195967a10334ce701c154e388da827b016175e30d303bfe25fcd9a
    role: target
  - path: data/pathways/s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii.yaml
    sha256: f0e69ece07afa65cf0a79a6c7d667a0535117f5485ea169c963772d60f8bfa98
    role: target
  - path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    sha256: 2e0923c9d3c632acfffdf1f5b36f6854ef11baf4ddb28280e951daa72ce25aaa
    role: target
  - path: data/pathways/sedoheptulose-bisphosphate-bypass.yaml
    sha256: 2113294da7218b2569d04deec59025b3b7a96496c9b7d302a088855a286dc4c6
    role: target
  - path: data/pathways/shikimate-degradation-i.yaml
    sha256: d878179370176533e4eab957da3a4e2872f2ddc74c14c984c25865f14e3e7f99
    role: target
  - path: data/pathways/shikimate-degradation-ii.yaml
    sha256: 0e78e4ff119b07e00f0bfee9dfa0328611baae692ee02c00b4e9d15dd621f483
    role: target
  - path: data/pathways/siroheme-biosynthesis.yaml
    sha256: fdd41f6e4fd835727f571f5e6cdfd7c80a16e2cff0ac785c0785d28e328cb415
    role: target
  - path: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
    sha256: 93e9a2240378c43a7d135e322219afc66caa74cc0f7f4caf3fe169230f6b4b39
    role: target
  - path: data/pathways/spermidine-biosynthesis-i.yaml
    sha256: 2920eccb375c6cbc713a816ebef9cb842970af965439997f40208b6c3b15cf70
    role: target
  - path: data/pathways/spermine-biosynthesis.yaml
    sha256: c58506e603c56204e8d1be345e304dc5b75ce77c5f6dd902531b8ddaf7b2e55d
    role: target
  - path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    sha256: f7e355fbba9b489b4fb7fce9a60026dff1f74637afed42bb17e52adee8a03d59
    role: target
  - path: data/pathways/sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster.yaml
    sha256: d797d8a0977341185e1bb88c2a8a3b894dcaa18a00381597723936b65ff0b92e
    role: target
  - path: data/pathways/staphyloferrin-a-biosynthesis.yaml
    sha256: b4f5b33140b5608b8ef4624e632c44e429d8296b97e5ebf681141211ee7faf24
    role: target
  - path: data/pathways/staphyloferrin-b-biosynthesis.yaml
    sha256: d9d5b75daebc448ad8559e557102bc0cfd76948d41cde2d07656b69cba705186
    role: target
  - path: data/pathways/succinate-to-propanoate.yaml
    sha256: 5944162de5311a06a2b0adb4af6151af317f96a6e07da81cf688172788d56fce
    role: target
  - path: data/pathways/sulfate-activation-for-sulfonation.yaml
    sha256: c4405e8156d18ca51c6c1baf8a19f96e2b2a7ce5a5c6b27d6de0aca81b1c9a0d
    role: target
  - path: data/pathways/sulfoquinovose-degradation-i.yaml
    sha256: 346543b2ca3f735d8b2e832ffb4136a5110a719b81f02c3cab519b5e8bc2fe1b
    role: target
  - path: data/pathways/sulfoquinovose-degradation-ii.yaml
    sha256: 29088f32c0efa7e62f11dab6c4a175405b34c449a637c2d82be2fcd0a35b5d5e
    role: target
  - path: data/pathways/superoxide-radicals-degradation.yaml
    sha256: c18f24ded931e5586697d913c95cece36bcf93d9f494161814e38f5772e8912e
    role: target
  - path: data/pathways/superpathway-of-menaquinol-8-biosynthesis-i.yaml
    sha256: 897ca7cb5085a550ee622e099c011248908a59b4dc1656c85c4755f913d79c85
    role: target
  - path: data/pathways/tca-cycle-detailed.yaml
    sha256: b78fe2e3e1584b242eedd21b165facf26ace97bdeca070786793a63246408551
    role: target
  - path: data/pathways/tetrahydrofolate-biosynthesis.yaml
    sha256: 664f35623d4501d4ec4d3bdc23b028d63bf1b2895f90badce8b356bd56691e8e
    role: target
  - path: data/pathways/tetrahydromonapterin-biosynthesis-escherichia-coli.yaml
    sha256: 2b5d589f68d34c2df19a6c9267bfc3f1bbeb89c5dd9242e6685cae1cf5df100f
    role: target
  - path: data/pathways/tetrahydromonapterin-biosynthesis.yaml
    sha256: 009ee218b03e420f34abeefa41b126337f9988299d5ec111c0244230ce40813e
    role: target
  - path: data/pathways/tetrapyrrole-biosynthesis.yaml
    sha256: df654d2493b51c0b7e51c28b671f46f43a340144977facd69fd3931c96675bfd
    role: target
  - path: data/pathways/thiamin-diphosphate-biosynthesis-escherichia-coli.yaml
    sha256: b5c23aaec498e456fc0e6ff249cdc23307aa105d6ef6aba302dba2f96f850db4
    role: target
  - path: data/pathways/thiamine-biosynthesis.yaml
    sha256: cfe86ed135602a9f3009c1de79c92ec44d84cdc771007a5b8761f5f70b3c3535
    role: target
  - path: data/pathways/thiamine-diphosphate-biosynthesis-i.yaml
    sha256: 22601acd44c675c9f4e34f75cf04031684885f85a31150fa9ec2a8b2346ad5b4
    role: target
  - path: data/pathways/thiazole-biosynthesis-i-escherichia-coli.yaml
    sha256: b90f2db1f7ca0397356b0a6ae229794a2981aa61cb4c444880c21a8fd723d457
    role: target
  - path: data/pathways/thioredoxin-pathway.yaml
    sha256: c69a1bbd5e13aef64793df30bceeaae428f1c7c648e0e7bab4566a29b629374d
    role: target
  - path: data/pathways/threonine-biosynthesis-from-aspartate-escherichia-coli.yaml
    sha256: 9eb4193d48d9f20b2c4f890214782bb03a91c3043c2490afb0317ca93ef6a8c2
    role: target
  - path: data/pathways/threonine-degradation.yaml
    sha256: d8239c248d55a1380ebe32f91223c3cb4ca7f531689abc8def84e016ad69397c
    role: target
  - path: data/pathways/trans-trans-farnesyl-diphosphate-biosynthesis.yaml
    sha256: 3285388f764437ce0f65ca014f9016c661cd2609913d8073d5909007425e461c
    role: target
  - path: data/pathways/trehalose-biosynthesis-i-escherichia-coli.yaml
    sha256: 7849824a2ab59840bfce27e77d5ac44b2ad44102858f3511598c50a271730482
    role: target
  - path: data/pathways/trehalose-biosynthesis-i.yaml
    sha256: 7ddfc348b76754234803cd45577521a6b3e1375199bba55640a84f0952a6345e
    role: target
  - path: data/pathways/triglyceride-biosynthesis.yaml
    sha256: 9d5e51d37359c05943023f6a5bb2a9cb5d57686ea041d285fe37de93c607b8f5
    role: target
  - path: data/pathways/tryptophan-degradation.yaml
    sha256: 6f8ccac5e8d7eadfe76dc847d55279d927724134b33d0cb892a5b8be334ed7cb
    role: target
  - path: data/pathways/tyrosine-biosynthesis.yaml
    sha256: 57dcfd0c94700bc98c5a20cdec5c2700528cdba4597945b304a92f70b47d671c
    role: target
  - path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
    sha256: 7197df30a0a74beae68b1ec10c7f033ccffce0b1b3d30ec803d25be0b448f9cc
    role: target
  - path: data/pathways/udp-n-acetylglucosamine-biosynthesis.yaml
    sha256: 3a97018023b77fa45f2e7dc46a15daaf733f98c9d1c5b5c7ea5d3f3fd6c77a63
    role: target
  - path: data/pathways/ump-biosynthesis-i.yaml
    sha256: a98268890b6b6d306f86b85ac08d2bcf4f3494ca87e636f12a87b2de84c58e03
    role: target
  - path: data/pathways/uracil-degradation-iii.yaml
    sha256: 2f9007b1b96cb98bd8fd505583d9fd5d453e6e200db7514c3a618873a7b97e33
    role: target
  - path: data/pathways/urea-degradation-i.yaml
    sha256: d099c615cb772a7eda7f9b4af9b7a21161d576899436f0ef8d903f6c76606a95
    role: target
  - path: data/pathways/utp-and-ctp-de-novo-biosynthesis.yaml
    sha256: 946e0f139f2d46aacb56bcfac373a473c311102fcfb81c1d7afb5acd1f36c0fd
    role: target
  - path: data/pathways/valine-degradation.yaml
    sha256: c3fab7ac7929f632b6924bd2396f4a5e7ce563fa96997e535567ae4bfceeb886
    role: target
  - path: data/pathways/very-long-chain-fatty-acid-biosynthesis.yaml
    sha256: c2065ab939f1f2b065fb2d2dd631c83d4483dd467b42635a2cfa831168e67490
    role: target
  - path: data/pathways/xylose-metabolism.yaml
    sha256: ea7a9088bf0f23271467222122335701de0dd059a99e5db616441f684fa3f631
    role: target
  - path: data/pathways/zymosterol-biosynthesis.yaml
    sha256: 993d36ffa72a824cc76988aa9ee5e373272ede1a93e08dc18621cbc2936275d9
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 19831eb19e9e0c2395ab643bdd43e7e9af2dc151e3fc8c1529b84612b8d73a6b
    role: target
  - path: docs/CURATION.md
    sha256: 2a90c445177b52a179df6b4ee237dbff61e6bcf0e7918a798764dcb0e9292e0b
    role: context
  - path: docs/HARMONIZATION.md
    sha256: 2d2c7d0a069f58fb74a9d44f5ccb8ecb61fee89360f9f0bca20798c801a02d16
    role: context
  - path: docs/IDENTIFIERS.md
    sha256: dec129f307e0cb6c55cc7fc6f3b67f84a7173e5e55aa5dda04d6cf6c8b4cec9a
    role: target
  - path: docs/record-review-profile.md
    sha256: f3f00eebb7841e9d5ac891271e269f45e926995e16856b8e9a885436570c7819
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json
    sha256: 4baeb44c8beb033e217a9eadf4d0fb8a0878c2c89eb623a9c995a4be566d1a47
    role: target
  - path: research/causal_graphs/2026-12-10/sedo-bypass-ecoli-curation.json
    sha256: 68e54f912c246061194d5950f65e8e57e06bbab43732e47f96abee7e95287b96
    role: context
  - path: scripts/build_source_identifier_snapshot.py
    sha256: 7a0709abfc9730616567656a337b6fcf0cc00b6670468ac1352df1e856d848a3
    role: target
  - path: src/pathwaymech/assets/pathway-network.css
    sha256: 573a3d1a719b3eb2b10dde6c406e6e3cf4a3609865047ca3a734eea83fcd0844
    role: target
  - path: src/pathwaymech/assets/pathway-network.js
    sha256: d930bbf970878267f0dbaaf124842ec6961d7bd9e4ddc09c68a856c757ca43f3
    role: target
  - path: src/pathwaymech/biocyc_aceto_activity.py
    sha256: 78b5d1b29896a087663ad87c8e349a52dc0f8288dddd058c62026dabcce57f0a
    role: target
  - path: src/pathwaymech/cli.py
    sha256: 6eea409511bb1a7ea88acac0cad82be3deb31d2136092ade65c7cf37e40cb651
    role: target
  - path: src/pathwaymech/graph_view.py
    sha256: d4a4a289ae1e16950266da27cd312d2002cf8480c4601a0f1e17a75ad45eb874
    role: target
  - path: src/pathwaymech/kgx.py
    sha256: 33fc7487c9dea35c6a1f21756b62448aee095290249e8184b6263b1e5baaddc2
    role: target
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 748979be71255ada5809d3db83a3c19c66e07c016a61436b237833ba71096d62
    role: target
  - path: src/pathwaymech/schema.py
    sha256: 6bb972fb00127699599edb26c21c5b5115dc5bbb8e20597e218c0e34fa5fba17
    role: target
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 980eddfaa00b3a5a19a7e90ae3e7f35d9e538ff8e5a99fb47787fbe0593035e3
    role: target
  - path: tests/graph_interaction_harness.cjs
    sha256: ca50ba0eb98c87dd3cbcf7d9b5cb399eaedd44bb800a334a1854ee9a44ab1f99
    role: target
  - path: tests/test_aceto_activity_authority.py
    sha256: 9a66f7cf06069b878615f023789865b64f44dccc2a052490a6e0a9946909607b
    role: target
  - path: tests/test_ecocyc_identifier_authority.py
    sha256: e673b17dd873cba8c5543c745c10d2e314cdec836f5739ea1c6993decd75398e
    role: target
  - path: tests/test_folate_inositol_chemistry.py
    sha256: c0f5db683fdf06e938af717c9ff5e1c486ca305a3243c15b22237c3d4699d180
    role: target
  - path: tests/test_kgx_export.py
    sha256: a329b024abe667eaa87c91b010ba7713d049dc01d06cc8343eecdcdacf7759b1
    role: target
  - path: tests/test_linkml_schema.py
    sha256: c7a5e1cd5317da0d32a8e8ba18057324aebc244799b786eda03ac9073b47a950
    role: target
  - path: tests/test_mechanism_quantity_changes.py
    sha256: 0ff6886c3413660ab3b6fe1d35e94cca0e792fd249c486750f640edc86f402bc
    role: target
  - path: tests/test_ncbi_gene_identifier_authority.py
    sha256: 9fa60b96427937215c0a48c15788bde81eaee0693877d781ce4cfc89bad57ad5
    role: target
targets:
- target_id: l-lysine-biosynthesis-iv
  path: data/pathways/l-lysine-biosynthesis-iv.yaml
  label: l-lysine-biosynthesis-iv.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lysine-biosynthesis-iv.yaml
    role: maintained
- target_id: l-methionine-biosynthesis-i
  path: data/pathways/l-methionine-biosynthesis-i.yaml
  label: l-methionine-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-methionine-biosynthesis-i.yaml
    role: maintained
- target_id: adenine-and-adenosine-salvage-iii
  path: data/pathways/adenine-and-adenosine-salvage-iii.yaml
  label: adenine-and-adenosine-salvage-iii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenine-and-adenosine-salvage-iii.yaml
    role: maintained
- target_id: d-glucarate-degradation-i
  path: data/pathways/d-glucarate-degradation-i.yaml
  label: d-glucarate-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-glucarate-degradation-i.yaml
    role: maintained
- target_id: fructoselysine-and-psicoselysine-degradation
  path: data/pathways/fructoselysine-and-psicoselysine-degradation.yaml
  label: fructoselysine-and-psicoselysine-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fructoselysine-and-psicoselysine-degradation.yaml
    role: maintained
- target_id: trehalose-biosynthesis-i-escherichia-coli
  path: data/pathways/trehalose-biosynthesis-i-escherichia-coli.yaml
  label: trehalose-biosynthesis-i-escherichia-coli.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/trehalose-biosynthesis-i-escherichia-coli.yaml
    role: maintained
- target_id: l-serine-biosynthesis-i
  path: data/pathways/l-serine-biosynthesis-i.yaml
  label: l-serine-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-serine-biosynthesis-i.yaml
    role: maintained
- target_id: spermine-biosynthesis
  path: data/pathways/spermine-biosynthesis.yaml
  label: spermine-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/spermine-biosynthesis.yaml
    role: maintained
- target_id: sulfoquinovose-degradation-ii
  path: data/pathways/sulfoquinovose-degradation-ii.yaml
  label: sulfoquinovose-degradation-ii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sulfoquinovose-degradation-ii.yaml
    role: maintained
- target_id: staphyloferrin-a-biosynthesis
  path: data/pathways/staphyloferrin-a-biosynthesis.yaml
  label: staphyloferrin-a-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/staphyloferrin-a-biosynthesis.yaml
    role: maintained
- target_id: citrate-lyase-activation
  path: data/pathways/citrate-lyase-activation.yaml
  label: citrate-lyase-activation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/citrate-lyase-activation.yaml
    role: maintained
- target_id: fatty-acid-oxidation-pathway
  path: data/pathways/fatty-acid-oxidation-pathway.yaml
  label: fatty-acid-oxidation-pathway.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-oxidation-pathway.yaml
    role: maintained
- target_id: ethylene-glycol-degradation
  path: data/pathways/ethylene-glycol-degradation.yaml
  label: ethylene-glycol-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethylene-glycol-degradation.yaml
    role: maintained
- target_id: galactose-degradation
  path: data/pathways/galactose-degradation.yaml
  label: galactose-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/galactose-degradation.yaml
    role: maintained
- target_id: nad-de-novo-biosynthesis-i-from-aspartate
  path: data/pathways/nad-de-novo-biosynthesis-i-from-aspartate.yaml
  label: nad-de-novo-biosynthesis-i-from-aspartate.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-de-novo-biosynthesis-i-from-aspartate.yaml
    role: maintained
- target_id: phosphatidylethanolamine-biosynthesis-i
  path: data/pathways/phosphatidylethanolamine-biosynthesis-i.yaml
  label: phosphatidylethanolamine-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phosphatidylethanolamine-biosynthesis-i.yaml
    role: maintained
- target_id: l-asparagine-biosynthesis-i
  path: data/pathways/l-asparagine-biosynthesis-i.yaml
  label: l-asparagine-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-asparagine-biosynthesis-i.yaml
    role: maintained
- target_id: phenylalanine-biosynthesis
  path: data/pathways/phenylalanine-biosynthesis.yaml
  label: phenylalanine-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phenylalanine-biosynthesis.yaml
    role: maintained
- target_id: pyrimidine-deoxyribonucleosides-degradation
  path: data/pathways/pyrimidine-deoxyribonucleosides-degradation.yaml
  label: pyrimidine-deoxyribonucleosides-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyrimidine-deoxyribonucleosides-degradation.yaml
    role: maintained
- target_id: adenine-and-adenosine-salvage-i
  path: data/pathways/adenine-and-adenosine-salvage-i.yaml
  label: adenine-and-adenosine-salvage-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenine-and-adenosine-salvage-i.yaml
    role: maintained
- target_id: l-cysteine-biosynthesis-i
  path: data/pathways/l-cysteine-biosynthesis-i.yaml
  label: l-cysteine-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-cysteine-biosynthesis-i.yaml
    role: maintained
- target_id: l-threonine-biosynthesis
  path: data/pathways/l-threonine-biosynthesis.yaml
  label: l-threonine-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-threonine-biosynthesis.yaml
    role: maintained
- target_id: sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster
  path: data/pathways/sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster.yaml
  label: sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster.yaml
    role: maintained
- target_id: sphingolipid-biosynthesis-yeast
  path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
  label: sphingolipid-biosynthesis-yeast.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained
- target_id: myxochelin-a-and-b-biosynthesis
  path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
  label: myxochelin-a-and-b-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
    role: maintained
- target_id: phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway
  path: data/pathways/phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway.yaml
  label: phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway.yaml
    role: maintained
- target_id: ethylmalonyl-coa-pathway
  path: data/pathways/ethylmalonyl-coa-pathway.yaml
  label: ethylmalonyl-coa-pathway.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethylmalonyl-coa-pathway.yaml
    role: maintained
- target_id: nad-salvage-pathway-v
  path: data/pathways/nad-salvage-pathway-v.yaml
  label: nad-salvage-pathway-v.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-salvage-pathway-v.yaml
    role: maintained
- target_id: glyoxylate-cycle
  path: data/pathways/glyoxylate-cycle.yaml
  label: glyoxylate-cycle.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glyoxylate-cycle.yaml
    role: maintained
- target_id: phospholipid-biosynthesis-ii-kennedy-pathway
  path: data/pathways/phospholipid-biosynthesis-ii-kennedy-pathway.yaml
  label: phospholipid-biosynthesis-ii-kennedy-pathway.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phospholipid-biosynthesis-ii-kennedy-pathway.yaml
    role: maintained
- target_id: homocysteine-and-cysteine-interconversion
  path: data/pathways/homocysteine-and-cysteine-interconversion.yaml
  label: homocysteine-and-cysteine-interconversion.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/homocysteine-and-cysteine-interconversion.yaml
    role: maintained
- target_id: protocatechuate-meta-cleavage
  path: data/pathways/protocatechuate-meta-cleavage.yaml
  label: protocatechuate-meta-cleavage.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-meta-cleavage.yaml
    role: maintained
- target_id: ergothioneine-biosynthesis-i
  path: data/pathways/ergothioneine-biosynthesis-i.yaml
  label: ergothioneine-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ergothioneine-biosynthesis-i.yaml
    role: maintained
- target_id: mycothiol-catabolism
  path: data/pathways/mycothiol-catabolism.yaml
  label: mycothiol-catabolism.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycothiol-catabolism.yaml
    role: maintained
- target_id: adp-l-glycero-beta-d-manno-heptose-biosynthesis
  path: data/pathways/adp-l-glycero-beta-d-manno-heptose-biosynthesis.yaml
  label: adp-l-glycero-beta-d-manno-heptose-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adp-l-glycero-beta-d-manno-heptose-biosynthesis.yaml
    role: maintained
- target_id: cyanate-degradation
  path: data/pathways/cyanate-degradation.yaml
  label: cyanate-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/cyanate-degradation.yaml
    role: maintained
- target_id: salvage-pathways-of-pyrimidine-ribonucleotides
  path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
  label: salvage-pathways-of-pyrimidine-ribonucleotides.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained
- target_id: mevalonate-pathway
  path: data/pathways/mevalonate-pathway.yaml
  label: mevalonate-pathway.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mevalonate-pathway.yaml
    role: maintained
- target_id: fatty-acid-elongation
  path: data/pathways/fatty-acid-elongation.yaml
  label: fatty-acid-elongation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-elongation.yaml
    role: maintained
- target_id: inosine-5-phosphate-biosynthesis-i
  path: data/pathways/inosine-5-phosphate-biosynthesis-i.yaml
  label: inosine-5-phosphate-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inosine-5-phosphate-biosynthesis-i.yaml
    role: maintained
- target_id: glyoxylate-assimilation
  path: data/pathways/glyoxylate-assimilation.yaml
  label: glyoxylate-assimilation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glyoxylate-assimilation.yaml
    role: maintained
- target_id: quinate-degradation-i
  path: data/pathways/quinate-degradation-i.yaml
  label: quinate-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/quinate-degradation-i.yaml
    role: maintained
- target_id: glycine-cleavage
  path: data/pathways/glycine-cleavage.yaml
  label: glycine-cleavage.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glycine-cleavage.yaml
    role: maintained
- target_id: catechol-degradation-ii
  path: data/pathways/catechol-degradation-ii.yaml
  label: catechol-degradation-ii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-ii.yaml
    role: maintained
- target_id: 4-aminobenzoate-biosynthesis-i
  path: data/pathways/4-aminobenzoate-biosynthesis-i.yaml
  label: 4-aminobenzoate-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/4-aminobenzoate-biosynthesis-i.yaml
    role: maintained
- target_id: tetrahydrofolate-biosynthesis
  path: data/pathways/tetrahydrofolate-biosynthesis.yaml
  label: tetrahydrofolate-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tetrahydrofolate-biosynthesis.yaml
    role: maintained
- target_id: 2-aminoethylphosphonate-catabolic-process
  path: data/pathways/2-aminoethylphosphonate-catabolic-process.yaml
  label: 2-aminoethylphosphonate-catabolic-process.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/2-aminoethylphosphonate-catabolic-process.yaml
    role: maintained
- target_id: palmitoleate-biosynthesis
  path: data/pathways/palmitoleate-biosynthesis.yaml
  label: palmitoleate-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/palmitoleate-biosynthesis.yaml
    role: maintained
- target_id: thiamine-biosynthesis
  path: data/pathways/thiamine-biosynthesis.yaml
  label: thiamine-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-biosynthesis.yaml
    role: maintained
- target_id: sedoheptulose-bisphosphate-bypass
  path: data/pathways/sedoheptulose-bisphosphate-bypass.yaml
  label: sedoheptulose-bisphosphate-bypass.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sedoheptulose-bisphosphate-bypass.yaml
    role: maintained
- target_id: catechol-degradation-to-beta-ketoadipate
  path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
  label: catechol-degradation-to-beta-ketoadipate.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    role: maintained
- target_id: gentisate-degradation-i
  path: data/pathways/gentisate-degradation-i.yaml
  label: gentisate-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/gentisate-degradation-i.yaml
    role: maintained
- target_id: flavin-biosynthesis-i
  path: data/pathways/flavin-biosynthesis-i.yaml
  label: flavin-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/flavin-biosynthesis-i.yaml
    role: maintained
- target_id: adenosine-ribonucleotides-de-novo-biosynthesis
  path: data/pathways/adenosine-ribonucleotides-de-novo-biosynthesis.yaml
  label: adenosine-ribonucleotides-de-novo-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-ribonucleotides-de-novo-biosynthesis.yaml
    role: maintained
- target_id: superpathway-of-menaquinol-8-biosynthesis-i
  path: data/pathways/superpathway-of-menaquinol-8-biosynthesis-i.yaml
  label: superpathway-of-menaquinol-8-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/superpathway-of-menaquinol-8-biosynthesis-i.yaml
    role: maintained
- target_id: trans-trans-farnesyl-diphosphate-biosynthesis
  path: data/pathways/trans-trans-farnesyl-diphosphate-biosynthesis.yaml
  label: trans-trans-farnesyl-diphosphate-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/trans-trans-farnesyl-diphosphate-biosynthesis.yaml
    role: maintained
- target_id: glutathione-biosynthesis
  path: data/pathways/glutathione-biosynthesis.yaml
  label: glutathione-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutathione-biosynthesis.yaml
    role: maintained
- target_id: phenylethylamine-degradation-ii
  path: data/pathways/phenylethylamine-degradation-ii.yaml
  label: phenylethylamine-degradation-ii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phenylethylamine-degradation-ii.yaml
    role: maintained
- target_id: aerobactin-biosynthesis
  path: data/pathways/aerobactin-biosynthesis.yaml
  label: aerobactin-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/aerobactin-biosynthesis.yaml
    role: maintained
- target_id: 5-prime-deoxyadenosine-degradation-i
  path: data/pathways/5-prime-deoxyadenosine-degradation-i.yaml
  label: 5-prime-deoxyadenosine-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/5-prime-deoxyadenosine-degradation-i.yaml
    role: maintained
- target_id: ubiquinol-6-biosynthesis-from-4-hydroxybenzoate
  path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
  label: ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
    role: maintained
- target_id: hydroxypropionate-hydroxybutyrate-cycle
  path: data/pathways/hydroxypropionate-hydroxybutyrate-cycle.yaml
  label: hydroxypropionate-hydroxybutyrate-cycle.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/hydroxypropionate-hydroxybutyrate-cycle.yaml
    role: maintained
- target_id: l-tryptophan-biosynthesis
  path: data/pathways/l-tryptophan-biosynthesis.yaml
  label: l-tryptophan-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-biosynthesis.yaml
    role: maintained
- target_id: quinate-degradation-ii
  path: data/pathways/quinate-degradation-ii.yaml
  label: quinate-degradation-ii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/quinate-degradation-ii.yaml
    role: maintained
- target_id: utp-and-ctp-de-novo-biosynthesis
  path: data/pathways/utp-and-ctp-de-novo-biosynthesis.yaml
  label: utp-and-ctp-de-novo-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/utp-and-ctp-de-novo-biosynthesis.yaml
    role: maintained
- target_id: 2-methylcitrate-cycle-i
  path: data/pathways/2-methylcitrate-cycle-i.yaml
  label: 2-methylcitrate-cycle-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/2-methylcitrate-cycle-i.yaml
    role: maintained
- target_id: carbon-fixation-by-3-hydroxypropionate-cycle
  path: data/pathways/carbon-fixation-by-3-hydroxypropionate-cycle.yaml
  label: carbon-fixation-by-3-hydroxypropionate-cycle.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carbon-fixation-by-3-hydroxypropionate-cycle.yaml
    role: maintained
- target_id: 2-3-dihydroxybenzoate-biosynthesis
  path: data/pathways/2-3-dihydroxybenzoate-biosynthesis.yaml
  label: 2-3-dihydroxybenzoate-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/2-3-dihydroxybenzoate-biosynthesis.yaml
    role: maintained
- target_id: l-arginine-degradation-v
  path: data/pathways/l-arginine-degradation-v.yaml
  label: l-arginine-degradation-v.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-arginine-degradation-v.yaml
    role: maintained
- target_id: spermidine-biosynthesis-i
  path: data/pathways/spermidine-biosynthesis-i.yaml
  label: spermidine-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/spermidine-biosynthesis-i.yaml
    role: maintained
- target_id: oxalate-catabolic-process
  path: data/pathways/oxalate-catabolic-process.yaml
  label: oxalate-catabolic-process.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/oxalate-catabolic-process.yaml
    role: maintained
- target_id: curcumin-degradation
  path: data/pathways/curcumin-degradation.yaml
  label: curcumin-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/curcumin-degradation.yaml
    role: maintained
- target_id: gallate-degradation-i
  path: data/pathways/gallate-degradation-i.yaml
  label: gallate-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/gallate-degradation-i.yaml
    role: maintained
- target_id: l-tyrosine-degradation-iii
  path: data/pathways/l-tyrosine-degradation-iii.yaml
  label: l-tyrosine-degradation-iii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained
- target_id: l-arginine-biosynthesis-i
  path: data/pathways/l-arginine-biosynthesis-i.yaml
  label: l-arginine-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-arginine-biosynthesis-i.yaml
    role: maintained
- target_id: pyochelin-biosynthesis
  path: data/pathways/pyochelin-biosynthesis.yaml
  label: pyochelin-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyochelin-biosynthesis.yaml
    role: maintained
- target_id: 5-aminoimidazole-ribonucleotide-biosynthesis-i
  path: data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-i.yaml
  label: 5-aminoimidazole-ribonucleotide-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-i.yaml
    role: maintained
- target_id: formaldehyde-oxidation-ii-glutathione-dependent
  path: data/pathways/formaldehyde-oxidation-ii-glutathione-dependent.yaml
  label: formaldehyde-oxidation-ii-glutathione-dependent.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/formaldehyde-oxidation-ii-glutathione-dependent.yaml
    role: maintained
- target_id: nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde
  path: data/pathways/nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde.yaml
  label: nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained
- target_id: guanine-and-guanosine-salvage-escherichia-coli
  path: data/pathways/guanine-and-guanosine-salvage-escherichia-coli.yaml
  label: guanine-and-guanosine-salvage-escherichia-coli.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/guanine-and-guanosine-salvage-escherichia-coli.yaml
    role: maintained
- target_id: pentose-phosphate-pathway-non-oxidative-branch-i
  path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-i.yaml
  label: pentose-phosphate-pathway-non-oxidative-branch-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-i.yaml
    role: maintained
- target_id: shikimate-degradation-ii
  path: data/pathways/shikimate-degradation-ii.yaml
  label: shikimate-degradation-ii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/shikimate-degradation-ii.yaml
    role: maintained
- target_id: l-homocysteine-biosynthesis
  path: data/pathways/l-homocysteine-biosynthesis.yaml
  label: l-homocysteine-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-homocysteine-biosynthesis.yaml
    role: maintained
- target_id: l-ara4n-modified-lipid-a-biosynthesis
  path: data/pathways/l-ara4n-modified-lipid-a-biosynthesis.yaml
  label: l-ara4n-modified-lipid-a-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-ara4n-modified-lipid-a-biosynthesis.yaml
    role: maintained
- target_id: allantoin-degradation-to-glyoxylate-i
  path: data/pathways/allantoin-degradation-to-glyoxylate-i.yaml
  label: allantoin-degradation-to-glyoxylate-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/allantoin-degradation-to-glyoxylate-i.yaml
    role: maintained
- target_id: protocatechuate-para-cleavage
  path: data/pathways/protocatechuate-para-cleavage.yaml
  label: protocatechuate-para-cleavage.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-para-cleavage.yaml
    role: maintained
- target_id: valine-degradation
  path: data/pathways/valine-degradation.yaml
  label: valine-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/valine-degradation.yaml
    role: maintained
- target_id: benzoyl-coa-degradation-i-aerobic
  path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
  label: benzoyl-coa-degradation-i-aerobic.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    role: maintained
- target_id: cysteine-biosynthesis-from-serine-escherichia-coli
  path: data/pathways/cysteine-biosynthesis-from-serine-escherichia-coli.yaml
  label: cysteine-biosynthesis-from-serine-escherichia-coli.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/cysteine-biosynthesis-from-serine-escherichia-coli.yaml
    role: maintained
- target_id: purine-deoxyribonucleosides-degradation
  path: data/pathways/purine-deoxyribonucleosides-degradation.yaml
  label: purine-deoxyribonucleosides-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/purine-deoxyribonucleosides-degradation.yaml
    role: maintained
- target_id: chorismate-biosynthesis-i
  path: data/pathways/chorismate-biosynthesis-i.yaml
  label: chorismate-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/chorismate-biosynthesis-i.yaml
    role: maintained
- target_id: pyrimidine-deoxyribonucleotide-salvage
  path: data/pathways/pyrimidine-deoxyribonucleotide-salvage.yaml
  label: pyrimidine-deoxyribonucleotide-salvage.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyrimidine-deoxyribonucleotide-salvage.yaml
    role: maintained
- target_id: allantoin-degradation-to-glyoxylate-iii
  path: data/pathways/allantoin-degradation-to-glyoxylate-iii.yaml
  label: allantoin-degradation-to-glyoxylate-iii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/allantoin-degradation-to-glyoxylate-iii.yaml
    role: maintained
- target_id: thioredoxin-pathway
  path: data/pathways/thioredoxin-pathway.yaml
  label: thioredoxin-pathway.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thioredoxin-pathway.yaml
    role: maintained
- target_id: catechol-degradation-iii
  path: data/pathways/catechol-degradation-iii.yaml
  label: catechol-degradation-iii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-iii.yaml
    role: maintained
- target_id: pentose-phosphate-pathway-oxidative-branch-i
  path: data/pathways/pentose-phosphate-pathway-oxidative-branch-i.yaml
  label: pentose-phosphate-pathway-oxidative-branch-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pentose-phosphate-pathway-oxidative-branch-i.yaml
    role: maintained
- target_id: baesr-two-component-signal-transduction
  path: data/pathways/baesr-two-component-signal-transduction.yaml
  label: baesr-two-component-signal-transduction.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/baesr-two-component-signal-transduction.yaml
    role: maintained
- target_id: oleate-biosynthesis
  path: data/pathways/oleate-biosynthesis.yaml
  label: oleate-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/oleate-biosynthesis.yaml
    role: maintained
- target_id: tryptophan-degradation
  path: data/pathways/tryptophan-degradation.yaml
  label: tryptophan-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained
- target_id: phospholipid-biosynthesis
  path: data/pathways/phospholipid-biosynthesis.yaml
  label: phospholipid-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phospholipid-biosynthesis.yaml
    role: maintained
- target_id: protocatechuate-ortho-cleavage
  path: data/pathways/protocatechuate-ortho-cleavage.yaml
  label: protocatechuate-ortho-cleavage.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained
- target_id: adenine-and-adenosine-salvage-i-escherichia-coli
  path: data/pathways/adenine-and-adenosine-salvage-i-escherichia-coli.yaml
  label: adenine-and-adenosine-salvage-i-escherichia-coli.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenine-and-adenosine-salvage-i-escherichia-coli.yaml
    role: maintained
- target_id: mycobacterium-cysteine-synthesis-from-o-acetylserine
  path: data/pathways/mycobacterium-cysteine-synthesis-from-o-acetylserine.yaml
  label: mycobacterium-cysteine-synthesis-from-o-acetylserine.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycobacterium-cysteine-synthesis-from-o-acetylserine.yaml
    role: maintained
- target_id: dolichyl-phosphate-d-mannose-biosynthesis
  path: data/pathways/dolichyl-phosphate-d-mannose-biosynthesis.yaml
  label: dolichyl-phosphate-d-mannose-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/dolichyl-phosphate-d-mannose-biosynthesis.yaml
    role: maintained
- target_id: nitrate-reduction-i-denitrification
  path: data/pathways/nitrate-reduction-i-denitrification.yaml
  label: nitrate-reduction-i-denitrification.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-i-denitrification.yaml
    role: maintained
- target_id: heme-biosynthesis-i-aerobic
  path: data/pathways/heme-biosynthesis-i-aerobic.yaml
  label: heme-biosynthesis-i-aerobic.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/heme-biosynthesis-i-aerobic.yaml
    role: maintained
- target_id: molybdenum-cofactor-biosynthesis
  path: data/pathways/molybdenum-cofactor-biosynthesis.yaml
  label: molybdenum-cofactor-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/molybdenum-cofactor-biosynthesis.yaml
    role: maintained
- target_id: d-galactonate-degradation
  path: data/pathways/d-galactonate-degradation.yaml
  label: d-galactonate-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-galactonate-degradation.yaml
    role: maintained
- target_id: lipoate-biosynthesis-and-incorporation-i
  path: data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml
  label: lipoate-biosynthesis-and-incorporation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/lipoate-biosynthesis-and-incorporation-i.yaml
    role: maintained
- target_id: catechol-degradation-i
  path: data/pathways/catechol-degradation-i.yaml
  label: catechol-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-i.yaml
    role: maintained
- target_id: actinorhodin-biosynthetic-gene-cluster
  path: data/pathways/actinorhodin-biosynthetic-gene-cluster.yaml
  label: actinorhodin-biosynthetic-gene-cluster.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/actinorhodin-biosynthetic-gene-cluster.yaml
    role: maintained
- target_id: leucine-degradation
  path: data/pathways/leucine-degradation.yaml
  label: leucine-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/leucine-degradation.yaml
    role: maintained
- target_id: isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli
  path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
  label: isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli.yaml
    role: maintained
- target_id: threonine-biosynthesis-from-aspartate-escherichia-coli
  path: data/pathways/threonine-biosynthesis-from-aspartate-escherichia-coli.yaml
  label: threonine-biosynthesis-from-aspartate-escherichia-coli.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/threonine-biosynthesis-from-aspartate-escherichia-coli.yaml
    role: maintained
- target_id: l-ascorbate-degradation-i
  path: data/pathways/l-ascorbate-degradation-i.yaml
  label: l-ascorbate-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-ascorbate-degradation-i.yaml
    role: maintained
- target_id: dolichyl-glucosyl-phosphate-biosynthesis
  path: data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml
  label: dolichyl-glucosyl-phosphate-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/dolichyl-glucosyl-phosphate-biosynthesis.yaml
    role: maintained
- target_id: putrescine-degradation-ii
  path: data/pathways/putrescine-degradation-ii.yaml
  label: putrescine-degradation-ii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/putrescine-degradation-ii.yaml
    role: maintained
- target_id: desferrioxamine-b-biosynthesis
  path: data/pathways/desferrioxamine-b-biosynthesis.yaml
  label: desferrioxamine-b-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/desferrioxamine-b-biosynthesis.yaml
    role: maintained
- target_id: chitin-biosynthesis
  path: data/pathways/chitin-biosynthesis.yaml
  label: chitin-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/chitin-biosynthesis.yaml
    role: maintained
- target_id: staphyloferrin-b-biosynthesis
  path: data/pathways/staphyloferrin-b-biosynthesis.yaml
  label: staphyloferrin-b-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/staphyloferrin-b-biosynthesis.yaml
    role: maintained
- target_id: glutamate-degradation-i
  path: data/pathways/glutamate-degradation-i.yaml
  label: glutamate-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutamate-degradation-i.yaml
    role: maintained
- target_id: adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i
  path: data/pathways/adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i.yaml
  label: adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i.yaml
    role: maintained
- target_id: lipid-iva-biosynthesis
  path: data/pathways/lipid-iva-biosynthesis.yaml
  label: lipid-iva-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/lipid-iva-biosynthesis.yaml
    role: maintained
- target_id: methanogenesis-from-h2-and-co2
  path: data/pathways/methanogenesis-from-h2-and-co2.yaml
  label: methanogenesis-from-h2-and-co2.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    role: maintained
- target_id: ethanol-degradation
  path: data/pathways/ethanol-degradation.yaml
  label: ethanol-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanol-degradation.yaml
    role: maintained
- target_id: amino-sugar-superpathway
  path: data/pathways/amino-sugar-superpathway.yaml
  label: amino-sugar-superpathway.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/amino-sugar-superpathway.yaml
    role: maintained
- target_id: calvin-cycle
  path: data/pathways/calvin-cycle.yaml
  label: calvin-cycle.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/calvin-cycle.yaml
    role: maintained
- target_id: ergosterol-biosynthesis-i
  path: data/pathways/ergosterol-biosynthesis-i.yaml
  label: ergosterol-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ergosterol-biosynthesis-i.yaml
    role: maintained
- target_id: adenine-and-adenosine-salvage-ii
  path: data/pathways/adenine-and-adenosine-salvage-ii.yaml
  label: adenine-and-adenosine-salvage-ii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenine-and-adenosine-salvage-ii.yaml
    role: maintained
- target_id: d-galacturonate-degradation-i
  path: data/pathways/d-galacturonate-degradation-i.yaml
  label: d-galacturonate-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-galacturonate-degradation-i.yaml
    role: maintained
- target_id: adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii
  path: data/pathways/adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii.yaml
  label: adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii.yaml
    role: maintained
- target_id: pyridoxal-5-phosphate-biosynthesis-i
  path: data/pathways/pyridoxal-5-phosphate-biosynthesis-i.yaml
  label: pyridoxal-5-phosphate-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyridoxal-5-phosphate-biosynthesis-i.yaml
    role: maintained
- target_id: 4-aminobutyrate-degradation
  path: data/pathways/4-aminobutyrate-degradation.yaml
  label: 4-aminobutyrate-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/4-aminobutyrate-degradation.yaml
    role: maintained
- target_id: n-acetylglucosamine-degradation-i
  path: data/pathways/n-acetylglucosamine-degradation-i.yaml
  label: n-acetylglucosamine-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/n-acetylglucosamine-degradation-i.yaml
    role: maintained
- target_id: benzoate-degradation-i-aerobic
  path: data/pathways/benzoate-degradation-i-aerobic.yaml
  label: benzoate-degradation-i-aerobic.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoate-degradation-i-aerobic.yaml
    role: maintained
- target_id: d-xylose-degradation-i
  path: data/pathways/d-xylose-degradation-i.yaml
  label: d-xylose-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-xylose-degradation-i.yaml
    role: maintained
- target_id: acetogenesis
  path: data/pathways/acetogenesis.yaml
  label: acetogenesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetogenesis.yaml
    role: maintained
- target_id: spermidine-biosynthesis-and-metabolism-escherichia-coli
  path: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
  label: spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/spermidine-biosynthesis-and-metabolism-escherichia-coli.yaml
    role: maintained
- target_id: l-arginine-biosynthesis-ii-acetyl-cycle
  path: data/pathways/l-arginine-biosynthesis-ii-acetyl-cycle.yaml
  label: l-arginine-biosynthesis-ii-acetyl-cycle.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-arginine-biosynthesis-ii-acetyl-cycle.yaml
    role: maintained
- target_id: mannosylglycerate-degradation
  path: data/pathways/mannosylglycerate-degradation.yaml
  label: mannosylglycerate-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannosylglycerate-degradation.yaml
    role: maintained
- target_id: glycerol-biosynthesis
  path: data/pathways/glycerol-biosynthesis.yaml
  label: glycerol-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glycerol-biosynthesis.yaml
    role: maintained
- target_id: glutathione-glutaredoxin-redox-reaction
  path: data/pathways/glutathione-glutaredoxin-redox-reaction.yaml
  label: glutathione-glutaredoxin-redox-reaction.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutathione-glutaredoxin-redox-reaction.yaml
    role: maintained
- target_id: nad-salvage-pathway-i-pnc-vi-cycle
  path: data/pathways/nad-salvage-pathway-i-pnc-vi-cycle.yaml
  label: nad-salvage-pathway-i-pnc-vi-cycle.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-salvage-pathway-i-pnc-vi-cycle.yaml
    role: maintained
- target_id: gallate-degradation-ii
  path: data/pathways/gallate-degradation-ii.yaml
  label: gallate-degradation-ii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/gallate-degradation-ii.yaml
    role: maintained
- target_id: sulfoquinovose-degradation-i
  path: data/pathways/sulfoquinovose-degradation-i.yaml
  label: sulfoquinovose-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sulfoquinovose-degradation-i.yaml
    role: maintained
- target_id: l-rhamnose-degradation-i
  path: data/pathways/l-rhamnose-degradation-i.yaml
  label: l-rhamnose-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-rhamnose-degradation-i.yaml
    role: maintained
- target_id: threonine-degradation
  path: data/pathways/threonine-degradation.yaml
  label: threonine-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/threonine-degradation.yaml
    role: maintained
- target_id: dtdp-l-rhamnose-biosynthesis
  path: data/pathways/dtdp-l-rhamnose-biosynthesis.yaml
  label: dtdp-l-rhamnose-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/dtdp-l-rhamnose-biosynthesis.yaml
    role: maintained
- target_id: allantoin-degradation-to-ureidoglycolate-i
  path: data/pathways/allantoin-degradation-to-ureidoglycolate-i.yaml
  label: allantoin-degradation-to-ureidoglycolate-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/allantoin-degradation-to-ureidoglycolate-i.yaml
    role: maintained
- target_id: carnitine-shuttle
  path: data/pathways/carnitine-shuttle.yaml
  label: carnitine-shuttle.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained
- target_id: thiamin-diphosphate-biosynthesis-escherichia-coli
  path: data/pathways/thiamin-diphosphate-biosynthesis-escherichia-coli.yaml
  label: thiamin-diphosphate-biosynthesis-escherichia-coli.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamin-diphosphate-biosynthesis-escherichia-coli.yaml
    role: maintained
- target_id: phenylacetate-degradation-i-aerobic
  path: data/pathways/phenylacetate-degradation-i-aerobic.yaml
  label: phenylacetate-degradation-i-aerobic.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phenylacetate-degradation-i-aerobic.yaml
    role: maintained
- target_id: l-leucine-biosynthesis
  path: data/pathways/l-leucine-biosynthesis.yaml
  label: l-leucine-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-leucine-biosynthesis.yaml
    role: maintained
- target_id: l-lyxose-degradation
  path: data/pathways/l-lyxose-degradation.yaml
  label: l-lyxose-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lyxose-degradation.yaml
    role: maintained
- target_id: l-asparagine-degradation
  path: data/pathways/l-asparagine-degradation.yaml
  label: l-asparagine-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-asparagine-degradation.yaml
    role: maintained
- target_id: tyrosine-biosynthesis
  path: data/pathways/tyrosine-biosynthesis.yaml
  label: tyrosine-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tyrosine-biosynthesis.yaml
    role: maintained
- target_id: shikimate-degradation-i
  path: data/pathways/shikimate-degradation-i.yaml
  label: shikimate-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/shikimate-degradation-i.yaml
    role: maintained
- target_id: l-arginine-degradation-iv
  path: data/pathways/l-arginine-degradation-iv.yaml
  label: l-arginine-degradation-iv.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-arginine-degradation-iv.yaml
    role: maintained
- target_id: pseudouridine-degradation
  path: data/pathways/pseudouridine-degradation.yaml
  label: pseudouridine-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pseudouridine-degradation.yaml
    role: maintained
- target_id: homogentisate-degradation
  path: data/pathways/homogentisate-degradation.yaml
  label: homogentisate-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/homogentisate-degradation.yaml
    role: maintained
- target_id: acetate-and-atp-formation-from-acetyl-coa-i
  path: data/pathways/acetate-and-atp-formation-from-acetyl-coa-i.yaml
  label: acetate-and-atp-formation-from-acetyl-coa-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetate-and-atp-formation-from-acetyl-coa-i.yaml
    role: maintained
- target_id: isoleucine-degradation
  path: data/pathways/isoleucine-degradation.yaml
  label: isoleucine-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained
- target_id: inosine-5-phosphate-biosynthesis-ii
  path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
  label: inosine-5-phosphate-biosynthesis-ii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    role: maintained
- target_id: epoxysqualene-biosynthesis
  path: data/pathways/epoxysqualene-biosynthesis.yaml
  label: epoxysqualene-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/epoxysqualene-biosynthesis.yaml
    role: maintained
- target_id: nitrate-reduction-viii
  path: data/pathways/nitrate-reduction-viii.yaml
  label: nitrate-reduction-viii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-viii.yaml
    role: maintained
- target_id: glycolysis-i-from-glucose-6-phosphate
  path: data/pathways/glycolysis-i-from-glucose-6-phosphate.yaml
  label: glycolysis-i-from-glucose-6-phosphate.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glycolysis-i-from-glucose-6-phosphate.yaml
    role: maintained
- target_id: uracil-degradation-iii
  path: data/pathways/uracil-degradation-iii.yaml
  label: uracil-degradation-iii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/uracil-degradation-iii.yaml
    role: maintained
- target_id: bacillibactin-biosynthesis
  path: data/pathways/bacillibactin-biosynthesis.yaml
  label: bacillibactin-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/bacillibactin-biosynthesis.yaml
    role: maintained
- target_id: ectoine-biosynthesis
  path: data/pathways/ectoine-biosynthesis.yaml
  label: ectoine-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ectoine-biosynthesis.yaml
    role: maintained
- target_id: triglyceride-biosynthesis
  path: data/pathways/triglyceride-biosynthesis.yaml
  label: triglyceride-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/triglyceride-biosynthesis.yaml
    role: maintained
- target_id: nad-salvage-pathway-iv-from-nicotinamide-riboside
  path: data/pathways/nad-salvage-pathway-iv-from-nicotinamide-riboside.yaml
  label: nad-salvage-pathway-iv-from-nicotinamide-riboside.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-salvage-pathway-iv-from-nicotinamide-riboside.yaml
    role: maintained
- target_id: 7-cyano-7-deazaguanine-biosynthesis
  path: data/pathways/7-cyano-7-deazaguanine-biosynthesis.yaml
  label: 7-cyano-7-deazaguanine-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/7-cyano-7-deazaguanine-biosynthesis.yaml
    role: maintained
- target_id: polyhydroxybutanoate-biosynthesis
  path: data/pathways/polyhydroxybutanoate-biosynthesis.yaml
  label: polyhydroxybutanoate-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/polyhydroxybutanoate-biosynthesis.yaml
    role: maintained
- target_id: methylphosphonate-degradation-i
  path: data/pathways/methylphosphonate-degradation-i.yaml
  label: methylphosphonate-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methylphosphonate-degradation-i.yaml
    role: maintained
- target_id: methylglyoxal-degradation-iii
  path: data/pathways/methylglyoxal-degradation-iii.yaml
  label: methylglyoxal-degradation-iii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methylglyoxal-degradation-iii.yaml
    role: maintained
- target_id: phosphatidylinositol-phosphate-biosynthesis
  path: data/pathways/phosphatidylinositol-phosphate-biosynthesis.yaml
  label: phosphatidylinositol-phosphate-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phosphatidylinositol-phosphate-biosynthesis.yaml
    role: maintained
- target_id: folate-interconversions
  path: data/pathways/folate-interconversions.yaml
  label: folate-interconversions.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/folate-interconversions.yaml
    role: maintained
- target_id: methylerythritol-phosphate-pathway-i
  path: data/pathways/methylerythritol-phosphate-pathway-i.yaml
  label: methylerythritol-phosphate-pathway-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methylerythritol-phosphate-pathway-i.yaml
    role: maintained
- target_id: methionine-salvage-pathway
  path: data/pathways/methionine-salvage-pathway.yaml
  label: methionine-salvage-pathway.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methionine-salvage-pathway.yaml
    role: maintained
- target_id: l-arginine-degradation-ii-ast-pathway
  path: data/pathways/l-arginine-degradation-ii-ast-pathway.yaml
  label: l-arginine-degradation-ii-ast-pathway.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-arginine-degradation-ii-ast-pathway.yaml
    role: maintained
- target_id: superoxide-radicals-degradation
  path: data/pathways/superoxide-radicals-degradation.yaml
  label: superoxide-radicals-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/superoxide-radicals-degradation.yaml
    role: maintained
- target_id: thiazole-biosynthesis-i-escherichia-coli
  path: data/pathways/thiazole-biosynthesis-i-escherichia-coli.yaml
  label: thiazole-biosynthesis-i-escherichia-coli.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiazole-biosynthesis-i-escherichia-coli.yaml
    role: maintained
- target_id: 2-phenylethanol-biosynthesis
  path: data/pathways/2-phenylethanol-biosynthesis.yaml
  label: 2-phenylethanol-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/2-phenylethanol-biosynthesis.yaml
    role: maintained
- target_id: tetrapyrrole-biosynthesis
  path: data/pathways/tetrapyrrole-biosynthesis.yaml
  label: tetrapyrrole-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tetrapyrrole-biosynthesis.yaml
    role: maintained
- target_id: phenylpropanoate-and-hydroxyphenylpropanoate-degradation
  path: data/pathways/phenylpropanoate-and-hydroxyphenylpropanoate-degradation.yaml
  label: phenylpropanoate-and-hydroxyphenylpropanoate-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phenylpropanoate-and-hydroxyphenylpropanoate-degradation.yaml
    role: maintained
- target_id: mycobacterium-cysteine-synthesis-from-o-phosphoserine
  path: data/pathways/mycobacterium-cysteine-synthesis-from-o-phosphoserine.yaml
  label: mycobacterium-cysteine-synthesis-from-o-phosphoserine.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycobacterium-cysteine-synthesis-from-o-phosphoserine.yaml
    role: maintained
- target_id: urea-degradation-i
  path: data/pathways/urea-degradation-i.yaml
  label: urea-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/urea-degradation-i.yaml
    role: maintained
- target_id: sulfate-activation-for-sulfonation
  path: data/pathways/sulfate-activation-for-sulfonation.yaml
  label: sulfate-activation-for-sulfonation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sulfate-activation-for-sulfonation.yaml
    role: maintained
- target_id: adenosylcobinamide-gdp-salvage-i
  path: data/pathways/adenosylcobinamide-gdp-salvage-i.yaml
  label: adenosylcobinamide-gdp-salvage-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosylcobinamide-gdp-salvage-i.yaml
    role: maintained
- target_id: pyruvate-fermentation-to-acetoin-iii
  path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
  label: pyruvate-fermentation-to-acetoin-iii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    role: maintained
- target_id: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde
  path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
  label: l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde.yaml
    role: maintained
- target_id: dicarboxylate-hydroxybutyrate-cycle
  path: data/pathways/dicarboxylate-hydroxybutyrate-cycle.yaml
  label: dicarboxylate-hydroxybutyrate-cycle.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/dicarboxylate-hydroxybutyrate-cycle.yaml
    role: maintained
- target_id: guanosine-ribonucleotides-de-novo-biosynthesis
  path: data/pathways/guanosine-ribonucleotides-de-novo-biosynthesis.yaml
  label: guanosine-ribonucleotides-de-novo-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/guanosine-ribonucleotides-de-novo-biosynthesis.yaml
    role: maintained
- target_id: ump-biosynthesis-i
  path: data/pathways/ump-biosynthesis-i.yaml
  label: ump-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ump-biosynthesis-i.yaml
    role: maintained
- target_id: very-long-chain-fatty-acid-biosynthesis
  path: data/pathways/very-long-chain-fatty-acid-biosynthesis.yaml
  label: very-long-chain-fatty-acid-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/very-long-chain-fatty-acid-biosynthesis.yaml
    role: maintained
- target_id: assimilatory-sulfate-reduction
  path: data/pathways/assimilatory-sulfate-reduction.yaml
  label: assimilatory-sulfate-reduction.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/assimilatory-sulfate-reduction.yaml
    role: maintained
- target_id: phosphatidylcholine-biosynthesis-i
  path: data/pathways/phosphatidylcholine-biosynthesis-i.yaml
  label: phosphatidylcholine-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phosphatidylcholine-biosynthesis-i.yaml
    role: maintained
- target_id: citrulline-biosynthesis
  path: data/pathways/citrulline-biosynthesis.yaml
  label: citrulline-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/citrulline-biosynthesis.yaml
    role: maintained
- target_id: trehalose-biosynthesis-i
  path: data/pathways/trehalose-biosynthesis-i.yaml
  label: trehalose-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/trehalose-biosynthesis-i.yaml
    role: maintained
- target_id: l-phenylalanine-biosynthesis-i
  path: data/pathways/l-phenylalanine-biosynthesis-i.yaml
  label: l-phenylalanine-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-phenylalanine-biosynthesis-i.yaml
    role: maintained
- target_id: siroheme-biosynthesis
  path: data/pathways/siroheme-biosynthesis.yaml
  label: siroheme-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/siroheme-biosynthesis.yaml
    role: maintained
- target_id: glycogen-catabolism
  path: data/pathways/glycogen-catabolism.yaml
  label: glycogen-catabolism.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glycogen-catabolism.yaml
    role: maintained
- target_id: glycerol-degradation-v
  path: data/pathways/glycerol-degradation-v.yaml
  label: glycerol-degradation-v.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glycerol-degradation-v.yaml
    role: maintained
- target_id: zymosterol-biosynthesis
  path: data/pathways/zymosterol-biosynthesis.yaml
  label: zymosterol-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/zymosterol-biosynthesis.yaml
    role: maintained
- target_id: benzoyl-coa-degradation-ii-anaerobic
  path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
  label: benzoyl-coa-degradation-ii-anaerobic.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    role: maintained
- target_id: l-histidine-biosynthesis
  path: data/pathways/l-histidine-biosynthesis.yaml
  label: l-histidine-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-histidine-biosynthesis.yaml
    role: maintained
- target_id: ethanolamine-utilization
  path: data/pathways/ethanolamine-utilization.yaml
  label: ethanolamine-utilization.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanolamine-utilization.yaml
    role: maintained
- target_id: 5-aminoimidazole-ribonucleotide-biosynthesis-ii
  path: data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-ii.yaml
  label: 5-aminoimidazole-ribonucleotide-biosynthesis-ii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/5-aminoimidazole-ribonucleotide-biosynthesis-ii.yaml
    role: maintained
- target_id: ribose-phosphorylation
  path: data/pathways/ribose-phosphorylation.yaml
  label: ribose-phosphorylation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ribose-phosphorylation.yaml
    role: maintained
- target_id: ppgpp-metabolism
  path: data/pathways/ppgpp-metabolism.yaml
  label: ppgpp-metabolism.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ppgpp-metabolism.yaml
    role: maintained
- target_id: petrobactin-biosynthesis
  path: data/pathways/petrobactin-biosynthesis.yaml
  label: petrobactin-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/petrobactin-biosynthesis.yaml
    role: maintained
- target_id: tetrahydromonapterin-biosynthesis
  path: data/pathways/tetrahydromonapterin-biosynthesis.yaml
  label: tetrahydromonapterin-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tetrahydromonapterin-biosynthesis.yaml
    role: maintained
- target_id: d-galactarate-degradation-i
  path: data/pathways/d-galactarate-degradation-i.yaml
  label: d-galactarate-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-galactarate-degradation-i.yaml
    role: maintained
- target_id: xylose-metabolism
  path: data/pathways/xylose-metabolism.yaml
  label: xylose-metabolism.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/xylose-metabolism.yaml
    role: maintained
- target_id: methylglyoxal-degradation-iii-escherichia-coli
  path: data/pathways/methylglyoxal-degradation-iii-escherichia-coli.yaml
  label: methylglyoxal-degradation-iii-escherichia-coli.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methylglyoxal-degradation-iii-escherichia-coli.yaml
    role: maintained
- target_id: methylglyoxal-degradation-i
  path: data/pathways/methylglyoxal-degradation-i.yaml
  label: methylglyoxal-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methylglyoxal-degradation-i.yaml
    role: maintained
- target_id: l-carnitine-degradation-i
  path: data/pathways/l-carnitine-degradation-i.yaml
  label: l-carnitine-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-carnitine-degradation-i.yaml
    role: maintained
- target_id: adenosine-nucleotides-degradation-ii
  path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
  label: adenosine-nucleotides-degradation-ii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained
- target_id: inositol-phosphate-biosynthesis
  path: data/pathways/inositol-phosphate-biosynthesis.yaml
  label: inositol-phosphate-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inositol-phosphate-biosynthesis.yaml
    role: maintained
- target_id: l-isoleucine-biosynthesis-i-from-threonine
  path: data/pathways/l-isoleucine-biosynthesis-i-from-threonine.yaml
  label: l-isoleucine-biosynthesis-i-from-threonine.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-isoleucine-biosynthesis-i-from-threonine.yaml
    role: maintained
- target_id: mycothiol-biosynthesis
  path: data/pathways/mycothiol-biosynthesis.yaml
  label: mycothiol-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycothiol-biosynthesis.yaml
    role: maintained
- target_id: pyrimidine-ribonucleosides-degradation
  path: data/pathways/pyrimidine-ribonucleosides-degradation.yaml
  label: pyrimidine-ribonucleosides-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyrimidine-ribonucleosides-degradation.yaml
    role: maintained
- target_id: phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway
  path: data/pathways/phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway.yaml
  label: phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway.yaml
    role: maintained
- target_id: allantoin-degradation-iv-anaerobic
  path: data/pathways/allantoin-degradation-iv-anaerobic.yaml
  label: allantoin-degradation-iv-anaerobic.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/allantoin-degradation-iv-anaerobic.yaml
    role: maintained
- target_id: 3-oxoadipate-degradation
  path: data/pathways/3-oxoadipate-degradation.yaml
  label: 3-oxoadipate-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/3-oxoadipate-degradation.yaml
    role: maintained
- target_id: myo-inositol-biosynthesis
  path: data/pathways/myo-inositol-biosynthesis.yaml
  label: myo-inositol-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myo-inositol-biosynthesis.yaml
    role: maintained
- target_id: phenylethylamine-degradation-i
  path: data/pathways/phenylethylamine-degradation-i.yaml
  label: phenylethylamine-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phenylethylamine-degradation-i.yaml
    role: maintained
- target_id: entner-doudoroff-pathway
  path: data/pathways/entner-doudoroff-pathway.yaml
  label: entner-doudoroff-pathway.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/entner-doudoroff-pathway.yaml
    role: maintained
- target_id: fructoselysine-catabolic-process
  path: data/pathways/fructoselysine-catabolic-process.yaml
  label: fructoselysine-catabolic-process.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fructoselysine-catabolic-process.yaml
    role: maintained
- target_id: l-cysteine-biosynthesis-iii-from-l-homocysteine
  path: data/pathways/l-cysteine-biosynthesis-iii-from-l-homocysteine.yaml
  label: l-cysteine-biosynthesis-iii-from-l-homocysteine.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-cysteine-biosynthesis-iii-from-l-homocysteine.yaml
    role: maintained
- target_id: d-arabinose-degradation-i
  path: data/pathways/d-arabinose-degradation-i.yaml
  label: d-arabinose-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-arabinose-degradation-i.yaml
    role: maintained
- target_id: mannose-degradation
  path: data/pathways/mannose-degradation.yaml
  label: mannose-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained
- target_id: nad-phosphorylation-and-dephosphorylation
  path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
  label: nad-phosphorylation-and-dephosphorylation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
    role: maintained
- target_id: tca-cycle-detailed
  path: data/pathways/tca-cycle-detailed.yaml
  label: tca-cycle-detailed.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tca-cycle-detailed.yaml
    role: maintained
- target_id: glutaryl-coa-degradation
  path: data/pathways/glutaryl-coa-degradation.yaml
  label: glutaryl-coa-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutaryl-coa-degradation.yaml
    role: maintained
- target_id: pyruvate-decarboxylation-to-acetyl-coa
  path: data/pathways/pyruvate-decarboxylation-to-acetyl-coa.yaml
  label: pyruvate-decarboxylation-to-acetyl-coa.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyruvate-decarboxylation-to-acetyl-coa.yaml
    role: maintained
- target_id: udp-n-acetylglucosamine-biosynthesis
  path: data/pathways/udp-n-acetylglucosamine-biosynthesis.yaml
  label: udp-n-acetylglucosamine-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/udp-n-acetylglucosamine-biosynthesis.yaml
    role: maintained
- target_id: coenzyme-a-biosynthesis-i-prokaryotic
  path: data/pathways/coenzyme-a-biosynthesis-i-prokaryotic.yaml
  label: coenzyme-a-biosynthesis-i-prokaryotic.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/coenzyme-a-biosynthesis-i-prokaryotic.yaml
    role: maintained
- target_id: tetrahydromonapterin-biosynthesis-escherichia-coli
  path: data/pathways/tetrahydromonapterin-biosynthesis-escherichia-coli.yaml
  label: tetrahydromonapterin-biosynthesis-escherichia-coli.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tetrahydromonapterin-biosynthesis-escherichia-coli.yaml
    role: maintained
- target_id: l-homoserine-biosynthesis
  path: data/pathways/l-homoserine-biosynthesis.yaml
  label: l-homoserine-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-homoserine-biosynthesis.yaml
    role: maintained
- target_id: l-proline-biosynthesis-i-from-l-glutamate
  path: data/pathways/l-proline-biosynthesis-i-from-l-glutamate.yaml
  label: l-proline-biosynthesis-i-from-l-glutamate.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-proline-biosynthesis-i-from-l-glutamate.yaml
    role: maintained
- target_id: l-arabinose-degradation-i
  path: data/pathways/l-arabinose-degradation-i.yaml
  label: l-arabinose-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-arabinose-degradation-i.yaml
    role: maintained
- target_id: acetoacetate-degradation
  path: data/pathways/acetoacetate-degradation.yaml
  label: acetoacetate-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetoacetate-degradation.yaml
    role: maintained
- target_id: methylthiopropanoate-degradation-i
  path: data/pathways/methylthiopropanoate-degradation-i.yaml
  label: methylthiopropanoate-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methylthiopropanoate-degradation-i.yaml
    role: maintained
- target_id: phospholipids-degradation
  path: data/pathways/phospholipids-degradation.yaml
  label: phospholipids-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phospholipids-degradation.yaml
    role: maintained
- target_id: peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
  label: peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways.yaml
    role: maintained
- target_id: benzoyl-coa-degradation-iii-anaerobic
  path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
  label: benzoyl-coa-degradation-iii-anaerobic.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    role: maintained
- target_id: nicotine-degradation-ii
  path: data/pathways/nicotine-degradation-ii.yaml
  label: nicotine-degradation-ii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained
- target_id: pentose-phosphate-pathway-non-oxidative-branch-ii
  path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml
  label: pentose-phosphate-pathway-non-oxidative-branch-ii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pentose-phosphate-pathway-non-oxidative-branch-ii.yaml
    role: maintained
- target_id: s-adenosyl-l-methionine-cycle-ii
  path: data/pathways/s-adenosyl-l-methionine-cycle-ii.yaml
  label: s-adenosyl-l-methionine-cycle-ii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/s-adenosyl-l-methionine-cycle-ii.yaml
    role: maintained
- target_id: hexaprenyl-diphosphate-biosynthesis
  path: data/pathways/hexaprenyl-diphosphate-biosynthesis.yaml
  label: hexaprenyl-diphosphate-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/hexaprenyl-diphosphate-biosynthesis.yaml
    role: maintained
- target_id: pyridoxal-5-phosphate-salvage-i
  path: data/pathways/pyridoxal-5-phosphate-salvage-i.yaml
  label: pyridoxal-5-phosphate-salvage-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyridoxal-5-phosphate-salvage-i.yaml
    role: maintained
- target_id: conversion-of-succinate-to-propanoate-escherichia-coli
  path: data/pathways/conversion-of-succinate-to-propanoate-escherichia-coli.yaml
  label: conversion-of-succinate-to-propanoate-escherichia-coli.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/conversion-of-succinate-to-propanoate-escherichia-coli.yaml
    role: maintained
- target_id: riboneogenesis
  path: data/pathways/riboneogenesis.yaml
  label: riboneogenesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/riboneogenesis.yaml
    role: maintained
- target_id: l-tyrosine-biosynthesis-i
  path: data/pathways/l-tyrosine-biosynthesis-i.yaml
  label: l-tyrosine-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-biosynthesis-i.yaml
    role: maintained
- target_id: aerobic-glycerol-degradation
  path: data/pathways/aerobic-glycerol-degradation.yaml
  label: aerobic-glycerol-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/aerobic-glycerol-degradation.yaml
    role: maintained
- target_id: pyruvate-to-cytochrome-bd-oxidase-electron-transfer
  path: data/pathways/pyruvate-to-cytochrome-bd-oxidase-electron-transfer.yaml
  label: pyruvate-to-cytochrome-bd-oxidase-electron-transfer.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyruvate-to-cytochrome-bd-oxidase-electron-transfer.yaml
    role: maintained
- target_id: mycobacterium-sulfate-assimilation
  path: data/pathways/mycobacterium-sulfate-assimilation.yaml
  label: mycobacterium-sulfate-assimilation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycobacterium-sulfate-assimilation.yaml
    role: maintained
- target_id: methanogenesis-from-acetate
  path: data/pathways/methanogenesis-from-acetate.yaml
  label: methanogenesis-from-acetate.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-acetate.yaml
    role: maintained
- target_id: l-threonine-degradation-iii
  path: data/pathways/l-threonine-degradation-iii.yaml
  label: l-threonine-degradation-iii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-threonine-degradation-iii.yaml
    role: maintained
- target_id: thiamine-diphosphate-biosynthesis-i
  path: data/pathways/thiamine-diphosphate-biosynthesis-i.yaml
  label: thiamine-diphosphate-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thiamine-diphosphate-biosynthesis-i.yaml
    role: maintained
- target_id: gluconeogenesis-i
  path: data/pathways/gluconeogenesis-i.yaml
  label: gluconeogenesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/gluconeogenesis-i.yaml
    role: maintained
- target_id: fructoselysine-and-psicoselysine-degradation-escherichia-coli
  path: data/pathways/fructoselysine-and-psicoselysine-degradation-escherichia-coli.yaml
  label: fructoselysine-and-psicoselysine-degradation-escherichia-coli.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fructoselysine-and-psicoselysine-degradation-escherichia-coli.yaml
    role: maintained
- target_id: s-adenosyl-l-methionine-cycle-i
  path: data/pathways/s-adenosyl-l-methionine-cycle-i.yaml
  label: s-adenosyl-l-methionine-cycle-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/s-adenosyl-l-methionine-cycle-i.yaml
    role: maintained
- target_id: aspartate-biosynthesis
  path: data/pathways/aspartate-biosynthesis.yaml
  label: aspartate-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/aspartate-biosynthesis.yaml
    role: maintained
- target_id: guanine-and-guanosine-salvage
  path: data/pathways/guanine-and-guanosine-salvage.yaml
  label: guanine-and-guanosine-salvage.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/guanine-and-guanosine-salvage.yaml
    role: maintained
- target_id: l-proline-degradation
  path: data/pathways/l-proline-degradation.yaml
  label: l-proline-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-proline-degradation.yaml
    role: maintained
- target_id: succinate-to-propanoate
  path: data/pathways/succinate-to-propanoate.yaml
  label: succinate-to-propanoate.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/succinate-to-propanoate.yaml
    role: maintained
- target_id: beta-alanine-biosynthesis-iv
  path: data/pathways/beta-alanine-biosynthesis-iv.yaml
  label: beta-alanine-biosynthesis-iv.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/beta-alanine-biosynthesis-iv.yaml
    role: maintained
- target_id: periplasmic-nad-degradation
  path: data/pathways/periplasmic-nad-degradation.yaml
  label: periplasmic-nad-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/periplasmic-nad-degradation.yaml
    role: maintained
- target_id: curcumin-degradation-escherichia-coli
  path: data/pathways/curcumin-degradation-escherichia-coli.yaml
  label: curcumin-degradation-escherichia-coli.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/curcumin-degradation-escherichia-coli.yaml
    role: maintained
- target_id: linearmycin-biosynthetic-gene-cluster
  path: data/pathways/linearmycin-biosynthetic-gene-cluster.yaml
  label: linearmycin-biosynthetic-gene-cluster.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/linearmycin-biosynthetic-gene-cluster.yaml
    role: maintained
- target_id: 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i
  path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
  label: 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i.yaml
    role: maintained
- target_id: biotin-biosynthesis-i
  path: data/pathways/biotin-biosynthesis-i.yaml
  label: biotin-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained
- target_id: l-lysine-biosynthesis-i
  path: data/pathways/l-lysine-biosynthesis-i.yaml
  label: l-lysine-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lysine-biosynthesis-i.yaml
    role: maintained
- target_id: l-valine-biosynthesis
  path: data/pathways/l-valine-biosynthesis.yaml
  label: l-valine-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-valine-biosynthesis.yaml
    role: maintained
- target_id: l-ornithine-biosynthesis-i
  path: data/pathways/l-ornithine-biosynthesis-i.yaml
  label: l-ornithine-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-ornithine-biosynthesis-i.yaml
    role: maintained
- target_id: phosphopantothenate-biosynthesis-i
  path: data/pathways/phosphopantothenate-biosynthesis-i.yaml
  label: phosphopantothenate-biosynthesis-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phosphopantothenate-biosynthesis-i.yaml
    role: maintained
- target_id: s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii
  path: data/pathways/s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii.yaml
  label: s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii.yaml
    role: maintained
- target_id: glutathione-degradation
  path: data/pathways/glutathione-degradation.yaml
  label: glutathione-degradation.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutathione-degradation.yaml
    role: maintained
- target_id: 5-prime-deoxyadenosine-degradation-ii
  path: data/pathways/5-prime-deoxyadenosine-degradation-ii.yaml
  label: 5-prime-deoxyadenosine-degradation-ii.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/5-prime-deoxyadenosine-degradation-ii.yaml
    role: maintained
- target_id: methylglyoxal-catabolism
  path: data/pathways/methylglyoxal-catabolism.yaml
  label: methylglyoxal-catabolism.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methylglyoxal-catabolism.yaml
    role: maintained
- target_id: l-fucose-degradation-i
  path: data/pathways/l-fucose-degradation-i.yaml
  label: l-fucose-degradation-i.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-fucose-degradation-i.yaml
    role: maintained
- target_id: mycobacterium-trehalose-biosynthesis
  path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
  label: mycobacterium-trehalose-biosynthesis.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
    role: maintained
- target_id: chromobacterium-violaceum-violacein-biosynthetic-gene-cluster
  path: data/pathways/chromobacterium-violaceum-violacein-biosynthetic-gene-cluster.yaml
  label: chromobacterium-violaceum-violacein-biosynthetic-gene-cluster.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/chromobacterium-violaceum-violacein-biosynthetic-gene-cluster.yaml
    role: maintained
- target_id: data/identifier_authorities/ontology.json
  path: data/identifier_authorities/ontology.json
  label: ontology.json
  kind: source
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/identifier_authorities/ontology.json
    role: source
- target_id: data/identifier_authorities/sources.json
  path: data/identifier_authorities/sources.json
  label: sources.json
  kind: source
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/identifier_authorities/sources.json
    role: source
- target_id: docs/CAUSAL_GRAPHS.md
  path: docs/CAUSAL_GRAPHS.md
  label: CAUSAL_GRAPHS.md
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: docs/CAUSAL_GRAPHS.md
    role: maintained
- target_id: docs/IDENTIFIERS.md
  path: docs/IDENTIFIERS.md
  label: IDENTIFIERS.md
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: docs/IDENTIFIERS.md
    role: maintained
- target_id: research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json
  path: research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json
  label: acetoacetate-bacteria-curation.json
  kind: source
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json
    role: source
- target_id: scripts/build_source_identifier_snapshot.py
  path: scripts/build_source_identifier_snapshot.py
  label: build_source_identifier_snapshot.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: scripts/build_source_identifier_snapshot.py
    role: maintained
- target_id: src/pathwaymech/assets/pathway-network.css
  path: src/pathwaymech/assets/pathway-network.css
  label: pathway-network.css
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: src/pathwaymech/assets/pathway-network.css
    role: maintained
- target_id: src/pathwaymech/assets/pathway-network.js
  path: src/pathwaymech/assets/pathway-network.js
  label: pathway-network.js
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: src/pathwaymech/assets/pathway-network.js
    role: maintained
- target_id: src/pathwaymech/biocyc_aceto_activity.py
  path: src/pathwaymech/biocyc_aceto_activity.py
  label: biocyc_aceto_activity.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: src/pathwaymech/biocyc_aceto_activity.py
    role: maintained
- target_id: src/pathwaymech/cli.py
  path: src/pathwaymech/cli.py
  label: cli.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: src/pathwaymech/cli.py
    role: maintained
- target_id: src/pathwaymech/graph_view.py
  path: src/pathwaymech/graph_view.py
  label: graph_view.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: src/pathwaymech/graph_view.py
    role: maintained
- target_id: src/pathwaymech/kgx.py
  path: src/pathwaymech/kgx.py
  label: kgx.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: src/pathwaymech/kgx.py
    role: maintained
- target_id: src/pathwaymech/reaction_mechanisms.py
  path: src/pathwaymech/reaction_mechanisms.py
  label: reaction_mechanisms.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: src/pathwaymech/reaction_mechanisms.py
    role: maintained
- target_id: src/pathwaymech/schema.py
  path: src/pathwaymech/schema.py
  label: schema.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: src/pathwaymech/schema.py
    role: maintained
- target_id: src/pathwaymech/schema/pathwaymech.yaml
  path: src/pathwaymech/schema/pathwaymech.yaml
  label: pathwaymech.yaml
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: src/pathwaymech/schema/pathwaymech.yaml
    role: maintained
- target_id: tests/graph_interaction_harness.cjs
  path: tests/graph_interaction_harness.cjs
  label: graph_interaction_harness.cjs
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: tests/graph_interaction_harness.cjs
    role: maintained
- target_id: tests/test_aceto_activity_authority.py
  path: tests/test_aceto_activity_authority.py
  label: test_aceto_activity_authority.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: tests/test_aceto_activity_authority.py
    role: maintained
- target_id: tests/test_ecocyc_identifier_authority.py
  path: tests/test_ecocyc_identifier_authority.py
  label: test_ecocyc_identifier_authority.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: tests/test_ecocyc_identifier_authority.py
    role: maintained
- target_id: tests/test_folate_inositol_chemistry.py
  path: tests/test_folate_inositol_chemistry.py
  label: test_folate_inositol_chemistry.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: tests/test_folate_inositol_chemistry.py
    role: maintained
- target_id: tests/test_kgx_export.py
  path: tests/test_kgx_export.py
  label: test_kgx_export.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: tests/test_kgx_export.py
    role: maintained
- target_id: tests/test_linkml_schema.py
  path: tests/test_linkml_schema.py
  label: test_linkml_schema.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: tests/test_linkml_schema.py
    role: maintained
- target_id: tests/test_mechanism_quantity_changes.py
  path: tests/test_mechanism_quantity_changes.py
  label: test_mechanism_quantity_changes.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: tests/test_mechanism_quantity_changes.py
    role: maintained
- target_id: tests/test_ncbi_gene_identifier_authority.py
  path: tests/test_ncbi_gene_identifier_authority.py
  label: test_ncbi_gene_identifier_authority.py
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: tests/test_ncbi_gene_identifier_authority.py
    role: maintained
schema_version: 1.0.0
review_id: 20261230T060828Z-pr1024-reconciliation
kind: repository
title: PR 1024 evidence and implementation reconciliation
started_at: '2026-12-30T05:27:38Z'
finished_at: '2026-12-30T06:08:28Z'
reviewer:
  identity: Codex worker 1
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Separate reviewers produced the packet reports. This worker
    applied and checked the corrections.
skill: pathwaymech-resolve-reviews
completion: partial
verdict: needs_curation
scientific_review: false
summary: The 22 record reports and two special reports contained 400 leads. Corrections
  affect 395 edges, one participant, six references and one record description in
  76 records. Issues 1025–1091 document the triage. Twenty items still need source
  or ownership decisions, including three with partial fixes.
scope:
  description: Verification against the committed PR evidence and corrected files.
  selection: All expected packets and the affected implementation and authority inputs.
  coverage: full
  population_size: 308
  reviewed_target_ids:
  - l-lysine-biosynthesis-iv
  - l-methionine-biosynthesis-i
  - adenine-and-adenosine-salvage-iii
  - d-glucarate-degradation-i
  - fructoselysine-and-psicoselysine-degradation
  - trehalose-biosynthesis-i-escherichia-coli
  - l-serine-biosynthesis-i
  - spermine-biosynthesis
  - sulfoquinovose-degradation-ii
  - staphyloferrin-a-biosynthesis
  - citrate-lyase-activation
  - fatty-acid-oxidation-pathway
  - ethylene-glycol-degradation
  - galactose-degradation
  - nad-de-novo-biosynthesis-i-from-aspartate
  - phosphatidylethanolamine-biosynthesis-i
  - l-asparagine-biosynthesis-i
  - phenylalanine-biosynthesis
  - pyrimidine-deoxyribonucleosides-degradation
  - adenine-and-adenosine-salvage-i
  - l-cysteine-biosynthesis-i
  - l-threonine-biosynthesis
  - sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster
  - sphingolipid-biosynthesis-yeast
  - myxochelin-a-and-b-biosynthesis
  - phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway
  - ethylmalonyl-coa-pathway
  - nad-salvage-pathway-v
  - glyoxylate-cycle
  - phospholipid-biosynthesis-ii-kennedy-pathway
  - homocysteine-and-cysteine-interconversion
  - protocatechuate-meta-cleavage
  - ergothioneine-biosynthesis-i
  - mycothiol-catabolism
  - adp-l-glycero-beta-d-manno-heptose-biosynthesis
  - cyanate-degradation
  - salvage-pathways-of-pyrimidine-ribonucleotides
  - mevalonate-pathway
  - fatty-acid-elongation
  - inosine-5-phosphate-biosynthesis-i
  - glyoxylate-assimilation
  - quinate-degradation-i
  - glycine-cleavage
  - catechol-degradation-ii
  - 4-aminobenzoate-biosynthesis-i
  - tetrahydrofolate-biosynthesis
  - 2-aminoethylphosphonate-catabolic-process
  - palmitoleate-biosynthesis
  - thiamine-biosynthesis
  - sedoheptulose-bisphosphate-bypass
  - catechol-degradation-to-beta-ketoadipate
  - gentisate-degradation-i
  - flavin-biosynthesis-i
  - adenosine-ribonucleotides-de-novo-biosynthesis
  - superpathway-of-menaquinol-8-biosynthesis-i
  - trans-trans-farnesyl-diphosphate-biosynthesis
  - glutathione-biosynthesis
  - phenylethylamine-degradation-ii
  - aerobactin-biosynthesis
  - 5-prime-deoxyadenosine-degradation-i
  - ubiquinol-6-biosynthesis-from-4-hydroxybenzoate
  - hydroxypropionate-hydroxybutyrate-cycle
  - l-tryptophan-biosynthesis
  - quinate-degradation-ii
  - utp-and-ctp-de-novo-biosynthesis
  - 2-methylcitrate-cycle-i
  - carbon-fixation-by-3-hydroxypropionate-cycle
  - 2-3-dihydroxybenzoate-biosynthesis
  - l-arginine-degradation-v
  - spermidine-biosynthesis-i
  - oxalate-catabolic-process
  - curcumin-degradation
  - gallate-degradation-i
  - l-tyrosine-degradation-iii
  - l-arginine-biosynthesis-i
  - pyochelin-biosynthesis
  - 5-aminoimidazole-ribonucleotide-biosynthesis-i
  - formaldehyde-oxidation-ii-glutathione-dependent
  - nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde
  - guanine-and-guanosine-salvage-escherichia-coli
  - pentose-phosphate-pathway-non-oxidative-branch-i
  - shikimate-degradation-ii
  - l-homocysteine-biosynthesis
  - l-ara4n-modified-lipid-a-biosynthesis
  - allantoin-degradation-to-glyoxylate-i
  - protocatechuate-para-cleavage
  - valine-degradation
  - benzoyl-coa-degradation-i-aerobic
  - cysteine-biosynthesis-from-serine-escherichia-coli
  - purine-deoxyribonucleosides-degradation
  - chorismate-biosynthesis-i
  - pyrimidine-deoxyribonucleotide-salvage
  - allantoin-degradation-to-glyoxylate-iii
  - thioredoxin-pathway
  - catechol-degradation-iii
  - pentose-phosphate-pathway-oxidative-branch-i
  - baesr-two-component-signal-transduction
  - oleate-biosynthesis
  - tryptophan-degradation
  - phospholipid-biosynthesis
  - protocatechuate-ortho-cleavage
  - adenine-and-adenosine-salvage-i-escherichia-coli
  - mycobacterium-cysteine-synthesis-from-o-acetylserine
  - dolichyl-phosphate-d-mannose-biosynthesis
  - nitrate-reduction-i-denitrification
  - heme-biosynthesis-i-aerobic
  - molybdenum-cofactor-biosynthesis
  - d-galactonate-degradation
  - lipoate-biosynthesis-and-incorporation-i
  - catechol-degradation-i
  - actinorhodin-biosynthetic-gene-cluster
  - leucine-degradation
  - isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli
  - threonine-biosynthesis-from-aspartate-escherichia-coli
  - l-ascorbate-degradation-i
  - dolichyl-glucosyl-phosphate-biosynthesis
  - putrescine-degradation-ii
  - desferrioxamine-b-biosynthesis
  - chitin-biosynthesis
  - staphyloferrin-b-biosynthesis
  - glutamate-degradation-i
  - adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i
  - lipid-iva-biosynthesis
  - methanogenesis-from-h2-and-co2
  - ethanol-degradation
  - amino-sugar-superpathway
  - calvin-cycle
  - ergosterol-biosynthesis-i
  - adenine-and-adenosine-salvage-ii
  - d-galacturonate-degradation-i
  - adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii
  - pyridoxal-5-phosphate-biosynthesis-i
  - 4-aminobutyrate-degradation
  - n-acetylglucosamine-degradation-i
  - benzoate-degradation-i-aerobic
  - d-xylose-degradation-i
  - acetogenesis
  - spermidine-biosynthesis-and-metabolism-escherichia-coli
  - l-arginine-biosynthesis-ii-acetyl-cycle
  - mannosylglycerate-degradation
  - glycerol-biosynthesis
  - glutathione-glutaredoxin-redox-reaction
  - nad-salvage-pathway-i-pnc-vi-cycle
  - gallate-degradation-ii
  - sulfoquinovose-degradation-i
  - l-rhamnose-degradation-i
  - threonine-degradation
  - dtdp-l-rhamnose-biosynthesis
  - allantoin-degradation-to-ureidoglycolate-i
  - carnitine-shuttle
  - thiamin-diphosphate-biosynthesis-escherichia-coli
  - phenylacetate-degradation-i-aerobic
  - l-leucine-biosynthesis
  - l-lyxose-degradation
  - l-asparagine-degradation
  - tyrosine-biosynthesis
  - shikimate-degradation-i
  - l-arginine-degradation-iv
  - pseudouridine-degradation
  - homogentisate-degradation
  - acetate-and-atp-formation-from-acetyl-coa-i
  - isoleucine-degradation
  - inosine-5-phosphate-biosynthesis-ii
  - epoxysqualene-biosynthesis
  - nitrate-reduction-viii
  - glycolysis-i-from-glucose-6-phosphate
  - uracil-degradation-iii
  - bacillibactin-biosynthesis
  - ectoine-biosynthesis
  - triglyceride-biosynthesis
  - nad-salvage-pathway-iv-from-nicotinamide-riboside
  - 7-cyano-7-deazaguanine-biosynthesis
  - polyhydroxybutanoate-biosynthesis
  - methylphosphonate-degradation-i
  - methylglyoxal-degradation-iii
  - phosphatidylinositol-phosphate-biosynthesis
  - folate-interconversions
  - methylerythritol-phosphate-pathway-i
  - methionine-salvage-pathway
  - l-arginine-degradation-ii-ast-pathway
  - superoxide-radicals-degradation
  - thiazole-biosynthesis-i-escherichia-coli
  - 2-phenylethanol-biosynthesis
  - tetrapyrrole-biosynthesis
  - phenylpropanoate-and-hydroxyphenylpropanoate-degradation
  - mycobacterium-cysteine-synthesis-from-o-phosphoserine
  - urea-degradation-i
  - sulfate-activation-for-sulfonation
  - adenosylcobinamide-gdp-salvage-i
  - pyruvate-fermentation-to-acetoin-iii
  - l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde
  - dicarboxylate-hydroxybutyrate-cycle
  - guanosine-ribonucleotides-de-novo-biosynthesis
  - ump-biosynthesis-i
  - very-long-chain-fatty-acid-biosynthesis
  - assimilatory-sulfate-reduction
  - phosphatidylcholine-biosynthesis-i
  - citrulline-biosynthesis
  - trehalose-biosynthesis-i
  - l-phenylalanine-biosynthesis-i
  - siroheme-biosynthesis
  - glycogen-catabolism
  - glycerol-degradation-v
  - zymosterol-biosynthesis
  - benzoyl-coa-degradation-ii-anaerobic
  - l-histidine-biosynthesis
  - ethanolamine-utilization
  - 5-aminoimidazole-ribonucleotide-biosynthesis-ii
  - ribose-phosphorylation
  - ppgpp-metabolism
  - petrobactin-biosynthesis
  - tetrahydromonapterin-biosynthesis
  - d-galactarate-degradation-i
  - xylose-metabolism
  - methylglyoxal-degradation-iii-escherichia-coli
  - methylglyoxal-degradation-i
  - l-carnitine-degradation-i
  - adenosine-nucleotides-degradation-ii
  - inositol-phosphate-biosynthesis
  - l-isoleucine-biosynthesis-i-from-threonine
  - mycothiol-biosynthesis
  - pyrimidine-ribonucleosides-degradation
  - phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway
  - allantoin-degradation-iv-anaerobic
  - 3-oxoadipate-degradation
  - myo-inositol-biosynthesis
  - phenylethylamine-degradation-i
  - entner-doudoroff-pathway
  - fructoselysine-catabolic-process
  - l-cysteine-biosynthesis-iii-from-l-homocysteine
  - d-arabinose-degradation-i
  - mannose-degradation
  - nad-phosphorylation-and-dephosphorylation
  - tca-cycle-detailed
  - glutaryl-coa-degradation
  - pyruvate-decarboxylation-to-acetyl-coa
  - udp-n-acetylglucosamine-biosynthesis
  - coenzyme-a-biosynthesis-i-prokaryotic
  - tetrahydromonapterin-biosynthesis-escherichia-coli
  - l-homoserine-biosynthesis
  - l-proline-biosynthesis-i-from-l-glutamate
  - l-arabinose-degradation-i
  - acetoacetate-degradation
  - methylthiopropanoate-degradation-i
  - phospholipids-degradation
  - peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  - benzoyl-coa-degradation-iii-anaerobic
  - nicotine-degradation-ii
  - pentose-phosphate-pathway-non-oxidative-branch-ii
  - s-adenosyl-l-methionine-cycle-ii
  - hexaprenyl-diphosphate-biosynthesis
  - pyridoxal-5-phosphate-salvage-i
  - conversion-of-succinate-to-propanoate-escherichia-coli
  - riboneogenesis
  - l-tyrosine-biosynthesis-i
  - aerobic-glycerol-degradation
  - pyruvate-to-cytochrome-bd-oxidase-electron-transfer
  - mycobacterium-sulfate-assimilation
  - methanogenesis-from-acetate
  - l-threonine-degradation-iii
  - thiamine-diphosphate-biosynthesis-i
  - gluconeogenesis-i
  - fructoselysine-and-psicoselysine-degradation-escherichia-coli
  - s-adenosyl-l-methionine-cycle-i
  - aspartate-biosynthesis
  - guanine-and-guanosine-salvage
  - l-proline-degradation
  - succinate-to-propanoate
  - beta-alanine-biosynthesis-iv
  - periplasmic-nad-degradation
  - curcumin-degradation-escherichia-coli
  - linearmycin-biosynthetic-gene-cluster
  - 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i
  - biotin-biosynthesis-i
  - l-lysine-biosynthesis-i
  - l-valine-biosynthesis
  - l-ornithine-biosynthesis-i
  - phosphopantothenate-biosynthesis-i
  - s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii
  - glutathione-degradation
  - 5-prime-deoxyadenosine-degradation-ii
  - methylglyoxal-catabolism
  - l-fucose-degradation-i
  - mycobacterium-trehalose-biosynthesis
  - chromobacterium-violaceum-violacein-biosynthetic-gene-cluster
  - data/identifier_authorities/ontology.json
  - data/identifier_authorities/sources.json
  - docs/CAUSAL_GRAPHS.md
  - docs/IDENTIFIERS.md
  - research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json
  - scripts/build_source_identifier_snapshot.py
  - src/pathwaymech/assets/pathway-network.css
  - src/pathwaymech/assets/pathway-network.js
  - src/pathwaymech/biocyc_aceto_activity.py
  - src/pathwaymech/cli.py
  - src/pathwaymech/graph_view.py
  - src/pathwaymech/kgx.py
  - src/pathwaymech/reaction_mechanisms.py
  - src/pathwaymech/schema.py
  - src/pathwaymech/schema/pathwaymech.yaml
  - tests/graph_interaction_harness.cjs
  - tests/test_aceto_activity_authority.py
  - tests/test_ecocyc_identifier_authority.py
  - tests/test_folate_inositol_chemistry.py
  - tests/test_kgx_export.py
  - tests/test_linkml_schema.py
  - tests/test_mechanism_quantity_changes.py
  - tests/test_ncbi_gene_identifier_authority.py
checks:
- check_id: pytest
  name: pytest
  status: passed
  required: true
  command: run_pytest_queue_20261229.sh with 3 workers and CHUNK=28
  exit_code: 0
  summary: All 8,528 collected tests accounted for. 8,525 passed, three skipped, zero
    failures.
  target_ids:
  - l-lysine-biosynthesis-iv
  - l-methionine-biosynthesis-i
  - adenine-and-adenosine-salvage-iii
  - d-glucarate-degradation-i
  - fructoselysine-and-psicoselysine-degradation
  - trehalose-biosynthesis-i-escherichia-coli
  - l-serine-biosynthesis-i
  - spermine-biosynthesis
  - sulfoquinovose-degradation-ii
  - staphyloferrin-a-biosynthesis
  - citrate-lyase-activation
  - fatty-acid-oxidation-pathway
  - ethylene-glycol-degradation
  - galactose-degradation
  - nad-de-novo-biosynthesis-i-from-aspartate
  - phosphatidylethanolamine-biosynthesis-i
  - l-asparagine-biosynthesis-i
  - phenylalanine-biosynthesis
  - pyrimidine-deoxyribonucleosides-degradation
  - adenine-and-adenosine-salvage-i
  - l-cysteine-biosynthesis-i
  - l-threonine-biosynthesis
  - sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster
  - sphingolipid-biosynthesis-yeast
  - myxochelin-a-and-b-biosynthesis
  - phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway
  - ethylmalonyl-coa-pathway
  - nad-salvage-pathway-v
  - glyoxylate-cycle
  - phospholipid-biosynthesis-ii-kennedy-pathway
  - homocysteine-and-cysteine-interconversion
  - protocatechuate-meta-cleavage
  - ergothioneine-biosynthesis-i
  - mycothiol-catabolism
  - adp-l-glycero-beta-d-manno-heptose-biosynthesis
  - cyanate-degradation
  - salvage-pathways-of-pyrimidine-ribonucleotides
  - mevalonate-pathway
  - fatty-acid-elongation
  - inosine-5-phosphate-biosynthesis-i
  - glyoxylate-assimilation
  - quinate-degradation-i
  - glycine-cleavage
  - catechol-degradation-ii
  - 4-aminobenzoate-biosynthesis-i
  - tetrahydrofolate-biosynthesis
  - 2-aminoethylphosphonate-catabolic-process
  - palmitoleate-biosynthesis
  - thiamine-biosynthesis
  - sedoheptulose-bisphosphate-bypass
  - catechol-degradation-to-beta-ketoadipate
  - gentisate-degradation-i
  - flavin-biosynthesis-i
  - adenosine-ribonucleotides-de-novo-biosynthesis
  - superpathway-of-menaquinol-8-biosynthesis-i
  - trans-trans-farnesyl-diphosphate-biosynthesis
  - glutathione-biosynthesis
  - phenylethylamine-degradation-ii
  - aerobactin-biosynthesis
  - 5-prime-deoxyadenosine-degradation-i
  - ubiquinol-6-biosynthesis-from-4-hydroxybenzoate
  - hydroxypropionate-hydroxybutyrate-cycle
  - l-tryptophan-biosynthesis
  - quinate-degradation-ii
  - utp-and-ctp-de-novo-biosynthesis
  - 2-methylcitrate-cycle-i
  - carbon-fixation-by-3-hydroxypropionate-cycle
  - 2-3-dihydroxybenzoate-biosynthesis
  - l-arginine-degradation-v
  - spermidine-biosynthesis-i
  - oxalate-catabolic-process
  - curcumin-degradation
  - gallate-degradation-i
  - l-tyrosine-degradation-iii
  - l-arginine-biosynthesis-i
  - pyochelin-biosynthesis
  - 5-aminoimidazole-ribonucleotide-biosynthesis-i
  - formaldehyde-oxidation-ii-glutathione-dependent
  - nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde
  - guanine-and-guanosine-salvage-escherichia-coli
  - pentose-phosphate-pathway-non-oxidative-branch-i
  - shikimate-degradation-ii
  - l-homocysteine-biosynthesis
  - l-ara4n-modified-lipid-a-biosynthesis
  - allantoin-degradation-to-glyoxylate-i
  - protocatechuate-para-cleavage
  - valine-degradation
  - benzoyl-coa-degradation-i-aerobic
  - cysteine-biosynthesis-from-serine-escherichia-coli
  - purine-deoxyribonucleosides-degradation
  - chorismate-biosynthesis-i
  - pyrimidine-deoxyribonucleotide-salvage
  - allantoin-degradation-to-glyoxylate-iii
  - thioredoxin-pathway
  - catechol-degradation-iii
  - pentose-phosphate-pathway-oxidative-branch-i
  - baesr-two-component-signal-transduction
  - oleate-biosynthesis
  - tryptophan-degradation
  - phospholipid-biosynthesis
  - protocatechuate-ortho-cleavage
  - adenine-and-adenosine-salvage-i-escherichia-coli
  - mycobacterium-cysteine-synthesis-from-o-acetylserine
  - dolichyl-phosphate-d-mannose-biosynthesis
  - nitrate-reduction-i-denitrification
  - heme-biosynthesis-i-aerobic
  - molybdenum-cofactor-biosynthesis
  - d-galactonate-degradation
  - lipoate-biosynthesis-and-incorporation-i
  - catechol-degradation-i
  - actinorhodin-biosynthetic-gene-cluster
  - leucine-degradation
  - isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli
  - threonine-biosynthesis-from-aspartate-escherichia-coli
  - l-ascorbate-degradation-i
  - dolichyl-glucosyl-phosphate-biosynthesis
  - putrescine-degradation-ii
  - desferrioxamine-b-biosynthesis
  - chitin-biosynthesis
  - staphyloferrin-b-biosynthesis
  - glutamate-degradation-i
  - adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i
  - lipid-iva-biosynthesis
  - methanogenesis-from-h2-and-co2
  - ethanol-degradation
  - amino-sugar-superpathway
  - calvin-cycle
  - ergosterol-biosynthesis-i
  - adenine-and-adenosine-salvage-ii
  - d-galacturonate-degradation-i
  - adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii
  - pyridoxal-5-phosphate-biosynthesis-i
  - 4-aminobutyrate-degradation
  - n-acetylglucosamine-degradation-i
  - benzoate-degradation-i-aerobic
  - d-xylose-degradation-i
  - acetogenesis
  - spermidine-biosynthesis-and-metabolism-escherichia-coli
  - l-arginine-biosynthesis-ii-acetyl-cycle
  - mannosylglycerate-degradation
  - glycerol-biosynthesis
  - glutathione-glutaredoxin-redox-reaction
  - nad-salvage-pathway-i-pnc-vi-cycle
  - gallate-degradation-ii
  - sulfoquinovose-degradation-i
  - l-rhamnose-degradation-i
  - threonine-degradation
  - dtdp-l-rhamnose-biosynthesis
  - allantoin-degradation-to-ureidoglycolate-i
  - carnitine-shuttle
  - thiamin-diphosphate-biosynthesis-escherichia-coli
  - phenylacetate-degradation-i-aerobic
  - l-leucine-biosynthesis
  - l-lyxose-degradation
  - l-asparagine-degradation
  - tyrosine-biosynthesis
  - shikimate-degradation-i
  - l-arginine-degradation-iv
  - pseudouridine-degradation
  - homogentisate-degradation
  - acetate-and-atp-formation-from-acetyl-coa-i
  - isoleucine-degradation
  - inosine-5-phosphate-biosynthesis-ii
  - epoxysqualene-biosynthesis
  - nitrate-reduction-viii
  - glycolysis-i-from-glucose-6-phosphate
  - uracil-degradation-iii
  - bacillibactin-biosynthesis
  - ectoine-biosynthesis
  - triglyceride-biosynthesis
  - nad-salvage-pathway-iv-from-nicotinamide-riboside
  - 7-cyano-7-deazaguanine-biosynthesis
  - polyhydroxybutanoate-biosynthesis
  - methylphosphonate-degradation-i
  - methylglyoxal-degradation-iii
  - phosphatidylinositol-phosphate-biosynthesis
  - folate-interconversions
  - methylerythritol-phosphate-pathway-i
  - methionine-salvage-pathway
  - l-arginine-degradation-ii-ast-pathway
  - superoxide-radicals-degradation
  - thiazole-biosynthesis-i-escherichia-coli
  - 2-phenylethanol-biosynthesis
  - tetrapyrrole-biosynthesis
  - phenylpropanoate-and-hydroxyphenylpropanoate-degradation
  - mycobacterium-cysteine-synthesis-from-o-phosphoserine
  - urea-degradation-i
  - sulfate-activation-for-sulfonation
  - adenosylcobinamide-gdp-salvage-i
  - pyruvate-fermentation-to-acetoin-iii
  - l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde
  - dicarboxylate-hydroxybutyrate-cycle
  - guanosine-ribonucleotides-de-novo-biosynthesis
  - ump-biosynthesis-i
  - very-long-chain-fatty-acid-biosynthesis
  - assimilatory-sulfate-reduction
  - phosphatidylcholine-biosynthesis-i
  - citrulline-biosynthesis
  - trehalose-biosynthesis-i
  - l-phenylalanine-biosynthesis-i
  - siroheme-biosynthesis
  - glycogen-catabolism
  - glycerol-degradation-v
  - zymosterol-biosynthesis
  - benzoyl-coa-degradation-ii-anaerobic
  - l-histidine-biosynthesis
  - ethanolamine-utilization
  - 5-aminoimidazole-ribonucleotide-biosynthesis-ii
  - ribose-phosphorylation
  - ppgpp-metabolism
  - petrobactin-biosynthesis
  - tetrahydromonapterin-biosynthesis
  - d-galactarate-degradation-i
  - xylose-metabolism
  - methylglyoxal-degradation-iii-escherichia-coli
  - methylglyoxal-degradation-i
  - l-carnitine-degradation-i
  - adenosine-nucleotides-degradation-ii
  - inositol-phosphate-biosynthesis
  - l-isoleucine-biosynthesis-i-from-threonine
  - mycothiol-biosynthesis
  - pyrimidine-ribonucleosides-degradation
  - phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway
  - allantoin-degradation-iv-anaerobic
  - 3-oxoadipate-degradation
  - myo-inositol-biosynthesis
  - phenylethylamine-degradation-i
  - entner-doudoroff-pathway
  - fructoselysine-catabolic-process
  - l-cysteine-biosynthesis-iii-from-l-homocysteine
  - d-arabinose-degradation-i
  - mannose-degradation
  - nad-phosphorylation-and-dephosphorylation
  - tca-cycle-detailed
  - glutaryl-coa-degradation
  - pyruvate-decarboxylation-to-acetyl-coa
  - udp-n-acetylglucosamine-biosynthesis
  - coenzyme-a-biosynthesis-i-prokaryotic
  - tetrahydromonapterin-biosynthesis-escherichia-coli
  - l-homoserine-biosynthesis
  - l-proline-biosynthesis-i-from-l-glutamate
  - l-arabinose-degradation-i
  - acetoacetate-degradation
  - methylthiopropanoate-degradation-i
  - phospholipids-degradation
  - peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  - benzoyl-coa-degradation-iii-anaerobic
  - nicotine-degradation-ii
  - pentose-phosphate-pathway-non-oxidative-branch-ii
  - s-adenosyl-l-methionine-cycle-ii
  - hexaprenyl-diphosphate-biosynthesis
  - pyridoxal-5-phosphate-salvage-i
  - conversion-of-succinate-to-propanoate-escherichia-coli
  - riboneogenesis
  - l-tyrosine-biosynthesis-i
  - aerobic-glycerol-degradation
  - pyruvate-to-cytochrome-bd-oxidase-electron-transfer
  - mycobacterium-sulfate-assimilation
  - methanogenesis-from-acetate
  - l-threonine-degradation-iii
  - thiamine-diphosphate-biosynthesis-i
  - gluconeogenesis-i
  - fructoselysine-and-psicoselysine-degradation-escherichia-coli
  - s-adenosyl-l-methionine-cycle-i
  - aspartate-biosynthesis
  - guanine-and-guanosine-salvage
  - l-proline-degradation
  - succinate-to-propanoate
  - beta-alanine-biosynthesis-iv
  - periplasmic-nad-degradation
  - curcumin-degradation-escherichia-coli
  - linearmycin-biosynthetic-gene-cluster
  - 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i
  - biotin-biosynthesis-i
  - l-lysine-biosynthesis-i
  - l-valine-biosynthesis
  - l-ornithine-biosynthesis-i
  - phosphopantothenate-biosynthesis-i
  - s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii
  - glutathione-degradation
  - 5-prime-deoxyadenosine-degradation-ii
  - methylglyoxal-catabolism
  - l-fucose-degradation-i
  - mycobacterium-trehalose-biosynthesis
  - chromobacterium-violaceum-violacein-biosynthetic-gene-cluster
  - data/identifier_authorities/ontology.json
  - data/identifier_authorities/sources.json
  - docs/CAUSAL_GRAPHS.md
  - docs/IDENTIFIERS.md
  - research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json
  - scripts/build_source_identifier_snapshot.py
  - src/pathwaymech/assets/pathway-network.css
  - src/pathwaymech/assets/pathway-network.js
  - src/pathwaymech/biocyc_aceto_activity.py
  - src/pathwaymech/cli.py
  - src/pathwaymech/graph_view.py
  - src/pathwaymech/kgx.py
  - src/pathwaymech/reaction_mechanisms.py
  - src/pathwaymech/schema.py
  - src/pathwaymech/schema/pathwaymech.yaml
  - tests/graph_interaction_harness.cjs
  - tests/test_aceto_activity_authority.py
  - tests/test_ecocyc_identifier_authority.py
  - tests/test_folate_inositol_chemistry.py
  - tests/test_kgx_export.py
  - tests/test_linkml_schema.py
  - tests/test_mechanism_quantity_changes.py
  - tests/test_ncbi_gene_identifier_authority.py
  evidence_ids:
  - gates
- check_id: validate
  name: validate
  status: passed
  required: true
  command: just validate
  exit_code: 0
  summary: 330 records passed, including identifier and page checks. Checked 72,017
    evidence blocks and 1,800 history records.
  target_ids:
  - l-lysine-biosynthesis-iv
  - l-methionine-biosynthesis-i
  - adenine-and-adenosine-salvage-iii
  - d-glucarate-degradation-i
  - fructoselysine-and-psicoselysine-degradation
  - trehalose-biosynthesis-i-escherichia-coli
  - l-serine-biosynthesis-i
  - spermine-biosynthesis
  - sulfoquinovose-degradation-ii
  - staphyloferrin-a-biosynthesis
  - citrate-lyase-activation
  - fatty-acid-oxidation-pathway
  - ethylene-glycol-degradation
  - galactose-degradation
  - nad-de-novo-biosynthesis-i-from-aspartate
  - phosphatidylethanolamine-biosynthesis-i
  - l-asparagine-biosynthesis-i
  - phenylalanine-biosynthesis
  - pyrimidine-deoxyribonucleosides-degradation
  - adenine-and-adenosine-salvage-i
  - l-cysteine-biosynthesis-i
  - l-threonine-biosynthesis
  - sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster
  - sphingolipid-biosynthesis-yeast
  - myxochelin-a-and-b-biosynthesis
  - phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway
  - ethylmalonyl-coa-pathway
  - nad-salvage-pathway-v
  - glyoxylate-cycle
  - phospholipid-biosynthesis-ii-kennedy-pathway
  - homocysteine-and-cysteine-interconversion
  - protocatechuate-meta-cleavage
  - ergothioneine-biosynthesis-i
  - mycothiol-catabolism
  - adp-l-glycero-beta-d-manno-heptose-biosynthesis
  - cyanate-degradation
  - salvage-pathways-of-pyrimidine-ribonucleotides
  - mevalonate-pathway
  - fatty-acid-elongation
  - inosine-5-phosphate-biosynthesis-i
  - glyoxylate-assimilation
  - quinate-degradation-i
  - glycine-cleavage
  - catechol-degradation-ii
  - 4-aminobenzoate-biosynthesis-i
  - tetrahydrofolate-biosynthesis
  - 2-aminoethylphosphonate-catabolic-process
  - palmitoleate-biosynthesis
  - thiamine-biosynthesis
  - sedoheptulose-bisphosphate-bypass
  - catechol-degradation-to-beta-ketoadipate
  - gentisate-degradation-i
  - flavin-biosynthesis-i
  - adenosine-ribonucleotides-de-novo-biosynthesis
  - superpathway-of-menaquinol-8-biosynthesis-i
  - trans-trans-farnesyl-diphosphate-biosynthesis
  - glutathione-biosynthesis
  - phenylethylamine-degradation-ii
  - aerobactin-biosynthesis
  - 5-prime-deoxyadenosine-degradation-i
  - ubiquinol-6-biosynthesis-from-4-hydroxybenzoate
  - hydroxypropionate-hydroxybutyrate-cycle
  - l-tryptophan-biosynthesis
  - quinate-degradation-ii
  - utp-and-ctp-de-novo-biosynthesis
  - 2-methylcitrate-cycle-i
  - carbon-fixation-by-3-hydroxypropionate-cycle
  - 2-3-dihydroxybenzoate-biosynthesis
  - l-arginine-degradation-v
  - spermidine-biosynthesis-i
  - oxalate-catabolic-process
  - curcumin-degradation
  - gallate-degradation-i
  - l-tyrosine-degradation-iii
  - l-arginine-biosynthesis-i
  - pyochelin-biosynthesis
  - 5-aminoimidazole-ribonucleotide-biosynthesis-i
  - formaldehyde-oxidation-ii-glutathione-dependent
  - nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde
  - guanine-and-guanosine-salvage-escherichia-coli
  - pentose-phosphate-pathway-non-oxidative-branch-i
  - shikimate-degradation-ii
  - l-homocysteine-biosynthesis
  - l-ara4n-modified-lipid-a-biosynthesis
  - allantoin-degradation-to-glyoxylate-i
  - protocatechuate-para-cleavage
  - valine-degradation
  - benzoyl-coa-degradation-i-aerobic
  - cysteine-biosynthesis-from-serine-escherichia-coli
  - purine-deoxyribonucleosides-degradation
  - chorismate-biosynthesis-i
  - pyrimidine-deoxyribonucleotide-salvage
  - allantoin-degradation-to-glyoxylate-iii
  - thioredoxin-pathway
  - catechol-degradation-iii
  - pentose-phosphate-pathway-oxidative-branch-i
  - baesr-two-component-signal-transduction
  - oleate-biosynthesis
  - tryptophan-degradation
  - phospholipid-biosynthesis
  - protocatechuate-ortho-cleavage
  - adenine-and-adenosine-salvage-i-escherichia-coli
  - mycobacterium-cysteine-synthesis-from-o-acetylserine
  - dolichyl-phosphate-d-mannose-biosynthesis
  - nitrate-reduction-i-denitrification
  - heme-biosynthesis-i-aerobic
  - molybdenum-cofactor-biosynthesis
  - d-galactonate-degradation
  - lipoate-biosynthesis-and-incorporation-i
  - catechol-degradation-i
  - actinorhodin-biosynthetic-gene-cluster
  - leucine-degradation
  - isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli
  - threonine-biosynthesis-from-aspartate-escherichia-coli
  - l-ascorbate-degradation-i
  - dolichyl-glucosyl-phosphate-biosynthesis
  - putrescine-degradation-ii
  - desferrioxamine-b-biosynthesis
  - chitin-biosynthesis
  - staphyloferrin-b-biosynthesis
  - glutamate-degradation-i
  - adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i
  - lipid-iva-biosynthesis
  - methanogenesis-from-h2-and-co2
  - ethanol-degradation
  - amino-sugar-superpathway
  - calvin-cycle
  - ergosterol-biosynthesis-i
  - adenine-and-adenosine-salvage-ii
  - d-galacturonate-degradation-i
  - adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii
  - pyridoxal-5-phosphate-biosynthesis-i
  - 4-aminobutyrate-degradation
  - n-acetylglucosamine-degradation-i
  - benzoate-degradation-i-aerobic
  - d-xylose-degradation-i
  - acetogenesis
  - spermidine-biosynthesis-and-metabolism-escherichia-coli
  - l-arginine-biosynthesis-ii-acetyl-cycle
  - mannosylglycerate-degradation
  - glycerol-biosynthesis
  - glutathione-glutaredoxin-redox-reaction
  - nad-salvage-pathway-i-pnc-vi-cycle
  - gallate-degradation-ii
  - sulfoquinovose-degradation-i
  - l-rhamnose-degradation-i
  - threonine-degradation
  - dtdp-l-rhamnose-biosynthesis
  - allantoin-degradation-to-ureidoglycolate-i
  - carnitine-shuttle
  - thiamin-diphosphate-biosynthesis-escherichia-coli
  - phenylacetate-degradation-i-aerobic
  - l-leucine-biosynthesis
  - l-lyxose-degradation
  - l-asparagine-degradation
  - tyrosine-biosynthesis
  - shikimate-degradation-i
  - l-arginine-degradation-iv
  - pseudouridine-degradation
  - homogentisate-degradation
  - acetate-and-atp-formation-from-acetyl-coa-i
  - isoleucine-degradation
  - inosine-5-phosphate-biosynthesis-ii
  - epoxysqualene-biosynthesis
  - nitrate-reduction-viii
  - glycolysis-i-from-glucose-6-phosphate
  - uracil-degradation-iii
  - bacillibactin-biosynthesis
  - ectoine-biosynthesis
  - triglyceride-biosynthesis
  - nad-salvage-pathway-iv-from-nicotinamide-riboside
  - 7-cyano-7-deazaguanine-biosynthesis
  - polyhydroxybutanoate-biosynthesis
  - methylphosphonate-degradation-i
  - methylglyoxal-degradation-iii
  - phosphatidylinositol-phosphate-biosynthesis
  - folate-interconversions
  - methylerythritol-phosphate-pathway-i
  - methionine-salvage-pathway
  - l-arginine-degradation-ii-ast-pathway
  - superoxide-radicals-degradation
  - thiazole-biosynthesis-i-escherichia-coli
  - 2-phenylethanol-biosynthesis
  - tetrapyrrole-biosynthesis
  - phenylpropanoate-and-hydroxyphenylpropanoate-degradation
  - mycobacterium-cysteine-synthesis-from-o-phosphoserine
  - urea-degradation-i
  - sulfate-activation-for-sulfonation
  - adenosylcobinamide-gdp-salvage-i
  - pyruvate-fermentation-to-acetoin-iii
  - l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde
  - dicarboxylate-hydroxybutyrate-cycle
  - guanosine-ribonucleotides-de-novo-biosynthesis
  - ump-biosynthesis-i
  - very-long-chain-fatty-acid-biosynthesis
  - assimilatory-sulfate-reduction
  - phosphatidylcholine-biosynthesis-i
  - citrulline-biosynthesis
  - trehalose-biosynthesis-i
  - l-phenylalanine-biosynthesis-i
  - siroheme-biosynthesis
  - glycogen-catabolism
  - glycerol-degradation-v
  - zymosterol-biosynthesis
  - benzoyl-coa-degradation-ii-anaerobic
  - l-histidine-biosynthesis
  - ethanolamine-utilization
  - 5-aminoimidazole-ribonucleotide-biosynthesis-ii
  - ribose-phosphorylation
  - ppgpp-metabolism
  - petrobactin-biosynthesis
  - tetrahydromonapterin-biosynthesis
  - d-galactarate-degradation-i
  - xylose-metabolism
  - methylglyoxal-degradation-iii-escherichia-coli
  - methylglyoxal-degradation-i
  - l-carnitine-degradation-i
  - adenosine-nucleotides-degradation-ii
  - inositol-phosphate-biosynthesis
  - l-isoleucine-biosynthesis-i-from-threonine
  - mycothiol-biosynthesis
  - pyrimidine-ribonucleosides-degradation
  - phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway
  - allantoin-degradation-iv-anaerobic
  - 3-oxoadipate-degradation
  - myo-inositol-biosynthesis
  - phenylethylamine-degradation-i
  - entner-doudoroff-pathway
  - fructoselysine-catabolic-process
  - l-cysteine-biosynthesis-iii-from-l-homocysteine
  - d-arabinose-degradation-i
  - mannose-degradation
  - nad-phosphorylation-and-dephosphorylation
  - tca-cycle-detailed
  - glutaryl-coa-degradation
  - pyruvate-decarboxylation-to-acetyl-coa
  - udp-n-acetylglucosamine-biosynthesis
  - coenzyme-a-biosynthesis-i-prokaryotic
  - tetrahydromonapterin-biosynthesis-escherichia-coli
  - l-homoserine-biosynthesis
  - l-proline-biosynthesis-i-from-l-glutamate
  - l-arabinose-degradation-i
  - acetoacetate-degradation
  - methylthiopropanoate-degradation-i
  - phospholipids-degradation
  - peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  - benzoyl-coa-degradation-iii-anaerobic
  - nicotine-degradation-ii
  - pentose-phosphate-pathway-non-oxidative-branch-ii
  - s-adenosyl-l-methionine-cycle-ii
  - hexaprenyl-diphosphate-biosynthesis
  - pyridoxal-5-phosphate-salvage-i
  - conversion-of-succinate-to-propanoate-escherichia-coli
  - riboneogenesis
  - l-tyrosine-biosynthesis-i
  - aerobic-glycerol-degradation
  - pyruvate-to-cytochrome-bd-oxidase-electron-transfer
  - mycobacterium-sulfate-assimilation
  - methanogenesis-from-acetate
  - l-threonine-degradation-iii
  - thiamine-diphosphate-biosynthesis-i
  - gluconeogenesis-i
  - fructoselysine-and-psicoselysine-degradation-escherichia-coli
  - s-adenosyl-l-methionine-cycle-i
  - aspartate-biosynthesis
  - guanine-and-guanosine-salvage
  - l-proline-degradation
  - succinate-to-propanoate
  - beta-alanine-biosynthesis-iv
  - periplasmic-nad-degradation
  - curcumin-degradation-escherichia-coli
  - linearmycin-biosynthetic-gene-cluster
  - 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i
  - biotin-biosynthesis-i
  - l-lysine-biosynthesis-i
  - l-valine-biosynthesis
  - l-ornithine-biosynthesis-i
  - phosphopantothenate-biosynthesis-i
  - s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii
  - glutathione-degradation
  - 5-prime-deoxyadenosine-degradation-ii
  - methylglyoxal-catabolism
  - l-fucose-degradation-i
  - mycobacterium-trehalose-biosynthesis
  - chromobacterium-violaceum-violacein-biosynthetic-gene-cluster
  - data/identifier_authorities/ontology.json
  - data/identifier_authorities/sources.json
  - docs/CAUSAL_GRAPHS.md
  - docs/IDENTIFIERS.md
  - research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json
  - scripts/build_source_identifier_snapshot.py
  - src/pathwaymech/assets/pathway-network.css
  - src/pathwaymech/assets/pathway-network.js
  - src/pathwaymech/biocyc_aceto_activity.py
  - src/pathwaymech/cli.py
  - src/pathwaymech/graph_view.py
  - src/pathwaymech/kgx.py
  - src/pathwaymech/reaction_mechanisms.py
  - src/pathwaymech/schema.py
  - src/pathwaymech/schema/pathwaymech.yaml
  - tests/graph_interaction_harness.cjs
  - tests/test_aceto_activity_authority.py
  - tests/test_ecocyc_identifier_authority.py
  - tests/test_folate_inositol_chemistry.py
  - tests/test_kgx_export.py
  - tests/test_linkml_schema.py
  - tests/test_mechanism_quantity_changes.py
  - tests/test_ncbi_gene_identifier_authority.py
  evidence_ids:
  - gates
- check_id: lint
  name: lint
  status: passed
  required: true
  command: just lint
  exit_code: 0
  summary: Repository Ruff check passed.
  target_ids:
  - l-lysine-biosynthesis-iv
  - l-methionine-biosynthesis-i
  - adenine-and-adenosine-salvage-iii
  - d-glucarate-degradation-i
  - fructoselysine-and-psicoselysine-degradation
  - trehalose-biosynthesis-i-escherichia-coli
  - l-serine-biosynthesis-i
  - spermine-biosynthesis
  - sulfoquinovose-degradation-ii
  - staphyloferrin-a-biosynthesis
  - citrate-lyase-activation
  - fatty-acid-oxidation-pathway
  - ethylene-glycol-degradation
  - galactose-degradation
  - nad-de-novo-biosynthesis-i-from-aspartate
  - phosphatidylethanolamine-biosynthesis-i
  - l-asparagine-biosynthesis-i
  - phenylalanine-biosynthesis
  - pyrimidine-deoxyribonucleosides-degradation
  - adenine-and-adenosine-salvage-i
  - l-cysteine-biosynthesis-i
  - l-threonine-biosynthesis
  - sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster
  - sphingolipid-biosynthesis-yeast
  - myxochelin-a-and-b-biosynthesis
  - phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway
  - ethylmalonyl-coa-pathway
  - nad-salvage-pathway-v
  - glyoxylate-cycle
  - phospholipid-biosynthesis-ii-kennedy-pathway
  - homocysteine-and-cysteine-interconversion
  - protocatechuate-meta-cleavage
  - ergothioneine-biosynthesis-i
  - mycothiol-catabolism
  - adp-l-glycero-beta-d-manno-heptose-biosynthesis
  - cyanate-degradation
  - salvage-pathways-of-pyrimidine-ribonucleotides
  - mevalonate-pathway
  - fatty-acid-elongation
  - inosine-5-phosphate-biosynthesis-i
  - glyoxylate-assimilation
  - quinate-degradation-i
  - glycine-cleavage
  - catechol-degradation-ii
  - 4-aminobenzoate-biosynthesis-i
  - tetrahydrofolate-biosynthesis
  - 2-aminoethylphosphonate-catabolic-process
  - palmitoleate-biosynthesis
  - thiamine-biosynthesis
  - sedoheptulose-bisphosphate-bypass
  - catechol-degradation-to-beta-ketoadipate
  - gentisate-degradation-i
  - flavin-biosynthesis-i
  - adenosine-ribonucleotides-de-novo-biosynthesis
  - superpathway-of-menaquinol-8-biosynthesis-i
  - trans-trans-farnesyl-diphosphate-biosynthesis
  - glutathione-biosynthesis
  - phenylethylamine-degradation-ii
  - aerobactin-biosynthesis
  - 5-prime-deoxyadenosine-degradation-i
  - ubiquinol-6-biosynthesis-from-4-hydroxybenzoate
  - hydroxypropionate-hydroxybutyrate-cycle
  - l-tryptophan-biosynthesis
  - quinate-degradation-ii
  - utp-and-ctp-de-novo-biosynthesis
  - 2-methylcitrate-cycle-i
  - carbon-fixation-by-3-hydroxypropionate-cycle
  - 2-3-dihydroxybenzoate-biosynthesis
  - l-arginine-degradation-v
  - spermidine-biosynthesis-i
  - oxalate-catabolic-process
  - curcumin-degradation
  - gallate-degradation-i
  - l-tyrosine-degradation-iii
  - l-arginine-biosynthesis-i
  - pyochelin-biosynthesis
  - 5-aminoimidazole-ribonucleotide-biosynthesis-i
  - formaldehyde-oxidation-ii-glutathione-dependent
  - nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde
  - guanine-and-guanosine-salvage-escherichia-coli
  - pentose-phosphate-pathway-non-oxidative-branch-i
  - shikimate-degradation-ii
  - l-homocysteine-biosynthesis
  - l-ara4n-modified-lipid-a-biosynthesis
  - allantoin-degradation-to-glyoxylate-i
  - protocatechuate-para-cleavage
  - valine-degradation
  - benzoyl-coa-degradation-i-aerobic
  - cysteine-biosynthesis-from-serine-escherichia-coli
  - purine-deoxyribonucleosides-degradation
  - chorismate-biosynthesis-i
  - pyrimidine-deoxyribonucleotide-salvage
  - allantoin-degradation-to-glyoxylate-iii
  - thioredoxin-pathway
  - catechol-degradation-iii
  - pentose-phosphate-pathway-oxidative-branch-i
  - baesr-two-component-signal-transduction
  - oleate-biosynthesis
  - tryptophan-degradation
  - phospholipid-biosynthesis
  - protocatechuate-ortho-cleavage
  - adenine-and-adenosine-salvage-i-escherichia-coli
  - mycobacterium-cysteine-synthesis-from-o-acetylserine
  - dolichyl-phosphate-d-mannose-biosynthesis
  - nitrate-reduction-i-denitrification
  - heme-biosynthesis-i-aerobic
  - molybdenum-cofactor-biosynthesis
  - d-galactonate-degradation
  - lipoate-biosynthesis-and-incorporation-i
  - catechol-degradation-i
  - actinorhodin-biosynthetic-gene-cluster
  - leucine-degradation
  - isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli
  - threonine-biosynthesis-from-aspartate-escherichia-coli
  - l-ascorbate-degradation-i
  - dolichyl-glucosyl-phosphate-biosynthesis
  - putrescine-degradation-ii
  - desferrioxamine-b-biosynthesis
  - chitin-biosynthesis
  - staphyloferrin-b-biosynthesis
  - glutamate-degradation-i
  - adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i
  - lipid-iva-biosynthesis
  - methanogenesis-from-h2-and-co2
  - ethanol-degradation
  - amino-sugar-superpathway
  - calvin-cycle
  - ergosterol-biosynthesis-i
  - adenine-and-adenosine-salvage-ii
  - d-galacturonate-degradation-i
  - adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii
  - pyridoxal-5-phosphate-biosynthesis-i
  - 4-aminobutyrate-degradation
  - n-acetylglucosamine-degradation-i
  - benzoate-degradation-i-aerobic
  - d-xylose-degradation-i
  - acetogenesis
  - spermidine-biosynthesis-and-metabolism-escherichia-coli
  - l-arginine-biosynthesis-ii-acetyl-cycle
  - mannosylglycerate-degradation
  - glycerol-biosynthesis
  - glutathione-glutaredoxin-redox-reaction
  - nad-salvage-pathway-i-pnc-vi-cycle
  - gallate-degradation-ii
  - sulfoquinovose-degradation-i
  - l-rhamnose-degradation-i
  - threonine-degradation
  - dtdp-l-rhamnose-biosynthesis
  - allantoin-degradation-to-ureidoglycolate-i
  - carnitine-shuttle
  - thiamin-diphosphate-biosynthesis-escherichia-coli
  - phenylacetate-degradation-i-aerobic
  - l-leucine-biosynthesis
  - l-lyxose-degradation
  - l-asparagine-degradation
  - tyrosine-biosynthesis
  - shikimate-degradation-i
  - l-arginine-degradation-iv
  - pseudouridine-degradation
  - homogentisate-degradation
  - acetate-and-atp-formation-from-acetyl-coa-i
  - isoleucine-degradation
  - inosine-5-phosphate-biosynthesis-ii
  - epoxysqualene-biosynthesis
  - nitrate-reduction-viii
  - glycolysis-i-from-glucose-6-phosphate
  - uracil-degradation-iii
  - bacillibactin-biosynthesis
  - ectoine-biosynthesis
  - triglyceride-biosynthesis
  - nad-salvage-pathway-iv-from-nicotinamide-riboside
  - 7-cyano-7-deazaguanine-biosynthesis
  - polyhydroxybutanoate-biosynthesis
  - methylphosphonate-degradation-i
  - methylglyoxal-degradation-iii
  - phosphatidylinositol-phosphate-biosynthesis
  - folate-interconversions
  - methylerythritol-phosphate-pathway-i
  - methionine-salvage-pathway
  - l-arginine-degradation-ii-ast-pathway
  - superoxide-radicals-degradation
  - thiazole-biosynthesis-i-escherichia-coli
  - 2-phenylethanol-biosynthesis
  - tetrapyrrole-biosynthesis
  - phenylpropanoate-and-hydroxyphenylpropanoate-degradation
  - mycobacterium-cysteine-synthesis-from-o-phosphoserine
  - urea-degradation-i
  - sulfate-activation-for-sulfonation
  - adenosylcobinamide-gdp-salvage-i
  - pyruvate-fermentation-to-acetoin-iii
  - l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde
  - dicarboxylate-hydroxybutyrate-cycle
  - guanosine-ribonucleotides-de-novo-biosynthesis
  - ump-biosynthesis-i
  - very-long-chain-fatty-acid-biosynthesis
  - assimilatory-sulfate-reduction
  - phosphatidylcholine-biosynthesis-i
  - citrulline-biosynthesis
  - trehalose-biosynthesis-i
  - l-phenylalanine-biosynthesis-i
  - siroheme-biosynthesis
  - glycogen-catabolism
  - glycerol-degradation-v
  - zymosterol-biosynthesis
  - benzoyl-coa-degradation-ii-anaerobic
  - l-histidine-biosynthesis
  - ethanolamine-utilization
  - 5-aminoimidazole-ribonucleotide-biosynthesis-ii
  - ribose-phosphorylation
  - ppgpp-metabolism
  - petrobactin-biosynthesis
  - tetrahydromonapterin-biosynthesis
  - d-galactarate-degradation-i
  - xylose-metabolism
  - methylglyoxal-degradation-iii-escherichia-coli
  - methylglyoxal-degradation-i
  - l-carnitine-degradation-i
  - adenosine-nucleotides-degradation-ii
  - inositol-phosphate-biosynthesis
  - l-isoleucine-biosynthesis-i-from-threonine
  - mycothiol-biosynthesis
  - pyrimidine-ribonucleosides-degradation
  - phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway
  - allantoin-degradation-iv-anaerobic
  - 3-oxoadipate-degradation
  - myo-inositol-biosynthesis
  - phenylethylamine-degradation-i
  - entner-doudoroff-pathway
  - fructoselysine-catabolic-process
  - l-cysteine-biosynthesis-iii-from-l-homocysteine
  - d-arabinose-degradation-i
  - mannose-degradation
  - nad-phosphorylation-and-dephosphorylation
  - tca-cycle-detailed
  - glutaryl-coa-degradation
  - pyruvate-decarboxylation-to-acetyl-coa
  - udp-n-acetylglucosamine-biosynthesis
  - coenzyme-a-biosynthesis-i-prokaryotic
  - tetrahydromonapterin-biosynthesis-escherichia-coli
  - l-homoserine-biosynthesis
  - l-proline-biosynthesis-i-from-l-glutamate
  - l-arabinose-degradation-i
  - acetoacetate-degradation
  - methylthiopropanoate-degradation-i
  - phospholipids-degradation
  - peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  - benzoyl-coa-degradation-iii-anaerobic
  - nicotine-degradation-ii
  - pentose-phosphate-pathway-non-oxidative-branch-ii
  - s-adenosyl-l-methionine-cycle-ii
  - hexaprenyl-diphosphate-biosynthesis
  - pyridoxal-5-phosphate-salvage-i
  - conversion-of-succinate-to-propanoate-escherichia-coli
  - riboneogenesis
  - l-tyrosine-biosynthesis-i
  - aerobic-glycerol-degradation
  - pyruvate-to-cytochrome-bd-oxidase-electron-transfer
  - mycobacterium-sulfate-assimilation
  - methanogenesis-from-acetate
  - l-threonine-degradation-iii
  - thiamine-diphosphate-biosynthesis-i
  - gluconeogenesis-i
  - fructoselysine-and-psicoselysine-degradation-escherichia-coli
  - s-adenosyl-l-methionine-cycle-i
  - aspartate-biosynthesis
  - guanine-and-guanosine-salvage
  - l-proline-degradation
  - succinate-to-propanoate
  - beta-alanine-biosynthesis-iv
  - periplasmic-nad-degradation
  - curcumin-degradation-escherichia-coli
  - linearmycin-biosynthetic-gene-cluster
  - 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i
  - biotin-biosynthesis-i
  - l-lysine-biosynthesis-i
  - l-valine-biosynthesis
  - l-ornithine-biosynthesis-i
  - phosphopantothenate-biosynthesis-i
  - s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii
  - glutathione-degradation
  - 5-prime-deoxyadenosine-degradation-ii
  - methylglyoxal-catabolism
  - l-fucose-degradation-i
  - mycobacterium-trehalose-biosynthesis
  - chromobacterium-violaceum-violacein-biosynthetic-gene-cluster
  - data/identifier_authorities/ontology.json
  - data/identifier_authorities/sources.json
  - docs/CAUSAL_GRAPHS.md
  - docs/IDENTIFIERS.md
  - research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json
  - scripts/build_source_identifier_snapshot.py
  - src/pathwaymech/assets/pathway-network.css
  - src/pathwaymech/assets/pathway-network.js
  - src/pathwaymech/biocyc_aceto_activity.py
  - src/pathwaymech/cli.py
  - src/pathwaymech/graph_view.py
  - src/pathwaymech/kgx.py
  - src/pathwaymech/reaction_mechanisms.py
  - src/pathwaymech/schema.py
  - src/pathwaymech/schema/pathwaymech.yaml
  - tests/graph_interaction_harness.cjs
  - tests/test_aceto_activity_authority.py
  - tests/test_ecocyc_identifier_authority.py
  - tests/test_folate_inositol_chemistry.py
  - tests/test_kgx_export.py
  - tests/test_linkml_schema.py
  - tests/test_mechanism_quantity_changes.py
  - tests/test_ncbi_gene_identifier_authority.py
  evidence_ids:
  - gates
- check_id: diff-check
  name: diff-check
  status: passed
  required: true
  command: git diff --check
  exit_code: 0
  summary: No whitespace errors in tracked corrections.
  target_ids:
  - l-lysine-biosynthesis-iv
  - l-methionine-biosynthesis-i
  - adenine-and-adenosine-salvage-iii
  - d-glucarate-degradation-i
  - fructoselysine-and-psicoselysine-degradation
  - trehalose-biosynthesis-i-escherichia-coli
  - l-serine-biosynthesis-i
  - spermine-biosynthesis
  - sulfoquinovose-degradation-ii
  - staphyloferrin-a-biosynthesis
  - citrate-lyase-activation
  - fatty-acid-oxidation-pathway
  - ethylene-glycol-degradation
  - galactose-degradation
  - nad-de-novo-biosynthesis-i-from-aspartate
  - phosphatidylethanolamine-biosynthesis-i
  - l-asparagine-biosynthesis-i
  - phenylalanine-biosynthesis
  - pyrimidine-deoxyribonucleosides-degradation
  - adenine-and-adenosine-salvage-i
  - l-cysteine-biosynthesis-i
  - l-threonine-biosynthesis
  - sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster
  - sphingolipid-biosynthesis-yeast
  - myxochelin-a-and-b-biosynthesis
  - phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway
  - ethylmalonyl-coa-pathway
  - nad-salvage-pathway-v
  - glyoxylate-cycle
  - phospholipid-biosynthesis-ii-kennedy-pathway
  - homocysteine-and-cysteine-interconversion
  - protocatechuate-meta-cleavage
  - ergothioneine-biosynthesis-i
  - mycothiol-catabolism
  - adp-l-glycero-beta-d-manno-heptose-biosynthesis
  - cyanate-degradation
  - salvage-pathways-of-pyrimidine-ribonucleotides
  - mevalonate-pathway
  - fatty-acid-elongation
  - inosine-5-phosphate-biosynthesis-i
  - glyoxylate-assimilation
  - quinate-degradation-i
  - glycine-cleavage
  - catechol-degradation-ii
  - 4-aminobenzoate-biosynthesis-i
  - tetrahydrofolate-biosynthesis
  - 2-aminoethylphosphonate-catabolic-process
  - palmitoleate-biosynthesis
  - thiamine-biosynthesis
  - sedoheptulose-bisphosphate-bypass
  - catechol-degradation-to-beta-ketoadipate
  - gentisate-degradation-i
  - flavin-biosynthesis-i
  - adenosine-ribonucleotides-de-novo-biosynthesis
  - superpathway-of-menaquinol-8-biosynthesis-i
  - trans-trans-farnesyl-diphosphate-biosynthesis
  - glutathione-biosynthesis
  - phenylethylamine-degradation-ii
  - aerobactin-biosynthesis
  - 5-prime-deoxyadenosine-degradation-i
  - ubiquinol-6-biosynthesis-from-4-hydroxybenzoate
  - hydroxypropionate-hydroxybutyrate-cycle
  - l-tryptophan-biosynthesis
  - quinate-degradation-ii
  - utp-and-ctp-de-novo-biosynthesis
  - 2-methylcitrate-cycle-i
  - carbon-fixation-by-3-hydroxypropionate-cycle
  - 2-3-dihydroxybenzoate-biosynthesis
  - l-arginine-degradation-v
  - spermidine-biosynthesis-i
  - oxalate-catabolic-process
  - curcumin-degradation
  - gallate-degradation-i
  - l-tyrosine-degradation-iii
  - l-arginine-biosynthesis-i
  - pyochelin-biosynthesis
  - 5-aminoimidazole-ribonucleotide-biosynthesis-i
  - formaldehyde-oxidation-ii-glutathione-dependent
  - nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde
  - guanine-and-guanosine-salvage-escherichia-coli
  - pentose-phosphate-pathway-non-oxidative-branch-i
  - shikimate-degradation-ii
  - l-homocysteine-biosynthesis
  - l-ara4n-modified-lipid-a-biosynthesis
  - allantoin-degradation-to-glyoxylate-i
  - protocatechuate-para-cleavage
  - valine-degradation
  - benzoyl-coa-degradation-i-aerobic
  - cysteine-biosynthesis-from-serine-escherichia-coli
  - purine-deoxyribonucleosides-degradation
  - chorismate-biosynthesis-i
  - pyrimidine-deoxyribonucleotide-salvage
  - allantoin-degradation-to-glyoxylate-iii
  - thioredoxin-pathway
  - catechol-degradation-iii
  - pentose-phosphate-pathway-oxidative-branch-i
  - baesr-two-component-signal-transduction
  - oleate-biosynthesis
  - tryptophan-degradation
  - phospholipid-biosynthesis
  - protocatechuate-ortho-cleavage
  - adenine-and-adenosine-salvage-i-escherichia-coli
  - mycobacterium-cysteine-synthesis-from-o-acetylserine
  - dolichyl-phosphate-d-mannose-biosynthesis
  - nitrate-reduction-i-denitrification
  - heme-biosynthesis-i-aerobic
  - molybdenum-cofactor-biosynthesis
  - d-galactonate-degradation
  - lipoate-biosynthesis-and-incorporation-i
  - catechol-degradation-i
  - actinorhodin-biosynthetic-gene-cluster
  - leucine-degradation
  - isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli
  - threonine-biosynthesis-from-aspartate-escherichia-coli
  - l-ascorbate-degradation-i
  - dolichyl-glucosyl-phosphate-biosynthesis
  - putrescine-degradation-ii
  - desferrioxamine-b-biosynthesis
  - chitin-biosynthesis
  - staphyloferrin-b-biosynthesis
  - glutamate-degradation-i
  - adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i
  - lipid-iva-biosynthesis
  - methanogenesis-from-h2-and-co2
  - ethanol-degradation
  - amino-sugar-superpathway
  - calvin-cycle
  - ergosterol-biosynthesis-i
  - adenine-and-adenosine-salvage-ii
  - d-galacturonate-degradation-i
  - adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii
  - pyridoxal-5-phosphate-biosynthesis-i
  - 4-aminobutyrate-degradation
  - n-acetylglucosamine-degradation-i
  - benzoate-degradation-i-aerobic
  - d-xylose-degradation-i
  - acetogenesis
  - spermidine-biosynthesis-and-metabolism-escherichia-coli
  - l-arginine-biosynthesis-ii-acetyl-cycle
  - mannosylglycerate-degradation
  - glycerol-biosynthesis
  - glutathione-glutaredoxin-redox-reaction
  - nad-salvage-pathway-i-pnc-vi-cycle
  - gallate-degradation-ii
  - sulfoquinovose-degradation-i
  - l-rhamnose-degradation-i
  - threonine-degradation
  - dtdp-l-rhamnose-biosynthesis
  - allantoin-degradation-to-ureidoglycolate-i
  - carnitine-shuttle
  - thiamin-diphosphate-biosynthesis-escherichia-coli
  - phenylacetate-degradation-i-aerobic
  - l-leucine-biosynthesis
  - l-lyxose-degradation
  - l-asparagine-degradation
  - tyrosine-biosynthesis
  - shikimate-degradation-i
  - l-arginine-degradation-iv
  - pseudouridine-degradation
  - homogentisate-degradation
  - acetate-and-atp-formation-from-acetyl-coa-i
  - isoleucine-degradation
  - inosine-5-phosphate-biosynthesis-ii
  - epoxysqualene-biosynthesis
  - nitrate-reduction-viii
  - glycolysis-i-from-glucose-6-phosphate
  - uracil-degradation-iii
  - bacillibactin-biosynthesis
  - ectoine-biosynthesis
  - triglyceride-biosynthesis
  - nad-salvage-pathway-iv-from-nicotinamide-riboside
  - 7-cyano-7-deazaguanine-biosynthesis
  - polyhydroxybutanoate-biosynthesis
  - methylphosphonate-degradation-i
  - methylglyoxal-degradation-iii
  - phosphatidylinositol-phosphate-biosynthesis
  - folate-interconversions
  - methylerythritol-phosphate-pathway-i
  - methionine-salvage-pathway
  - l-arginine-degradation-ii-ast-pathway
  - superoxide-radicals-degradation
  - thiazole-biosynthesis-i-escherichia-coli
  - 2-phenylethanol-biosynthesis
  - tetrapyrrole-biosynthesis
  - phenylpropanoate-and-hydroxyphenylpropanoate-degradation
  - mycobacterium-cysteine-synthesis-from-o-phosphoserine
  - urea-degradation-i
  - sulfate-activation-for-sulfonation
  - adenosylcobinamide-gdp-salvage-i
  - pyruvate-fermentation-to-acetoin-iii
  - l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde
  - dicarboxylate-hydroxybutyrate-cycle
  - guanosine-ribonucleotides-de-novo-biosynthesis
  - ump-biosynthesis-i
  - very-long-chain-fatty-acid-biosynthesis
  - assimilatory-sulfate-reduction
  - phosphatidylcholine-biosynthesis-i
  - citrulline-biosynthesis
  - trehalose-biosynthesis-i
  - l-phenylalanine-biosynthesis-i
  - siroheme-biosynthesis
  - glycogen-catabolism
  - glycerol-degradation-v
  - zymosterol-biosynthesis
  - benzoyl-coa-degradation-ii-anaerobic
  - l-histidine-biosynthesis
  - ethanolamine-utilization
  - 5-aminoimidazole-ribonucleotide-biosynthesis-ii
  - ribose-phosphorylation
  - ppgpp-metabolism
  - petrobactin-biosynthesis
  - tetrahydromonapterin-biosynthesis
  - d-galactarate-degradation-i
  - xylose-metabolism
  - methylglyoxal-degradation-iii-escherichia-coli
  - methylglyoxal-degradation-i
  - l-carnitine-degradation-i
  - adenosine-nucleotides-degradation-ii
  - inositol-phosphate-biosynthesis
  - l-isoleucine-biosynthesis-i-from-threonine
  - mycothiol-biosynthesis
  - pyrimidine-ribonucleosides-degradation
  - phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway
  - allantoin-degradation-iv-anaerobic
  - 3-oxoadipate-degradation
  - myo-inositol-biosynthesis
  - phenylethylamine-degradation-i
  - entner-doudoroff-pathway
  - fructoselysine-catabolic-process
  - l-cysteine-biosynthesis-iii-from-l-homocysteine
  - d-arabinose-degradation-i
  - mannose-degradation
  - nad-phosphorylation-and-dephosphorylation
  - tca-cycle-detailed
  - glutaryl-coa-degradation
  - pyruvate-decarboxylation-to-acetyl-coa
  - udp-n-acetylglucosamine-biosynthesis
  - coenzyme-a-biosynthesis-i-prokaryotic
  - tetrahydromonapterin-biosynthesis-escherichia-coli
  - l-homoserine-biosynthesis
  - l-proline-biosynthesis-i-from-l-glutamate
  - l-arabinose-degradation-i
  - acetoacetate-degradation
  - methylthiopropanoate-degradation-i
  - phospholipids-degradation
  - peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  - benzoyl-coa-degradation-iii-anaerobic
  - nicotine-degradation-ii
  - pentose-phosphate-pathway-non-oxidative-branch-ii
  - s-adenosyl-l-methionine-cycle-ii
  - hexaprenyl-diphosphate-biosynthesis
  - pyridoxal-5-phosphate-salvage-i
  - conversion-of-succinate-to-propanoate-escherichia-coli
  - riboneogenesis
  - l-tyrosine-biosynthesis-i
  - aerobic-glycerol-degradation
  - pyruvate-to-cytochrome-bd-oxidase-electron-transfer
  - mycobacterium-sulfate-assimilation
  - methanogenesis-from-acetate
  - l-threonine-degradation-iii
  - thiamine-diphosphate-biosynthesis-i
  - gluconeogenesis-i
  - fructoselysine-and-psicoselysine-degradation-escherichia-coli
  - s-adenosyl-l-methionine-cycle-i
  - aspartate-biosynthesis
  - guanine-and-guanosine-salvage
  - l-proline-degradation
  - succinate-to-propanoate
  - beta-alanine-biosynthesis-iv
  - periplasmic-nad-degradation
  - curcumin-degradation-escherichia-coli
  - linearmycin-biosynthetic-gene-cluster
  - 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i
  - biotin-biosynthesis-i
  - l-lysine-biosynthesis-i
  - l-valine-biosynthesis
  - l-ornithine-biosynthesis-i
  - phosphopantothenate-biosynthesis-i
  - s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii
  - glutathione-degradation
  - 5-prime-deoxyadenosine-degradation-ii
  - methylglyoxal-catabolism
  - l-fucose-degradation-i
  - mycobacterium-trehalose-biosynthesis
  - chromobacterium-violaceum-violacein-biosynthetic-gene-cluster
  - data/identifier_authorities/ontology.json
  - data/identifier_authorities/sources.json
  - docs/CAUSAL_GRAPHS.md
  - docs/IDENTIFIERS.md
  - research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json
  - scripts/build_source_identifier_snapshot.py
  - src/pathwaymech/assets/pathway-network.css
  - src/pathwaymech/assets/pathway-network.js
  - src/pathwaymech/biocyc_aceto_activity.py
  - src/pathwaymech/cli.py
  - src/pathwaymech/graph_view.py
  - src/pathwaymech/kgx.py
  - src/pathwaymech/reaction_mechanisms.py
  - src/pathwaymech/schema.py
  - src/pathwaymech/schema/pathwaymech.yaml
  - tests/graph_interaction_harness.cjs
  - tests/test_aceto_activity_authority.py
  - tests/test_ecocyc_identifier_authority.py
  - tests/test_folate_inositol_chemistry.py
  - tests/test_kgx_export.py
  - tests/test_linkml_schema.py
  - tests/test_mechanism_quantity_changes.py
  - tests/test_ncbi_gene_identifier_authority.py
  evidence_ids:
  - gates
- check_id: final-focus
  name: final-focus
  status: passed
  required: true
  command: uv run --frozen --extra dev pytest -q tests/test_curation_publication.py
    tests/test_gocam_chemical_identities.py tests/test_kgx_export.py tests/test_linkml_schema.py
    tests/test_graph_view.py
  exit_code: 0
  summary: 275 passed after processing parts 09 and 10.
  target_ids:
  - 7-cyano-7-deazaguanine-biosynthesis
  - acetogenesis
  - actinorhodin-biosynthetic-gene-cluster
  - adenine-and-adenosine-salvage-ii
  - adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii
  - adenosine-ribonucleotides-de-novo-biosynthesis
  - adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i
  - aerobic-glycerol-degradation
  - amino-sugar-superpathway
  - assimilatory-sulfate-reduction
  - calvin-cycle
  - catechol-degradation-to-beta-ketoadipate
  - chitin-biosynthesis
  - citrulline-biosynthesis
  - d-galacturonate-degradation-i
  - d-xylose-degradation-i
  - desferrioxamine-b-biosynthesis
  - dolichyl-glucosyl-phosphate-biosynthesis
  - ethanolamine-utilization
  - ethylmalonyl-coa-pathway
  - fructoselysine-and-psicoselysine-degradation-escherichia-coli
  - gentisate-degradation-i
  - gluconeogenesis-i
  - glutamate-degradation-i
  - glutathione-biosynthesis
  - glycerol-biosynthesis
  - guanosine-ribonucleotides-de-novo-biosynthesis
  - inositol-phosphate-biosynthesis
  - isoleucine-degradation
  - isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli
  - l-arginine-biosynthesis-i
  - l-arginine-biosynthesis-ii-acetyl-cycle
  - l-ascorbate-degradation-i
  - l-histidine-biosynthesis
  - l-homocysteine-biosynthesis
  - l-lysine-biosynthesis-i
  - l-lyxose-degradation
  - l-ornithine-biosynthesis-i
  - l-tryptophan-biosynthesis
  - l-tyrosine-biosynthesis-i
  - lipid-iva-biosynthesis
  - lipoate-biosynthesis-and-incorporation-i
  - methylerythritol-phosphate-pathway-i
  - methylglyoxal-catabolism
  - methylglyoxal-degradation-iii
  - methylglyoxal-degradation-iii-escherichia-coli
  - mycobacterium-cysteine-synthesis-from-o-phosphoserine
  - mycobacterium-trehalose-biosynthesis
  - mycothiol-biosynthesis
  - nad-salvage-pathway-v
  - nitrate-reduction-i-denitrification
  - oleate-biosynthesis
  - peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  - periplasmic-nad-degradation
  - phenylethylamine-degradation-ii
  - phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway
  - phosphatidylinositol-phosphate-biosynthesis
  - phospholipid-biosynthesis
  - putrescine-degradation-ii
  - pyochelin-biosynthesis
  - pyridoxal-5-phosphate-biosynthesis-i
  - s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii
  - sedoheptulose-bisphosphate-bypass
  - shikimate-degradation-i
  - shikimate-degradation-ii
  - staphyloferrin-b-biosynthesis
  - superoxide-radicals-degradation
  - superpathway-of-menaquinol-8-biosynthesis-i
  - thiamin-diphosphate-biosynthesis-escherichia-coli
  - thiamine-biosynthesis
  - thiamine-diphosphate-biosynthesis-i
  - thiazole-biosynthesis-i-escherichia-coli
  - threonine-biosynthesis-from-aspartate-escherichia-coli
  - trans-trans-farnesyl-diphosphate-biosynthesis
  - tyrosine-biosynthesis
  - valine-degradation
  evidence_ids:
  - gates
- check_id: final-pages
  name: final-pages
  status: passed
  required: true
  command: uv run --frozen --extra dev pytest -q -rs tests/test_render_pages.py tests/test_new_history_record.py
  exit_code: 0
  summary: 69 page and history tests passed on the final records.
  target_ids:
  - 7-cyano-7-deazaguanine-biosynthesis
  - acetogenesis
  - actinorhodin-biosynthetic-gene-cluster
  - adenine-and-adenosine-salvage-ii
  - adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii
  - adenosine-ribonucleotides-de-novo-biosynthesis
  - adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i
  - aerobic-glycerol-degradation
  - amino-sugar-superpathway
  - assimilatory-sulfate-reduction
  - calvin-cycle
  - catechol-degradation-to-beta-ketoadipate
  - chitin-biosynthesis
  - citrulline-biosynthesis
  - d-galacturonate-degradation-i
  - d-xylose-degradation-i
  - desferrioxamine-b-biosynthesis
  - dolichyl-glucosyl-phosphate-biosynthesis
  - ethanolamine-utilization
  - ethylmalonyl-coa-pathway
  - fructoselysine-and-psicoselysine-degradation-escherichia-coli
  - gentisate-degradation-i
  - gluconeogenesis-i
  - glutamate-degradation-i
  - glutathione-biosynthesis
  - glycerol-biosynthesis
  - guanosine-ribonucleotides-de-novo-biosynthesis
  - inositol-phosphate-biosynthesis
  - isoleucine-degradation
  - isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli
  - l-arginine-biosynthesis-i
  - l-arginine-biosynthesis-ii-acetyl-cycle
  - l-ascorbate-degradation-i
  - l-histidine-biosynthesis
  - l-homocysteine-biosynthesis
  - l-lysine-biosynthesis-i
  - l-lyxose-degradation
  - l-ornithine-biosynthesis-i
  - l-tryptophan-biosynthesis
  - l-tyrosine-biosynthesis-i
  - lipid-iva-biosynthesis
  - lipoate-biosynthesis-and-incorporation-i
  - methylerythritol-phosphate-pathway-i
  - methylglyoxal-catabolism
  - methylglyoxal-degradation-iii
  - methylglyoxal-degradation-iii-escherichia-coli
  - mycobacterium-cysteine-synthesis-from-o-phosphoserine
  - mycobacterium-trehalose-biosynthesis
  - mycothiol-biosynthesis
  - nad-salvage-pathway-v
  - nitrate-reduction-i-denitrification
  - oleate-biosynthesis
  - peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  - periplasmic-nad-degradation
  - phenylethylamine-degradation-ii
  - phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway
  - phosphatidylinositol-phosphate-biosynthesis
  - phospholipid-biosynthesis
  - putrescine-degradation-ii
  - pyochelin-biosynthesis
  - pyridoxal-5-phosphate-biosynthesis-i
  - s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii
  - sedoheptulose-bisphosphate-bypass
  - shikimate-degradation-i
  - shikimate-degradation-ii
  - staphyloferrin-b-biosynthesis
  - superoxide-radicals-degradation
  - superpathway-of-menaquinol-8-biosynthesis-i
  - thiamin-diphosphate-biosynthesis-escherichia-coli
  - thiamine-biosynthesis
  - thiamine-diphosphate-biosynthesis-i
  - thiazole-biosynthesis-i-escherichia-coli
  - threonine-biosynthesis-from-aspartate-escherichia-coli
  - trans-trans-farnesyl-diphosphate-biosynthesis
  - tyrosine-biosynthesis
  - valine-degradation
  evidence_ids:
  - gates
evidence:
- evidence_id: comparison
  kind: record_content
  reference: CultureBotAI/PathwayMech at 3026a2e737e4d8278896712f138ff1c1d9706c61
  summary: The field index compares each maintained YAML with its pinned blob. Every
    surviving quotation and reference pair occurred together in that same original
    record.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: data/pathways and scripts/adhoc/reconcile_1024.py compare
- evidence_id: gates
  kind: validation
  reference: PR 1024 worker gate logs
  summary: The full suite ran in 125 parts. A one-test queue canary wrote a nonempty
    log and return-code file. Final supplemental tests covered the last packet edits,
    export, history, LinkML and rendering. The three skips were empty command-file
    parameters.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
- evidence_id: packet-00
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-00.txt
  summary: Reviewed 19 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: f3677aefe51b17f8ace6288fbe1a90f20c3e45c42f2232b5b75c07444935d349
- evidence_id: packet-01
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-01.txt
  summary: Reviewed 14 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: c971c1f2a5164ddbb1d1c5b7e2b2448f3f056502a592ea9277c71fafa45b0641
- evidence_id: packet-02
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-02.txt
  summary: Reviewed 14 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: b79e9c73727f43b0fc601e863d883c95f12973a159ca222a876da1fb077f4379
- evidence_id: packet-03
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-03.txt
  summary: Reviewed 14 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: 263fca94252cede52ef05db350a5619040bdcf197a656cb3bc7d988d70926f64
- evidence_id: packet-04
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-04.txt
  summary: Reviewed 18 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: 4291c949acee822ac83b82dd1d8f4c68cd36f7dee2777f03f2719eb41ef01eb1
- evidence_id: packet-05
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-05.txt
  summary: Reviewed 15 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: 66cb31f20534176903514e87005172ac54342a4064bdb461f821947823ccaff5
- evidence_id: packet-06
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-06.txt
  summary: Reviewed 17 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: b953b095f92c0306c2250497a3c45f5acd764419f72e4f12d5a0c51801bae09b
- evidence_id: packet-07
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-07.txt
  summary: Reviewed 15 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: 75d3937c32e05aa382eb8d4fb81df82c3d725dc6d499e492377161da368fb462
- evidence_id: packet-08
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-08.txt
  summary: Reviewed 16 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: 3b03de7a62865c1eebab2e8eb2a97340aafb01346c00be8f7592bf4da34e44a7
- evidence_id: packet-09
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-09.txt
  summary: Reviewed 18 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: 9f72fe958e1565461f3a3c0f7fb627054ce8306c988c9e7621588ed33202dd01
- evidence_id: packet-10
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-10.txt
  summary: Reviewed 18 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: b2137eca65bccf98a0e97e5baf13e4c69a3e5d5fdf2635da6b7bdc17a3d1cb68
- evidence_id: packet-11
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-11.txt
  summary: Reviewed 18 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: 9a8e28ca8e5323ab0aee290f5298b75560ea719d8baccf74225117b0f708c7ef
- evidence_id: packet-12
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-12.txt
  summary: Reviewed 16 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: 208001526ad078c88fcebb79c93d4ec3a716cbe7519b993405623ba240ecce57
- evidence_id: packet-13
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-13.txt
  summary: Reviewed 22 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: dc132f0763aed121205fef92887b76ba5dd3cd01b36def30dea2d46ac2f75074
- evidence_id: packet-14
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-14.txt
  summary: Reviewed 18 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: fec634c8a03104529e6411781c6db115276a201fdf8b07dbf67a4256590ae70a
- evidence_id: packet-15
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-15.txt
  summary: Reviewed 15 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: e2f0d01b575cdeab8437bfb4d051a50ac2357acbd0e1aa4eed04d0bf83b51c51
- evidence_id: packet-16
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-16.txt
  summary: Reviewed 19 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: 8561992e60918df5acd9d0b135635b7480af963f2d57ae12e79ce3f4a111abe7
- evidence_id: packet-17
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-17.txt
  summary: Reviewed 21 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: 079e1922260cde66c4b5ef34a02e42ab1b08fff5175e028698dab49afd90c8e2
- evidence_id: packet-18
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-18.txt
  summary: Reviewed 16 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: c0a0cf68d268ee0f10714327efac4eca293f9bdfdef0382cbfa6bf011518e707
- evidence_id: packet-19
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-19.txt
  summary: Reviewed 21 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: 4be36079887296ec85152dd3fd0ded154d3ec1e08060bad05cf540bac01ffa99
- evidence_id: packet-20
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-20.txt
  summary: Reviewed 20 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: 45afe1e276a2ae149f1a1738c23349768dc054d13745211be8378b5467ec47f9
- evidence_id: packet-21
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-part-21.txt
  summary: Reviewed 15 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: 73f265add1798140b0bd46a989efb3f922b212be9e3682aa86bffb05e9452fee
- evidence_id: packet-code
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-code.txt
  summary: Reviewed 11 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: 749371f0dd148c3d6e530dddbdd917ff3a41b6a4b2714cd0575b74e614c90562
- evidence_id: packet-merge
  kind: prior_review
  reference: pr1024-agy-review-20261230/findings-merge.txt
  summary: Reviewed 10 reported items as leads against 3026a2e737.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Numbered FINDING blocks and COVERAGE lines
  snapshot_sha256: 81b0ae9c907aa0e3503e05d97d34f2ce3b7cd9ea3e7dae8b133fd2a269a58073
- evidence_id: coverage
  kind: prior_review
  reference: pr1024-agy-review-20261230/expected.tsv
  summary: All 285 names and final evidence numbers agree across the 22 packet reports.
    All 22 footer counts match the parsed findings.
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Record, last evidence number and part checked by scripts/adhoc/audit_1024.py
- evidence_id: issue-1025
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1025
  summary: 'Remove personal home-directory prefixes from portable research and review
    provenance (PR #1024)'
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: 968c7d418f8f64bd4fc414c60a077452aa35f4b71dad6ff3c0294df0a9f7344c
- evidence_id: issue-1036
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1036
  summary: 'Review embedded BioCyc originals and personal data before release (PR
    #1024)'
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: 85fb6113fbea92be73ae52fe2e812fde34347976316e3f636fcba95c9110b8ff
- evidence_id: issue-1037
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1037
  summary: 'Restore replay inputs for 29 authority source keys missing from the manifest
    (PR #1024)'
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: aa4f30e6c31b72c448fa4cf1e7712b1a1ed82279f61e504ff1abaa5001ff5e70
- evidence_id: issue-1039
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1039
  summary: 'Align ontology replay with the causal authority additions (PR #1024)'
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: 15a47c16da6e1d722716200897183fb8f87b52209614f7ab1d635bce03a83c22
- evidence_id: issue-1041
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1041
  summary: 'Reconcile acetogenesis UniProt synonyms with the authority producer (PR
    #1024)'
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: e7cea3cd8163e7859c73ed029245e0355e5d156f773cd83f165a1788811b79f4
- evidence_id: issue-1042
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1042
  summary: 'Keep the RpoS expression inference distinct from the fbaA promoter test
    (PR #1024)'
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: 6e1a3fc2e3fffd3137a5d95c2363ec9a5c066ccd478391f26e5f26cd46e91cd9
- evidence_id: issue-1055
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1055
  summary: 'Remove duplicate QsuD evidence and unsupported kinetic precision (PR #1024)'
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: 5c0616ed3829a86f99e886448c7a9d48078481bdd4f32f0fa03d777107145734
- evidence_id: issue-1056
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1056
  summary: 'Supply evidence for the nuclear Qns1-GFP observation (PR #1024)'
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: f4d4f06023b115f8267ca13f4578bb19a20c5336f4b63fdcc221bc6a4742c9d3
- evidence_id: issue-1067
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1067
  summary: 'Separate preparation-specific Tat1 blot evidence from the mitochondrial
    assignment (PR #1024)'
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: b914f346b6a8ea6e30de06c374591fd5fbe55abb7653392055ec9db5cbd7698c
- evidence_id: issue-1075
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1075
  summary: Check GlcNAc pathway evidence against the actual substrate in the primary
    text
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: 516806718a79e14c1bedd12f18db31118219e8d3faf7a82ab46a2d4e55d2b94d
- evidence_id: issue-1082
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1082
  summary: Correct gene and product wording on the ascorbate annotation edges
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: bfb9e88f932a8c8d2749decfb83f1b352da9519f95598d632837f6bc3486d197
- evidence_id: issue-1083
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1083
  summary: Recover the protein XML provenance for curated-homoserine-077
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: b5a2b7cc8c7669850bdf143194242c8a0632b4c5efa150bd6e7df80af9603f38
- evidence_id: issue-1084
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1084
  summary: Clarify which version of the SbnB thesis evidence was inspected
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: 9c9e29b91b39faba904f4ee7bbd14e3b15eb20d397c8b3ca59f5feef18cb49a8
- evidence_id: issue-1085
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1085
  summary: Keep the secondary BRENDA annotation distinct from the underlying paper
    identifier
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: a823b5693bfdf24c4990a056dee957691a53e4887e4f1b902a40acc8bad9c6c8
- evidence_id: issue-1086
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1086
  summary: Verify clipped primary excerpts against their claim and source location
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: 0a0b51f8356c78065dcc647242b741febbb8141b4996a394b755fe076e1feb83
- evidence_id: issue-1087
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1087
  summary: Check curator qualifications attributed verbatim to primary sources
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: 0f7d3095842ca5b8b21034ae23326a3ca7ada214dbebbbcc795bb8c0feae4a08
- evidence_id: issue-1088
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1088
  summary: Recover specific support behind generic UniProt assertions
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: fc3e8b6fb3ecf8924a3806f4b2dc7caa5c733fe20a8e85e3dacd5388b1618cb4
- evidence_id: issue-1089
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1089
  summary: Reconcile replay locations with the records identified by their references
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: a13ab5e183b67ba8c6bbaf855fcee0c11d0e3793042eafb209ecd51b8fdf5f61
- evidence_id: issue-1090
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1090
  summary: Check whether each cited assay supports the stated participant and reaction
    direction
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: f00ddd3c657206df0994758bcc57dc717687c9151299f0bb05d418575241edc7
- evidence_id: issue-1091
  kind: prior_review
  reference: https://github.com/CultureBotAI/PathwayMech/issues/1091
  summary: Check which construct and preparation each endpoint qualifier actually
    describes
  support: supports
  accessed_at: '2026-12-30T06:08:28Z'
  locator: Issue body and affected record or source identifiers
  snapshot_sha256: 3f01c1f53983e0b4b6dcbf943a1c25fe2f7e96ef1f9da30adb6617c61496b99f
assessments:
- assessment_id: packet-coverage
  topic: Reconciled packet boundaries
  area: scope
  summary: 285 records checked against the original head. The review includes unchanged
    records for coverage only. The seven concurrent M5 records were excluded from
    edits.
  target_ids:
  - l-lysine-biosynthesis-iv
  - l-methionine-biosynthesis-i
  - adenine-and-adenosine-salvage-iii
  - d-glucarate-degradation-i
  - fructoselysine-and-psicoselysine-degradation
  - trehalose-biosynthesis-i-escherichia-coli
  - l-serine-biosynthesis-i
  - spermine-biosynthesis
  - sulfoquinovose-degradation-ii
  - staphyloferrin-a-biosynthesis
  - citrate-lyase-activation
  - fatty-acid-oxidation-pathway
  - ethylene-glycol-degradation
  - galactose-degradation
  - nad-de-novo-biosynthesis-i-from-aspartate
  - phosphatidylethanolamine-biosynthesis-i
  - l-asparagine-biosynthesis-i
  - phenylalanine-biosynthesis
  - pyrimidine-deoxyribonucleosides-degradation
  - adenine-and-adenosine-salvage-i
  - l-cysteine-biosynthesis-i
  - l-threonine-biosynthesis
  - sporosarcina-pasteurii-ectoine-biosynthetic-gene-cluster
  - sphingolipid-biosynthesis-yeast
  - myxochelin-a-and-b-biosynthesis
  - phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway
  - ethylmalonyl-coa-pathway
  - nad-salvage-pathway-v
  - glyoxylate-cycle
  - phospholipid-biosynthesis-ii-kennedy-pathway
  - homocysteine-and-cysteine-interconversion
  - protocatechuate-meta-cleavage
  - ergothioneine-biosynthesis-i
  - mycothiol-catabolism
  - adp-l-glycero-beta-d-manno-heptose-biosynthesis
  - cyanate-degradation
  - salvage-pathways-of-pyrimidine-ribonucleotides
  - mevalonate-pathway
  - fatty-acid-elongation
  - inosine-5-phosphate-biosynthesis-i
  - glyoxylate-assimilation
  - quinate-degradation-i
  - glycine-cleavage
  - catechol-degradation-ii
  - 4-aminobenzoate-biosynthesis-i
  - tetrahydrofolate-biosynthesis
  - 2-aminoethylphosphonate-catabolic-process
  - palmitoleate-biosynthesis
  - thiamine-biosynthesis
  - sedoheptulose-bisphosphate-bypass
  - catechol-degradation-to-beta-ketoadipate
  - gentisate-degradation-i
  - flavin-biosynthesis-i
  - adenosine-ribonucleotides-de-novo-biosynthesis
  - superpathway-of-menaquinol-8-biosynthesis-i
  - trans-trans-farnesyl-diphosphate-biosynthesis
  - glutathione-biosynthesis
  - phenylethylamine-degradation-ii
  - aerobactin-biosynthesis
  - 5-prime-deoxyadenosine-degradation-i
  - ubiquinol-6-biosynthesis-from-4-hydroxybenzoate
  - hydroxypropionate-hydroxybutyrate-cycle
  - l-tryptophan-biosynthesis
  - quinate-degradation-ii
  - utp-and-ctp-de-novo-biosynthesis
  - 2-methylcitrate-cycle-i
  - carbon-fixation-by-3-hydroxypropionate-cycle
  - 2-3-dihydroxybenzoate-biosynthesis
  - l-arginine-degradation-v
  - spermidine-biosynthesis-i
  - oxalate-catabolic-process
  - curcumin-degradation
  - gallate-degradation-i
  - l-tyrosine-degradation-iii
  - l-arginine-biosynthesis-i
  - pyochelin-biosynthesis
  - 5-aminoimidazole-ribonucleotide-biosynthesis-i
  - formaldehyde-oxidation-ii-glutathione-dependent
  - nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde
  - guanine-and-guanosine-salvage-escherichia-coli
  - pentose-phosphate-pathway-non-oxidative-branch-i
  - shikimate-degradation-ii
  - l-homocysteine-biosynthesis
  - l-ara4n-modified-lipid-a-biosynthesis
  - allantoin-degradation-to-glyoxylate-i
  - protocatechuate-para-cleavage
  - valine-degradation
  - benzoyl-coa-degradation-i-aerobic
  - cysteine-biosynthesis-from-serine-escherichia-coli
  - purine-deoxyribonucleosides-degradation
  - chorismate-biosynthesis-i
  - pyrimidine-deoxyribonucleotide-salvage
  - allantoin-degradation-to-glyoxylate-iii
  - thioredoxin-pathway
  - catechol-degradation-iii
  - pentose-phosphate-pathway-oxidative-branch-i
  - baesr-two-component-signal-transduction
  - oleate-biosynthesis
  - tryptophan-degradation
  - phospholipid-biosynthesis
  - protocatechuate-ortho-cleavage
  - adenine-and-adenosine-salvage-i-escherichia-coli
  - mycobacterium-cysteine-synthesis-from-o-acetylserine
  - dolichyl-phosphate-d-mannose-biosynthesis
  - nitrate-reduction-i-denitrification
  - heme-biosynthesis-i-aerobic
  - molybdenum-cofactor-biosynthesis
  - d-galactonate-degradation
  - lipoate-biosynthesis-and-incorporation-i
  - catechol-degradation-i
  - actinorhodin-biosynthetic-gene-cluster
  - leucine-degradation
  - isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli
  - threonine-biosynthesis-from-aspartate-escherichia-coli
  - l-ascorbate-degradation-i
  - dolichyl-glucosyl-phosphate-biosynthesis
  - putrescine-degradation-ii
  - desferrioxamine-b-biosynthesis
  - chitin-biosynthesis
  - staphyloferrin-b-biosynthesis
  - glutamate-degradation-i
  - adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i
  - lipid-iva-biosynthesis
  - methanogenesis-from-h2-and-co2
  - ethanol-degradation
  - amino-sugar-superpathway
  - calvin-cycle
  - ergosterol-biosynthesis-i
  - adenine-and-adenosine-salvage-ii
  - d-galacturonate-degradation-i
  - adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii
  - pyridoxal-5-phosphate-biosynthesis-i
  - 4-aminobutyrate-degradation
  - n-acetylglucosamine-degradation-i
  - benzoate-degradation-i-aerobic
  - d-xylose-degradation-i
  - acetogenesis
  - spermidine-biosynthesis-and-metabolism-escherichia-coli
  - l-arginine-biosynthesis-ii-acetyl-cycle
  - mannosylglycerate-degradation
  - glycerol-biosynthesis
  - glutathione-glutaredoxin-redox-reaction
  - nad-salvage-pathway-i-pnc-vi-cycle
  - gallate-degradation-ii
  - sulfoquinovose-degradation-i
  - l-rhamnose-degradation-i
  - threonine-degradation
  - dtdp-l-rhamnose-biosynthesis
  - allantoin-degradation-to-ureidoglycolate-i
  - carnitine-shuttle
  - thiamin-diphosphate-biosynthesis-escherichia-coli
  - phenylacetate-degradation-i-aerobic
  - l-leucine-biosynthesis
  - l-lyxose-degradation
  - l-asparagine-degradation
  - tyrosine-biosynthesis
  - shikimate-degradation-i
  - l-arginine-degradation-iv
  - pseudouridine-degradation
  - homogentisate-degradation
  - acetate-and-atp-formation-from-acetyl-coa-i
  - isoleucine-degradation
  - inosine-5-phosphate-biosynthesis-ii
  - epoxysqualene-biosynthesis
  - nitrate-reduction-viii
  - glycolysis-i-from-glucose-6-phosphate
  - uracil-degradation-iii
  - bacillibactin-biosynthesis
  - ectoine-biosynthesis
  - triglyceride-biosynthesis
  - nad-salvage-pathway-iv-from-nicotinamide-riboside
  - 7-cyano-7-deazaguanine-biosynthesis
  - polyhydroxybutanoate-biosynthesis
  - methylphosphonate-degradation-i
  - methylglyoxal-degradation-iii
  - phosphatidylinositol-phosphate-biosynthesis
  - folate-interconversions
  - methylerythritol-phosphate-pathway-i
  - methionine-salvage-pathway
  - l-arginine-degradation-ii-ast-pathway
  - superoxide-radicals-degradation
  - thiazole-biosynthesis-i-escherichia-coli
  - 2-phenylethanol-biosynthesis
  - tetrapyrrole-biosynthesis
  - phenylpropanoate-and-hydroxyphenylpropanoate-degradation
  - mycobacterium-cysteine-synthesis-from-o-phosphoserine
  - urea-degradation-i
  - sulfate-activation-for-sulfonation
  - adenosylcobinamide-gdp-salvage-i
  - pyruvate-fermentation-to-acetoin-iii
  - l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde
  - dicarboxylate-hydroxybutyrate-cycle
  - guanosine-ribonucleotides-de-novo-biosynthesis
  - ump-biosynthesis-i
  - very-long-chain-fatty-acid-biosynthesis
  - assimilatory-sulfate-reduction
  - phosphatidylcholine-biosynthesis-i
  - citrulline-biosynthesis
  - trehalose-biosynthesis-i
  - l-phenylalanine-biosynthesis-i
  - siroheme-biosynthesis
  - glycogen-catabolism
  - glycerol-degradation-v
  - zymosterol-biosynthesis
  - benzoyl-coa-degradation-ii-anaerobic
  - l-histidine-biosynthesis
  - ethanolamine-utilization
  - 5-aminoimidazole-ribonucleotide-biosynthesis-ii
  - ribose-phosphorylation
  - ppgpp-metabolism
  - petrobactin-biosynthesis
  - tetrahydromonapterin-biosynthesis
  - d-galactarate-degradation-i
  - xylose-metabolism
  - methylglyoxal-degradation-iii-escherichia-coli
  - methylglyoxal-degradation-i
  - l-carnitine-degradation-i
  - adenosine-nucleotides-degradation-ii
  - inositol-phosphate-biosynthesis
  - l-isoleucine-biosynthesis-i-from-threonine
  - mycothiol-biosynthesis
  - pyrimidine-ribonucleosides-degradation
  - phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway
  - allantoin-degradation-iv-anaerobic
  - 3-oxoadipate-degradation
  - myo-inositol-biosynthesis
  - phenylethylamine-degradation-i
  - entner-doudoroff-pathway
  - fructoselysine-catabolic-process
  - l-cysteine-biosynthesis-iii-from-l-homocysteine
  - d-arabinose-degradation-i
  - mannose-degradation
  - nad-phosphorylation-and-dephosphorylation
  - tca-cycle-detailed
  - glutaryl-coa-degradation
  - pyruvate-decarboxylation-to-acetyl-coa
  - udp-n-acetylglucosamine-biosynthesis
  - coenzyme-a-biosynthesis-i-prokaryotic
  - tetrahydromonapterin-biosynthesis-escherichia-coli
  - l-homoserine-biosynthesis
  - l-proline-biosynthesis-i-from-l-glutamate
  - l-arabinose-degradation-i
  - acetoacetate-degradation
  - methylthiopropanoate-degradation-i
  - phospholipids-degradation
  - peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  - benzoyl-coa-degradation-iii-anaerobic
  - nicotine-degradation-ii
  - pentose-phosphate-pathway-non-oxidative-branch-ii
  - s-adenosyl-l-methionine-cycle-ii
  - hexaprenyl-diphosphate-biosynthesis
  - pyridoxal-5-phosphate-salvage-i
  - conversion-of-succinate-to-propanoate-escherichia-coli
  - riboneogenesis
  - l-tyrosine-biosynthesis-i
  - aerobic-glycerol-degradation
  - pyruvate-to-cytochrome-bd-oxidase-electron-transfer
  - mycobacterium-sulfate-assimilation
  - methanogenesis-from-acetate
  - l-threonine-degradation-iii
  - thiamine-diphosphate-biosynthesis-i
  - gluconeogenesis-i
  - fructoselysine-and-psicoselysine-degradation-escherichia-coli
  - s-adenosyl-l-methionine-cycle-i
  - aspartate-biosynthesis
  - guanine-and-guanosine-salvage
  - l-proline-degradation
  - succinate-to-propanoate
  - beta-alanine-biosynthesis-iv
  - periplasmic-nad-degradation
  - curcumin-degradation-escherichia-coli
  - linearmycin-biosynthetic-gene-cluster
  - 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i
  - biotin-biosynthesis-i
  - l-lysine-biosynthesis-i
  - l-valine-biosynthesis
  - l-ornithine-biosynthesis-i
  - phosphopantothenate-biosynthesis-i
  - s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii
  - glutathione-degradation
  - 5-prime-deoxyadenosine-degradation-ii
  - methylglyoxal-catabolism
  - l-fucose-degradation-i
  - mycobacterium-trehalose-biosynthesis
  - chromobacterium-violaceum-violacein-biosynthetic-gene-cluster
  evidence_ids:
  - coverage
  - comparison
  outcome: supported
- assessment_id: edit-phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway
  topic: phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway
  evidence_ids:
  - comparison
  - gates
  - packet-02
  outcome: supported
  details: mechanistic_edges[edge-017] (endpoint_qualifiers, evidence)
- assessment_id: edit-ethylmalonyl-coa-pathway
  topic: ethylmalonyl-coa-pathway
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - ethylmalonyl-coa-pathway
  evidence_ids:
  - comparison
  - gates
  - packet-02
  outcome: supported
  details: mechanistic_edges[emc-095] (endpoint_qualifiers) | mechanistic_edges[emc-096]
    (description) | mechanistic_edges[emc-097] (endpoint_qualifiers) | mechanistic_edges[emc-098]
    (endpoint_qualifiers) | mechanistic_edges[emc-099] (endpoint_qualifiers) | mechanistic_edges[emc-101]
    (endpoint_qualifiers) | mechanistic_edges[emc-102] (endpoint_qualifiers) | mechanistic_edges[emc-103]
    (endpoint_qualifiers) | mechanistic_edges[emc-104] (endpoint_qualifiers)
- assessment_id: edit-nad-salvage-pathway-v
  topic: nad-salvage-pathway-v
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - nad-salvage-pathway-v
  evidence_ids:
  - comparison
  - gates
  - packet-02
  outcome: supported
  details: mechanistic_edges[causal-review-36] (knowledge_level) | mechanistic_edges[causal-review-37]
    (knowledge_level)
- assessment_id: edit-thiamine-biosynthesis
  topic: thiamine-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - thiamine-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-04
  outcome: supported
  details: mechanistic_edges[edge-067] (endpoint_qualifiers) | mechanistic_edges[snz3-has-input-28938]
    (coefficient) | mechanistic_edges[snz3-has-input-58273] (coefficient) | mechanistic_edges[snz3-has-input-59776]
    (coefficient) | mechanistic_edges[snz3-has-output-15377] (coefficient) | mechanistic_edges[snz3-has-output-15378]
    (coefficient) | mechanistic_edges[snz3-has-output-43474] (coefficient) | mechanistic_edges[snz3-has-output-597326]
    (coefficient) | mechanistic_edges[thiamine-thdp-hydrolysis-15377] (coefficient)
    | mechanistic_edges[thiamine-thdp-hydrolysis-15378] (coefficient) | mechanistic_edges[thiamine-thdp-hydrolysis-37575]
    (coefficient) | mechanistic_edges[thiamine-thdp-hydrolysis-43474] (coefficient)
    | mechanistic_edges[thiamine-thdp-hydrolysis-58937] (coefficient)
- assessment_id: edit-sedoheptulose-bisphosphate-bypass
  topic: sedoheptulose-bisphosphate-bypass
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - sedoheptulose-bisphosphate-bypass
  evidence_ids:
  - comparison
  - gates
  - packet-04
  outcome: supported
  details: mechanistic_edges[sbp-032] (description) | mechanistic_edges[sbp-033] (description)
    | mechanistic_edges[sbp-034] (description) | mechanistic_edges[sbp-035] (description)
    | mechanistic_edges[sbp-036] (description) | mechanistic_edges[sbp-056] (description,
    knowledge_level) | mechanistic_edges[sbp-058] (knowledge_level) | mechanistic_edges[sbp-059]
    (knowledge_level) | references[PMID:21272324] (source_version)
- assessment_id: edit-catechol-degradation-to-beta-ketoadipate
  topic: catechol-degradation-to-beta-ketoadipate
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - catechol-degradation-to-beta-ketoadipate
  evidence_ids:
  - comparison
  - gates
  - packet-04
  outcome: supported
  details: mechanistic_edges[cat-021] (endpoint_qualifiers)
- assessment_id: edit-gentisate-degradation-i
  topic: gentisate-degradation-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - gentisate-degradation-i
  evidence_ids:
  - comparison
  - gates
  - packet-04
  outcome: supported
  details: mechanistic_edges[gentisate-curated-005] (endpoint_qualifiers, knowledge_level)
    | mechanistic_edges[gentisate-curated-006] (endpoint_qualifiers, knowledge_level)
    | mechanistic_edges[gentisate-curated-007] (endpoint_qualifiers, knowledge_level)
- assessment_id: edit-adenosine-ribonucleotides-de-novo-biosynthesis
  topic: adenosine-ribonucleotides-de-novo-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - adenosine-ribonucleotides-de-novo-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-04
  outcome: supported
  details: mechanistic_edges[amp-curated-003] (knowledge_level) | mechanistic_edges[amp-curated-004]
    (endpoint_qualifiers) | mechanistic_edges[amp-curated-005] (endpoint_qualifiers)
    | mechanistic_edges[edge-004] (endpoint_qualifiers) | mechanistic_edges[edge-010]
    (endpoint_qualifiers)
- assessment_id: edit-superpathway-of-menaquinol-8-biosynthesis-i
  topic: superpathway-of-menaquinol-8-biosynthesis-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - superpathway-of-menaquinol-8-biosynthesis-i
  evidence_ids:
  - comparison
  - gates
  - packet-04
  outcome: supported
  details: mechanistic_edges[menaquinol-edge-047] (description, evidence)
- assessment_id: edit-trans-trans-farnesyl-diphosphate-biosynthesis
  topic: trans-trans-farnesyl-diphosphate-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - trans-trans-farnesyl-diphosphate-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-04
  outcome: supported
  details: mechanistic_edges[cofactor-73954f3c0fc0] (endpoint_qualifiers, evidence,
    knowledge_level) | mechanistic_edges[edge-001] (endpoint_qualifiers) | mechanistic_edges[edge-003]
    (endpoint_qualifiers) | mechanistic_edges[edge-008] (endpoint_qualifiers)
- assessment_id: edit-glutathione-biosynthesis
  topic: glutathione-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - glutathione-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-04
  outcome: supported
  details: mechanistic_edges[gsh-curated-035] (knowledge_level)
- assessment_id: edit-phenylethylamine-degradation-ii
  topic: phenylethylamine-degradation-ii
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - phenylethylamine-degradation-ii
  evidence_ids:
  - comparison
  - gates
  - packet-04
  outcome: supported
  details: mechanistic_edges[phenethylamine-ii-edge-013] (endpoint_qualifiers) | mechanistic_edges[phenethylamine-ii-edge-014]
    (endpoint_qualifiers)
- assessment_id: edit-l-tryptophan-biosynthesis
  topic: l-tryptophan-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - l-tryptophan-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-05
  outcome: supported
  details: mechanistic_edges[edge-038] (knowledge_level)
- assessment_id: edit-l-arginine-biosynthesis-i
  topic: l-arginine-biosynthesis-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - l-arginine-biosynthesis-i
  evidence_ids:
  - comparison
  - gates
  - packet-06
  outcome: supported
  details: mechanistic_edges[arginine-curated-013] (endpoint_qualifiers) | mechanistic_edges[arginine-curated-014]
    (endpoint_qualifiers) | mechanistic_edges[edge-068] (description) | mechanistic_edges[edge-070]
    (description)
- assessment_id: edit-pyochelin-biosynthesis
  topic: pyochelin-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - pyochelin-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-06
  outcome: supported
  details: mechanistic_edges[pch-edge-055] (description) | mechanistic_edges[pch-edge-056]
    (description) | mechanistic_edges[pch-edge-057] (description) | mechanistic_edges[pch-edge-058]
    (description) | mechanistic_edges[pch-edge-059] (description) | mechanistic_edges[pch-edge-060]
    (description) | mechanistic_edges[pch-edge-062] (description) | mechanistic_edges[pch-edge-063]
    (description) | mechanistic_edges[pch-edge-064] (description) | mechanistic_edges[pch-edge-065]
    (description) | mechanistic_edges[pch-edge-066] (description)
- assessment_id: edit-shikimate-degradation-ii
  topic: shikimate-degradation-ii
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - shikimate-degradation-ii
  evidence_ids:
  - comparison
  - gates
  - packet-06
  outcome: supported
  details: mechanistic_edges[shikimate-ii-015] (description, evidence)
- assessment_id: edit-l-homocysteine-biosynthesis
  topic: l-homocysteine-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - l-homocysteine-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-06
  outcome: supported
  details: mechanistic_edges[curated-023] (description) | mechanistic_edges[curated-024]
    (endpoint_qualifiers) | mechanistic_edges[curated-025] (description) | mechanistic_edges[curated-028]
    (knowledge_level)
- assessment_id: edit-valine-degradation
  topic: valine-degradation
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - valine-degradation
  evidence_ids:
  - comparison
  - gates
  - packet-07
  outcome: supported
  details: mechanistic_edges[cofactor-43ef6e61857d] (knowledge_level)
- assessment_id: edit-oleate-biosynthesis
  topic: oleate-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - oleate-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-07
  outcome: supported
  details: mechanistic_edges[cofactor-896cc10c6831] (knowledge_level)
- assessment_id: edit-phospholipid-biosynthesis
  topic: phospholipid-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - phospholipid-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-08
  outcome: supported
  details: mechanistic_edges[cofactor-4f48b265fa2b] (description)
- assessment_id: edit-nitrate-reduction-i-denitrification
  topic: nitrate-reduction-i-denitrification
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - nitrate-reduction-i-denitrification
  evidence_ids:
  - comparison
  - gates
  - packet-08
  outcome: supported
  details: mechanistic_edges[denitrification-edge-002] (description, evidence) | mechanistic_edges[denitrification-edge-046]
    (evidence) | mechanistic_edges[denitrification-edge-047] (evidence)
- assessment_id: edit-lipoate-biosynthesis-and-incorporation-i
  topic: lipoate-biosynthesis-and-incorporation-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - lipoate-biosynthesis-and-incorporation-i
  evidence_ids:
  - comparison
  - gates
  - packet-08
  outcome: supported
  details: mechanistic_edges[lipoate-edge-019] (endpoint_qualifiers)
- assessment_id: edit-actinorhodin-biosynthetic-gene-cluster
  topic: actinorhodin-biosynthetic-gene-cluster
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - actinorhodin-biosynthetic-gene-cluster
  evidence_ids:
  - comparison
  - gates
  - packet-08
  outcome: supported
  details: mechanistic_edges[actVA-component-3] (endpoint_qualifiers, evidence) |
    mechanistic_edges[actVA-component-4] (endpoint_qualifiers, evidence)
- assessment_id: edit-isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli
  topic: isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli
  evidence_ids:
  - comparison
  - gates
  - packet-09
  outcome: supported
  details: mechanistic_edges[isph-his6-flda-fpr-dmapp] (predicate) | mechanistic_edges[isph-his6-flda-fpr-ipp]
    (predicate) | mechanistic_edges[smp0000991-edge-033] (description) | mechanistic_edges[smp0000991-edge-060]
    (knowledge_level) | mechanistic_edges[smp0000991-edge-061] (description) | mechanistic_edges[smp0000991-edge-063]
    (description) | mechanistic_edges[smp0000991-edge-065] (description) | mechanistic_edges[smp0000991-edge-069]
    (description) | mechanistic_edges[smp0000991-edge-071] (description)
- assessment_id: edit-threonine-biosynthesis-from-aspartate-escherichia-coli
  topic: threonine-biosynthesis-from-aspartate-escherichia-coli
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - threonine-biosynthesis-from-aspartate-escherichia-coli
  evidence_ids:
  - comparison
  - gates
  - packet-09
  outcome: supported
  details: mechanistic_edges[smp0000992-edge-031] (description) | mechanistic_edges[smp0000992-edge-037]
    (knowledge_level) | mechanistic_edges[smp0000992-edge-038] (knowledge_level)
- assessment_id: edit-l-ascorbate-degradation-i
  topic: l-ascorbate-degradation-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - l-ascorbate-degradation-i
  evidence_ids:
  - comparison
  - gates
  - packet-09
  outcome: supported
  details: mechanistic_edges[ascorbate-014] (description) | mechanistic_edges[ascorbate-015]
    (description) | mechanistic_edges[ascorbate-016] (description) | mechanistic_edges[ascorbate-017]
    (description) | mechanistic_edges[ascorbate-018] (description) | mechanistic_edges[ascorbate-019]
    (description) | mechanistic_edges[ascorbate-020] (description) | mechanistic_edges[ascorbate-023]
    (description) | mechanistic_edges[ascorbate-024] (description) | mechanistic_edges[ascorbate-038]
    (knowledge_level) | mechanistic_edges[ascorbate-053] (description, evidence) |
    mechanistic_edges[ascorbate-054] (evidence)
- assessment_id: edit-dolichyl-glucosyl-phosphate-biosynthesis
  topic: dolichyl-glucosyl-phosphate-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - dolichyl-glucosyl-phosphate-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-09
  outcome: supported
  details: mechanistic_edges[cofactor-ad9ff5447ab5] (knowledge_level)
- assessment_id: edit-putrescine-degradation-ii
  topic: putrescine-degradation-ii
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - putrescine-degradation-ii
  evidence_ids:
  - comparison
  - gates
  - packet-09
  outcome: supported
  details: mechanistic_edges[putrescine-edge-024] (endpoint_qualifiers) | mechanistic_edges[putrescine-edge-025]
    (endpoint_qualifiers) | mechanistic_edges[putrescine-edge-026] (endpoint_qualifiers)
- assessment_id: edit-desferrioxamine-b-biosynthesis
  topic: desferrioxamine-b-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - desferrioxamine-b-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-09
  outcome: supported
  details: mechanistic_edges[dfoB-edge-049] (knowledge_level)
- assessment_id: edit-chitin-biosynthesis
  topic: chitin-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - chitin-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-09
  outcome: supported
  details: mechanistic_edges[edge-003] (endpoint_qualifiers) | mechanistic_edges[edge-005]
    (endpoint_qualifiers) | mechanistic_edges[edge-027] (endpoint_qualifiers)
- assessment_id: edit-staphyloferrin-b-biosynthesis
  topic: staphyloferrin-b-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - staphyloferrin-b-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-09
  outcome: supported
  details: mechanistic_edges[sbn-edge-051] (endpoint_qualifiers) | mechanistic_edges[sbn-edge-052]
    (endpoint_qualifiers) | mechanistic_edges[sbn-edge-054] (endpoint_qualifiers)
- assessment_id: edit-glutamate-degradation-i
  topic: glutamate-degradation-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - glutamate-degradation-i
  evidence_ids:
  - comparison
  - gates
  - packet-09
  outcome: supported
  details: mechanistic_edges[cofactor-fcb2daae135a] (knowledge_level)
- assessment_id: edit-adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i
  topic: adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i
  evidence_ids:
  - comparison
  - gates
  - packet-09
  outcome: supported
  details: mechanistic_edges[nla-edge-017] (knowledge_level) | mechanistic_edges[nla-edge-018]
    (knowledge_level) | mechanistic_edges[nla-edge-019] (knowledge_level)
- assessment_id: edit-lipid-iva-biosynthesis
  topic: lipid-iva-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - lipid-iva-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-09
  outcome: supported
  details: mechanistic_edges[cofactor-3a4351d53560] (knowledge_level)
- assessment_id: edit-amino-sugar-superpathway
  topic: amino-sugar-superpathway
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - amino-sugar-superpathway
  evidence_ids:
  - comparison
  - gates
  - packet-10
  outcome: supported
  details: mechanistic_edges[amino-050] (evidence) | mechanistic_edges[amino-051]
    (evidence) | mechanistic_edges[amino-052] (evidence) | mechanistic_edges[amino-053]
    (evidence) | mechanistic_edges[amino-054] (evidence) | mechanistic_edges[amino-055]
    (evidence) | mechanistic_edges[amino-056] (evidence) | mechanistic_edges[amino-057]
    (evidence) | mechanistic_edges[amino-058] (evidence) | mechanistic_edges[amino-060]
    (evidence) | mechanistic_edges[amino-069] (knowledge_level) | mechanistic_edges[amino-085]
    (evidence)
- assessment_id: edit-calvin-cycle
  topic: calvin-cycle
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - calvin-cycle
  evidence_ids:
  - comparison
  - gates
  - packet-10
  outcome: supported
  details: mechanistic_edges[calvin-edge-106] (knowledge_level) | mechanistic_edges[calvin-edge-107]
    (knowledge_level)
- assessment_id: edit-adenine-and-adenosine-salvage-ii
  topic: adenine-and-adenosine-salvage-ii
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - adenine-and-adenosine-salvage-ii
  evidence_ids:
  - comparison
  - gates
  - packet-10
  outcome: supported
  details: mechanistic_edges[aas2-019] (description)
- assessment_id: edit-d-galacturonate-degradation-i
  topic: d-galacturonate-degradation-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - d-galacturonate-degradation-i
  evidence_ids:
  - comparison
  - gates
  - packet-10
  outcome: supported
  details: mechanistic_edges[galacturonate-curated-011] (endpoint_qualifiers)
- assessment_id: edit-adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii
  topic: adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii
  evidence_ids:
  - comparison
  - gates
  - packet-10
  outcome: supported
  details: mechanistic_edges[edge-012] (knowledge_level)
- assessment_id: edit-pyridoxal-5-phosphate-biosynthesis-i
  topic: pyridoxal-5-phosphate-biosynthesis-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - pyridoxal-5-phosphate-biosynthesis-i
  evidence_ids:
  - comparison
  - gates
  - packet-10
  outcome: supported
  details: mechanistic_edges[edge-049] (endpoint_qualifiers) | mechanistic_edges[edge-062]
    (endpoint_qualifiers) | mechanistic_edges[pdxB-bound-nad] (endpoint_qualifiers)
    | mechanistic_edges[pdxB-regeneration-enables] (knowledge_level) | mechanistic_edges[pdxB-regeneration-output-15801]
    (knowledge_level)
- assessment_id: edit-d-xylose-degradation-i
  topic: d-xylose-degradation-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - d-xylose-degradation-i
  evidence_ids:
  - comparison
  - gates
  - packet-10
  outcome: supported
  details: mechanistic_edges[edge-013] (knowledge_level)
- assessment_id: edit-acetogenesis
  topic: acetogenesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - acetogenesis
  evidence_ids:
  - comparison
  - gates
  - packet-11
  outcome: supported
  details: mechanistic_edges[pool-hyd-rnf] (knowledge_level) | mechanistic_edges[rnf-a-46801]
    (endpoint_qualifiers) | mechanistic_edges[rnf-a-46802] (endpoint_qualifiers) |
    mechanistic_edges[rnf-a-fes] (endpoint_qualifiers) | mechanistic_edges[rnf-b-46801]
    (endpoint_qualifiers) | mechanistic_edges[rnf-b-46802] (endpoint_qualifiers) |
    mechanistic_edges[rnf-b-sf4] (endpoint_qualifiers) | mechanistic_edges[rnf-c-46801]
    (endpoint_qualifiers) | mechanistic_edges[rnf-c-46802] (endpoint_qualifiers) |
    mechanistic_edges[rnf-c-fmn] (endpoint_qualifiers) | mechanistic_edges[rnf-c-sf4]
    (endpoint_qualifiers) | mechanistic_edges[rnf-d-46801] (endpoint_qualifiers) |
    mechanistic_edges[rnf-d-46802] (endpoint_qualifiers) | mechanistic_edges[rnf-d-fmn]
    (endpoint_qualifiers) | mechanistic_edges[rnf-d-rbf] (endpoint_qualifiers) | mechanistic_edges[rnf-e-46801]
    (endpoint_qualifiers) | mechanistic_edges[rnf-e-46802] (endpoint_qualifiers) |
    mechanistic_edges[rnf-e-fes] (endpoint_qualifiers) | mechanistic_edges[rnf-g-46801]
    (endpoint_qualifiers) | mechanistic_edges[rnf-g-46802] (endpoint_qualifiers) |
    mechanistic_edges[rnf-g-fmn] (endpoint_qualifiers)
- assessment_id: edit-l-arginine-biosynthesis-ii-acetyl-cycle
  topic: l-arginine-biosynthesis-ii-acetyl-cycle
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - l-arginine-biosynthesis-ii-acetyl-cycle
  evidence_ids:
  - comparison
  - gates
  - packet-11
  outcome: supported
  details: mechanistic_edges[curated-handoff-001] (description) | mechanistic_edges[curated-handoff-002]
    (description) | mechanistic_edges[curated-handoff-003] (description) | mechanistic_edges[curated-handoff-004]
    (description) | mechanistic_edges[curated-handoff-006] (description) | mechanistic_edges[curated-handoff-007]
    (description) | mechanistic_edges[curated-handoff-008] (description)
- assessment_id: edit-glycerol-biosynthesis
  topic: glycerol-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - glycerol-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-11
  outcome: supported
  details: mechanistic_edges[edge-013] (endpoint_qualifiers, evidence)
- assessment_id: edit-thiamin-diphosphate-biosynthesis-escherichia-coli
  topic: thiamin-diphosphate-biosynthesis-escherichia-coli
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - thiamin-diphosphate-biosynthesis-escherichia-coli
  evidence_ids:
  - comparison
  - gates
  - packet-12
  outcome: supported
  details: mechanistic_edges[smp0002042-edge-001] (description) | mechanistic_edges[smp0002042-edge-002]
    (description) | mechanistic_edges[smp0002042-edge-003] (description) | mechanistic_edges[smp0002042-edge-004]
    (description) | mechanistic_edges[smp0002042-edge-005] (description) | mechanistic_edges[smp0002042-edge-006]
    (description) | mechanistic_edges[smp0002042-edge-007] (description) | mechanistic_edges[smp0002042-edge-008]
    (description) | mechanistic_edges[smp0002042-edge-009] (description) | mechanistic_edges[smp0002042-edge-010]
    (description) | mechanistic_edges[smp0002042-edge-011] (description) | mechanistic_edges[smp0002042-edge-012]
    (description) | mechanistic_edges[smp0002042-edge-013] (description) | mechanistic_edges[smp0002042-edge-014]
    (description) | mechanistic_edges[smp0002042-edge-015] (description) | mechanistic_edges[smp0002042-edge-016]
    (description) | mechanistic_edges[smp0002042-edge-017] (description) | mechanistic_edges[smp0002042-edge-018]
    (description) | mechanistic_edges[smp0002042-edge-019] (description) | mechanistic_edges[smp0002042-edge-020]
    (description) | mechanistic_edges[smp0002042-edge-021] (description) | mechanistic_edges[smp0002042-edge-022]
    (description) | mechanistic_edges[smp0002042-edge-023] (description) | mechanistic_edges[smp0002042-edge-024]
    (description) | mechanistic_edges[smp0002042-edge-025] (description) | mechanistic_edges[smp0002042-edge-026]
    (description) | mechanistic_edges[smp0002042-edge-027] (description) | mechanistic_edges[smp0002042-edge-028]
    (description) | mechanistic_edges[smp0002042-edge-029] (description) | mechanistic_edges[smp0002042-edge-030]
    (description) | mechanistic_edges[smp0002042-edge-031] (description) | mechanistic_edges[smp0002042-edge-032]
    (description) | mechanistic_edges[smp0002042-edge-033] (description) | mechanistic_edges[smp0002042-edge-034]
    (description) | mechanistic_edges[smp0002042-edge-035] (description) | mechanistic_edges[smp0002042-edge-036]
    (description) | mechanistic_edges[smp0002042-edge-037] (description) | mechanistic_edges[smp0002042-edge-038]
    (description) | mechanistic_edges[smp0002042-edge-039] (description) | mechanistic_edges[smp0002042-edge-040]
    (description) | mechanistic_edges[smp0002042-edge-041] (description) | mechanistic_edges[smp0002042-edge-042]
    (description) | mechanistic_edges[smp0002042-edge-043] (description) | mechanistic_edges[smp0002042-edge-044]
    (description) | mechanistic_edges[smp0002042-edge-045] (description) | mechanistic_edges[smp0002042-edge-046]
    (description) | mechanistic_edges[smp0002042-edge-047] (description) | mechanistic_edges[smp0002042-edge-048]
    (description) | mechanistic_edges[smp0002042-edge-049] (description) | mechanistic_edges[smp0002042-edge-050]
    (description) | mechanistic_edges[smp0002042-edge-051] (description) | mechanistic_edges[smp0002042-edge-052]
    (description) | mechanistic_edges[smp0002042-edge-053] (description) | mechanistic_edges[smp0002042-edge-054]
    (description) | mechanistic_edges[smp0002042-edge-055] (description) | mechanistic_edges[smp0002042-edge-056]
    (description) | mechanistic_edges[smp0002042-edge-057] (description) | mechanistic_edges[smp0002042-edge-058]
    (description) | mechanistic_edges[smp0002042-edge-059] (description) | mechanistic_edges[smp0002042-edge-060]
    (description) | mechanistic_edges[smp0002042-edge-061] (description) | mechanistic_edges[smp0002042-edge-062]
    (description)
- assessment_id: edit-l-lyxose-degradation
  topic: l-lyxose-degradation
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - l-lyxose-degradation
  evidence_ids:
  - comparison
  - gates
  - packet-12
  outcome: supported
  details: mechanistic_edges[lyxose-029] (knowledge_level)
- assessment_id: edit-tyrosine-biosynthesis
  topic: tyrosine-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - tyrosine-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-12
  outcome: supported
  details: mechanistic_edges[curated-043] (description) | mechanistic_edges[curated-045]
    (description) | mechanistic_edges[curated-046] (description) | mechanistic_edges[curated-049]
    (knowledge_level) | mechanistic_edges[curated-050] (knowledge_level)
- assessment_id: edit-shikimate-degradation-i
  topic: shikimate-degradation-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - shikimate-degradation-i
  evidence_ids:
  - comparison
  - gates
  - packet-12
  outcome: supported
  details: references[RHEA:24848] (source_version) | references[RHEA:24849] (source_version)
- assessment_id: edit-isoleucine-degradation
  topic: isoleucine-degradation
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - isoleucine-degradation
  evidence_ids:
  - comparison
  - gates
  - packet-13
  outcome: supported
  details: mechanistic_edges[cofactor-43ef6e61857d] (knowledge_level)
- assessment_id: edit-7-cyano-7-deazaguanine-biosynthesis
  topic: 7-cyano-7-deazaguanine-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - 7-cyano-7-deazaguanine-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-13
  outcome: supported
  details: record (description) | references[UniProtKB:P64554] (source_version) |
    references[UniProtKB:P65870] (source_version) | references[UniProtKB:P77756] (source_version)
- assessment_id: edit-methylglyoxal-degradation-iii
  topic: methylglyoxal-degradation-iii
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - methylglyoxal-degradation-iii
  evidence_ids:
  - comparison
  - gates
  - packet-13
  outcome: supported
  details: mechanistic_edges[mg3-edge-019] (knowledge_level) | mechanistic_edges[mg3-edge-020]
    (knowledge_level)
- assessment_id: edit-phosphatidylinositol-phosphate-biosynthesis
  topic: phosphatidylinositol-phosphate-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - phosphatidylinositol-phosphate-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-14
  outcome: supported
  details: mechanistic_edges[location-8aa8513cd905] (description)
- assessment_id: edit-methylerythritol-phosphate-pathway-i
  topic: methylerythritol-phosphate-pathway-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - methylerythritol-phosphate-pathway-i
  evidence_ids:
  - comparison
  - gates
  - packet-14
  outcome: supported
  details: mechanistic_edges[edge-033] (description) | mechanistic_edges[mep-curated-012]
    (endpoint_qualifiers)
- assessment_id: edit-superoxide-radicals-degradation
  topic: superoxide-radicals-degradation
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - superoxide-radicals-degradation
  evidence_ids:
  - comparison
  - gates
  - packet-14
  outcome: supported
  details: mechanistic_edges[cofactor-24d56d9c917e] (description)
- assessment_id: edit-thiazole-biosynthesis-i-escherichia-coli
  topic: thiazole-biosynthesis-i-escherichia-coli
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - thiazole-biosynthesis-i-escherichia-coli
  evidence_ids:
  - comparison
  - gates
  - packet-14
  outcome: supported
  details: mechanistic_edges[smp0002055-edge-001] (description) | mechanistic_edges[smp0002055-edge-002]
    (description) | mechanistic_edges[smp0002055-edge-003] (description) | mechanistic_edges[smp0002055-edge-004]
    (description) | mechanistic_edges[smp0002055-edge-005] (description) | mechanistic_edges[smp0002055-edge-006]
    (description) | mechanistic_edges[smp0002055-edge-007] (description) | mechanistic_edges[smp0002055-edge-008]
    (description) | mechanistic_edges[smp0002055-edge-009] (description) | mechanistic_edges[smp0002055-edge-010]
    (description) | mechanistic_edges[smp0002055-edge-011] (description) | mechanistic_edges[smp0002055-edge-012]
    (description) | mechanistic_edges[smp0002055-edge-013] (description)
- assessment_id: edit-mycobacterium-cysteine-synthesis-from-o-phosphoserine
  topic: mycobacterium-cysteine-synthesis-from-o-phosphoserine
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - mycobacterium-cysteine-synthesis-from-o-phosphoserine
  evidence_ids:
  - comparison
  - gates
  - packet-14
  outcome: supported
  details: mechanistic_edges[biopax-edge-14] (description) | mechanistic_edges[biopax-edge-18]
    (description) | mechanistic_edges[biopax-edge-19] (description) | mechanistic_edges[biopax-edge-20]
    (description) | mechanistic_edges[biopax-edge-21] (description) | mechanistic_edges[biopax-edge-23]
    (description) | mechanistic_edges[biopax-edge-25] (description) | mechanistic_edges[biopax-edge-26]
    (description) | mechanistic_edges[biopax-edge-29] (description) | mechanistic_edges[biopax-edge-30]
    (description) | mechanistic_edges[biopax-edge-31] (description) | mechanistic_edges[biopax-edge-33]
    (description) | mechanistic_edges[biopax-edge-34] (description) | mechanistic_edges[biopax-edge-9]
    (description)
- assessment_id: edit-guanosine-ribonucleotides-de-novo-biosynthesis
  topic: guanosine-ribonucleotides-de-novo-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - guanosine-ribonucleotides-de-novo-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-15
  outcome: supported
  details: mechanistic_edges[gmp-curated-007] (description) | mechanistic_edges[gmp-curated-008]
    (description, knowledge_level)
- assessment_id: edit-assimilatory-sulfate-reduction
  topic: assimilatory-sulfate-reduction
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - assimilatory-sulfate-reduction
  evidence_ids:
  - comparison
  - gates
  - packet-15
  outcome: supported
  details: mechanistic_edges[cofactor-4193d639ed35] (knowledge_level) | mechanistic_edges[cofactor-5c1742e090c6]
    (knowledge_level)
- assessment_id: edit-citrulline-biosynthesis
  topic: citrulline-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - citrulline-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-15
  outcome: supported
  details: mechanistic_edges[cofactor-39cceffa6749] (knowledge_level) | mechanistic_edges[cofactor-9da6898b0c4d]
    (knowledge_level)
- assessment_id: edit-l-histidine-biosynthesis
  topic: l-histidine-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - l-histidine-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-16
  outcome: supported
  details: mechanistic_edges[edge-075] (description) | mechanistic_edges[edge-081]
    (description)
- assessment_id: edit-ethanolamine-utilization
  topic: ethanolamine-utilization
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - ethanolamine-utilization
  evidence_ids:
  - comparison
  - gates
  - packet-16
  outcome: supported
  details: mechanistic_edges[option-gtp-ENZRXN-26156] (description) | mechanistic_edges[option-gtp-ENZRXN-26157]
    (description)
- assessment_id: edit-methylglyoxal-degradation-iii-escherichia-coli
  topic: methylglyoxal-degradation-iii-escherichia-coli
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - methylglyoxal-degradation-iii-escherichia-coli
  evidence_ids:
  - comparison
  - gates
  - packet-16
  outcome: supported
  details: mechanistic_edges[smp0002091-edge-002] (evidence) | mechanistic_edges[smp0002091-edge-007]
    (evidence) | mechanistic_edges[smp0002091-edge-019] (knowledge_level) | mechanistic_edges[smp0002091-edge-020]
    (knowledge_level)
- assessment_id: edit-inositol-phosphate-biosynthesis
  topic: inositol-phosphate-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - inositol-phosphate-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-17
  outcome: supported
  details: mechanistic_edges[edge-024] (description) | mechanistic_edges[edge-040]
    (description) | mechanistic_edges[edge-050] (description) | mechanistic_edges[edge-062]
    (description) | mechanistic_edges[inositol-curated-013] (description) | mechanistic_edges[inositol-curated-014]
    (description)
- assessment_id: edit-mycothiol-biosynthesis
  topic: mycothiol-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - mycothiol-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-17
  outcome: supported
  details: mechanistic_edges[causal-review-12] (description) | mechanistic_edges[causal-review-13]
    (description) | mechanistic_edges[causal-review-14] (description) | mechanistic_edges[causal-review-1]
    (description) | mechanistic_edges[causal-review-20] (description) | mechanistic_edges[causal-review-21]
    (description) | mechanistic_edges[causal-review-22] (description) | mechanistic_edges[causal-review-23]
    (description) | mechanistic_edges[causal-review-24] (description) | mechanistic_edges[causal-review-25]
    (description) | mechanistic_edges[causal-review-26] (description) | mechanistic_edges[causal-review-27]
    (description) | mechanistic_edges[causal-review-28] (description) | mechanistic_edges[causal-review-29]
    (description) | mechanistic_edges[causal-review-2] (description) | mechanistic_edges[causal-review-30]
    (description) | mechanistic_edges[causal-review-31] (description) | mechanistic_edges[causal-review-32]
    (description) | mechanistic_edges[causal-review-33] (description) | mechanistic_edges[causal-review-34]
    (description) | mechanistic_edges[causal-review-35] (description) | mechanistic_edges[causal-review-36]
    (description) | mechanistic_edges[causal-review-37] (description) | mechanistic_edges[causal-review-38]
    (description) | mechanistic_edges[causal-review-39] (description) | mechanistic_edges[causal-review-40]
    (description) | mechanistic_edges[causal-review-41] (description) | mechanistic_edges[causal-review-44]
    (description) | mechanistic_edges[causal-review-47] (description)
- assessment_id: edit-peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  topic: peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  evidence_ids:
  - comparison
  - gates
  - packet-19
  outcome: supported
  details: mechanistic_edges[pg-location-P07862-0005737] (description) | mechanistic_edges[pg-location-P08373-0005737]
    (description) | mechanistic_edges[pg-location-P0A749-0005737] (description) |
    mechanistic_edges[pg-location-P0ACC7-0005737] (description) | mechanistic_edges[pg-location-P11880-0005737]
    (description) | mechanistic_edges[pg-location-P13016-0005737] (description) |
    mechanistic_edges[pg-location-P14900-0005737] (description) | mechanistic_edges[pg-location-P17169-0005737]
    (description) | mechanistic_edges[pg-location-P17952-0005737] (description) |
    mechanistic_edges[pg-location-P22188-0005737] (description) | mechanistic_edges[pg-location-P75949-0005737]
    (description) | mechanistic_edges[pg-location-P76008-0005737] (description)
- assessment_id: edit-l-tyrosine-biosynthesis-i
  topic: l-tyrosine-biosynthesis-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - l-tyrosine-biosynthesis-i
  evidence_ids:
  - comparison
  - gates
  - packet-19
  outcome: supported
  details: mechanistic_edges[edge-017] (description) | mechanistic_edges[edge-018]
    (description)
- assessment_id: edit-aerobic-glycerol-degradation
  topic: aerobic-glycerol-degradation
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - aerobic-glycerol-degradation
  evidence_ids:
  - comparison
  - gates
  - packet-19
  outcome: supported
  details: mechanistic_edges[edge-001] (description) | mechanistic_edges[edge-004]
    (description) | mechanistic_edges[edge-007] (description) | mechanistic_edges[edge-009]
    (description) | mechanistic_edges[edge-013] (description)
- assessment_id: edit-thiamine-diphosphate-biosynthesis-i
  topic: thiamine-diphosphate-biosynthesis-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - thiamine-diphosphate-biosynthesis-i
  evidence_ids:
  - comparison
  - gates
  - packet-20
  outcome: supported
  details: mechanistic_edges[thiamin-curated-007] (description) | mechanistic_edges[thiamin-curated-008]
    (description) | mechanistic_edges[thiamin-curated-011] (description) | mechanistic_edges[thiamin-curated-012]
    (description) | mechanistic_edges[thiamin-curated-013] (description) | mechanistic_edges[thiamin-curated-014]
    (description) | mechanistic_edges[thiamine-edge-018] (description) | mechanistic_edges[thiamine-edge-019]
    (description) | mechanistic_edges[thiamine-edge-020] (description) | mechanistic_edges[thiamine-edge-021]
    (description) | mechanistic_edges[thiamine-edge-022] (description) | mechanistic_edges[thiamine-edge-023]
    (description) | mechanistic_edges[thiamine-edge-024] (description) | mechanistic_edges[thiamine-edge-025]
    (description) | mechanistic_edges[thiamine-edge-026] (description) | mechanistic_edges[thiamine-edge-027]
    (description) | mechanistic_edges[thiamine-edge-028] (description) | mechanistic_edges[thiamine-edge-029]
    (description) | mechanistic_edges[thiamine-edge-030] (description) | mechanistic_edges[thiamine-edge-038]
    (description) | mechanistic_edges[thiamine-edge-039] (description) | mechanistic_edges[thiamine-edge-040]
    (description) | mechanistic_edges[thiamine-edge-041] (description) | mechanistic_edges[thiamine-edge-042]
    (description) | mechanistic_edges[thiamine-edge-043] (description) | mechanistic_edges[thiamine-edge-044]
    (description) | mechanistic_edges[thiamine-edge-045] (description) | mechanistic_edges[thiamine-edge-046]
    (description) | mechanistic_edges[thiamine-edge-047] (description) | mechanistic_edges[thiamine-edge-048]
    (description) | mechanistic_edges[thiamine-edge-049] (description) | mechanistic_edges[thiamine-edge-050]
    (description) | mechanistic_edges[thiamine-edge-051] (description) | mechanistic_edges[thiamine-edge-052]
    (description) | mechanistic_edges[thiamine-edge-053] (description) | mechanistic_edges[thiamine-edge-054]
    (description) | mechanistic_edges[thiamine-edge-055] (description) | mechanistic_edges[thiamine-edge-056]
    (description) | mechanistic_edges[thiamine-edge-057] (description) | mechanistic_edges[thiamine-edge-058]
    (description) | mechanistic_edges[thiamine-edge-059] (description)
- assessment_id: edit-gluconeogenesis-i
  topic: gluconeogenesis-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - gluconeogenesis-i
  evidence_ids:
  - comparison
  - gates
  - packet-20
  outcome: supported
  details: mechanistic_edges[edge-059] (knowledge_level)
- assessment_id: edit-fructoselysine-and-psicoselysine-degradation-escherichia-coli
  topic: fructoselysine-and-psicoselysine-degradation-escherichia-coli
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result.
  target_ids:
  - fructoselysine-and-psicoselysine-degradation-escherichia-coli
  evidence_ids:
  - comparison
  - gates
  - packet-20
  outcome: supported
  details: mechanistic_edges[fructoselysine-curated-001] (description) | mechanistic_edges[fructoselysine-curated-002]
    (description)
- assessment_id: edit-periplasmic-nad-degradation
  topic: periplasmic-nad-degradation
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - periplasmic-nad-degradation
  evidence_ids:
  - comparison
  - gates
  - packet-20
  outcome: supported
  details: mechanistic_edges[cofactor-2796f5bbf4d9] (knowledge_level) | mechanistic_edges[cofactor-c9b4e60918e0]
    (knowledge_level) | mechanistic_edges[edge-011] (knowledge_level)
- assessment_id: edit-l-lysine-biosynthesis-i
  topic: l-lysine-biosynthesis-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - l-lysine-biosynthesis-i
  evidence_ids:
  - comparison
  - gates
  - packet-21
  outcome: supported
  details: mechanistic_edges[edge-090] (knowledge_level)
- assessment_id: edit-l-ornithine-biosynthesis-i
  topic: l-ornithine-biosynthesis-i
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - l-ornithine-biosynthesis-i
  evidence_ids:
  - comparison
  - gates
  - packet-21
  outcome: supported
  details: mechanistic_edges[edge-047] (knowledge_level)
- assessment_id: edit-s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii
  topic: s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii
  evidence_ids:
  - comparison
  - gates
  - packet-21
  outcome: supported
  details: mechanistic_edges[oah-plp] (knowledge_level)
- assessment_id: edit-methylglyoxal-catabolism
  topic: methylglyoxal-catabolism
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - methylglyoxal-catabolism
  evidence_ids:
  - comparison
  - gates
  - packet-21
  outcome: supported
  details: mechanistic_edges[cofactor-3263ffaee847] (knowledge_level) | mechanistic_edges[cofactor-33012249bd91]
    (knowledge_level) | mechanistic_edges[cofactor-701d2ba34569] (knowledge_level)
- assessment_id: edit-mycobacterium-trehalose-biosynthesis
  topic: mycobacterium-trehalose-biosynthesis
  area: consistency
  summary: Compared the corrected fields with their source record and validated the
    result. Further evidence checks remain open.
  target_ids:
  - mycobacterium-trehalose-biosynthesis
  evidence_ids:
  - comparison
  - gates
  - packet-21
  outcome: supported
  details: participants[Reactome:R-ALL-868632] (category)
- assessment_id: interfaces
  topic: Schema, authority producer, graph and export changes
  area: schema
  summary: Issues 1026–1035, 1038 and 1040 cover nested evidence fields, explicit
    coefficients, accessible prediction labels, KGX column order, source context and
    request identity. Tests exercise the production paths and rendered outputs.
  target_ids:
  - data/identifier_authorities/ontology.json
  - data/identifier_authorities/sources.json
  - docs/CAUSAL_GRAPHS.md
  - docs/IDENTIFIERS.md
  - research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json
  - scripts/build_source_identifier_snapshot.py
  - src/pathwaymech/assets/pathway-network.css
  - src/pathwaymech/assets/pathway-network.js
  - src/pathwaymech/biocyc_aceto_activity.py
  - src/pathwaymech/cli.py
  - src/pathwaymech/graph_view.py
  - src/pathwaymech/kgx.py
  - src/pathwaymech/reaction_mechanisms.py
  - src/pathwaymech/schema.py
  - src/pathwaymech/schema/pathwaymech.yaml
  - tests/graph_interaction_harness.cjs
  - tests/test_aceto_activity_authority.py
  - tests/test_ecocyc_identifier_authority.py
  - tests/test_folate_inositol_chemistry.py
  - tests/test_kgx_export.py
  - tests/test_linkml_schema.py
  - tests/test_mechanism_quantity_changes.py
  - tests/test_ncbi_gene_identifier_authority.py
  evidence_ids:
  - packet-code
  - packet-merge
  - gates
  outcome: supported
- assessment_id: record-triage
  topic: Indirect assignments and evidence scope
  area: evidence
  summary: Issues 1042–1082 track corrections to assay attribution, locators, copied
    text, qualifiers, coefficients, reaction roles and 57 knowledge levels. For issue
    1048, hphb-edge-132 was already a prediction at the pinned revision. No change
    was needed there. Source-specific uncertainty stays in the descriptions.
  target_ids:
  - 7-cyano-7-deazaguanine-biosynthesis
  - acetogenesis
  - actinorhodin-biosynthetic-gene-cluster
  - adenine-and-adenosine-salvage-ii
  - adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii
  - adenosine-ribonucleotides-de-novo-biosynthesis
  - adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i
  - aerobic-glycerol-degradation
  - amino-sugar-superpathway
  - assimilatory-sulfate-reduction
  - calvin-cycle
  - catechol-degradation-to-beta-ketoadipate
  - chitin-biosynthesis
  - citrulline-biosynthesis
  - d-galacturonate-degradation-i
  - d-xylose-degradation-i
  - desferrioxamine-b-biosynthesis
  - dolichyl-glucosyl-phosphate-biosynthesis
  - ethanolamine-utilization
  - ethylmalonyl-coa-pathway
  - fructoselysine-and-psicoselysine-degradation-escherichia-coli
  - gentisate-degradation-i
  - gluconeogenesis-i
  - glutamate-degradation-i
  - glutathione-biosynthesis
  - glycerol-biosynthesis
  - guanosine-ribonucleotides-de-novo-biosynthesis
  - inositol-phosphate-biosynthesis
  - isoleucine-degradation
  - isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli
  - l-arginine-biosynthesis-i
  - l-arginine-biosynthesis-ii-acetyl-cycle
  - l-ascorbate-degradation-i
  - l-histidine-biosynthesis
  - l-homocysteine-biosynthesis
  - l-lysine-biosynthesis-i
  - l-lyxose-degradation
  - l-ornithine-biosynthesis-i
  - l-tryptophan-biosynthesis
  - l-tyrosine-biosynthesis-i
  - lipid-iva-biosynthesis
  - lipoate-biosynthesis-and-incorporation-i
  - methylerythritol-phosphate-pathway-i
  - methylglyoxal-catabolism
  - methylglyoxal-degradation-iii
  - methylglyoxal-degradation-iii-escherichia-coli
  - mycobacterium-cysteine-synthesis-from-o-phosphoserine
  - mycobacterium-trehalose-biosynthesis
  - mycothiol-biosynthesis
  - nad-salvage-pathway-v
  - nitrate-reduction-i-denitrification
  - oleate-biosynthesis
  - peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  - periplasmic-nad-degradation
  - phenylethylamine-degradation-ii
  - phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway
  - phosphatidylinositol-phosphate-biosynthesis
  - phospholipid-biosynthesis
  - putrescine-degradation-ii
  - pyochelin-biosynthesis
  - pyridoxal-5-phosphate-biosynthesis-i
  - s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii
  - sedoheptulose-bisphosphate-bypass
  - shikimate-degradation-i
  - shikimate-degradation-ii
  - staphyloferrin-b-biosynthesis
  - superoxide-radicals-degradation
  - superpathway-of-menaquinol-8-biosynthesis-i
  - thiamin-diphosphate-biosynthesis-escherichia-coli
  - thiamine-biosynthesis
  - thiamine-diphosphate-biosynthesis-i
  - thiazole-biosynthesis-i-escherichia-coli
  - threonine-biosynthesis-from-aspartate-escherichia-coli
  - trans-trans-farnesyl-diphosphate-biosynthesis
  - tyrosine-biosynthesis
  - valine-degradation
  - hydroxypropionate-hydroxybutyrate-cycle
  evidence_ids:
  - comparison
  - coverage
  outcome: supported
- assessment_id: boundaries
  topic: Claims retained after checking their context
  area: graph
  summary: Pathway interfaces can link steps without a shared explicit material. A
    negative control or a phenotype can qualify an otherwise supported edge. For example,
    native-ne053 keeps the conflicting cofactor assertions. The MtrA qualifier explicitly
    describes the subunit within the intact complex. The nuclear Rnr2 and Rnr4 assignments
    separate normal localization from redistribution. The model supplies the coefficient
    on nla-edge-016 independently of the similarity annotation.
  target_ids:
  - methanogenesis-from-h2-and-co2
  - adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii
  - adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i
  evidence_ids:
  - packet-09
  - packet-10
  - comparison
  outcome: supported
findings:
- finding_id: issue-1025
  issue_key: pr1024-1025
  status: open
  title: 'Remove personal home-directory prefixes from portable research and review
    provenance (PR #1024)'
  category: provenance
  severity: major
  certainty: confirmed
  description: The tracked tree at 3026a2e737 contains a personal home-directory prefix
    in 1,086 files, up from 612 on main at 400368900a. Counting files with git grep
    -Il for the specific home prefix gives 713 research files, 369 review files, three
    reports and one skill at the PR head. The increase is in research and reviews.
    This exposes local account information and makes evidence locators machine-specific.
  target_ids:
  - research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json
  evidence_ids:
  - issue-1025
  - packet-merge
  field_paths:
  - source metadata
  ownership_note: Repository and authority maintainers
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1025
- finding_id: issue-1036
  issue_key: pr1024-1036
  status: open
  title: 'Review embedded BioCyc originals and personal data before release (PR #1024)'
  category: provenance
  severity: blocker
  certainty: confirmed
  description: Six new authority records include original_base64 XML and projected
    metadata in data/identifier_authorities/sources.json. The two causal89 EcoCyc
    activities and glutaryl269 META G1G01-166, G-44560, G-44561 and G-80394 have outstanding
    redistribution notes. At least one projection includes personal contact data.
    Assess redistribution and privacy before merge or publication, including compressed
    fixtures. Reconcile any change with the complete-original verification contracts
    and hashes. Do not paste original payloads into this issue.
  target_ids:
  - data/identifier_authorities/sources.json
  evidence_ids:
  - issue-1036
  - packet-merge
  field_paths:
  - source metadata
  ownership_note: Repository and authority maintainers
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1036
- finding_id: issue-1037
  issue_key: pr1024-1037
  status: open
  title: 'Restore replay inputs for 29 authority source keys missing from the manifest
    (PR #1024)'
  category: provenance
  severity: major
  certainty: confirmed
  description: Comparing sources.json keys with conf/identifier_sources.json leaves
    PathBank-SMP0000957-PW000940-2019, uniprot-P25906-2026-12-10-causal and 27 metacyc
    keys ending in 2026-12-10-causal. Recover exact acquisition paths, parser kinds,
    versions and original artifact digests before replay. Verify the MetaCyc projections
    against the original native frames. Do not guess request metadata.
  target_ids:
  - data/identifier_authorities/sources.json
  evidence_ids:
  - issue-1037
  - packet-merge
  field_paths:
  - source metadata
  ownership_note: Repository and authority maintainers
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1037
- finding_id: issue-1039
  issue_key: pr1024-1039
  status: open
  title: 'Align ontology replay with the causal authority additions (PR #1024)'
  category: provenance
  severity: major
  certainty: confirmed
  description: data/identifier_authorities/ontology.json cites two additional QuickGO
    responses for GO:0005476 and GO:0032153 and Rhea 142 terms outside conf/rhea_identifier_updates.json.
    Check the incremental research ledgers against the original artifacts and ensure
    that rebuilding from the documented inputs reproduces every added term and label.
    The current producer alone cannot replay the QuickGO sources.
  target_ids:
  - data/identifier_authorities/ontology.json
  evidence_ids:
  - issue-1039
  - packet-merge
  field_paths:
  - source metadata
  ownership_note: Repository and authority maintainers
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1039
- finding_id: issue-1041
  issue_key: pr1024-1041
  status: open
  title: 'Reconcile acetogenesis UniProt synonyms with the authority producer (PR
    #1024)'
  category: provenance
  severity: major
  certainty: confirmed
  description: H6LBX7, H6LBX8, H6LBX9 and H6LFG7 have gene or locus aliases in sources.json
    that uniprot_terms does not extract. H6LBX7 also includes rnfC although the record
    identifies rnfC2 at Awo_c09290 and separately represents H6LC32. Verify the raw
    gene lists and document an exact supported projection before relying on the extra
    aliases.
  target_ids:
  - data/identifier_authorities/sources.json
  - acetogenesis
  evidence_ids:
  - issue-1041
  - packet-merge
  field_paths:
  - source metadata
  ownership_note: Repository and authority maintainers
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1041
- finding_id: issue-1042
  issue_key: pr1024-1042
  status: open
  title: 'Keep the RpoS expression inference distinct from the fbaA promoter test
    (PR #1024)'
  category: evidence
  severity: major
  certainty: confirmed
  description: sedoheptulose-bisphosphate-bypass sbp-056 cites a negative immediate-promoter
    result. The record separately supports a condition-specific expression association.
    Mark the inference and keep the promoter limit. M5 should inspect PMID 19838295
    for the signed expression contrast before asserting activation as established.
    The local correction is in place. The original passage still needs checking.
  target_ids:
  - sedoheptulose-bisphosphate-bypass
  evidence_ids:
  - issue-1042
  - comparison
  field_paths:
  - mechanistic_edges
  - references
  ownership_note: M5 causal curation
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1042
- finding_id: issue-1055
  issue_key: pr1024-1055
  status: open
  title: 'Remove duplicate QsuD evidence and unsupported kinetic precision (PR #1024)'
  category: evidence
  severity: major
  certainty: confirmed
  description: shikimate-degradation-ii shikimate-ii-015 repeats MetaCyc:ENZRXN-17383
    but lost the specific Km assertion from the earlier release. Keep the supported
    comparative statement. Verify 46.6 mM against the 22.5 original before restoring
    the numerical value. The local correction is in place. The original passage still
    needs checking.
  target_ids:
  - shikimate-degradation-ii
  evidence_ids:
  - issue-1055
  - comparison
  field_paths:
  - mechanistic_edges
  - references
  ownership_note: M5 causal curation
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1055
- finding_id: issue-1056
  issue_key: pr1024-1056
  status: open
  title: 'Supply evidence for the nuclear Qns1-GFP observation (PR #1024)'
  category: evidence
  severity: major
  certainty: confirmed
  description: nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde curated-051
    repeats the cytosol token from curated-050 despite targeting the nucleus. The
    descriptions mention both compartments. M5 should inspect PMID 12898714 Results
    and Figure 5 before replacing the excerpt. A token referring to another compartment
    is insufficient.
  target_ids:
  - nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde
  evidence_ids:
  - issue-1056
  - comparison
  field_paths:
  - mechanistic_edges
  - references
  ownership_note: M5 causal curation
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1056
- finding_id: issue-1067
  issue_key: pr1024-1067
  status: open
  title: 'Separate preparation-specific Tat1 blot evidence from the mitochondrial
    assignment (PR #1024)'
  category: evidence
  severity: major
  certainty: confirmed
  description: l-tyrosine-degradation-iii and tryptophan-degradation each copy the
    tat1-plasma-membrane qualifier onto tat1-mitochondrial-membrane-candidate. M5
    should check the specific mitochondrial fractionation evidence and constructs
    before assigning the preparation to that endpoint.
  target_ids:
  - l-tyrosine-degradation-iii
  - tryptophan-degradation
  evidence_ids:
  - issue-1067
  - comparison
  field_paths:
  - mechanistic_edges
  - references
  ownership_note: M5 causal curation
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1067
- finding_id: issue-1075
  issue_key: pr1024-1075
  status: open
  title: Check GlcNAc pathway evidence against the actual substrate in the primary
    text
  category: evidence
  severity: major
  certainty: confirmed
  description: 'In #1024 amino-sugar-superpathway, amino-071, amino-072 and amino-087
    use a ManNAc token from PMID:9864311. Their reaction is the GlcNAc PTS route.
    The token alone cannot establish GlcNAc uptake or supply to NagA, especially on
    amino-087 where it is the sole evidence. M5 should verify the specific passages
    and retain the distinction between the two substrates. Do not promote the earlier
    paraphrase to a quotation.'
  target_ids:
  - amino-sugar-superpathway
  evidence_ids:
  - issue-1075
  - comparison
  field_paths:
  - mechanistic_edges
  - references
  ownership_note: M5 causal curation
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1075
- finding_id: issue-1082
  issue_key: pr1024-1082
  status: open
  title: Correct gene and product wording on the ascorbate annotation edges
  category: evidence
  severity: major
  certainty: confirmed
  description: 'In #1024 l-ascorbate-degradation-i, ascorbate-053 and ascorbate-054
    say a protein record encodes ulaG or ulaA. Correct the UniProt assertion using
    the paired Entrez mapping. The uptake token on ascorbate-053 alone cannot demonstrate
    lactonase activity. Preserve the outcome boundary and check the primary text for
    a better excerpt in M5. The local correction is in place. The original passage
    still needs checking.'
  target_ids:
  - l-ascorbate-degradation-i
  evidence_ids:
  - issue-1082
  - comparison
  field_paths:
  - mechanistic_edges
  - references
  ownership_note: M5 causal curation
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1082
- finding_id: issue-1083
  issue_key: pr1024-1083
  status: open
  title: Recover the protein XML provenance for curated-homoserine-077
  category: evidence
  severity: major
  certainty: confirmed
  description: 'In #1024 threonine-biosynthesis-from-aspartate-escherichia-coli, curated-homoserine-077
    uses MetaCyc:HOMOSERSYN-PWY with a locator into the separate ASPKINIHOMOSERDEHYDROGI-MONOMER
    file. M5 should check the original bytes and supply the corresponding frame and
    digest before changing the reference.'
  target_ids:
  - threonine-biosynthesis-from-aspartate-escherichia-coli
  evidence_ids:
  - issue-1083
  - comparison
  field_paths:
  - mechanistic_edges
  - references
  ownership_note: M5 causal curation
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1083
- finding_id: issue-1084
  issue_key: pr1024-1084
  status: open
  title: Clarify which version of the SbnB thesis evidence was inspected
  category: evidence
  severity: major
  certainty: confirmed
  description: 'In #1024 staphyloferrin-b-biosynthesis, sbn-edge-049, -050 and -058
    lost support from DOI:10.14288/1.0228113 recorded on main. The current description
    says the thesis was unrecovered. The earlier digest alone cannot authenticate
    a fresh extraction. M5 should locate the archived source and explain the disposition
    or restore supported evidence.'
  target_ids:
  - staphyloferrin-b-biosynthesis
  evidence_ids:
  - issue-1084
  - comparison
  field_paths:
  - mechanistic_edges
  - references
  ownership_note: M5 causal curation
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1084
- finding_id: issue-1085
  issue_key: pr1024-1085
  status: open
  title: Keep the secondary BRENDA annotation distinct from the underlying paper identifier
  category: evidence
  severity: major
  certainty: confirmed
  description: 'In #1024 leucine-degradation, adh67-nadph-material-1 through -5, leucine-aldehyde-to-nadph-1
    and yim1-nadph-reduction cite the journal DOI for BRENDA literature 763285. The
    title, locator and source version disclose the secondary origin, but a DOI resolver
    will return the article. Select and verify a stable secondary reference identifier
    with authority coverage. M5 should separately check the underlying donor-specific
    claims.'
  target_ids:
  - leucine-degradation
  evidence_ids:
  - issue-1085
  - comparison
  field_paths:
  - mechanistic_edges
  - references
  ownership_note: M5 causal curation
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1085
- finding_id: issue-1086
  issue_key: pr1024-1086
  status: open
  title: Verify clipped primary excerpts against their claim and source location
  category: evidence
  severity: major
  certainty: provisional
  description: 'The named edges retain one to four word quotations flagged as stubs
    in the #1024 review. At least some are single labels without a relationship, such
    as the ManNAc example in #1075. M5 should reopen the cited passages, retain exact
    text and precise locators, and supply context only where the actual passage warrants
    it. Shortness alone does not invalidate an excerpt. Preserve independently supported
    structured assertions. The linked inventory identifies 131 records with edge coordinates.'
  target_ids:
  - 2-aminoethylphosphonate-catabolic-process
  - 2-methylcitrate-cycle-i
  - 2-phenylethanol-biosynthesis
  - 4-aminobenzoate-biosynthesis-i
  - 4-aminobutyrate-degradation
  - acetate-and-atp-formation-from-acetyl-coa-i
  - adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii
  - adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i
  - aerobic-glycerol-degradation
  - allantoin-degradation-iv-anaerobic
  - allantoin-degradation-to-glyoxylate-i
  - allantoin-degradation-to-glyoxylate-iii
  - amino-sugar-superpathway
  - aspartate-biosynthesis
  - assimilatory-sulfate-reduction
  - bacillibactin-biosynthesis
  - baesr-two-component-signal-transduction
  - benzoyl-coa-degradation-i-aerobic
  - beta-alanine-biosynthesis-iv
  - calvin-cycle
  - carbon-fixation-by-3-hydroxypropionate-cycle
  - chromobacterium-violaceum-violacein-biosynthetic-gene-cluster
  - citrate-lyase-activation
  - coenzyme-a-biosynthesis-i-prokaryotic
  - conversion-of-succinate-to-propanoate-escherichia-coli
  - curcumin-degradation
  - curcumin-degradation-escherichia-coli
  - cysteine-biosynthesis-from-serine-escherichia-coli
  - d-galactonate-degradation
  - d-galacturonate-degradation-i
  - d-glucarate-degradation-i
  - dicarboxylate-hydroxybutyrate-cycle
  - dolichyl-glucosyl-phosphate-biosynthesis
  - ectoine-biosynthesis
  - entner-doudoroff-pathway
  - ergothioneine-biosynthesis-i
  - ethanolamine-utilization
  - ethylene-glycol-degradation
  - ethylmalonyl-coa-pathway
  - fatty-acid-elongation
  - flavin-biosynthesis-i
  - fructoselysine-and-psicoselysine-degradation
  - fructoselysine-catabolic-process
  - gallate-degradation-i
  - gluconeogenesis-i
  - glutamate-degradation-i
  - glutaryl-coa-degradation
  - glutathione-biosynthesis
  - glyoxylate-assimilation
  - glyoxylate-cycle
  - heme-biosynthesis-i-aerobic
  - homocysteine-and-cysteine-interconversion
  - hydroxypropionate-hydroxybutyrate-cycle
  - isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli
  - l-arabinose-degradation-i
  - l-ascorbate-degradation-i
  - l-asparagine-biosynthesis-i
  - l-asparagine-degradation
  - l-carnitine-degradation-i
  - l-cysteine-biosynthesis-i
  - l-cysteine-biosynthesis-iii-from-l-homocysteine
  - l-fucose-degradation-i
  - l-homocysteine-biosynthesis
  - l-homoserine-biosynthesis
  - l-isoleucine-biosynthesis-i-from-threonine
  - l-leucine-biosynthesis
  - l-lyxose-degradation
  - l-methionine-biosynthesis-i
  - l-phenylalanine-biosynthesis-i
  - l-proline-biosynthesis-i-from-l-glutamate
  - l-serine-biosynthesis-i
  - l-threonine-biosynthesis
  - l-threonine-degradation-iii
  - l-tryptophan-biosynthesis
  - l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde
  - l-tyrosine-biosynthesis-i
  - l-valine-biosynthesis
  - linearmycin-biosynthetic-gene-cluster
  - mannosylglycerate-degradation
  - methanogenesis-from-acetate
  - methylerythritol-phosphate-pathway-i
  - methylglyoxal-catabolism
  - methylglyoxal-degradation-iii-escherichia-coli
  - mycobacterium-trehalose-biosynthesis
  - mycothiol-catabolism
  - myxochelin-a-and-b-biosynthesis
  - n-acetylglucosamine-degradation-i
  - nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde
  - nad-de-novo-biosynthesis-i-from-aspartate
  - nad-phosphorylation-and-dephosphorylation
  - nad-salvage-pathway-i-pnc-vi-cycle
  - nad-salvage-pathway-iv-from-nicotinamide-riboside
  - nad-salvage-pathway-v
  - nitrate-reduction-i-denitrification
  - nitrate-reduction-viii
  - oleate-biosynthesis
  - oxalate-catabolic-process
  - palmitoleate-biosynthesis
  - pentose-phosphate-pathway-non-oxidative-branch-i
  - pentose-phosphate-pathway-non-oxidative-branch-ii
  - pentose-phosphate-pathway-oxidative-branch-i
  - peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  - periplasmic-nad-degradation
  - petrobactin-biosynthesis
  - phenylacetate-degradation-i-aerobic
  - phenylalanine-biosynthesis
  - phenylpropanoate-and-hydroxyphenylpropanoate-degradation
  - phosphopantothenate-biosynthesis-i
  - pyochelin-biosynthesis
  - pyridoxal-5-phosphate-salvage-i
  - pyruvate-to-cytochrome-bd-oxidase-electron-transfer
  - ribose-phosphorylation
  - s-adenosyl-l-methionine-cycle-i
  - sedoheptulose-bisphosphate-bypass
  - shikimate-degradation-i
  - siroheme-biosynthesis
  - spermidine-biosynthesis-i
  - spermine-biosynthesis
  - sphingolipid-biosynthesis-yeast
  - succinate-to-propanoate
  - sulfate-activation-for-sulfonation
  - superpathway-of-menaquinol-8-biosynthesis-i
  - tetrahydrofolate-biosynthesis
  - tetrapyrrole-biosynthesis
  - threonine-biosynthesis-from-aspartate-escherichia-coli
  - threonine-degradation
  - trehalose-biosynthesis-i
  - trehalose-biosynthesis-i-escherichia-coli
  - triglyceride-biosynthesis
  - tyrosine-biosynthesis
  - urea-degradation-i
  evidence_ids:
  - issue-1086
  - comparison
  field_paths:
  - mechanistic_edges
  - references
  ownership_note: M5 causal curation
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1086
- finding_id: issue-1087
  issue_key: pr1024-1087
  status: open
  title: Check curator qualifications attributed verbatim to primary sources
  category: evidence
  severity: major
  certainty: provisional
  description: 'Each listed edge in #1024 has a source assertion identical to a qualifier
    description containing language about scope, access, external references or uncertainty.
    The reader cannot reliably separate observed facts from reviewer judgments. M5
    should verify the attribution from the cited source and retain the limitation
    in the qualifier when it is the curator’s interpretation. Avoid treating a repeated
    factual statement as a defect by itself. The linked inventory identifies 32 records
    with edge coordinates.'
  target_ids:
  - 5-aminoimidazole-ribonucleotide-biosynthesis-i
  - 5-aminoimidazole-ribonucleotide-biosynthesis-ii
  - adenine-and-adenosine-salvage-i-escherichia-coli
  - adenine-and-adenosine-salvage-iii
  - ergosterol-biosynthesis-i
  - galactose-degradation
  - glycine-cleavage
  - guanine-and-guanosine-salvage
  - guanosine-ribonucleotides-de-novo-biosynthesis
  - inosine-5-phosphate-biosynthesis-i
  - inositol-phosphate-biosynthesis
  - l-arginine-biosynthesis-i
  - l-arginine-degradation-iv
  - l-arginine-degradation-v
  - l-histidine-biosynthesis
  - l-lysine-biosynthesis-i
  - l-ornithine-biosynthesis-i
  - mevalonate-pathway
  - phenylethylamine-degradation-i
  - phosphatidylcholine-biosynthesis-i
  - phosphatidylethanolamine-biosynthesis-i
  - phosphatidylinositol-phosphate-biosynthesis
  - phospholipid-biosynthesis
  - ppgpp-metabolism
  - pyrimidine-ribonucleosides-degradation
  - tetrahydromonapterin-biosynthesis
  - tetrahydromonapterin-biosynthesis-escherichia-coli
  - thiamin-diphosphate-biosynthesis-escherichia-coli
  - thiamine-diphosphate-biosynthesis-i
  - udp-n-acetylglucosamine-biosynthesis
  - ump-biosynthesis-i
  - utp-and-ctp-de-novo-biosynthesis
  evidence_ids:
  - issue-1087
  - comparison
  field_paths:
  - mechanistic_edges
  - references
  ownership_note: M5 causal curation
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1087
- finding_id: issue-1088
  issue_key: pr1024-1088
  status: open
  title: Recover specific support behind generic UniProt assertions
  category: evidence
  severity: major
  certainty: provisional
  description: 'These #1024 edges retain generic reviewed-entry text. Verify specific
    fields, evidence codes, cross-references and releases from the cited UniProt versions
    before restoring any omitted detail. The older assertion may describe another
    release. Distinguish direct localization or cofactor evidence from contextual
    inference. The linked inventory identifies 10 records with edge coordinates.'
  target_ids:
  - dolichyl-glucosyl-phosphate-biosynthesis
  - dolichyl-phosphate-d-mannose-biosynthesis
  - ergosterol-biosynthesis-i
  - inositol-phosphate-biosynthesis
  - l-histidine-biosynthesis
  - mevalonate-pathway
  - phospholipid-biosynthesis
  - trans-trans-farnesyl-diphosphate-biosynthesis
  - xylose-metabolism
  - zymosterol-biosynthesis
  evidence_ids:
  - issue-1088
  - comparison
  field_paths:
  - mechanistic_edges
  - references
  ownership_note: M5 causal curation
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1088
- finding_id: issue-1089
  issue_key: pr1024-1089
  status: open
  title: Reconcile replay locations with the records identified by their references
  category: evidence
  severity: major
  certainty: provisional
  description: 'The #1024 reports identify local replay paths, cross-file pointers
    and internal annotations on these edges. M5 should match the referenced artifact
    and version to the locator and recover a reproducible original field or document
    coordinate. Check the archived source before substituting a new identifier or
    digest. The linked inventory identifies 11 records with edge coordinates.'
  target_ids:
  - d-galactarate-degradation-i
  - glycine-cleavage
  - l-methionine-biosynthesis-i
  - l-rhamnose-degradation-i
  - lipoate-biosynthesis-and-incorporation-i
  - nitrate-reduction-i-denitrification
  - quinate-degradation-ii
  - s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii
  - threonine-degradation
  - triglyceride-biosynthesis
  - uracil-degradation-iii
  evidence_ids:
  - issue-1089
  - comparison
  field_paths:
  - mechanistic_edges
  - references
  ownership_note: M5 causal curation
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1089
- finding_id: issue-1090
  issue_key: pr1024-1090
  status: open
  title: Check whether each cited assay supports the stated participant and reaction
    direction
  category: evidence
  severity: major
  certainty: provisional
  description: 'The #1024 records below pair edge-specific claims with evidence involving
    another substrate, preparation, species, reaction direction or assay target. Check
    the cited results to distinguish direct support from comparison or boundary evidence.
    Preserve explicit negative controls and reversible reactions. A contrast in an
    assay does not by itself refute a claim. The linked inventory identifies 23 records
    with edge coordinates.'
  target_ids:
  - 2-phenylethanol-biosynthesis
  - 3-oxoadipate-degradation
  - allantoin-degradation-to-glyoxylate-i
  - benzoyl-coa-degradation-i-aerobic
  - ectoine-biosynthesis
  - ethanolamine-utilization
  - gallate-degradation-ii
  - homocysteine-and-cysteine-interconversion
  - l-histidine-biosynthesis
  - l-homoserine-biosynthesis
  - l-lysine-biosynthesis-iv
  - l-proline-biosynthesis-i-from-l-glutamate
  - l-threonine-degradation-iii
  - methanogenesis-from-acetate
  - mycobacterium-sulfate-assimilation
  - nad-phosphorylation-and-dephosphorylation
  - nad-salvage-pathway-iv-from-nicotinamide-riboside
  - pentose-phosphate-pathway-non-oxidative-branch-i
  - peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  - phosphatidylinositol-phosphate-biosynthesis
  - sphingolipid-biosynthesis-yeast
  - tetrapyrrole-biosynthesis
  - thiamine-diphosphate-biosynthesis-i
  evidence_ids:
  - issue-1090
  - comparison
  field_paths:
  - mechanistic_edges
  - references
  ownership_note: M5 causal curation
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1090
- finding_id: issue-1091
  issue_key: pr1024-1091
  status: open
  title: Check which construct and preparation each endpoint qualifier actually describes
  category: evidence
  severity: major
  certainty: provisional
  description: 'The #1024 review raised mixed or incomplete experimental scope on
    these edges. Check reported preparations against the endpoint, the assay and the
    explicitly described limitations. M5 should verify any missing details in the
    source before splitting a qualifier or changing an assignment. Preserve caveats
    where they correctly limit a source. The linked inventory identifies 58 records
    with edge coordinates.'
  target_ids:
  - 2-3-dihydroxybenzoate-biosynthesis
  - 2-methylcitrate-cycle-i
  - 4-aminobenzoate-biosynthesis-i
  - 5-aminoimidazole-ribonucleotide-biosynthesis-i
  - 5-aminoimidazole-ribonucleotide-biosynthesis-ii
  - 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i
  - acetoacetate-degradation
  - adenine-and-adenosine-salvage-i
  - adenine-and-adenosine-salvage-i-escherichia-coli
  - adenine-and-adenosine-salvage-iii
  - aspartate-biosynthesis
  - bacillibactin-biosynthesis
  - biotin-biosynthesis-i
  - dicarboxylate-hydroxybutyrate-cycle
  - entner-doudoroff-pathway
  - ergosterol-biosynthesis-i
  - ethanol-degradation
  - ethylene-glycol-degradation
  - fructoselysine-catabolic-process
  - gluconeogenesis-i
  - glycolysis-i-from-glucose-6-phosphate
  - guanine-and-guanosine-salvage
  - heme-biosynthesis-i-aerobic
  - homogentisate-degradation
  - hydroxypropionate-hydroxybutyrate-cycle
  - isoleucine-degradation
  - l-arabinose-degradation-i
  - l-arginine-biosynthesis-ii-acetyl-cycle
  - l-arginine-degradation-v
  - l-cysteine-biosynthesis-iii-from-l-homocysteine
  - l-fucose-degradation-i
  - l-lysine-biosynthesis-iv
  - l-ornithine-biosynthesis-i
  - l-proline-degradation
  - l-threonine-degradation-iii
  - leucine-degradation
  - lipid-iva-biosynthesis
  - methanogenesis-from-acetate
  - methionine-salvage-pathway
  - methylthiopropanoate-degradation-i
  - nad-phosphorylation-and-dephosphorylation
  - phenylethylamine-degradation-i
  - phosphatidylethanolamine-biosynthesis-i
  - phospholipid-biosynthesis
  - pyrimidine-deoxyribonucleosides-degradation
  - pyrimidine-ribonucleosides-degradation
  - staphyloferrin-a-biosynthesis
  - staphyloferrin-b-biosynthesis
  - sulfate-activation-for-sulfonation
  - sulfoquinovose-degradation-ii
  - tetrahydrofolate-biosynthesis
  - tetrahydromonapterin-biosynthesis
  - tetrahydromonapterin-biosynthesis-escherichia-coli
  - thiamine-diphosphate-biosynthesis-i
  - udp-n-acetylglucosamine-biosynthesis
  - utp-and-ctp-de-novo-biosynthesis
  - xylose-metabolism
  - zymosterol-biosynthesis
  evidence_ids:
  - issue-1091
  - comparison
  field_paths:
  - mechanistic_edges
  - references
  ownership_note: M5 causal curation
  external_issues:
  - https://github.com/CultureBotAI/PathwayMech/issues/1091
actions:
- action_id: follow-1025
  description: 'Remove personal home-directory prefixes from portable research and
    review provenance (PR #1024)'
  target_ids:
  - research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json
  finding_ids:
  - issue-1025
  ownership_note: Repository and authority maintainers
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1036
  description: 'Review embedded BioCyc originals and personal data before release
    (PR #1024)'
  target_ids:
  - data/identifier_authorities/sources.json
  finding_ids:
  - issue-1036
  ownership_note: Repository and authority maintainers
  acceptance_checks:
  - Record privacy and redistribution decisions before publishing originals.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1037
  description: 'Restore replay inputs for 29 authority source keys missing from the
    manifest (PR #1024)'
  target_ids:
  - data/identifier_authorities/sources.json
  finding_ids:
  - issue-1037
  ownership_note: Repository and authority maintainers
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1039
  description: 'Align ontology replay with the causal authority additions (PR #1024)'
  target_ids:
  - data/identifier_authorities/ontology.json
  finding_ids:
  - issue-1039
  ownership_note: Repository and authority maintainers
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1041
  description: 'Reconcile acetogenesis UniProt synonyms with the authority producer
    (PR #1024)'
  target_ids:
  - data/identifier_authorities/sources.json
  - acetogenesis
  finding_ids:
  - issue-1041
  ownership_note: Repository and authority maintainers
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1042
  description: 'Keep the RpoS expression inference distinct from the fbaA promoter
    test (PR #1024)'
  target_ids:
  - sedoheptulose-bisphosphate-bypass
  finding_ids:
  - issue-1042
  ownership_note: M5 causal curation
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1055
  description: 'Remove duplicate QsuD evidence and unsupported kinetic precision (PR
    #1024)'
  target_ids:
  - shikimate-degradation-ii
  finding_ids:
  - issue-1055
  ownership_note: M5 causal curation
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1056
  description: 'Supply evidence for the nuclear Qns1-GFP observation (PR #1024)'
  target_ids:
  - nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde
  finding_ids:
  - issue-1056
  ownership_note: M5 causal curation
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1067
  description: 'Separate preparation-specific Tat1 blot evidence from the mitochondrial
    assignment (PR #1024)'
  target_ids:
  - l-tyrosine-degradation-iii
  - tryptophan-degradation
  finding_ids:
  - issue-1067
  ownership_note: M5 causal curation
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1075
  description: Check GlcNAc pathway evidence against the actual substrate in the primary
    text
  target_ids:
  - amino-sugar-superpathway
  finding_ids:
  - issue-1075
  ownership_note: M5 causal curation
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1082
  description: Correct gene and product wording on the ascorbate annotation edges
  target_ids:
  - l-ascorbate-degradation-i
  finding_ids:
  - issue-1082
  ownership_note: M5 causal curation
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1083
  description: Recover the protein XML provenance for curated-homoserine-077
  target_ids:
  - threonine-biosynthesis-from-aspartate-escherichia-coli
  finding_ids:
  - issue-1083
  ownership_note: M5 causal curation
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1084
  description: Clarify which version of the SbnB thesis evidence was inspected
  target_ids:
  - staphyloferrin-b-biosynthesis
  finding_ids:
  - issue-1084
  ownership_note: M5 causal curation
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1085
  description: Keep the secondary BRENDA annotation distinct from the underlying paper
    identifier
  target_ids:
  - leucine-degradation
  finding_ids:
  - issue-1085
  ownership_note: M5 causal curation
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1086
  description: Verify clipped primary excerpts against their claim and source location
  target_ids:
  - 2-aminoethylphosphonate-catabolic-process
  - 2-methylcitrate-cycle-i
  - 2-phenylethanol-biosynthesis
  - 4-aminobenzoate-biosynthesis-i
  - 4-aminobutyrate-degradation
  - acetate-and-atp-formation-from-acetyl-coa-i
  - adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii
  - adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i
  - aerobic-glycerol-degradation
  - allantoin-degradation-iv-anaerobic
  - allantoin-degradation-to-glyoxylate-i
  - allantoin-degradation-to-glyoxylate-iii
  - amino-sugar-superpathway
  - aspartate-biosynthesis
  - assimilatory-sulfate-reduction
  - bacillibactin-biosynthesis
  - baesr-two-component-signal-transduction
  - benzoyl-coa-degradation-i-aerobic
  - beta-alanine-biosynthesis-iv
  - calvin-cycle
  - carbon-fixation-by-3-hydroxypropionate-cycle
  - chromobacterium-violaceum-violacein-biosynthetic-gene-cluster
  - citrate-lyase-activation
  - coenzyme-a-biosynthesis-i-prokaryotic
  - conversion-of-succinate-to-propanoate-escherichia-coli
  - curcumin-degradation
  - curcumin-degradation-escherichia-coli
  - cysteine-biosynthesis-from-serine-escherichia-coli
  - d-galactonate-degradation
  - d-galacturonate-degradation-i
  - d-glucarate-degradation-i
  - dicarboxylate-hydroxybutyrate-cycle
  - dolichyl-glucosyl-phosphate-biosynthesis
  - ectoine-biosynthesis
  - entner-doudoroff-pathway
  - ergothioneine-biosynthesis-i
  - ethanolamine-utilization
  - ethylene-glycol-degradation
  - ethylmalonyl-coa-pathway
  - fatty-acid-elongation
  - flavin-biosynthesis-i
  - fructoselysine-and-psicoselysine-degradation
  - fructoselysine-catabolic-process
  - gallate-degradation-i
  - gluconeogenesis-i
  - glutamate-degradation-i
  - glutaryl-coa-degradation
  - glutathione-biosynthesis
  - glyoxylate-assimilation
  - glyoxylate-cycle
  - heme-biosynthesis-i-aerobic
  - homocysteine-and-cysteine-interconversion
  - hydroxypropionate-hydroxybutyrate-cycle
  - isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli
  - l-arabinose-degradation-i
  - l-ascorbate-degradation-i
  - l-asparagine-biosynthesis-i
  - l-asparagine-degradation
  - l-carnitine-degradation-i
  - l-cysteine-biosynthesis-i
  - l-cysteine-biosynthesis-iii-from-l-homocysteine
  - l-fucose-degradation-i
  - l-homocysteine-biosynthesis
  - l-homoserine-biosynthesis
  - l-isoleucine-biosynthesis-i-from-threonine
  - l-leucine-biosynthesis
  - l-lyxose-degradation
  - l-methionine-biosynthesis-i
  - l-phenylalanine-biosynthesis-i
  - l-proline-biosynthesis-i-from-l-glutamate
  - l-serine-biosynthesis-i
  - l-threonine-biosynthesis
  - l-threonine-degradation-iii
  - l-tryptophan-biosynthesis
  - l-tryptophan-degradation-to-2-amino-3-carboxymuconate-semialdehyde
  - l-tyrosine-biosynthesis-i
  - l-valine-biosynthesis
  - linearmycin-biosynthetic-gene-cluster
  - mannosylglycerate-degradation
  - methanogenesis-from-acetate
  - methylerythritol-phosphate-pathway-i
  - methylglyoxal-catabolism
  - methylglyoxal-degradation-iii-escherichia-coli
  - mycobacterium-trehalose-biosynthesis
  - mycothiol-catabolism
  - myxochelin-a-and-b-biosynthesis
  - n-acetylglucosamine-degradation-i
  - nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde
  - nad-de-novo-biosynthesis-i-from-aspartate
  - nad-phosphorylation-and-dephosphorylation
  - nad-salvage-pathway-i-pnc-vi-cycle
  - nad-salvage-pathway-iv-from-nicotinamide-riboside
  - nad-salvage-pathway-v
  - nitrate-reduction-i-denitrification
  - nitrate-reduction-viii
  - oleate-biosynthesis
  - oxalate-catabolic-process
  - palmitoleate-biosynthesis
  - pentose-phosphate-pathway-non-oxidative-branch-i
  - pentose-phosphate-pathway-non-oxidative-branch-ii
  - pentose-phosphate-pathway-oxidative-branch-i
  - peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  - periplasmic-nad-degradation
  - petrobactin-biosynthesis
  - phenylacetate-degradation-i-aerobic
  - phenylalanine-biosynthesis
  - phenylpropanoate-and-hydroxyphenylpropanoate-degradation
  - phosphopantothenate-biosynthesis-i
  - pyochelin-biosynthesis
  - pyridoxal-5-phosphate-salvage-i
  - pyruvate-to-cytochrome-bd-oxidase-electron-transfer
  - ribose-phosphorylation
  - s-adenosyl-l-methionine-cycle-i
  - sedoheptulose-bisphosphate-bypass
  - shikimate-degradation-i
  - siroheme-biosynthesis
  - spermidine-biosynthesis-i
  - spermine-biosynthesis
  - sphingolipid-biosynthesis-yeast
  - succinate-to-propanoate
  - sulfate-activation-for-sulfonation
  - superpathway-of-menaquinol-8-biosynthesis-i
  - tetrahydrofolate-biosynthesis
  - tetrapyrrole-biosynthesis
  - threonine-biosynthesis-from-aspartate-escherichia-coli
  - threonine-degradation
  - trehalose-biosynthesis-i
  - trehalose-biosynthesis-i-escherichia-coli
  - triglyceride-biosynthesis
  - tyrosine-biosynthesis
  - urea-degradation-i
  finding_ids:
  - issue-1086
  ownership_note: M5 causal curation
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1087
  description: Check curator qualifications attributed verbatim to primary sources
  target_ids:
  - 5-aminoimidazole-ribonucleotide-biosynthesis-i
  - 5-aminoimidazole-ribonucleotide-biosynthesis-ii
  - adenine-and-adenosine-salvage-i-escherichia-coli
  - adenine-and-adenosine-salvage-iii
  - ergosterol-biosynthesis-i
  - galactose-degradation
  - glycine-cleavage
  - guanine-and-guanosine-salvage
  - guanosine-ribonucleotides-de-novo-biosynthesis
  - inosine-5-phosphate-biosynthesis-i
  - inositol-phosphate-biosynthesis
  - l-arginine-biosynthesis-i
  - l-arginine-degradation-iv
  - l-arginine-degradation-v
  - l-histidine-biosynthesis
  - l-lysine-biosynthesis-i
  - l-ornithine-biosynthesis-i
  - mevalonate-pathway
  - phenylethylamine-degradation-i
  - phosphatidylcholine-biosynthesis-i
  - phosphatidylethanolamine-biosynthesis-i
  - phosphatidylinositol-phosphate-biosynthesis
  - phospholipid-biosynthesis
  - ppgpp-metabolism
  - pyrimidine-ribonucleosides-degradation
  - tetrahydromonapterin-biosynthesis
  - tetrahydromonapterin-biosynthesis-escherichia-coli
  - thiamin-diphosphate-biosynthesis-escherichia-coli
  - thiamine-diphosphate-biosynthesis-i
  - udp-n-acetylglucosamine-biosynthesis
  - ump-biosynthesis-i
  - utp-and-ctp-de-novo-biosynthesis
  finding_ids:
  - issue-1087
  ownership_note: M5 causal curation
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1088
  description: Recover specific support behind generic UniProt assertions
  target_ids:
  - dolichyl-glucosyl-phosphate-biosynthesis
  - dolichyl-phosphate-d-mannose-biosynthesis
  - ergosterol-biosynthesis-i
  - inositol-phosphate-biosynthesis
  - l-histidine-biosynthesis
  - mevalonate-pathway
  - phospholipid-biosynthesis
  - trans-trans-farnesyl-diphosphate-biosynthesis
  - xylose-metabolism
  - zymosterol-biosynthesis
  finding_ids:
  - issue-1088
  ownership_note: M5 causal curation
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1089
  description: Reconcile replay locations with the records identified by their references
  target_ids:
  - d-galactarate-degradation-i
  - glycine-cleavage
  - l-methionine-biosynthesis-i
  - l-rhamnose-degradation-i
  - lipoate-biosynthesis-and-incorporation-i
  - nitrate-reduction-i-denitrification
  - quinate-degradation-ii
  - s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii
  - threonine-degradation
  - triglyceride-biosynthesis
  - uracil-degradation-iii
  finding_ids:
  - issue-1089
  ownership_note: M5 causal curation
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1090
  description: Check whether each cited assay supports the stated participant and
    reaction direction
  target_ids:
  - 2-phenylethanol-biosynthesis
  - 3-oxoadipate-degradation
  - allantoin-degradation-to-glyoxylate-i
  - benzoyl-coa-degradation-i-aerobic
  - ectoine-biosynthesis
  - ethanolamine-utilization
  - gallate-degradation-ii
  - homocysteine-and-cysteine-interconversion
  - l-histidine-biosynthesis
  - l-homoserine-biosynthesis
  - l-lysine-biosynthesis-iv
  - l-proline-biosynthesis-i-from-l-glutamate
  - l-threonine-degradation-iii
  - methanogenesis-from-acetate
  - mycobacterium-sulfate-assimilation
  - nad-phosphorylation-and-dephosphorylation
  - nad-salvage-pathway-iv-from-nicotinamide-riboside
  - pentose-phosphate-pathway-non-oxidative-branch-i
  - peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways
  - phosphatidylinositol-phosphate-biosynthesis
  - sphingolipid-biosynthesis-yeast
  - tetrapyrrole-biosynthesis
  - thiamine-diphosphate-biosynthesis-i
  finding_ids:
  - issue-1090
  ownership_note: M5 causal curation
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
- action_id: follow-1091
  description: Check which construct and preparation each endpoint qualifier actually
    describes
  target_ids:
  - 2-3-dihydroxybenzoate-biosynthesis
  - 2-methylcitrate-cycle-i
  - 4-aminobenzoate-biosynthesis-i
  - 5-aminoimidazole-ribonucleotide-biosynthesis-i
  - 5-aminoimidazole-ribonucleotide-biosynthesis-ii
  - 6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i
  - acetoacetate-degradation
  - adenine-and-adenosine-salvage-i
  - adenine-and-adenosine-salvage-i-escherichia-coli
  - adenine-and-adenosine-salvage-iii
  - aspartate-biosynthesis
  - bacillibactin-biosynthesis
  - biotin-biosynthesis-i
  - dicarboxylate-hydroxybutyrate-cycle
  - entner-doudoroff-pathway
  - ergosterol-biosynthesis-i
  - ethanol-degradation
  - ethylene-glycol-degradation
  - fructoselysine-catabolic-process
  - gluconeogenesis-i
  - glycolysis-i-from-glucose-6-phosphate
  - guanine-and-guanosine-salvage
  - heme-biosynthesis-i-aerobic
  - homogentisate-degradation
  - hydroxypropionate-hydroxybutyrate-cycle
  - isoleucine-degradation
  - l-arabinose-degradation-i
  - l-arginine-biosynthesis-ii-acetyl-cycle
  - l-arginine-degradation-v
  - l-cysteine-biosynthesis-iii-from-l-homocysteine
  - l-fucose-degradation-i
  - l-lysine-biosynthesis-iv
  - l-ornithine-biosynthesis-i
  - l-proline-degradation
  - l-threonine-degradation-iii
  - leucine-degradation
  - lipid-iva-biosynthesis
  - methanogenesis-from-acetate
  - methionine-salvage-pathway
  - methylthiopropanoate-degradation-i
  - nad-phosphorylation-and-dephosphorylation
  - phenylethylamine-degradation-i
  - phosphatidylethanolamine-biosynthesis-i
  - phospholipid-biosynthesis
  - pyrimidine-deoxyribonucleosides-degradation
  - pyrimidine-ribonucleosides-degradation
  - staphyloferrin-a-biosynthesis
  - staphyloferrin-b-biosynthesis
  - sulfate-activation-for-sulfonation
  - sulfoquinovose-degradation-ii
  - tetrahydrofolate-biosynthesis
  - tetrahydromonapterin-biosynthesis
  - tetrahydromonapterin-biosynthesis-escherichia-coli
  - thiamine-diphosphate-biosynthesis-i
  - udp-n-acetylglucosamine-biosynthesis
  - utp-and-ctp-de-novo-biosynthesis
  - xylose-metabolism
  - zymosterol-biosynthesis
  finding_ids:
  - issue-1091
  ownership_note: M5 causal curation
  acceptance_checks:
  - Verify the retained original and document a reproducible source locator.
  - Validate any correction and preserve historical evidence and review lineage.
limitations:
- No fresh primary literature review or scientific status renewal. Source-dependent
  findings require verification before changing the remaining claims.
- The code and merge reports end with specialized coverage lines for 57 files and
  five records. Neither has a REVIEWED footer. They were assessed separately.
- The existing 846 reviews passed the shared checker. An ignored-file-inclusive search
  found no competing pr1024 keys. The prose reports have no structured predecessors.
- The first vendored check rejected the disabled push URL. Its retry and remote CI
  are separate release checks outside this observation.
```
