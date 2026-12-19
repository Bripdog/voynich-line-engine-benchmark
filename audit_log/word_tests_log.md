# Voynich word tests log (Tests #1–#34, Rounds 3–24)

Corpus: ZL3b-n.txt (Zandbergen-Landini IVTFF EVA transcription of Yale Beinecke MS 408), parsed into a line table (38,718 readable tokens). Output file names below refer to the per-test result files produced during the investigation.
Verdicts are from the reported test results. Round 1 Test #1 verdict is the drafted PARTIAL as recorded when Test #1 was delivered.

| # | Word | Round 1 guess | Round 1 key stats | R1 verdict | Round 2 guess | Round 2 key stats | R2 verdict | Round 3 |
|---|------|---------------|-------------------|-----------|---------------|-------------------|-----------|---------|
| 1 | qokain | water / bath / liquid (Biological) | 279 total, 0 labels; Biological 25.13/1000 vs rest OR 6.98, page-perm p 0.0002; 42.7% outside Biological; follows -y/-dy 87.1% like other qo- words | PARTIAL | prefixed form of okain, shared stem kain, same right-hand followers | qokain 279, okain 141, kain 43; follower cosine 0.652, perm p 0.003; but qokaiin cosine 0.674; page corr Recipes r +0.78 (p 0.0004), Biological r +0.25 (p 0.30) | PARTIAL | pending |
| 2 | otaiin | star / celestial body / degree (Astro/Zodiac) | 155 total (2 labels); Astronomical 0; Astro+Zodiac OR 1.60, page-perm p 0.143; 51% in Recipes; under-represented on Recipes star-marked Line 1 | FAIL | unprefixed stem of qotaiin, shifts by Quire 20 C0/C1 register | otaiin 155, qotaiin 79, taiin 45; follower cosine 0.226 (perm p 0.09), closer to aiin/okaiin/otain; both forms C0-heavy (C0>C1 p < 1e-5); Recipes page corr r +0.46 (p 0.028) | FAIL | — |
| 3 | chol | leaf / herb / foliage (Herbal) | 395 total; Herbal A 27.15 vs Herbal B 2.89/1000 (OR 9.20); Currier A 24.00 vs B 4.13/1000; 2/1164 labels | FAIL | Currier A counterpart of Currier B chedy / ol | rank #2 in A (chedy #1, ol #2 in B); chol chol obs/exp 3.47 vs 0.87 for chedy/ol; after chol d- 25.6% vs chedy 7.8%, ol 5.2%; line-final 0.7% | FAIL | — |
| 4 | daiin | this / from / of / the (language-wide particle) | 849 total; section rates 9.30-48.41/1000; Currier A 43.40 vs B 13.07/1000; daiin daiin 11 times; H(next) 8.21 | PARTIAL | clause/list-boundary separator (punctuation) | Currier A line-final 20.6%, Currier B line-initial 29.2%; boundary MI p 0.67 (also chedy/chol); word-level neighbour MI p 0.018 (dependent) | FAIL | — |
| 5 | ol | in / of / the (preposition / article) | 561 total, 0 labels; 22-fold section spread, Biological 34.72/1000; line-final 42 (7.5%); ol ol 9 times; H(next) 7.35 | PARTIAL | detached prefix / compound linker (ol + X also glued as olX) | 518 bigrams; glued overlap 59.8% token / 33.7% type; random-word null 33.4%, p 0.001; but s 71.7%, l 74.9%, o 77.9% overlap; page corr r +0.82 | PARTIAL | — |
| 6 | chedy | boil / heat / mix (Currier B action verb) | 507 total; Currier B 20.75 vs A 0.09/1000; Recipes 18.27, Herbal B 18.77, Biological 28.90/1000; chedy chedy 10 times | FAIL | mid-body linker locked to [-l/-r/-n] -> chedy -> [qo-], low burstiness | frame 27.3% vs 8.8% baseline, but independent expectation 26.8%; right qo- 41.2% vs 40.6% regardless of left; shedy frame 36.0%; dispersion rank 2/20 among top words | PARTIAL | — |
| 7 | pchedy | Take / Recipe (medical paragraph opener) | 36 total; L1_W1 only 5/36 (2 in Recipes); Recipes 11/13 mid-line on Line 1; Biological 15 > Recipes 13 | FAIL | orthographic Line-1 decorative ascender variant of chedy | left -y/-dy 68.2% vs chedy 29.0% (p 0.0003); right qo- 36.4% vs 40.5% (p 0.39), class cosine 0.970; covers at most ~26% of chedy Line-1 shortfall | FAIL | — |
| 8 | dar | give / add (Latin da/dare recipe imperative) | 323 total; Recipes lowest 4.06/1000, page-perm p 0.996; 5 labels; dar dar 3 times; followers like other -r words | FAIL | cross-dialect A+B general relator | rate ratio A/B 1.10; line-final 27.0% A vs 7.9% B (p < 0.0001); left -y/-dy 33% vs 56% (p 0.001); positional TVD 0.207, least stable of 18 common words | FAIL | — |
| 9 | okal | jar / vessel / root (Pharma jar/root or Zodiac label) | 156 total (7 labels); Pharma OR 0.51 (perm p 0.928); Zodiac OR 1.46 (perm p 0.188); 0/241 Pharma labels; 4 Zodiac labels | FAIL | unprefixed post-consonant / label stem of qokal | qokal 197; follower cosine 0.543 (perm p 0.001) but qokain 0.547; page corr ~0; Quire 20 okal C0-leaning, qokal C1-leaning; left -l/-r/-n 64% vs 21% | PARTIAL | — |
| 10 | shedy | grammatical twin of chedy (boiled / infused) | ratio shedy/(shedy+chedy): Bio 0.543, Recipes B 0.369, Herbal B 0.356; Recipes Line 1 shedy peak, chedy avoids; neighbour classifier AUC ~0.49-0.55 | PARTIAL | Line-1 / C1-register variant of chedy (macro AUC > 0.65) | follower cosine 0.753 (perm p 0.107), qokeedy 0.756; macro AUC all Currier B 0.656 [0.614, 0.701], Recipes 0.635, Biological 0.598 | PARTIAL | — |

## Round 3

### Round 3 Test #1 — qokain
- Guess: productive qo- vs o- left-boundary rule.
- 32 qualifying Currier B qoX/oX pairs (both >= 15).
- Fleet held-out 5-fold folio-grouped CV AUC 0.706, 95% CI [0.689, 0.727] (bar >= 0.78, CI > 0.74): missed.
- qokain/okain in-pair held-out AUC 0.704 [0.634, 0.736]; zero-shot cross-stem AUC 0.748 [0.688, 0.806] (bar >= 0.78): missed.
- Share of non-initial qoX preceded by -y/-dy: qokain 79.2% vs fleet excl. kain 79.7% (-0.5 pp, within +/-5).
- Conditional P(qo | prev -y/-dy): kain pair 82.2% vs fleet 67.3% (+14.9 pp).
- Fleet: qoX after -y/-dy 73.6% vs oX 38.1%; qoX after -l/-r/-n 15.6% vs oX 53.3%.
- Verdict: PARTIAL. Output: results_phase18_r3_test1.txt

### Brian's preregistered guess — qokain = "ingredient / water / mixture"
- Body rates per 1,000: Biological 25.64 (160), Recipes 8.80 (102), Pharmaceutical 0.43 (1), Herbal A 0.13 (1), Herbal B 1.73 (6), Astronomical 0, Zodiac 0, Cosmological 0.50 (1), Text-only 3.50 (8).
- Pharmaceutical labels: qokain 0/241 (qo-initial 0/241). All labels: qokain 0/1,164.
- Wet (Bio+Recipes+Pharma) 263/20,132 vs dry (Herbal A/B+Astro+Zodiac) 7/13,103: OR 23.16, Fisher p 8.8e-48. Siblings also wet-enriched: qokeedy OR 15.01, qokal 7.60, qokeey 6.33, qokaiin 3.96, qokedy 3.49.
- Recipe paragraphs f103-f116 (285): qokain in 60 (21.1%); 45 once, 13 at 2-5x, 2 at 6+x; random-spread expected coverage 79.1. Comparators: qokaiin 28.8%, qokeedy 28.4%, qokeey 27.7%, chedy 42.1%, ol 32.6%, daiin 30.2%.
- Decisive sibling test: Bio+Recipes share qokain 93.9%, qokeedy 92.5%, qokedy 79.3%, qokeey 79.2%, qokal 78.9%, qokaiin 77.7%. Pharma per 1k: 0.43, 0.00, 0.43, 9.11, 1.30, 0.87. After -y/-dy: 78.0% vs 72.5-86.5%. Section-profile cosine vs qokain 0.840-0.985 (qokeedy 0.984).
- Verdict: FAIL (prediction 1 partial, 2 fail, 3 fail). Output: results_phase18_brian_qokain.txt; script: phase18_brian_qokain_mixture.py

### Round 3 Test #2 — otaiin
- Guess: Quire 20 C0 neighborhood anchor; otaiin's +-2 neighbors (excluding otaiin) predict C0 vs C1 on held-out Quire 20 folios at AUC >= 0.70 (95% CI > 0.60) and beat a random-word +-2 window baseline.
- C0/C1 split = Phase 16 (C0: 13 pages; C1: 10 pages). otaiin in Quire 20 Recipes: 77 (C0 61, C1 16) on 10 folios.
- Classifier: closed-form Multinomial Naive Bayes (Laplace), 5-fold folio-grouped CV, 200 folio-bootstrap resamples, 50 random-window draws.
- Held-out AUC 0.573 (assignments 0.549-0.584), 95% CI [0.422, 0.985]: AUC bar NOT met, CI bar NOT met.
- Random-word baseline mean AUC 0.507 (sd 0.095; 11/50 draws >= 0.573); class-matched baseline 0.476: beats baseline mean, but not distinguishable from it.
- Neighbors: C0 qokaiin x9, aiin x7, otal/okaiin x6, <SELF> x6; C1 shedy x6, qokedy/al/oteedy/qokeey/okar/chol x2.
- Verdict: FAIL (1/3 bar conditions met). Output: results_phase18_r3_test2.txt; script: phase18_r3_test2_otaiin.py

