# Voynich Line-Engine Benchmark

**A reproducible statistical benchmark of line-bounded text generation in the Voynich Manuscript (Yale Beinecke Library, MS 408)**

Author: Brian Shea · December 2026

---

## Headline finding

Across 34 verified tests in 24 rounds, the Voynich Manuscript behaves less like ordinary prose, or a standard cipher of prose, and more like a disciplined, **line-bounded generative system**. Every tested English, Latin or picture-based word meaning failed. Six structural regularities ("laws") hold across the manuscript, and they can be reproduced from the raw Zandbergen-Landini `ZL3b` transcription by the single-seed script in this repository.

### The six core laws

1. **Hard line-break reset.** Word-to-word links collapse at every physical line break. In Currier B, `-y/-dy → qo-` drops from 31.73% (1.723×) within lines to 15.76% (1.108×) across line wraps, and `-l/-r/-n → o-/ch-/sh-` drops from 63.6% (1.291×) to 20.1% (1.016×). Five-fold folio cross-validation gives within-line **+0.1520 bits** versus across-break **-0.0017 bits**.
2. **Single-section suffix-channel dominance.** Inside single Currier B sections, `Suffix(i-1) → Prefix_i` carries **95.1%** of the Markov-1 signal in Q13 Balneological and **96.9%** in Q20 Stars (Test #25, own-class tables; 93.73% and 94.32% with the replication script's fixed EVA-11 classes). Whole-word residue falls from +0.0211 in pooled Currier B to +0.0093 (Q13) and +0.0055 (Q20).
3. **Reactive, width-aware right-margin `-m` compression.** Line-final words show `-m/-am/-om` far more often than interior words in every Currier B section (e.g. Q20 Stars 23.0% vs 0.6%; Rosettes surrounding prose `f85–f86` 28.7% vs 0.9%), and also in Hand 4 Astrological spokes (9.4% vs 0.0%) and prose (19.1% vs 1.7%), with positive Spearman correlation to line width (rho +0.180 to +0.455).
4. **Optional-space splitting.** 27 of the top 50 directional Currier B bigrams (54.0%) also occur fused as single tokens, versus 19.8% under the null (p = 0.002). Tier-3 rejoining removes 39.2% of Currier B residue in the replication run.
5. **Scribal-hand cadence split and Q20 bare-prefix bottleneck.** Hand 2 (Q13) suppresses lag-1 same-prefix repeats (-0.0227) with a lag-2 rebound (+0.0215); Hand 3 (Q20) shows near-zero lag-1 (+0.0002) because Group A suppression (-0.0065) cancels Group B attraction (+0.0091). Splitting Q20's EVA "other" class by first character raises `Suffix → Target` cross-validated gain from +0.1392 to +0.2153 bits.
6. **Generative verification.** Compact generators reproduce the core statistics (see benchmark table below), while extra per-prefix dials made scores worse, which marks a human scribal noise floor.

### 34-test audit summary

| Phase | Tests | Focus | Outcome |
|---|---|---|---|
| Rounds 1–4 | Tests #1–#9 + six semantic guesses | Word meanings and slot behaviour | 0 English/Latin word meanings passed; positional laws found (`qo-`/`o-` left-boundary switch, `daiin` A-final ↔ B-initial, `-m` line-end law) |
| Rounds 5–9 | Tests #10–#19 | Line engine | Hard line-break reset, `-m` width lock, Markov-1 beats fixed positional grille, boundary-character chaining, natural-language/cipher calibration failures, optional spaces |
| Rounds 10–20 | Tests #20–#30 | Model evolution (4d → 6g) | Single-section split; Model 6c reaches 10/15 (Q13); Model 6f-1 reaches 11/15 (Q20); Model 6g falls back to 9/15 |
| Rounds 21–24 | Tests #31–#34 | Whole-manuscript map | Astrological, Rosettes, Herbal B `f26–f66` and late Herbal B `f94–f95` checks |
| Visual audits | Tests G, H, I + Zodiac crack | Pharma, Zodiac, Herbal colour cribs | All retired as direct decipherment cribs |

The full per-test record, including every null result and rejected model, is in [`audit_log/word_tests_log.md`](audit_log/word_tests_log.md). The narrative report is [`docs/Voynich_Technical_Dossier.md`](docs/Voynich_Technical_Dossier.md).

### Benchmark table: generative models

| Model | Scope | Score | Mechanism | Notes |
|---|---|---|---|---|
| Model 4 | Currier B | **7/7** (Capstone gate) + vocabulary fidelity | One-sheet suffix→word table + light 1-letter self-citation + `-m` margin | Only candidate passing 7/7 (real Currier B/A: 6/7 + 1 partial) |
| Model 5b | Currier B / A | 9/15 (B, unrestricted) · 8/15 (A) | Sampled paragraph palette + lag-1 anti-repeat + width-conditioned margin | Prefix share stuck at 25–27% |
| Model 6c | Q13 Balneological (Hand 2) | **10/15** | Factorized `Prefix_i → W_i` morpheme-slot table + bare particles | Q13 high-water mark |
| Model 6f-1 | Q20 Stars (Hand 3) | **11/15** | 20-class bare-prefix bottleneck + tuned palette and lag damping | Highest single-section score |
| Model 6g | Q20 Stars (Hand 3) | 9/15 | Three per-prefix lag dials | Fixed adjacent-line cosine but broke lag-1 and suffix share |

Single-seed replication values (seed `20261218`, from [`results/replication_benchmark_results.json`](results/replication_benchmark_results.json)):

| Model | Within CV | Across CV | Suffix share | Residue | Other |
|---|---|---|---|---|---|
| Model 4 (Currier B) | +0.1237 | -0.0010 | — | -0.0004 | 3,790 types · 42.3% hapax · H0 9.84 bits · ED=1 1.82× · Pos -1 `-m` 21.32% |
| Model 6c (Q13) | +0.2520 | -0.0017 | 94.26% | +0.0159 | TVD -1 0.2554 · width rho +0.213 · lag-1 -0.030 · lag-2 +0.023 |
| Model 6f-1 (Q20) | +0.1539 | -0.0051 | 91.50% | +0.0137 | TVD -1 0.1342 · width rho +0.323 · lag-1 +0.004 · lag-2 -0.002 |

The X/7 and X/15 scores come from the test log and dossier; the replication script recomputes the underlying statistics, not the scorecard tallies.

---

## Quickstart

Requirements: Python 3.9+ and `numpy`.

```bash
# 1. Get the transcription (see "Data" below)
curl -L -o ZL3b-n.txt http://www.voynich.nu/data/ZL3b-n.txt

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the benchmark (fixed seed 20261218, about 17 seconds)
python3 voynich_replication_benchmark.py --input ZL3b-n.txt
```

Optional flags: `--output path/to/results.json` (default `results/replication_benchmark_results.json`) and `--seed N` (default `20261218`). If `ZL3b-n.txt` is in the repository root, `--input` can be omitted.

The script prints a summary of all six laws and writes the JSON results. The committed [`results/replication_benchmark_results.json`](results/replication_benchmark_results.json) was produced by this script from `ZL3b-n.txt` v3b (SHA-256 `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`, 411,671 bytes). Runtime varies slightly by machine; the numbers do not.

---

## Data

The transcription is **not** redistributed in this repository, because its header carries no explicit redistribution licence. Download it from its publisher:

- **File:** `ZL3b-n.txt`, "ZL transliteration file, updated from EVMT project", Version 3b of 13/05/2025, IVTFF 2.0, EVA alphabet.
- **Source:** René Zandbergen's site, <http://www.voynich.nu/data/ZL3b-n.txt> (listed at <http://www.voynich.nu/transcr.html>).
- **Check:** `sha256sum ZL3b-n.txt` should give `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`.

The script reads the IVTFF page headers (`$Q`, `$P`, `$F`, `$B`, `$I`, `$L`, `$H`, `$C`) for quire, section, Currier language and scribal hand, and keeps strictly alphabetic lowercase EVA tokens as readable words.

---

## Repository layout

```
.
├── README.md                              This overview
├── LICENSE                                MIT License
├── requirements.txt                       numpy
├── voynich_replication_benchmark.py       Single-seed replication of the six laws
├── results/
│   └── replication_benchmark_results.json Verified output (seed 20261218)
├── docs/
│   └── Voynich_Technical_Dossier.md       Technical report: hypothesis tracker, section/hand map, models
└── audit_log/
    └── word_tests_log.md                  Complete per-test log, Tests #1–#34, including null results
```

---

## Scope and open residuals

- **No decipherment is claimed.** This work describes statistical and physical regularities of how the text is laid out line by line. It does not assign meanings to words and does not recover a plaintext.
- **Interpretation stays open.** The results are consistent with a constructed or procedural text and with a rigid mechanical encipherment whose outer layer dominates the surface. They do not decide between these.
- **Human scribal noise floor.** Model scores plateau below the maximum (11/15 on Q20 with Model 6f-1; 10/15 on Q13 with Model 6c). Adding dials (Models 4d, 4e, 6g) fixed some metrics while breaking others, so the remaining gap is treated as non-stationary scribal variation rather than a missing rule.
- **Small residuals.** Remaining gaps include Q20's lag-2 cadence (+0.014 in the real text) and Pos -1 contrast for Model 6f-1, the pooled-Currier-B whole-word residue that single-section analysis reduces but does not remove, and small sections (late Herbal B `f94–f95`, two folios) where folio cross-validation is degenerate.
- **Tokenisation depends on transcription choices.** Counts differ slightly between parsing conventions (e.g. 37,950 readable tokens in the replication script versus 38,718 in the test log's line table); each table states its own basis.

---

## Citation and attribution

- **Manuscript:** Beinecke Rare Book and Manuscript Library, Yale University, MS 408 (Voynich Manuscript).
- **Transcription:** Zandbergen-Landini (ZL) transliteration, Version 3b (13/05/2025), IVTFF format, by René Zandbergen and Gabriel Landini, published at <http://www.voynich.nu/>.

If you use this benchmark, please cite this repository and the ZL transcription.

## License

The code and documentation in this repository are released under the [MIT License](LICENSE). The ZL transcription and the manuscript images are not included and remain subject to their own terms.
