# Voynich Manuscript Investigation Dossier

**Technical report · Brian Shea · December 18, 2026**

**Corpus:** Zandbergen-Landini `ZL3b` IVTFF EVA transcription (v3b of 13/05/2025) of Yale Beinecke Library MS 408.

**Scope:** All 34 verified tests across Rounds 1–24 (word-test track, Rounds 3–24 logged in `audit_log/word_tests_log.md`), cross-section visual audits (Pharma blend Test G, Zodiac Test H, Herbal colors Test I, with independent model reviews), the Zodiac crack analysis, Pharmacy/Currier A and Capstone 7-point generator calibration, and a clean standalone single-seed replication script (`voynich_replication_benchmark.py`, seed `20261218`) run directly against raw `ZL3b-n.txt`.

---

## 1. Executive summary and headline verdict

Across 34 verified tests in 24 rounds, the Voynich Manuscript behaves not as ordinary prose or a standard cipher of prose, but as a disciplined, line-bounded generative system. Every tested English, Latin or picture-based word meaning failed. Instead, six structural laws hold across the manuscript:

1. **Hard line-break reset:** Every physical line break wipes out word-to-word links (`-y/-dy → qo-` drops from 31.73% / 1.723× within-line to 15.76% / 1.108× across wraps; `-l/-r/-n → o-/ch-/sh-` drops from 63.6% / 1.291× to 20.1% / 1.016×; 5-fold folio CV `Within +0.1520 bits` vs. `Across -0.0017 bits`).
2. **Single-section suffix channel dominance:** Inside single Currier B sections, `Suffix(i-1) → Prefix_i` accounts for **95.1%** of the Markov-1 signal in Q13 Balneo and **96.9%** in Q20 Stars (own-class Test #25; **93.73%** and **94.32%** in the standalone EVA-11 replication), collapsing whole-word residue from `+0.0211` pooled B down to `+0.0093` (Q13) and `+0.0055` (Q20).
3. **Reactive width-aware right-margin `-m` compression:** Physical line ends trigger `-m/-am/-om` compression across every Currier B section (Q13 7.6% vs. 0.0%, Q20 23.0% vs. 0.6%, Herbal B `f26–f66` 21.5% vs. 1.2%, Late Herbal B `f94–f95` 19.7% vs. 0.0%, Rosettes surrounding prose `f85–f86` 28.7% vs. 0.9%) and even Hand 4 Astrological spokes (9.4% vs. 0.0%) and prose (19.1% vs. 1.7%), with positive Spearman width correlation (`rho = +0.180` to `+0.455`).
4. **Optional-space splitting:** 54.0% (27/50) of top directional Currier B bigrams also appear fused as single tokens vs. 19.8% null (`p = 0.002`); Tier-3 rejoining removes 39.2% of Currier B residue in the standalone replication (25–44% in Test #19b) and collapses Astrological residue to ~0.
5. **Scribal hand cadence split & Q20 bare-prefix bottleneck:** Hand 2 (Q13 Balneo) cleanly suppresses lag-1 same-prefix repeats (`-0.0227`, Group A `-0.0251`) with a lag-2 rebound (`+0.0215`), whereas Hand 3 (Q20 Stars) cancels Group A suppression (`-0.0065`) against Group B attraction (`+0.0091`) at lag-1 (`+0.0002`). Splitting Q20's EVA `other` class by first character (20-class bare-prefix bottleneck) boosts `Suffix → Target` CV gain from `+0.1392` to `+0.2153` bits (`+0.0761` bits; Test #28 `+0.1291 → +0.2209`).
6. **Generative high-water marks & human scribal noise floor:** On the Capstone 7-point gate, **Model 4** is the only candidate passing 7/7 + vocabulary fidelity (real Currier B/A score 6/7 + 1 PARTIAL on M4). Inside single sections on the strict 15-metric scorecard, factorized morpheme-slot generators reach **10/15 on Q13 Balneo (Model 6c)** and **11/15 on Q20 Stars (Model 6f-1)**; adding further per-prefix dials (Model 6g) degraded Q20 to 9/15, marking where the non-stationary human scribal noise floor sits.

| Headline figure | Value |
|---|---|
| Verified tests / rounds | 34 tests across 24 rounds (+ visual audits & Capstone) |
| Single-section suffix share (Test #25, own-class) | 95.1% (Q13 Balneo) / 96.9% (Q20 Stars) |
| Single-section model high-water marks | Model 6c 10/15 (Q13) · Model 6f-1 11/15 (Q20) |
| Standalone replication runtime (seed `20261218`) | 16.63 s against raw `ZL3b-n.txt` (exit 0) |

---

## 2. Complete hypothesis tracker (Rounds 1–24)

### 2.1 Rounds 1–9 (Tests #1–#19) — Summary
- **Rounds 1–4 (Word & Slot Tests, Tests #1–#9 + Brian's 6 semantic tests):** 0 English/Latin word meanings passed. Real structural laws verified: `qo-`/`o-` left-boundary switch (`okal`/`qokal` all-MS AUC 0.791, Currier B 0.745), `daiin` A-final (10.3% para-final, 11.7% Herbal A) ↔ B-initial (29.2%), `olX` fusion (59.9%), `shedy`-before-`chedy` in Q20 (26–7, p = 0.001), `okaiin → otaiin` one-way pair (7/8 adjacent, p = 0.001), and `-m` physical line-end law (80.5% B, para-final 8.2% vs. 20.4% other line ends).
- **Rounds 5–9 (Structural & Line Engine, Tests #10–#19):** Hard line-break reset (#10), Line 2+ `y-/d-/s-` → `ch-/sh-` launch (#11), `-m` right-margin width lock (#12), Markov-1 beats fixed positional grille with zero Pos 1 → Pos -1 coupling (**FULL PASS**, #13 & Adjusted #13), boundary-character chaining carries 88.5–95.9% of B and 74.5% of A (#14–#15), natural languages/cipher/Rugg/Timm–Schinner all fail calibration (#16), same-prefix runs & optional-space splitting (#17–#19).

### 2.2 Rounds 10–24 (Tests #20–#34) — Model Evolution & Whole-Manuscript Map

| Round · Test | Hypothesis / Scope | Key verified metrics | Verdict |
|---|---|---|---|
| R10 #20 | Lag-2 cadence, Pos -2 shift, post-rejoin core & Model 4d | Tier-3 + (Pre,Suf) + bare closes Prefix target to ~0 (+0.0014 n.s.); Model 4d breaks suffix channel (75.7%); no closure | PARTIAL |
| R11 #21 | Model 4e calibration pass | 4e(0.30) B suffix share 85.0%, residue +0.0294, TVD -2 0.0698; misses Within, TVD -1, cosine & lag-1/2 | FAIL |
| R12 #22 | Model 5 (sampled paragraph palette + lag-1 anti-repeat + margin) | Fixes suffix share (88.7%), residue (+0.0225), TVD -1 (0.2159) & lag signs; overshoots cosine (0.72–0.81) & lag magnitudes | PARTIAL |
| R13 #23 | Model 5b midpoint calibration (15-metric scorecard) | Cosine interpolated to 0.60–0.615; best B 9/15 (unrestricted), restricted 7/15; A 8/15; prefix share stuck 25–27% | PARTIAL |
| R14 #24 | Real-manuscript `Prefix(i-1)` carry-over dissection | Local 1-step (lag-1 +0.0443 >> lag-2 +0.0111 >> folio -0.0008); given suffix, extra CV gain only +0.001–0.006 bits | Diagnostic |
| R15 #25 | Single-section Model 5b verification (Q20 Stars & Q13 Balneo) | Single-section suffix share jumps to **96.9% (Q20)** & **95.1% (Q13)**; residue drops to +0.0055 / +0.0093; 5b hits 8/15 Q20, 9/15 Q13 | PARTIAL |
| R16 #26 | Model 6 (factorized morpheme-slot generator) on Q13 & Q20 | **Q13 Model 6b/6c reach 10/15** (Q13 high-water mark; TVD -1 0.2929 vs 0.2931); Q20 best 8/15 | PARTIAL |
| R17 #27 | Q20 Stars bottleneck widening (Model 6d) | Recovers Within (+0.1911 vs +0.1855) but raises Mk1/residue & drops TVD -1; best 8/15; splits concentrate in EVA `other` | PARTIAL |
| R18 #28 | Model 6e (20-class split of EVA `other` only) on Q20 Stars | `Suffix → Target` CV jumps +0.1291 (11-class) to +0.2209 (20-class); 6e-b/6e-c reach 9/15 on Q20 | PARTIAL |
| R19 #29 | Q20 lag-1/lag-2 decomposition & Model 6f | Q20 Group A `{qo,ch,sh}` lag-1 -0.0058 cancels Group B +0.0097; **Model 6f-1 reaches 11/15** (Q20 high-water mark) | PARTIAL |
| R20 #30 | Model 6g (3-dial lock on Q20 Stars) | Cosine matches (0.629–0.637 vs 0.632) but lag-1 jumps to +0.029 & score drops to 9/15 vs 6f-1 11/15 | FAIL |
| R21 #31 | Astrological rings, spokes & star labels (`f67r–f70v1`, Hand 4) | Weak A-like chaining (Within +0.0322); `-m` margin law holds on spokes (9.2% vs 0%, p 0.0009) & prose (19.0%, p<0.0001); Tier-3 collapses residue to ~0 | Diagnostic |
| R22 #32 | Cosmological Rosettes foldout (`fRos` Hand 4 + `f85–f86` Hand 2) | `fRos` rings weak (+0.0315, ED<=1 9.4%); surrounding `f85–f86` prose strong B-like (`-m` 29.4% vs 1.1%, p<0.0001; suffix share 88.1%) | Diagnostic |
| R23 #33 | Herbal B (`f26r–f66v`, Hand 2/5) vs Q13 Balneo | Within +0.1171, residue +0.0027, prefix share 28.0%; `-m` 21.7% vs 1.5%; Model 6c refit 9/15 | Diagnostic |
| R24 #34 | Late Herbal B (`f94–f95`, Hand 3) vs Q20 Stars & `f26–f66` | Explains 35.5% pooled Herbal B prefix share; `f94–f95` too small (2 folios) for folio CV; `-m` 19.7% vs 0%, width rho +0.491; no Q20 `ch/sh` dip | Diagnostic |

### 2.3 Visual & Section Cribs (All Retired as Direct Decipherment Cribs)
- **Pharma blend (Test G):** Plant-part labels exact hit in own paragraph 0.0175 vs. 0.0333 null (p = 0.9086); jar label exact echo 0.0000. **FAIL.**
- **Zodiac (Test H + Zodiac Crack & Sheets analyses + independent model review):** No non-contiguous 1400s astrology category survives Holm; physical bifolio does not lock `ot-` (perm p = 0.202); neighbouring nymphs show 1-letter near-copy tweaking (17 vs. 9.4, p = 0.0041). Retired as direct decipherment crib.
- **Zodiac → Pharmacy (Option B):** Type-permutation chi² p = 0.676, MI p = 0.773. **FAIL.**
- **Herbal colors (Test I + independent model review):** 122 pages, 56 blue; 0 words survive FDR q < 0.05 in any scope. **FAIL.**

---

## 3. Whole-manuscript section and hand map

| Section | Dialect | Hand | Pages / Folios | Lines / Tokens (raw `ZL3b-n`) | Within CV (own-class) | Suffix share | Residue | Pos -1 `-m` (width) | Key finding |
|---|---|---|---|---|---|---|---|---|---|
| Q13 Balneological (`f75–f84`) | B | Hand 2 | 20 / 10 | 792 / 6,741 | +0.2113 | 95.1% | +0.0093 | 7.9% vs 0.0% (rho +0.23) | Lag-1 -0.023, Lag-2 +0.020; Model 6c 10/15 |
| Q20 Stars / Recipes (`f103–f116`) | B | Hand 3 | 23 / 12 | 1,084 / 10,836 | +0.1855 | 96.9% | +0.0055 | 23.3% vs 0.6% (rho +0.41) | Group A/B cancel at lag-1; 20-class 6f-1 11/15 |
| Herbal B early (`f26–f66`) | B | Hand 2, 5 | 26 / 14 | 316 / 2,790 | +0.1171 | 97.0%* | +0.0027 | 21.7% vs 1.5% (rho +0.21) | Matches Q13 cadence; Model 6c refit 9/15 |
| Late Herbal B (`f94–f95`) | B | Hand 3 | 6 / 2 | 61 / 515 | n/a (2 folios) | n/a | n/a | 19.7% vs 0.0% (rho +0.49) | No Q20 `ch/sh` dip; boosts pooled HB prefix share to 35.5% |
| Herbal A (`f1–f57`, etc.) | A | Hand 1 | 95 / 47 | 1,225 / 7,470 | +0.0435 | 88.7% | +0.0048 | 11.0% (A pooled) | `daiin` para-final 11.7%; strong `chol/chor` ED<=1 (5.6%) |
| Astrological (`f67–f70v1`) | ? | Hand 4 | 15 / 4 | 416 / 1,828 | +0.0322 | 55.9% | +0.0082 | Spokes 9.2%, prose 19.0% | Weak A-like chaining; Tier-3 collapses residue to ~0 |
| Rosettes `fRos` + `f85–f86` | B | Hand 4 / 2 | 1 + 6 | 160 + 182 | +0.0315 / +0.0766 | 107.8% / 88.1% | — / +0.0089 | `f85–f86` prose 29.4% vs 1.1% | `fRos` rings weak & high ED<=1 (9.4%); `f85–f86` B-like |

---

## 4. Model evolution and architectural specification

| Model | Scope | Best score | Added mechanism | Outcome & diagnosis |
|---|---|---|---|---|
| Model 4 (Capstone) | Currier B | **7/7** (Capstone) | 1-sheet suffix→word table + light 1-letter self-citation + `-m` margin | Only candidate passing 7/7 + vocab (5,087 types, 65.1% hapax, H0 9.94) |
| Model 4b / 4d / 4e | B & A | 6/15 (4b) | Two-channel `(Pre,Suf)`, bare particles, paragraph tilt & Pos -2 | 4d tilt broke suffix share; 4e missed Within, TVD -1, cosine & lags |
| Model 5 / 5b | B & A | 9/15 (5b unrestr.) | Sampled paragraph palette + lag-1 anti-repeat + width × Pos -2 margin | Fixed cosine (0.60–0.615) & lag signs; prefix share stuck 25–27% |
| Model 6b / 6c | Q13 Balneo | **10/15** (Q13 peak) | Factorized `Prefix_i → W_i` morpheme-slot table + bare particles | Nearly exact Q13 Within (+0.2104) & TVD -1 (0.2929 vs 0.2931) |
| Model 6d / 6e | Q20 Stars | 9/15 (6e) | Widened EVA `other` into 20-class bare-prefix bottleneck | Boosted Q20 `Suffix → Head` CV +0.1291 to +0.2209; fixed Mk1 & residue |
| Model 6f-1 | Q20 Stars | **11/15** (Q20 peak) | 20-class bottleneck + tuned palette & lag damping | Highest single-section score; misses Q20 lag-2 (+0.014) & Pos -1 contrast |
| Model 6g | Q20 Stars | 9/15 | 3-dial per-prefix lag lock (`ch/sh` damped, `qo/ot/other` boosted) | Fixed cosine (0.629–0.637) but broke lag-1 (+0.029) & suffix share |

---

## 5. Clean single-seed replication benchmark (`voynich_replication_benchmark.py`)

- **Script:** `voynich_replication_benchmark.py` (repository root; Python stdlib + `numpy` only)
- **Input:** Raw `ZL3b-n.txt` (Zandbergen-Landini IVTFF EVA transcription, v3b of 13/05/2025; download per `README.md`) (37,950 strictly alpha-lowercase readable tokens)
- **Output JSON:** `results/replication_benchmark_results.json`
- **Seed & Runtime:** `20261218`, **16.63 seconds**, exit code 0

### Law 1 — Hard Line-Break Reset (Currier B)
- `-y/-dy → qo-`: within **31.73% (1.723×)** vs. wrap **15.76% (1.108×, p = 0.1125)**
- `-l/-r/-n → o-/ch-/sh-`: within **63.6% (1.291×)** vs. wrap **20.1% (1.016×, p = 0.8053)**
- 5-fold folio CV (EVA-11): Within **+0.1520 bits** vs. Across **-0.0017 bits**

### Law 2 — Single-Section Suffix Channel Dominance (5-Fold Folio CV, EVA-11)

| Section | Tokens | Within | Across | Mk1 | Suffix share | Residue |
|---|---|---|---|---|---|---|
| Currier B (pooled) | 22,864 | +0.1520 | -0.0017 | +0.1773 | 87.46% | +0.0222 |
| Currier A (pooled) | 10,708 | +0.0523 | -0.0036 | +0.0671 | 78.08% | +0.0147 |
| Q13 Balneo (Hand 2) | 6,741 | +0.2050 | -0.0044 | +0.2112 | 93.73% | +0.0132 |
| Q20 Stars (Hand 3) | 10,836 | +0.1377 | -0.0010 | +0.1476 | 94.32% | +0.0084 |
| Herbal A (Hand 1) | 7,470 | +0.0524 | -0.0029 | +0.0538 | 78.72% | +0.0114 |
| Herbal B (`f26–f66`) | 2,790 | +0.0834 | -0.0168 | +0.0798 | 90.34% | +0.0077 |

### Law 3 — Reactive Right-Margin `-m` Compression & Width Correlation

| Section | Pos -1 `-m` | Interior `-m` | Fisher p | Width rho |
|---|---|---|---|---|
| Currier B (all prose) | 17.9% | 0.5% | p < 1e-300 | +0.308 |
| Q13 Balneo (Hand 2) | 7.6% | 0.0% | 4.14e-55 | +0.223 |
| Q20 Stars (Hand 3) | 23.0% | 0.6% | 9.52e-203 | +0.414 |
| Herbal B (`f26–f66`) | 21.5% | 1.2% | 1.10e-43 | +0.180 |
| Late Herbal B (`f94–f95`) | 19.7% | 0.0% | 2.73e-12 | +0.455 |
| Astrological spokes | 9.4% | 0.0% | 2.70e-05 | — |
| Astrological prose | 19.1% | 1.7% | 1.21e-08 | — |
| Rosettes `f85–f86` prose | 28.7% | 0.9% | 1.96e-40 | — |

### Law 4 — Optional-Space Splitting (Currier B)
- Top-50 directional bigrams fused: **27/50 (54.0%)** vs. null **9.9 (19.8%)**, `p = 0.002`
- Tier-3 rejoining (272 pairs): Residue **+0.0222 → +0.0135 (-39.2%)**

### Law 5 — Scribal Hand Cadence Split & Q20 Bare-Prefix Bottleneck
- Q13 (Hand 2): lag-1 **-0.0227** (Group A **-0.0251**, Group B **+0.0021**), lag-2 **+0.0215**
- Q20 (Hand 3): lag-1 **+0.0002** (Group A **-0.0065**, Group B **+0.0091**), lag-2 **+0.0143**
- Q20 bottleneck CV: 11-class **+0.1392** → 20-class **+0.2153 bits (+0.0761)**

### Law 6 — Single-Seed Generative Verification (seed `20261218`)
- **Model 4 (Currier B):** types = 3,790, hapax = 42.3%, H0 = 9.84 bits, Within +0.1237 / Across -0.0010, ED=1 **1.82×**, Pos -1 `-m` 21.32%, TVD -1 0.1964
- **Model 6c (Q13 Balneo):** Within +0.2520, Across -0.0017, Suffix share **94.26%**, Residue +0.0159, TVD -1 0.2554, Width rho **+0.213**, lag-1 **-0.030**, lag-2 **+0.023**
- **Model 6f-1 (Q20 Stars):** Within +0.1539, Across -0.0051, Suffix share **91.50%**, Residue +0.0137, TVD -1 0.1342, Width rho **+0.323**, lag-1 +0.004, lag-2 -0.002