### Round 3 Test #3 — chol
- Guess: Currier A exact-word reduplication law; top 20 Currier A words repeat back-to-back at > 2x the Currier B obs/exp rate, p < 0.01.
- Expected repeats = within-folio unigram independence (dialect-level shown as sensitivity).
- Overall: Currier A 95 repeats / 9,636 pairs (9.86 per 1,000), obs/exp 0.56; Currier B 195 / 21,088 (9.25 per 1,000), obs/exp 0.91. OR 1.07, Fisher one-sided p 0.324.
- Top 20 pooled obs/exp: A 60/79.05 = 0.759; B 105/111.35 = 0.943; ratio A/B 0.80 (dialect-level 0.89). Mann-Whitney one-sided p 0.734; per-word permutation p 0.741; page permutation p 0.727.
- chol: obs/exp 2.38 (within-folio), 4.14 (dialect) in Currier A; chol chol 24 pairs (A 23, B 1), 20 in Herbal A, 22 mid-line, 2 line-initial; preceded by -l/-r/-n 54.5% vs 65.0% for single chol (p 0.447).
- Verdict: FAIL (0/3 bar conditions met). chol chol is word-specific, not a Currier A rule. Output: results_phase18_r3_test3.txt; script: phase18_r3_test3_chol.py

### Round 3 Test #4 — daiin
- Guess: class-wide Currier A-final <-> B-initial/interior flip across common d- / -aiin words (>= 30 in both A and B); >= 75% shift more line-final in A, p < 0.01, and daiin is the #1 flipper.
- Primary list (12 words): saiin, dair, dain, daiin, dar, dal, aiin, dy, dol, otaiin, okaiin, dam.
- More line-final in A: 11/12 = 91.7% raw and baseline-adjusted; sign-test p 0.0032. Non-class baseline words: 5/27 = 18.5% adjusted; class-label permutation p 0.0002.
- More line-initial in B: only 6/12 = 50.0%.
- daiin rank: #4 by combined flip score (saiin +40.7, dair +39.1, dain +31.1, daiin +28.9 pp); #5 by TVD (saiin 0.342, dair 0.326, dar 0.202, dain 0.171, daiin 0.167).
- Secondary >= 15 list (18 words): 16/18 = 88.9%, sign p 0.0007; daiin #5 by flip score, #8 by TVD.
- Verdict: PARTIAL (class-wide A-final shift met; daiin #1 flipper not met). Output: results_phase18_r3_test4.txt; script: phase18_r3_test4_daiin.py

### Brian's preregistered guess — otaiin = demonstrative / case-inflected form of daiin (Currier B counterpart of A daiin)
- Rates per 1,000 (otaiin / daiin): Currier A 2.76 / 44.43; Currier B 4.66 / 13.21; Quire 20 7.11 / 11.07; Q20 C0 10.46 / 12.17; Q20 C1 3.20 / 9.80; Biological 1.92 / 12.98. Combined otaiin+daiin: A 47.19 -> B 17.87.
- Correlation otaiin vs daiin: 23 Currier B Recipes pages r +0.307 (p 0.156); 83 Currier B pages r -0.088 (p 0.433); 12 Recipes folios r +0.378 (p 0.234); 41 B folios r -0.225 (p 0.163). otaiin vs okaiin positive (Recipes pages +0.437, p 0.035).
- Follower cosine, otaiin B: daiin A 0.128, daiin B 0.331, okaiin 0.410, qokaiin 0.449, aiin 0.467 (vs daiin A perm p 0.0005).
- Position: otaiin B line-initial 1.8% vs daiin A 12.4%, daiin B 29.2%, okaiin 5.3%; position TVD to daiin A 0.251, daiin B 0.296, okaiin 0.035. Left -l/-r/-n: otaiin 54.6%, daiin A 55.4%, okaiin 62.1%, daiin B 28.5%.
- Verdict: FAIL (pred. 1 fail, 2 fail, 3 mixed, 4 paradigm member like okaiin). Output: results_phase18_brian_otaiin.txt; script: phase18_brian_otaiin_daiin.py

### Round 3 Test #5 — ol
- Guess: true detachable prefix; glued olX followers match standalone X at cosine > 0.70 (p < 0.01), better than mismatched stems and better than ol itself.
- Top 10 olX/X (olX>=15, X>=15): oly/y 61/306, olaiin/aiin 52/504, olkeedy/keedy 45/62, olchedy/chedy 39/507, olkeey/keey 38/56, olkain/kain 34/43, olkaiin/kaiin 31/79, oldy/dy 30/275, olor/or 30/390, olkedy/kedy 26/47. (17 qualifying pairs total.)
- Full-word mean cos: olX~X 0.209; olX~ol 0.205 (4/10 pairs, p 0.45); mismatched 0.144 (p 0.018); same-ending 0.133 (p 0.026).
- Prefix-class mean cos: olX~X 0.861; olX~ol 0.738 (7/10, p 0.044); mismatched 0.738 (p 0.0002); same-ending 0.798 (p 0.017).
- Verdict: PARTIAL. Output: results_phase18_r3_test5.txt; script: phase18_r3_test5_ol.py

### Round 3 Test #6 — chedy
- Guess: section-invariant Currier B backbone; left-ending and right-prefix profiles identical across Biological, Recipes, Herbal B (all pairwise cosines > 0.95, permutation p > 0.05).
- chedy counts: Biological 184, Recipes 198, Herbal B 65.
- Left-ending: -l/-r/-n Bio 72.6%, Rec 65.6%, HB 56.9%. Cosines Bio-Rec 0.996, Bio-HB 0.972, Rec-HB 0.988; permutation p 0.0915. Left side met.
- Right-prefix: qo- after chedy Bio 49.7%, Rec 41.2%, HB 16.1%. Cosines Bio-Rec 0.979, Bio-HB 0.717, Rec-HB 0.792; permutation p 0.0005. Right side not met.
- Specificity: only daiin of the top 10 Currier B words passes both sides; chedy ranks #5/10 on left stability and #7/10 on right stability.
- Verdict: PARTIAL (left side met, right side not). Output: results_phase18_r3_test6.txt; script: phase18_r3_test6_chedy.py

### Round 3 Test #7 — pchedy
- Guess: universal p- gallows-prefix switch; non-initial pX follows -y/-dy > 60% (p < 0.001 vs bare X), right-hand prefix-class cosine pX~X > 0.90 and beats mismatched p < 0.05.
- 20 qualifying pairs (pX >= 5, X >= 20): pchedy 36, pol 19, pchor 12, pchedar 11, pcheol 11, pchdy 10, pchey 8, polaiin 8, por 8, paiin 7, polchedy 7, par 6, pchody 6, pchol 6, pchedal 5, pcheody 5, pcheor 5, pchodaiin 5, podaiin 5, psheody 5.
- Left flip pooled: non-initial pX 51/73 = 69.9% -y/-dy vs bare X 21.7%; OR 8.27, Fisher p 4.4e-18. 15/18 pairs shift toward -y/-dy. All 174 pX with existing X: 63.2% vs 26.2%. Qualifying pX line-initial 60.0% vs bare X 3.4%.
- Right side: pooled prefix-class cosine 0.982 (> 0.90) but mismatched pooled null mean 0.973, p 0.083 (not < 0.05). Mean per-pair cosine 0.835 vs null 0.683, p 0.001.
- Verdict: PARTIAL (left flip met; right preservation pooled cosine met but stem-specificity vs mismatched not met). Output: results_phase18_r3_test7.txt; script: phase18_r3_test7_pchedy.py

### Round 3 Test #8 — dar
- Guess: Currier A -ar line-final terminator; -ar class more line-final than non--ar at p < 0.001, >= 75% of common -ar words above baseline, and dar/-ar more enriched at line-end on short lines (<= 7 tokens) after length control.
- Currier A non-label: -ar words 80/530 = 15.1% line-final vs non--ar 1477/10701 = 13.8%; OR 1.12, one-sided p 0.217. Excluding dar: 12.3%.
- Common -ar words (>= 15 in A): dar 27.6%, ar 15.1%, char 0.0%, chear 4.5%, sar 25.0%, qokar 0.0%; 3/6 = 50% above the 13.9% baseline.
- Short vs long lines: dar line-final 40.0% short vs 23.3% long, but length-normalised enrichment 2.25 vs 2.34; OR vs other words 2.82 vs 2.75, interaction p 0.479. -ar class OR 1.17 vs 1.16, p 0.480.
- Verdict: FAIL (0 of the bar conditions met; dar's line-final spike is word-specific). Output: results_phase18_r3_test8.txt; script: phase18_r3_test8_dar.py

### Round 3 Test #9 — okal
- Guess: held-out left-boundary + register switch predicting okal vs qokal on held-out folios at AUC >= 0.78, 95% CI > 0.72.
- Non-label counts: all manuscript okal 149, qokal 194 (59 folios); Currier B okal 104, qokal 171 (37 folios). Labels excluded: okal 7, qokal 3.
- All manuscript held-out 5-fold folio CV AUC: (a) preceding word 0.719 [0.655, 0.772]; (b) section + PC1 0.706 [0.630, 0.780]; (c) combined 0.791 [0.722, 0.846].
- Currier B held-out AUC: (a) 0.675 [0.609, 0.737]; (b) 0.694 [0.600, 0.768]; (c) combined 0.745 [0.659, 0.819].
- Verdict: PARTIAL. All-manuscript combined passes (CI lower 0.722, thin margin); Currier B combined fails both bars. Output: results_phase18_r3_test9.txt; script: phase18_r3_test9_okal.py

### Round 3 Test #10 — shedy
- Guess: combined macro-structure (Line 1, line position, folio register PC1, section) + local boundary features predicts shedy vs chedy on held-out 5-fold folio CV at AUC >= 0.70, 95% CI > 0.66.
- Currier B non-label: shedy 423, chedy 497 (41 folios). Quire 20 Recipes: 116 / 198. Biological: 218 / 184.
- All Currier B held-out AUC: (a) macro 0.659 [0.613, 0.701]; (b) local 0.591 [0.556, 0.626]; (c) combined 0.661 [0.610, 0.703].
- Quire 20 Recipes: macro 0.627, local 0.524, combined 0.627 [0.585, 0.685]. Biological: macro 0.593, local 0.519, combined 0.575 [0.534, 0.637].
- Verdict: PARTIAL. Combined all-Currier-B AUC 0.661 misses 0.70 and CI lower 0.610 misses 0.66; above chance, driven by macro features. Output: results_phase18_r3_test10.txt; script: phase18_r3_test10_shedy.py

### Brian's preregistered guess — otaiin / okaiin = paired polarity / binary condition modifiers
- Whole manuscript: otaiin 155, okaiin 216. Adjacent otaiin okaiin 1, okaiin otaiin 7; within 2 tokens 11; lines with both 16; paragraphs with both 30.
- Adjacent pairs 8 vs permutation expected 2.24 (p 0.001); within-2 11 vs 4.20 (p 0.002); lines with both 16 vs 11.27 (p 0.082). Quire 20: adjacent 5 vs 1.53 (p 0.015); lines with both 9 vs 7.24 (p 0.284).
- Order on lines with both: whole manuscript otaiin first 4 vs okaiin first 12 (corrected binomial p 0.077); Quire 20 0 vs 9 (corrected p 0.0039). Printed p = 1.000 in the output was a script bug; correction appended to results.
- ot/(ot+ok) body: Zodiac 0.69, Biological 0.29, Q20 C0 0.48, Q20 C1 0.33, Herbal A 0.48, Herbal B 0.21; heterogeneity p ~ 0.012. Labels: otaiin 2, okaiin 5.
- Fleet pooled ot/(ot+ok) varies by section (p 5.9e-13); ot-/ok- neighbor class cosines 0.89-0.999.
- Correlations otaiin vs okaiin: Quire 20 pages r +0.437 (p 0.033); Zodiac+Astro pages r +0.778 (p 0.003); whole manuscript folios r +0.260 (p 0.008). Positive, not complementary.
- Verdict: FAIL as paired polarity (prediction 1 partial, 2 weak, 3 fail). Runtime 98 s, over the 5 s target. Output: results_phase18_brian_otaiin_okaiin.txt; script: phase18_brian_otaiin_okaiin_polarity.py

### Brian's Test #4 — chedy / shedy = core processing action (wash / soak / steep / purge)
- Quire 20 paragraph coverage (285 paragraphs): chedy 42.1%, shedy 26.7%, either 57.2% (Poisson-null 61.1%); qokain 21.1%. Only 2 paragraphs start with a '*' code. C0 either 48.3%, C1 either 71.2%. Biological either 89.5% (86 paragraphs).
- Pharmaceutical: chedy 1, shedy 1 of 2,306 body tokens; 0/241 Pharma labels.
- Adjacency, all Currier B: qo- -> chedy 131 (obs/exp 1.48) vs chedy -> qo- 187 (2.26); qo- -> shedy 108 (1.44) vs shedy -> qo- 200 (2.77).
- Order: Quire 20 paragraphs with both (33): shedy first 26 vs chedy first 7 (p 0.001); Biological (56): 32 vs 24 (p 0.35). Same-line co-occurrence at/below chance (74 vs 78.9); adjacency below chance (10 vs 20.3).
- Burstiness Fano: chedy 2.70, shedy 3.30, ol 2.89, qokain 3.88, qokeedy 4.06; section ratio chedy 2.94, shedy 3.49 (lowest).
- Verdict: FAIL as core processing verb; partial for Quire 20 shedy-before-chedy order. Output: results_phase18_brian_test4_chedy_shedy.txt; script: phase18_brian_test4_chedy_shedy.py

## Brian's Test #5 — Paragraph-initial gallows (p-, t-, k-, f- in Quire 20) = recipe header / indication classifiers (2026-12-18)
- Script: phase18_brian_test5_gallows_headers.py; results: results_phase18_brian_test5_gallows_headers.txt (~3-4 s runtime)
- 285 Quire 20 paragraphs (23 page-top). Strict first letter: p- 154 (54.0%), t- 61 (21.4%), k- 20 (7.0%), f- 15 (5.3%), non-gallows 35 (12.3%). Contains-gallows: p- 157, t- 64, k- 29, f- 16, no-gallows 18, ckh 1. Bench-gallows-initial: none.
- Page-top vs non-top: gallows-initial 91.3% vs 87.4% (p 0.44); k- 21.7% vs 5.7%, f- 17.4% vs 4.2% enriched at page top; p- 39.1% vs 55.3%.
- Opening class x C0/C1: strict all p_perm 0.027, V 0.20; strict non-top p_perm 0.0005, V 0.27; contains all 0.0085, V 0.23; contains non-top 0.0015, V 0.26. Held-out folio CV AUC 0.339-0.398 (below chance).
- Body words vs opening class: BH q<0.05 for 0/50 words (both definitions); length KW strict p~0.029 (non-top 0.163), contains p~0.217. Multinomial body classifier: balanced acc 0.250, macro AUC 0.506, perm p 0.12 (contains 0.248 / 0.490).
- VERDICT: FAIL.

## Brian's Test #6 — ol = true pre-nominal determiner / preposition ("the / in / of") across Currier A and B (2026-12-18)
- Script: phase18_brian_test6_ol_determiner.py; results: results_phase18_brian_test6_ol_determiner.txt (~2.4 s)
- ol: 531 tokens (A 106, B 423).
- Line-final: A 4.7% (baseline 13.7%, p 0.004; daiin 20.6%); B 8.7% (baseline 10.6%, p 0.23; daiin 8.5%); overall 7.9% (baseline 11.7%). Paragraph-final 0-0.2%.
- Right-neighbor entropy: A 6.12 bits vs generic 6.25 (pct 12.6); B 6.92 vs 7.61 (pct 0); overall 7.27 vs 7.95 (pct 0). B: top-7 structural right neighbors 17.6% vs 9.8% baseline; k- followers 14.5% vs 3.3%.
- Rate per 1k: A 9.4, B 18.3 (ratio 1.94, p 8.7e-11); Biological 35.4; Herbal A 7.5; Pharma 18.2; Herbal B 10.4; Q20 C0 8.7, C1 12.4.
- ol ol: 9/489 = 1.8% (expected 1.6%). Left neighbor -l/-r/-n 64.8% (baseline ~48%), -y/-dy 20.7%.
- Glued: olX exists for 59.9% of ol X bigrams (A 51.5%, B 62.4%); controls or 51.1%, ar 35.4%, chol 26.0%.
- VERDICT: FAIL.

## Round 4 - Test #7 — ol- fusion (olshedy/olchedy/olkedy/olXdy): inherits -dy -> qo- right-lock? blocks 'ol olXdy'? (2026-12-18)
- Script: phase18_r4_test7_ol_fusion.py; results: results_phase18_r4_test7_ol_fusion.txt (~0.7 s)
- Right qo- (Currier B, pooled matched olXdy): fused 66/176 = 37.5%, split 30/82 = 36.6%, bare 616/1609 = 38.3% (fused vs bare p 0.87; fused vs split p 1). Four stems: 42.2% / 36.4% / 43.6%. Whole MS: 36.7% / 34.9% / 36.3%.
- Double-ol (Currier B): ol before fused olXdy 2/210 vs 4.7% before bare Xdy stems, obs/exp 0.20, p 0.005; four stems 0/120 (exp 6.9); any olX 20/748 = 2.7% vs 3.4% (obs/exp 0.79, p 0.36) -> no blocking for general olX.
- Left neighbor (Currier B): -l/-r/-n before fused four-stem olXdy 53.3% vs standalone ol 68.0% (p 0.0046) vs bare 66.7% (p 0.0044); fused left -y/-dy 38.3%.
- Line position (Currier B pooled olXdy): line-final fused 20.4%, split 3.5%, bare 9.6% (p 9e-06).
- VERDICT: PARTIAL.

## Round 4 - Test #8 — qo- and ok-/ot-: sequential stages or alternative branches? (2026-12-18)
- Script: phase18_r4_test8_qo_vs_okot.py; results: results_phase18_r4_test8_qo_vs_okot.txt (~1.2 s)
- Same-line co-occurrence both-lines obs/exp: Q20 C0 305/296 = 1.03 (shuffle 1.05, p 0.004); all Q20 1.02; Bio 1.01; Currier B 1.00. No repulsion. Per-line count r mildly negative (C0 -0.11).
- Adjacency C0: qo->ok/ot 133 (obs/exp 1.15), ok/ot->qo 130 (1.12). Currier B: 1.17 (p 0.0006) vs 0.96.
- Order on both-lines, first qo- before first ok/ot-: C0 163 vs 142 (p 0.25); all Q20 328 vs 284 (p 0.082); Bio 233 vs 79; Currier B 721 vs 463. Pairwise C0 644 vs 515 (p 0.0002).
- Mean line position C0: sh 0.407, qo 0.505, ch 0.521, ok 0.526, ot 0.592.
- VERDICT: NEITHER / MIXED; PARTIAL. Branching rejected; strict chain not supported.

## Round 4 - Test #9 — line-terminal sink words (-am, -ol, -or, -y, daiin; o- words -aiin -> -am) as clause/template closers (2026-12-18)
- Script: phase18_r4_test9_line_sinks.py; results: results_phase18_r4_test9_line_sinks.txt (~1.2 s). Biological = Biological section in Currier B.
- Line-final (Currier B, baseline 10.6%): -am 80.0%, -m 80.5%, -om 87.2%; -ol 7.0%, -or 8.2%, -ar 5.6%, -al 11.0%, -y 10.0%, -dy 8.4%; otam 63.2%, okam 75.0%, dam 70.3%, daiin 8.5%. Currier A: -m 51.5% (baseline 13.7%), daiin 20.6%.
- Paragraph-final vs other line-final tokens, -m share: Quire 20 8.9% vs 28.4%; Currier B 8.2% vs 20.4%.
- o- shift (Currier B): ot- -am interior 1.2% vs line-final 26.8%; -aiin 10.0% vs 5.4%; -ar 11.2% vs 3.4%. otam/okam line-final 67.7% vs otaiin/okaiin 5.8% (OR 32.9, p 3e-25).
- Transitions: predecessor qo- before line-final vs mid-line, B 16.9% vs 18.7%; ok-/ot- 15.1% vs 11.9%. qo- before line-final -m 12.2% vs other line-final 18.0%.
- VERDICT: PARTIAL.

## Test #10 — true paragraph-final closers + cross-line-wrap continuity (2026-12-18)
- Script: phase18_r4_test10_para_closers_and_wraps.py; results: results_phase18_r4_test10_para_closers.txt (~0.3 s)
- Part A (Quire 20): para-final vs non-para line-final vs interior: -y 45.6/34.8/42.4%; -edy 14.6/5.8/16.0%; -aiin 13.5/3.2/11.9%; -m 8.9/28.4/0.6%. Para-final resembles interior; no ending enriched vs interior. Top words small counts (cheody 5, alkam 3, daiin 4).
- Paragraph-final lines shorter: Quire 20 6.9 vs 11.2 tokens. -m on long vs short para-final lines: Quire 20 17.6% vs 8.3% (p 0.18); Currier B 16.1% vs 7.2% (p 0.035).
- Part B: -y/-dy -> qo- within 32.3% vs wrap 6.9% (Quire 20, wrap obs/exp 0.97). -l/-r/-n -> o-/ch-/sh- within 60.8% vs wrap 28.7% (wrap obs/exp 1.12). qo-/ok-ot across wraps at or below expectation.
- VERDICT: Part A no distinct paragraph closer; margin explanation for -m plausible, not proven. Part B: slot links do not cross line breaks.

## Round 5 - Test #11 — line-initial opener grammar (2026-12-18)
- Script: phase18_r5_test11_line_openers.py; results: results_phase18_r5_test11_line_openers.txt (~1.5 s)
- Line 2+ Pos 1 vs interior (Quire 20): y- 22.5% vs 1.9%, d- 21.1% vs 2.7%, s- 15.7% vs 0.9%; ch- 3.8% vs 20.6%, qo- 7.2% vs 17.9%. Paragraph Line 1: p- 54.6%, t- 21.6%.
- Top Line 2+ openers Quire 20: daiin 48, y 30, saiin 26, sain 19, dain 18.
- Pos1->Pos2 vs interior: -y/-dy -> qo- Quire 20 29.3% vs 31.7% (p 0.47); -l/-r/-n -> o-/ch-/sh- 73.0% vs 60.4% (p 3e-07). Pos 2 ch-/sh- 41.1% vs 25.7%.
- Consecutive opener same class: Quire 20 obs/exp 0.97; Biological 0.56; Currier B 0.80; Currier A 0.47.
- VERDICT: PARTIAL.

## Round 5 - Test #12 — the -m right-margin compression / substitution test (2026-12-18)
- Script: phase18_r5_test12_m_compression.py; results: results_phase18_r5_test12_m_compression.txt (Runtime: 1.15 s)
- Stem mapping, Currier B -am types: Xaiin 41.9%, Xain 36.9%, Xal 46.2%, Xar 48.8%, Xy 68.1%; controls similar. Closest stem-twin Currier B: -al (Jaccard 0.223 vs -aiin 0.173).
- Predecessor twin, Currier B left-neighbor cosine: -ar 0.902, -al 0.891, -aiin 0.843, -ain 0.809. -aiin never the closest twin in any scope.
- Margin: -m lines vs -aiin/-ain lines, within folio: Currier B +5.20 chars (p 8.5e-05), Quire 20 +8.47 (p 0.005), Biological +3.50 (p 0.009), Currier A +1.95 (p 0.256). Final word -m 4.54 vs interior -aiin 6.02 (B).
- VERDICT: PARTIAL. -m is margin-linked and space-related in Currier B language, but -am patterns with -ar/-al, not as a shorthand for -aiin.

## Round 5 - Test #13 — line entropy & fixed positional template vs first-order Markov chain (2026-12-18)
- Script: phase18_r5_test13_template_vs_markov.py; results: results_phase18_r5_test13_template_vs_markov.txt (Runtime: 2.89 s). Line 2+ only; interior = Pos 3..N-2; 5-fold folio-grouped CV; hierarchical interpolation, smoothing by inner folio CV.
- Slot profile: Pos 1 y-/d-/s- Quire 20 59.6%, B 51.4%; Pos 2 ch-/sh- 40.1% / 37.8%; Final -m 24.7% / 19.8%. Interior Pos 3..6 nearly flat; interior slot dependence small (Quire 20 prefix Cramer V 0.072).
- Held-out bits saved, interior: position-only <= +0.005; Markov-1 prefix +0.117 (Q20), +0.164 (Bio), +0.147 (B); ending +0.020 / +0.010 / +0.020. Position added on top of Markov-1: -0.0006 to +0.0014 (threshold 0.01).
- Markov-2 vs Markov-1: -0.0012 to +0.0025 bits.
- VERDICT: MARKOV CHAIN WITH BOUNDARY RULES — FULL PASS on the decisive interior test; small caveat that interior slots are weakly non-stationary.

## Brian's Adjusted Test #13 — pinpointing the line engine's mechanism (2026-12-18)
- Script: phase18_r5_test13_adjusted.py; results: results_phase18_r5_test13_adjusted.txt (Runtime: 2.49 s)
- Test #13 headline: position-only <= +0.005 bits; Markov-1 prefix +0.117 (Q20) / +0.164 (Bio) / +0.147 (B); position added on Markov-1 <= +0.0014.
- Check 1: Pos 1 y/d/s 59.2% (Q20), Pos 2 sh/ch 40.9%. Pos -1 -m 22.1% (Q20) vs interior 0.5%, distance from interior 0.360; Pos -2 distance from interior 0.114 (Q20), 0.031 (Bio), 0.077 (B). Pos -1 -m short vs long Q20 12.6% vs 26.0%.
- Check 2 slot identity, held-out bits: position +0.0014/+0.0010/+0.0034; Markov-1 +0.1195/+0.1570/+0.1296; position added on Markov-1 -0.0001/+0.0005/+0.0011. Markov-2 lift -0.0024 to +0.0040.
- Check 3 Pos 1 -> Pos -1, folio x length permutation p: minimum 0.118 (Bio all lines >= 7); all others >= 0.18. Plain chi-square significant for Currier B incl. Line 1 (p 0.0024) but not after stratification.
- VERDICT: MARKOV GENERATOR WITH BOUNDARY RULES — FULL PASS; grille and whole-line planned unit not supported.

## Round 6 - Test #14 — character-boundary chaining (Suffix_(i-1) -> Prefix_i) vs whole-word Markov (2026-12-18)
- Script: phase18_r6_test14_boundary_vs_word.py; results: results_r6_test14_boundary_vs_word.txt (Runtime: 3.33 s). Line 2+, lines >= 5, interior Pos 3..N-2, same 5-fold folio split as Test #13.
- Part A Suffix share of backed-off Full W gain: Slot 95.9% (Q20) / 94.3% (Bio) / 88.5% (B); Prefix 95.0% / 94.3% / 87.5%. Last 1-2 chars 88-107%. Prefix_(i-1) only 22-32%.
- Extra bits Full W beyond Suffix: Slot +0.0060 (Q20) / +0.0117 (Bio) / +0.0201 (B, CI [+0.0137, +0.0269]).
- Part B Suffix share, top-100: 97.7% / 100.5% / 91.7%; full vocab: 99.6% / 100.6% / 95.9%.
- Part C same-suffix splits: Quire 20 all n.s.; Currier B -dy, -aiin, -al, -ar, -ol permutation p <= 0.003. Residuals: aiin -> ok, ol -> ch/sh/ol, chedy/shedy -> qo, ar -> aiin.
- VERDICT: PARTIAL. Boundary chaining carries most (>= 80%) of the Markov-1 gain, but pooled Currier B keeps a small significant whole-word residue (~0.02 bits).

## Round 6 - Test #14b — Currier B bare-particle ablation (2026-12-18)
- Script: phase18_r6_test15_currier_a_and_14b.py; results: results_r6_test15_currier_a_and_14b.txt (Runtime: 5.06 s, both parts)
- Slot residue (backed-off full W minus boundary): Suffix +0.0201; +bare-4 +0.0154; +bare-all +0.0122; +bare-all+chedy/shedy +0.0106; Last2 +0.0157; Last2+bare-4 +0.0109; Last2+bare-all +0.0091. All 5/5 folds positive, all CIs above 0.
- Result: bare particles explain part, not all, of the whole-word residue.

## Round 6 - Test #15 — Currier A line-engine benchmark (2026-12-18)
- daiin para-final A 10.3% vs interior 4.1%; -m para-final A 10.8% vs other line ends 11.1% (B 8.2% vs 20.4%).
- Wrap: A Suffix->Prefix CV gain within +0.0498 vs wrap -0.0015 (B +0.1483 vs -0.0047).
- Interior Markov-1 prefix gain A +0.0507 vs B +0.1476; position added -0.0011; Markov-2 lift -0.0005.
- Pos -1 TVD from interior A 0.225, Pos -2 0.059. Pos 1 -> Pos -1 A Line 2+ p 0.451 / 0.144.
- Boundary: A Suffix share 74.5% (Slot) / 69.6% (Prefix), residue +0.0189 / +0.0233; B 88.5% / 87.5%, residue +0.0201 / +0.0206.
- Result: Currier A shares the line-break reset, edge effects and Markov-with-boundaries pattern, with a weaker Markov-1 signal and a larger relative whole-word residue.

## Round 6 - Test #16 — natural language & synthetic generator calibration (2026-12-18)
- Script: phase18_r6_test16_calibration.py; results: results_r6_test16_calibration.txt (Runtime ~10 s). Corpora + sources: corpora/SOURCES.md (Pliny NH XX-XXIII Latin 41,400 tokens; Decameron Italian 35,277; Apicius 15,104 supplementary). All mapped to Currier B skeleton (2,478 lines, 23,188 slots). Same 5-fold folio CV as Test #15.
- Own-class battery, Currier B: within +0.172, across -0.003 (retention -1%), Mk1 +0.182, suffix share 88%, residue +0.021, prefix_(i-1) share 33%, Pos -1 TVD 0.223 / Pos -2 0.061.
- Currier A: within +0.043, retention -16%, Mk1 +0.053, suffix share 73%, residue +0.014, TVD 0.221 / 0.082.
- Latin wrapped: within +0.012, retention 24%, suffix share 29%. Latin clause-per-line: retention 1% (mimics reset) but within +0.011, suffix share 23%.
- Italian wrapped: Mk1 +0.118 but suffix share 27%, residue +0.086, retention 38%.
- Latin verbose cipher: within +0.006. Rugg table: Mk1 +0.72 but suffix share ~0%, prefix share 183%. Timm-Schinner: within +0.002, suffix share 10%.
- Markov boundary control: within +0.152, retention 0%, Mk1 +0.151, suffix share 99.6%, residue +0.0005, Pos -1 TVD 0.075.
- Result: only the suffix-conditioned Markov control matches B's core fingerprint; natural languages, cipher, grille and self-citation fail. Control misses B's whole-word residue and strong right-edge anomaly.

## Round 7 - Tests #17c, #17a, #17b — three residual gaps (2026-12-18)
- Script: phase18_r7_test17_three_gaps.py; results: results_r7_test17_three_gaps.txt (Runtime ~33 s). Currier B and A, Line 2+, interior Pos 3..N-2, lines >= 5, same 5-fold folio CV.
- #17c: adjacent ED<=1 enriched 1.6x (B) / 1.9x (A) vs within-folio shuffle (p 0.010). Removing ED<=1 pairs leaves 89-100% of B residue, 68-83% of A residue. Top-50 bigrams (retrained) leave 35-42% (B) / 11-18% (A). Same-prefix pairs carry residue +0.066..+0.093 vs +0.007..+0.014 otherwise. Folio-specific words do not drive residue. Verdict: lexical/collocation + same-prefix layer, not near-copy tweaking; not a tiny closed set.
- #17a: within-word MI(prefix;suffix) B 0.215, A 0.173 bits (EVA). Morphological control Prefix_(i-1) share B 6.1% own / 3.4% EVA, A 0.3% / 0.0% vs real 33.1/27.9% and 44.8/24.6%. Verdict: coupling does not close the gap (pure suffix control already sampled whole words).
- #17b: B Pos -1 prefix shift: qo 19.6->10.4%, other 19.9->30.6%, sh 8.6->3.1%; suffix -am 0.4->15.2%, -y 9.0->18.4%, -ey 12.8->4.4%. Remaining width vs len(Pos -1) rho B +0.316, A +0.258. Combined model TVD -1 0.165-0.173 (B), 0.149-0.168 (A) vs real ~0.22; residue and prefix share unchanged. Verdict: partial.

## Round 8 - Tests #18b (mechanism diagnosis) & #18a (Model 4b/4c) (2026-12-18)
- Script: phase18_r8_test18_two_channel.py; results: results_r8_test18_two_channel.txt (Runtime 18.1 s).
- #18b: same-prefix run L=2 ~shuffle (B 1.02x, A 1.06x) but L=3/4+ enriched (B 1.16x/1.11x, A 1.27x/1.69x). Lag lift B k1 1.17, k2 1.31, k3 1.23, k4 1.23, k5 1.16; wrap 1.03. Same-prefix pair tokens not shorter. Top-50 excess bigrams directional (asym B 0.744 vs 0.514 control; A 0.789 vs 0.618). Fusion B 44% vs 21% (p 0.0019), A 32% vs 38% (p 0.52). Same-prefix lift broad across suffixes.
- Verdict #18b: split-word not supported; symmetric table persistence disfavoured by directionality; pattern = multi-token prefix persistence + directional lexical bigrams, partly spacing variants in B.
- #18a (own classes): Model 4b Prefix(i-1) share B 28.2% (real 33.1%), A 31.1% (real 44.8%); residue B +0.0163 (real +0.0211), A +0.0102 (+0.0141); TVD -1 B 0.164 (0.223), A 0.179 (0.221); TVD -2 B 0.019 (0.061), A 0.035 (0.082). Model 4c residue B +0.070, A +0.041 (overshoot), suffix share B 69.9%, A 47.5%.
- Verdict #18a: neither closes all three gaps; 4b is closest.

## Round 9 - Tests #19a (line-level latent prefix mode) & #19b (optional-space rejoining) (2026-12-18)
- Script: phase18_r9_test19_mode_and_spaces.py; results: results_r9_test19_mode_and_spaces.txt (Runtime 19.3 s).
- #19a: line prefix concentration above within-folio shuffle (B Herfindahl 0.2921 vs 0.2796; A 0.3414 vs 0.3258; p 0.005). Within-line shuffle matches observed lag 2-5 rates; observed lag-1 is below within-line shuffle (B 0.1589 vs 0.1677). Pos 1 vs interior mode: B p 0.66-0.80, A p 0.084. Adjacent lines in paragraph more similar (B cosine 0.603 vs 0.544; A 0.544 vs 0.507; p 0.002). TVD -2 observed B 0.0667 / A 0.0907 vs within-line shuffle 0.0351 / 0.0461 (p 0.005).
- #19b: B residue Slot/Prefix baseline +0.0198/+0.0207; Tier1 +0.0131/+0.0156; Tier2 +0.0135/+0.0147; Tier3 +0.0112/+0.0136. A baseline +0.0184/+0.0230; Tier3 +0.0063/+0.0074.
- Verdict: line-level composition exists but Pos 1 does not set it and TVD -2 is positional; rejoining removes ~25-44% of B residue and more of A's.

## Round 10 - Test #20 (a: lag-2 cadence, b: Pos -2 shift, c: post-rejoin core, d: Model 4d closure) (2026-12-18)
- Script: phase18_r10_test20_closure_and_core.py; results: results_r10_test20_closure_and_core.txt (Runtime 42.6 s, over the 20-25 s target). Currier B and A, Line 2+, lines >= 5, same 5-fold folio CV.
- #20a: B lag-1 same-prefix 0.1589 vs within-line shuffle 0.1677; lag-2 0.1828 vs 0.1678. Top A->B->A triplets by excess: qo->sh->qo +51.1, qo->ch->qo +36.3, sh->qo->sh +29.6, ch->other->ch +20.6, ch->qo->ch +18.9. Lag-1 dip comes from ch (-94.3) and sh (-43.0) adjacent repeats. A cadence is weak (lag-2 +0.0019).
- #20a Model 4b: lag-1 minus own shuffle +0.0152 (B) / +0.0185 (A); lag-2 +0.0004 / -0.0047. A pure first-order chain gives neither the lag-1 dip nor the lag-2 spike: extra lag-2 alternation beyond first order.
- #20b: Pos -2 vs interior Pos 3..N-3, B prefix TVD 0.0724 (other +3.88, qo -2.77, sh -2.58, ot +1.75); B suffix TVD 0.0959 (ey -3.76, ar +2.03, aiin +1.97). A prefix TVD 0.1047 (d +7.70, qo -4.89, sh -3.01); A suffix TVD 0.0812 (ol -3.61, ey -3.42, aiin +2.74). Mean word length at Pos -2 = interior (B 4.96 vs 4.98; A 4.63 vs 4.59). rho(remaining width, len(Pos -2)) B +0.144, A +0.150 vs Pos -1 rho +0.316 / +0.258. Verdict: Pos -2 is a lexical/positional shift (qo-/sh- avoided, feeds Pos -1), only weakly width-sensitive.
- #20c: Tier-3 residue B +0.0112 Slot / +0.0136 Prefix; A +0.0063 / +0.0074. Top remaining B bigrams: shey qokain, qokaiin shedy, qokal shedy, shedy qokaiin, aiin okal, shedy qokedy ... (qo/sh alternation). A dominated by chol chol (17x, 14 folios).
- #20c combined ablation (full W backed off to combined context): Tier-3 + (Prefix,Suffix) + bare-all leaves B +0.0042 Slot [+0.0007,+0.0074] / +0.0014 Prefix [-0.0013,+0.0041] (n.s.); A +0.0022 [-0.0004,+0.0046] / +0.0009 [-0.0011,+0.0027] (n.s.). Prefix target closes to ~0; B Slot keeps a small +0.004. (The first ablation block in the results file subtracts the combined gain from the suffix-backed full-W gain and is not the requested quantity; use section 20c.2.)
- #20d Model 4d (paragraph tilt alpha 1.5 both dialects, Tier-3 rejoined two-channel step, optional-space split, empirical Pos -2, width x Pos -2 suffix Pos -1): matches adjacent-line cosine (B 0.6051 vs 0.6028; A 0.5318 vs 0.5442), width rho (B +0.314 vs +0.316; A +0.256 vs +0.258), TVD -2 (B 0.0701 vs 0.0607; A 0.0876 vs 0.0816), retention, Mk2.
- #20d misses: B Within +0.1035 vs +0.1719; suffix share 75.7% vs 88.4%; residue +0.0431 vs +0.0211; prefix(i-1) share 55.2% vs 33.1%; TVD -1 0.1410 vs 0.2226; lag-1 0.2029 vs 0.1589. A: suffix share 50.2% vs 73.4%; residue +0.0332 vs +0.0141; prefix share 93.5% vs 44.8%; lag-1 0.2097 vs 0.1737. Without tilt, 4d is close to 4b (B suffix share 86.1%, residue +0.0249). Paragraph tilt fitted on each paragraph's own composition raises prefix persistence and breaks the suffix channel. Neither 4d nor 4b reproduces the lag-1 dip / lag-2 spike relative to within-line shuffle.
- Verdict: closure not reached. Model 4b remains the closer overall match; 4d adds paragraph similarity, Pos -2 and width, but at the cost of the suffix-channel metrics.

## Round 11 - Test #21 (Model 4e calibration pass) (2026-12-18)
- Script: phase18_r11_test21_model4e.py; results: results_r11_test21_model4e.txt (Runtime 57.2 s). Currier B and A, same 5-fold folio CV battery; 3 simulations per variant.
- Model 4e = Model 4b on un-rejoined words + bare-particle distinction + paragraph tilt alpha 0.30 (0.20/0.40 checked) + lag-1 anti-repeat damping + Pos -2 prefix/suffix funnel + width-binned empirical Pos -1.
- Damping as specified (obs same-prefix count / Model 4b same-prefix count) is NOT below 1 in B: ch 1.079, sh 1.017, qo 1.144. The lag-1 dip is relative to the within-line shuffle, not to Model 4b's raw counts. So the damping step did essentially nothing (4e no damping: lag-1 +0.0175 vs 4e +0.0186).
- Currier B, real / 4b / 4e(0.30): Within +0.1719 / +0.1257 / +0.1340; suffix share 88.4 / 89.6 / 85.0%; residue +0.0211 / +0.0177 / +0.0294; prefix(i-1) share 33.1 / 26.9 / 29.2%; TVD -1 0.2226 / 0.1647 / 0.1705; TVD -2 0.0607 / 0.0317 / 0.0698; width rho +0.316 / +0.290 / +0.325; adjacent cosine 0.6028 / 0.5357 / 0.5434; lag-1 minus shuffle -0.0087 / +0.0184 / +0.0186; lag-2 minus shuffle +0.0141 / -0.0005 / -0.0001.
- Currier A, real / 4b / 4e(0.30): Within +0.0426 / +0.0320 / +0.0334; suffix share 73.4 / 78.7 / 63.4%; residue +0.0141 / +0.0114 / +0.0235; prefix share 44.8 / 33.5 / 52.0%; TVD -1 0.2211 / 0.1773 / 0.1932; TVD -2 0.0816 / 0.0351 / 0.1143; width rho +0.258 / +0.301 / +0.275; cosine 0.5442 / 0.4678 / 0.4859; lag-1 -0.0026 / +0.0181 / +0.0233; lag-2 +0.0022 / -0.0021 / -0.0048.
- Verdict: NOT closure. 4e improves B TVD -2, width rho and prefix share slightly, but misses Within, TVD -1, adjacent-line cosine and both lag metrics; alpha 0.30 barely moves cosine. A is worse than 4b on suffix share, residue, TVD -2 and lag-1.

## Round 12 - Test #22 (Model 5: paragraph palette + lag-1 anti-repeat + margin conditioning) (2026-12-18)
- Script: phase18_r12_test22_model5.py; results: results_r12_test22_model5.txt (Runtime 79.9 s). Currier B and A, same 15-metric scorecard; 3 simulations per variant.
- Palette: top-K EVA prefixes of a REAL paragraph sampled uniformly per generated paragraph (sampled mode; own-paragraph palette run as leaky reference, nearly identical: B cosine 0.8115 vs 0.8097).
- Currier B, real / 4b / 5-Hard l0.45 / 5-Soft l0.45 / 5-Soft l0.55: Within +0.1719 / +0.1257 / +0.1920 / +0.1826 / +0.1961; suffix share 88.4 / 89.6 / 88.3 / 88.7 / 90.2%; residue +0.0211 / +0.0177 / +0.0249 / +0.0225 / +0.0214; prefix share 33.1 / 26.9 / 29.4 / 25.2 / 23.0%; TVD -1 0.2226 / 0.1647 / 0.2430 / 0.2159 / 0.2204; TVD -2 0.0607 / 0.0317 / 0.0754 / 0.0814 / 0.0833; width rho +0.316 / +0.290 / +0.318 / +0.321 / +0.302; adjacent cosine 0.6028 / 0.5357 / 0.8097 / 0.7220 / 0.7203; lag-1 minus shuffle -0.0087 / +0.0184 / -0.0706 / -0.0583 / -0.0414; lag-2 minus shuffle +0.0141 / -0.0005 / +0.0438 / +0.0363 / +0.0246; Mk2 ~0.
- Currier A, real / 4b / 5-Hard l0.45: cosine 0.5442 / 0.4678 / 0.7786; lag-1 -0.0026 / +0.0181 / -0.0760; lag-2 +0.0022 / -0.0021 / +0.0412; suffix share 73.4 / 78.7 / 73.7%; TVD -1 0.2211 / 0.1773 / 0.2376.
- Anti-repeat does flip the lag signs (without it B lag-1 +0.0184), but overshoots: lag-1 dip and lag-2 spike are 3-8x the real size, and the palette makes adjacent lines far too similar.
- TVD -1: battery TVD -1 is own-class prefix at Pos -1 vs interior Pos 3..N-2 (Line 2+, N >= 5), same definition for real and models. 4e/4b shortfall is a real model shortfall, not a definition mismatch. Model 5 with (width bin, Pos -2 suffix) Pos -1 reaches B 0.2159-0.2430 around real 0.2226; width-only Pos -1 overshoots to 0.2669.
- Verdict: NOT CLOSURE. Model 5 fixes suffix share, residue, TVD -1, width rho and lag signs, but overshoots adjacent-line cosine (+0.12 to +0.21), lag-1/lag-2 magnitudes, TVD -2 and Mk1/Within.

## Round 13 - Test #23 (Model 5b midpoint calibration) (2026-12-18)
- Script: phase18_r13_test23_model5b.py; results: results_r13_test23_model5b.txt (Runtime 52.1 s). Same 15-metric scorecard, 3 simulations per variant. Pass = |model - real| within stated tolerance (see results).
- Model 5b = 5-Soft base (K=3 sampled palette, bare-particle distinction, (width bin, Pos -2 suffix) Pos -1) + interpolated eps/lambda + lambda restricted to ch/sh/qo (B) or ch/sh (A), bare particles exempt + Pos -2 funnel softened by square root.
- Currier B real / 5b-B1 (0.48, 0.78) / 5b-B2 (0.48, 0.68) / 5b-B3 (0.55, 0.72): Within +0.1719 / +0.1935 / +0.1971 / +0.1864; Mk1 +0.1816 / +0.2213 / +0.2241 / +0.2097; residue +0.0211 / +0.0264 / +0.0273 / +0.0273; prefix share 33.1 / 25.5 / 26.2 / 27.3%; TVD -1 0.2226 / 0.1762 / 0.1713 / 0.1717; TVD -2 0.0607 / 0.0364 / 0.0397 / 0.0364; cosine 0.6028 / 0.6108 / 0.6150 / 0.5959; lag-1 minus shuffle -0.0087 / +0.0073 / +0.0016 / +0.0020; lag-2 +0.0141 / +0.0078 / +0.0088 / +0.0078.
- Pass count B out of 15: 4b 6, 5-Soft 8, 5b-B1 7, 5b-B2 7, 5b-B3 7, 5b-B1 with lambda on all prefixes 9, 5b-B1 with full funnel 7.
- Currier A pass count out of 15: 4b 7, 5-Soft 8, 5b-A1 8, 5b-A2 7, 5b-A3 7. A 5b-A1: cosine 0.5357 vs 0.5442; lag-1 +0.0121 vs -0.0026; TVD -1 0.1742 vs 0.2211; prefix share 30.5% vs 44.8%.
- Findings: cosine interpolation worked (B ~0.60-0.615). Restricting lambda to ch/sh/qo removed the lag-1 dip (lag-1 became positive); unrestricted lambda at 0.78 gives B lag-1 -0.0060. Prefix share did not recover (25-27%). Softened funnel undershot TVD -2 (0.036 vs 0.061). TVD -1 fell back to ~0.17.
- Verdict: NOT CLOSURE. Best B variant 9/15 (unrestricted), specified restricted variants 7/15.

## Round 14 - Test #24 (real-manuscript Prefix(i-1) carry-over dissection) (2026-12-18)
- Script: phase18_r14_test24_prefix_dissection.py; results: results_r14_test24_prefix_dissection.txt (Runtime 5.0 s). Real text only.
- Q20 C0/C1 cannot be split: file has no C0/C1 label; Q20 hands all 3 where known.
- #24a prefix(i-1) share: B all 33.1%; B Herbal 35.5%; B Balneo Q13 26.2%; B Stars Q20 27.8%; B hand 2 35.7%; B hand 3 25.7%. A all 44.8%; A Herbal 37.9%; A Pharma ~0% (Mk1 small, noisy). Small groups (B Cosmo, hand 5) unusable.
- #24b CV gain predicting EVA Prefix_i, B all: lag-1 +0.0443, lag-2 +0.0111, lag-3 +0.0043, same-line random +0.0043, previous-line +0.0020, same-folio other paragraph -0.0008. Given Suffix_(i-1): lag-1 +0.0011, lag-2 +0.0010, folio -0.0019. A all: lag-1 +0.0120, lag-2 +0.0071; given suffix lag-1 +0.0023.
- #24c plug-in I(Prefix_(i-1);Prefix_i | Suffix_(i-1)): B 0.1618 bits/token; net share same-prefix 32.7%, qo<->ch/sh 34.3%, other cross-prefix 33.0%. Top B: sh->qo +350 bits (lift 1.61), other->other +176.6, qo->ch +119.8. A: same 27.9%, qo<->ch/sh 7.5%, other 64.6%; top sh->qo +91.2, ch->ch +68.5, qo->qo +53.4.
- Verdict: prefix carry-over is local one-step (lag-1 >> lag-2/lag-3/folio), not slow folio register, but once Suffix_(i-1) is known the extra held-out information from Prefix_(i-1) is ~0.001-0.006 bits. Section/hand splits change the share (26-36% in B), so part is composition. The plug-in conditional MI is large but mostly in-sample.

## Round 15 - Test #25 (single-section Model 5b verification: Q20 Stars / Hand 3, Q13 Balneological / Hand 2) (2026-12-18)
- Script: phase18_r15_test25_single_section.py; results: results_r15_test25_single_section.txt (Runtime 13.2 s). Training, skeleton and 5-fold folio CV strictly inside each section; 3 sims per variant; Test #23 tolerances.
- Premise check: Test #24 single-section residue is LOWER than pooled B (Q20 +0.0055, Q13 +0.0093 vs pooled +0.0211), so pooling did not deflate residue.
- Q20 pass count /15: 4b 8; 5b-a (eps .42, lam .85) 7; 5b-b (eps .48, lam .90) 4; suffix-only 8. Real Q20: Within +0.1855, Mk1 +0.1777, suffix share 96.9%, residue +0.0055, prefix share 27.8%, TVD -1 0.2131, TVD -2 0.0889, rho +0.414, cosine 0.6321, lag-1 +0.0000, lag-2 +0.0140. 5b-a: Within +0.1981, Mk1 +0.2162, residue +0.0163, prefix share 21.6%, TVD -1 0.1637, cosine 0.6971.
- Q13 pass count /15: 4b 8; 5b-a (eps .48, lam .68) 9; 5b-b (eps .55, lam .65) 7; suffix-only 7. Real Q13: Within +0.2113, Mk1 +0.1875, residue +0.0093, prefix share 26.2%, TVD -1 0.2931, cosine 0.5974, lag-1 -0.0247, lag-2 +0.0226. 5b-a: Within +0.2249, Mk1 +0.2400, residue +0.0184, prefix share 25.0%, TVD -1 0.2560, cosine 0.5975, lag-1 -0.0259, lag-2 +0.0274.
- Suffix-only ablation: prefix share collapses (Q20 5.5%, Q13 9.2%); residue Q20 +0.0034 (pass), Q13 -0.0038 (miss).
- Verdict: NOT CLOSURE in either section (best 8/15 Q20, 9/15 Q13). Persistent misses: Within, Mk1, TVD -1, residue (5b above real).

## Round 16 - Test #26 (Model 6: factorized morpheme-slot generator) (2026-12-18)
- Script: phase18_r16_test26_model6.py; results: results_r16_test26_model6.txt (Runtime 12.6 s). Q20 Stars and Q13 Balneo, strictly inside section; 3 sims; Test #23/#25 tolerances.
- Model 6: sample EVA Prefix_i (6a from Suffix_(i-1); 6b from (Prefix_(i-1), Suffix_(i-1)), backoff < 5; 6c adds bare-particle W_(i-1)), x palette eps x lambda; then W_i ~ P(W_i | Prefix_i). Pos -2 funnel exponent 0.75 on prefix and on suffix of W; Pos -1 from (width bin, Pos -2 suffix), no palette.
- Q20 (eps .50, lam .85) pass /15: 5b-a 7; 6a 5; 6b 8; 6c 6. Real Q20 Within +0.1855, Mk1 +0.1777, residue +0.0055, prefix share 27.8%, TVD -1 0.2131. 6b: Within +0.1283, Mk1 +0.1378, residue +0.0066, prefix share 29.5%, TVD -1 0.1665, cosine 0.6699 vs 0.6321.
- Q13 (eps .48, lam .68) pass /15: 5b-a 9; 6a 6; 6b 10; 6c 10. Real Q13 Within +0.2113, Mk1 +0.1875, residue +0.0093, prefix share 26.2%, TVD -1 0.2931. 6c: Within +0.2104, Mk1 +0.2268, residue +0.0115, prefix share 24.8%, TVD -1 0.2929, TVD -2 0.0655 vs 0.0426. 6b: Mk1 +0.2186, TVD -1 0.2891.
- 6a (pure suffix -> prefix) collapses prefix share (Q20 0.9%, Q13 9.6%) and residue ~0.
- Verdict: NOT CLOSURE. Q13 6b/6c reach 10/15 (best so far for Q13) with TVD -1 nearly matched; Q20 best 8/15. Persistent misses: Mk1, Across, TVD -2, lag metrics; Q20 also Within, TVD -1, cosine, width rho.

## Round 17 - Test #27 (Q20 Stars / Hand 3 bottleneck widening, Model 6d) (2026-12-18)
- Script: phase18_r17_test27_q20_bottleneck.py; results: results_r17_test27_q20_bottleneck.txt (Runtime 8.7 s). Q20 only, 3 sims, eps 0.60, lambda 0.85, funnel 0.75.
- Real Q20 diagnostic, CV gain Suffix_(i-1) -> T_i: EVA Prefix +0.1291 (11 classes); (Prefix, core char1) +0.1711 (130); First2 +0.1844 (121); First3 +0.1422 (357). Battery Within +0.1855 (own classes).
- Top splits Suffix_(i-1) -> (Prefix_i, core1) beyond prefix: -or -> other+i +102.5 bits (lift 3.56); -ar -> other+i +91.7 (2.31); -other -> other+(end) +73.4; -ey -> other+k +60.3; -ol -> other+e +56.3. All in the EVA 'other' prefix class.
- Scorecard pass /15: 6c-Prefix 7; 6d-PrefCore1 8; 6d-First2 6; 6d-First3 7.
- Within: real +0.1855; 6c +0.1285; PrefCore1 +0.1911; First2 +0.1908; First3 +0.1849. Widening recovers Within.
- But Mk1 rises above real (real +0.1777; PrefCore1 +0.2039, First2 +0.2116, First3 +0.2022), residue rises (real +0.0055; 0.0141-0.0156), TVD -1 falls (real 0.2131; 0.1327-0.1557), prefix share drops (18.9-23.7% vs 27.8%).
- Verdict: NOT CLOSURE. Wider bottleneck fixes Within only by reintroducing whole-word-like memory; best 8/15.

## Round 18 - Test #28 (Model 6e: split of EVA "other" only), Q20 Stars / Hand 3 (2026-12-18)
- Script: phase18_r18_test28_model6e_q20.py; results: results_r18_test28_model6e_q20.txt (Runtime 8.3 s). Q20 only, 3 sims, eps 0.60, lambda 0.85, funnel 0.75.
- Target: 10 EVA prefixes kept; 'other' split by first char a,l,k,t,p,r,c,q,f + other:rare = 20 classes. Note: the 10 non-other prefixes in code are qo,ch,sh,ok,ot,ol,d,y,s,o (not da).
- CV gain Suffix_(i-1) -> T_i: EVA Prefix +0.1291; 20-class split +0.2209; (Prefix,core1) +0.1711; First2 +0.1844; First3 +0.1422.
- Pass /15: 6c-Prefix 7; 6e-b 9; 6e-c 9; 6e-sfx 7. Below the hoped 11-13.
- 6e-b: Within +0.1693, Mk1 +0.1758, residue +0.0067, suffix share 96.4%, prefix share 22.7%, TVD -1 0.1924, width rho +0.360.
- 6e-c: Within +0.1745, Mk1 +0.1834, residue +0.0109, prefix share 26.5%, TVD -1 0.1927, width rho +0.347.
- 6e-sfx: prefix share 3.6%, Within +0.1598, TVD -1 0.2085.
- Real: Within +0.1855, Mk1 +0.1777, residue +0.0055, TVD -1 0.2131, width rho +0.414, lag-2 - shuffle +0.0140.
- TVD -1 diagnostic: real Pos -1 has 'other' 0.355 vs interior 0.243 and sh 0.024 vs 0.080; 6c-Prefix sim 1 has 'other' 0.306 and sh 0.041, so its Pos -1 contrast is weaker. Pos -1 is drawn from tables keyed by generated remaining width and generated Pos -2 suffix, so generated context shifts the mix.
- Verdict: NOT CLOSURE. Split helps Mk1/residue/suffix share; Within still short by 0.011-0.016, lag-1/lag-2 and width rho miss.

## Round 19 - Test #29 (Q20 Stars lag-1/lag-2 decomposition + Model 6f) (2026-12-18)
- Script: phase18_r19_test29_q20_lag_and_6f.py; results: results_r19_test29_q20_lag_and_6f.txt (Runtime 12.0 s, above the 8-10 s target because of 50 shuffles).
- Part A, 50 within-line shuffles. Q20 lag-1 total +0.0013 (scorecard 30 shuffles: +0.0000): Group A {qo,ch,sh} -0.0058 (qo +0.0043, ch -0.0075, sh -0.0027); Group B full +0.0072; brief {ol,d,y,ot,other} +0.0097; {ok,s,o} -0.0025.
- Q20 lag-2 total +0.0139: Group A +0.0122 (qo +0.0076, ch +0.0037, sh +0.0009); Group B full +0.0018; brief -0.0003.
- Q13 lag-1 -0.0232: Group A -0.0251, Group B full +0.0018. Q13 lag-2 +0.0203: Group A +0.0187, Group B full +0.0017.
- Falsifier: supported in direction. In Q20, Group A lag-1 is negative and Group B positive, and they cancel. Caveat: qo alone is positive at lag-1 (+0.0043); the dip comes from ch and sh.
- Part B pass /15: 6e-b 9; 6f-1 11; 6f-2 7; 6f-3 10.
- 6e-b rerun differs from Test #28 (Within +0.1818 vs +0.1693, Mk1 +0.1956 vs +0.1758) because the generator's random stream differs; same settings.
- 6f-1: lag-1 +0.0064 (miss), lag-2 +0.0013 (miss), TVD -1 0.1648, cosine 0.6686.
- 6f-3: lag-1 -0.0037 (pass), lag-2 +0.0033 (miss).
- Model lag decomposition (sim 1): real lag-2 Group B +0.0018; models lag-2 Group B -0.009 to -0.012, which drags model lag-2 down.
- Verdict: 6f-1 reaches 11/15, but no variant reproduces lag-2 +0.014.

## Round 20 - Test #30 (Model 6g: 3-dial lock on Q20 Stars) (2026-12-18)
- Script: phase18_r20_test30_model6g_q20.py; results: results_r20_test30_model6g_q20.txt. Runtime 116 s, far above the 8-10 s target, because the lag decomposition reruns 50 shuffles for every simulation.
- Lambda 6g: ch 0.65, sh 0.80, qo 1.15, ot 1.35, other 1.25 (EVA other -> other), rest 1.00. Pos -1 has no palette reweighting in any variant, including 6f-1.
- Pass /15: 6f-1 11; 6g-1 9; 6g-2 9; 6g-w 7.
- Cosine: 6g-1 0.6374, 6g-2 0.6289 vs real 0.6321 (pass).
- Lag-1: 6g +0.0286 to +0.0296 vs real +0.0000. Other echo +0.0177 and qo +0.0108 at lag-1 vs real +0.0043 each.
- Lag-2: 6g -0.0005 / -0.0038 vs real +0.0140.
- TVD -1: 6g 0.1634 / 0.1683 / 0.1618 vs real 0.2131. Model interior 'other' share ~0.31 vs real 0.243, so the Pos -1 vs interior contrast is small.
- 6g also misses Mk1 (+0.198 vs +0.178), suffix share (93.4% vs 96.9%), residue (+0.0132 vs +0.0055). 6g-w Within +0.1541.
- Verdict: NOT CLOSURE; 6g is worse than 6f-1 (11/15).

## Round 21 - Test #31 (Astrological rings, radial spokes, star labels, f67r-f70v1) (2026-12-18)
- Script: phase18_r21_test31_astrological.py; results: results_r21_test31_astrological.txt (Runtime 14.6 s).
- Inventory f67r-f70v1: P 89 lines/505 tokens; C 28/771; R 138/349; L 161/233. All panels $H=4; no $L in ZL3b headers (tsv L=?); $I = A (f67r1, f67r2, f67v1, f68r1-3, f68v1-2), C (f67v2, f68v3, f69r-f70r2), Z (f70v1).
- Part 1 (all-units): Astro Within +0.0322, Mk1 +0.0186, suffix share 55.9%, residue +0.0082, prefix share 33.9%, ED<=1 3.5%. Currier A Herbal +0.0435 / +0.0424 / 88.7% / +0.0048 / 5.6%; Q13 +0.2113; Q20 +0.1855; Zodiac rings +0.0793. Astro lag-1 -0.0018, lag-2 +0.0018. Closest to Currier A, but weak.
- Part 2: -m at Pos -1 vs interior: spokes 9/98 (9.2%) vs 0/111, p 0.0009; rings 1/21 vs 7/716, p 0.21; Astro prose 16/84 (19.0%) vs 6/330, p < 0.0001; Zodiac rings 4/32 vs 14/822, p 0.0034; Q13 7.9% vs 0.0%; Q20 23.3% vs 0.6%.
- Spoke openers: ok- 25.5%, ot- 14.6%, y/d/s 36.5%; Pos 2 ch/sh 24.2% (Q20 Line 2+ 41.1%). Spoke->next spoke same-prefix 1.06x, p 0.445 (reset).
- Part 3: f68r1-3 labels: 68 readable tokens, 67 types, TTR 0.985; ok-/ot- 42.6%; hub6 hits 0; adjacent ED<=1 1/64 vs shuffle 0.58, p 0.456; 30/67 types unique to f68r; shared Zodiac 3, Pharmacy 6.
- Part 4: daiin Pos -1: rings 0/21, spokes 1/136, prose 0/64, block-final 0/25 (Currier A block-final 10.3-11.7%, B 1.3%). Top-50 Astro bigrams fused: 19 vs random 4.6, p 0.000. Tier-3 residue Astro +0.0082 -> -0.0078 (collapses to ~0).

## Round 22 - Test #32 (Cosmological Rosettes foldout) (2026-12-18)
- Script: phase18_r22_test32_rosettes.py; results: results_r22_test32_rosettes.txt (Runtime 13.3 s).
- Mapping: 9-Rosette Map = composite page ID fRos ($Q=N $I=C $L=B $H=4; comment lists panels 85v2 86r4 86r6 / 85v1 86r3 86r5). No f85v* or f86r* IDs. Other panels all $L=B $H=2: f85r1 (T), f85r2 (C), f86v3 (C), f86v4 (C), f86v5 (T), f86v6 (T).
- fRos: C 12 lines/344 tokens, L 137/157, P 11/39. No @R and no causeway locus type.
- Part 1: fRos rings Within +0.0315, Mk1 +0.0409, suffix share 107.8%, ED<=1 9.4%, lag-1 +0.0777, lag-2 +0.0494 (Group B repeats). Surrounding pooled Within +0.0766, Mk1 +0.0743, suffix share 88.1%, residue +0.0089. Astro +0.0322; A Herbal +0.0435; Q13 +0.2113; Q20 +0.1855.
- Part 2: -m Pos -1 vs interior: fRos rings 0/10 vs 7/322; surrounding prose 52/177 (29.4%) vs 14/1297 (1.1%), p < 0.0001; surrounding circles 3/6 vs 1/175, p 0.0001. fRos ring starts ok/ot 66.7%.
- Part 3: fRos labels 150 readable, 136 types, TTR 0.907, hapax 91.9%, hub6 1 (okar, 0.7%); adjacent ED<=1 within circle 2/122 vs 2.21, p 0.693; unique 59/136 (43.4%).
- Part 4: daiin block-final 0 on all f85-f86 panels and fRos. Top-50 fused: fRos 11 vs 6.0 (p 0.017); surrounding 17 vs 4.1 (p 0.000). Tier-3 residue: surrounding +0.0089 -> +0.0061; pooled +0.0063 -> -0.0027; fRos -0.3672 (CV artifact, not interpretable).
- Caveat: pooled rows grouped by $I (Within -0.31 / -0.55) and fRos all-running (Mk1 -1.11) are CV artifacts; use per-panel and rings-only rows.

## Round 23 — Test #33: Herbal B (f26r–f66v, Currier B) vs Q13 Balneological (Hand 2)
Script: phase18_r23_test33_herbal_b.py | Results: results_r23_test33_herbal_b.txt
- Inventory: Herbal B f26–f66 ($I=H,$L=B) = 14 folios / 26 pages / 316 lines / 2,941 tokens; Hand 2 20 pages 254 lines 2,361 tok; Hand 5 6 pages (f41r/v, f48r/v, f57r, f66v) 62 lines 580 tok. Outside range, $I=H,$L=B Hand 3: f94r–f95v2 (6 pages, 61 lines, 535 tok). Inside range not Herbal B: f65v $L=? $I=H Hand 3; f66r $L=B $I=T Hand 5.
- Part 1 (All HB | HB H2 | Q13 | Q20 | Herbal A): Within +0.1171 | +0.1053 | +0.2113 | +0.1855 | +0.0435; Mk1 +0.0886 | +0.0858 | +0.1875 | +0.1777 | +0.0427; Prefix(i-1) share 28.0% | 22.1% | 26.2% | 27.8% | 37.9% (the expected ~35.5% is NOT reproduced); residue +0.0027 | +0.0086 | +0.0093 | +0.0055 | +0.0048; Across -0.0151 | -0.0205. Folio prefix TVD HB 0.166 vs Q13 0.120; conditional Prefix(i-1) gain beyond suffix +0.0023 (HB) vs +0.0051 (Q13) -> no genuine extra prefix persistence.
- Top-50 fused 18 vs random 4.0, p<0.001 (Hand 2: 19 vs 4.3); dominated by s aiin->saiin, or aiin->oraiin; ol shedy not in Herbal B top. Tier-3 residue: All HB +0.0027 -> +0.0025 (40 pairs, 68 merges); HB H2 +0.0086 -> +0.0028 (27 pairs, 55 merges). Not to zero.
- Part 2 (50 shuffles): lag-1 All HB -0.0103 (A -0.0074, B -0.0056), HB H2 -0.0127; Q13 -0.0232 (A -0.0251). lag-2 HB +0.0138, HB H2 +0.0136, Q13 +0.0203. ED<=1: HB 4.22%, HB H2 4.45%, Q13 4.70%, Q20 4.16%, Herbal A 5.57% (chol/chor echoes are Herbal A only).
- Part 3: short stubs <=4 tok HB 8.9%, Q13 6.7%, Q20 3.9%, Herbal A 21.6%. -m Pos -1 vs interior: HB 21.7% vs 1.5% (14.2x, p<1e-4); stubs 5/28 vs 0/42 (p 0.008). Width rho HB +0.214, H2 +0.181, Q13 +0.231. Line2+ Pos1 y/d/s HB 48.3%, Q13 45.4%; Pos2 ch/sh 36.6% vs 34.3%. Wrap same-prefix 0.80x, p 0.92 (reset holds). daiin interior 2.1%, paragraph-final 0/53.
- Part 4 Model 6c: All HB zero-tuning 6/15, best refit (eps 0.42, lambda 0.68) 9/15; HB Hand 2 zero-tuning 4/15, best refit (eps 0.60) 8/15. Q13 reference re-run with same 3 sims: 9/15.

## Round 24 — Test #34: Late Herbal B (f94–f95, Hand 3) vs Q20 Stars & f26r–f66v Herbal B
Script: phase18_r24_test34_late_herbal_b.py | Results: results_r24_test34_late_herbal_b.txt
- Source of 35.5%: Test #24 "B Herbal (I=H)" = ALL $L=B,$I=H = f26–f66 + f94–f95 (32 pages, 377 lines, 3,476 tok); share = (m0−mP)/(m0−mM1), folio-fold CV. Pooled re-run reproduces Within +0.1155, Mk1 +0.0941, residue +0.0052, prefix share 35.5%. f26–f66 alone = 28.0%. "B hand 2" 35.7% is all Currier B Hand 2, not Herbal B.
- f94–f95 alone: 2 folios only, so folio-fold CV is degenerate (Within −0.834, Mk1 −1.705, residue −0.625, shares nan); 5 line-block CV: Within −0.0078, Mk1 −0.0017, residue −0.0009, shares still nan. TVD −1 0.2506, TVD −2 0.2240, width ρ +0.491, cosine 0.5224, lag-1 −0.0108, lag-2 +0.0208.
- Top-50 fused: f94–f95 3 vs random 3.0, p 0.599 (no enrichment); pooled 17 vs 3.9, p<0.001. Tier-3: f94–f95 0 pairs, residue −0.6249 → −0.6249 (CV artifact); pooled +0.0052 → +0.0004 (46 pairs, 79 merges).
- Lag (50 shuffles): f94–f95 lag-1 −0.0096 (A −0.0013, B −0.0033; ch +0.0051, sh +0.0024, qo −0.0088, other −0.0200), lag-2 +0.0181 (B +0.0154). Q20 lag-1 +0.0013 (ch −0.0075, sh −0.0027). f94–f95 does NOT show Q20 ch/sh suppression.
- 20-class Suffix→Head gain: Q20 +0.0812, f26–66 +0.0418, pooled +0.0419; f94–f95 folio-fold −0.3493 (artifact), block-fold +0.0140.
- ED≤1: f94–f95 15/470 = 3.19%; Q20 4.16%; f26–66 4.22%.
- Layout f94–f95: 8.77 tok/line, 52.2 chars/line, 4.9% stubs ≤4. −m Pos −1 12/61 (19.7%) vs interior 0/411, p<0.0001. Line2+ Pos1 y/d/s 47.9%, Pos2 ch/sh 45.8%. Wrap 1.09x, p 0.453. daiin: Pos1 6/60 (10.0%), interior 2/411 (0.5%), Pos −1 0/48, paragraph-final 1/13 (7.7%).
- Model 6f-1 (5 sims): folio-fold scoring (a) Q20-trained 1/15, (b) fitted on f94–f95 3/15; both-sides block scoring (a) 2/15, (b) 3/15. Across, Retention, Suffix share, Prefix share undefined (nan) on f94–f95, so max is 11/15. Q20 reference 6f-1: 11/15.
