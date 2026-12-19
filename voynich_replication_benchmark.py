#!/usr/bin/env python3
"""
Voynich Manuscript Single-Seed Replication Benchmark
====================================================
Clean, self-contained replication script running directly against raw IVTFF EVA
transcription ZL3b-n.txt (Yale Beinecke MS 408).

Dependencies: Python 3 standard library + numpy only.
Fixed default seed: 20261218. Target runtime: < 60 seconds.

Usage:
    python3 voynich_replication_benchmark.py \
        --input ZL3b-n.txt \
        --output results/replication_benchmark_results.json \
        --seed 20261218

The transcription file is not distributed with this repository; see README.md
for download instructions.
"""

import argparse
import collections
import json
import math
import os
import re
import sys
import time
from typing import Dict, List, Tuple

import numpy as np
def _log_comb(n: int, k: int) -> float:
    if k < 0 or k > n:
        return -math.inf
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)


def fisher_exact_two_sided(a: int, b: int, c: int, d: int) -> float:
    """Exact two-sided Fisher's exact test p-value for a 2x2 table [[a, b], [c, d]]."""
    r1 = a + b
    r2 = c + d
    c1 = a + c
    n = r1 + r2
    if n == 0:
        return 1.0
    denom = _log_comb(n, c1)
    lo = max(0, c1 - r2)
    hi = min(r1, c1)
    obs_lp = _log_comb(r1, a) + _log_comb(r2, c1 - a) - denom
    p = 0.0
    for k in range(lo, hi + 1):
        lp = _log_comb(r1, k) + _log_comb(r2, c1 - k) - denom
        if lp <= obs_lp + 1e-12:
            p += math.exp(lp)
    return min(1.0, p)


def _rankdata(arr: np.ndarray) -> np.ndarray:
    order = np.argsort(arr, kind="mergesort")
    ranks = np.empty(len(arr), dtype=np.float64)
    s = arr[order]
    i = 0
    n = len(arr)
    while i < n:
        j = i
        while j + 1 < n and s[j + 1] == s[i]:
            j += 1
        avg_rank = 0.5 * (i + j) + 1.0
        ranks[order[i : j + 1]] = avg_rank
        i = j + 1
    return ranks


def spearman_corr(x_list: List[float], y_list: List[float]) -> Tuple[float, float]:
    """Spearman rank correlation and two-sided normal-approx p-value (accurate for n >= 30)."""
    x = _rankdata(np.asarray(x_list, dtype=np.float64))
    y = _rankdata(np.asarray(y_list, dtype=np.float64))
    xm = x - x.mean()
    ym = y - y.mean()
    den = float(np.sqrt(np.sum(xm * xm) * np.sum(ym * ym)))
    if den <= 0.0:
        return 0.0, 1.0
    rho = float(np.sum(xm * ym) / den)
    rho = max(-1.0, min(1.0, rho))
    n = len(x)
    if n <= 2 or abs(rho) >= 1.0:
        return rho, 0.0 if abs(rho) >= 1.0 else 1.0
    t_stat = abs(rho) * math.sqrt((n - 2) / max(1.0 - rho * rho, 1e-15))
    # Two-sided p-value via erfc normal approximation on t_stat (very close to t_{n-2} for n >= 50)
    pval = math.erfc(t_stat / math.sqrt(2.0))
    return rho, pval



# =============================================================================
# 1. Raw IVTFF (ZL3b-n.txt) Parser
# =============================================================================

HEADER_RE = re.compile(r"^<([^>.]+)>\s+<!([^>]*)>")
LOCUS_RE = re.compile(r"^<([^>.]+)\.([^,>]+),([^>]+)>\s*(.*)$")
TAG_RE = re.compile(r"<![^>]*>|<[^>]*>")
ALT_RE = re.compile(r"\[([^\]:]+):[^\]]*\]")

SUF_LIST = [
    "eedy", "edy", "dy", "aiin", "ain", "in", "ey", "y",
    "al", "ol", "ar", "or", "am", "om", "l", "r", "n",
]
PRE11_LIST = ["qo", "ch", "sh", "ok", "ot", "ol", "d", "y", "s", "o", "other"]
GROUP_A = {"qo", "ch", "sh"}
GROUP_B_BRIEF = {"ol", "d", "y", "ot", "other"}
BARE_PARTICLES = {"ol", "or", "ar", "al", "aiin", "ain", "dy", "y", "s", "r", "l", "o", "d"}


def folio_id(page: str) -> str:
    m = re.match(r"^(f\d+)", page)
    return m.group(1) if m else page


def is_readable(w: str) -> bool:
    return bool(w) and w.isalpha() and w.islower()


def pre11(w: str) -> str:
    for p in ("qo", "ch", "sh", "ok", "ot", "ol"):
        if w.startswith(p):
            return p
    if w and w[0] in "dys":
        return w[0]
    if w and w[0] == "o":
        return "o"
    return "other"


def suffix_eva(w: str) -> str:
    for s in SUF_LIST:
        if (w.endswith(s) and len(w) > len(s)) or (w == s):
            return s
    return "other"


def ends_y_dy(w: str) -> bool:
    return w.endswith("y")


def ends_lrn(w: str) -> bool:
    return bool(w) and w[-1] in "lrn"


def starts_ochsh(w: str) -> bool:
    return w.startswith(("o", "ch", "sh")) and not w.startswith("qo")


def parse_zl3b(path: str) -> Tuple[List[dict], Dict[str, dict]]:
    pages_meta: Dict[str, dict] = {}
    lines: List[dict] = []
    cur_page = None
    para_id = 0
    line_in_para = 0

    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        for raw_line in fh:
            line = raw_line.rstrip("\r\n")
            if not line or line.startswith("#"):
                continue

            hm = HEADER_RE.match(line)
            if hm:
                pg = hm.group(1).strip()
                meta = dict(re.findall(r"\$([A-Z])=([^\s>]+)", hm.group(2)))
                pages_meta[pg] = meta
                cur_page = pg
                continue

            lm = LOCUS_RE.match(line)
            if not lm:
                continue

            pg, locus_num, ltype, body = lm.group(1), lm.group(2), lm.group(3), lm.group(4)
            meta = pages_meta.get(pg, {})
            # Clean inline comments, tags, alternative readings, and braces
            txt = TAG_RE.sub("", body)
            txt = ALT_RE.sub(r"\1", txt)
            txt = txt.replace("{", "").replace("}", "").replace("'", "")
            raw_toks = [t.strip() for t in re.split(r"[.,\s]+", txt) if t.strip()]
            if not raw_toks:
                continue

            # Determine locus category: P (paragraph prose), C (circle/ring), R (radial spoke), L (label)
            cat = "O"
            if "P" in ltype:
                cat = "P"
            elif "C" in ltype:
                cat = "C"
            elif "R" in ltype:
                cat = "R"
            elif "L" in ltype:
                cat = "L"

            is_para_start = ltype.startswith(("@P", "*P"))
            is_para_end = ltype.startswith("=P") or "<$>" in body
            if cat == "P":
                if is_para_start or line_in_para == 0:
                    para_id += 1
                    line_in_para = 1
                else:
                    line_in_para += 1
                pid = f"{pg}:P{para_id}"
                k_in_para = line_in_para - 1
            else:
                pid = f"{pg}:{cat}{locus_num}"
                k_in_para = 0
                line_in_para = 0

            lines.append({
                "page": pg,
                "folio": folio_id(pg),
                "locus": locus_num,
                "ltype": ltype,
                "cat": cat,
                "para_id": pid,
                "k": k_in_para,
                "is_para_end": is_para_end,
                "Q": meta.get("Q", "?"),
                "I": meta.get("I", "?"),
                "L": meta.get("L", "?"),
                "H": meta.get("H", "?"),
                "raw": raw_toks,
                "readable": [w for w in raw_toks if is_readable(w)],
            })
            if is_para_end:
                line_in_para = 0

    return lines, pages_meta


# =============================================================================
# 2. Cross-Validation Information Gain (5-Fold Folio-Grouped, Hierarchical Backoff)
# =============================================================================

def assign_folio_folds(folios: List[str], n_folds: int = 5, seed: int = 20261218) -> Dict[str, int]:
    uniq = sorted(set(folios))
    rng = np.random.default_rng(seed)
    perm = rng.permutation(len(uniq))
    return {uniq[idx]: i % n_folds for i, idx in enumerate(perm)}


def eval_backoff_cv(
    contexts_list: List[List[str]],
    targets: List[str],
    folds: List[int],
    alpha_grid: Tuple[float, ...] = (0.5, 2.0, 8.0, 25.0, 80.0, 250.0, 1000.0),
) -> float:
    """
    Evaluate held-out cross-entropy (bits/token) of a hierarchical backoff model
    contexts_list = [level0_keys, level1_keys, ...] from finest to coarsest.
    Tunes each level's Dirichlet smoothing alpha sequentially on an inner 3-fold
    split of the training fold (leak-free).
    """
    n = len(targets)
    if n == 0:
        return float("nan")

    uniq_y = sorted(set(targets))
    y_to_id = {y: i for i, y in enumerate(uniq_y)}
    K = len(uniq_y)
    y_arr = np.array([y_to_id[y] for y in targets], dtype=np.int32)
    f_arr = np.array(folds, dtype=np.int32)
    uniq_f = sorted(set(folds))
    if len(uniq_f) < 2:
        return float("nan")

    levels_rev = list(reversed(contexts_list))  # coarsest -> finest
    total_bits = 0.0
    total_n = 0

    for fold in uniq_f:
        tr_idx = np.where(f_arr != fold)[0]
        te_idx = np.where(f_arr == fold)[0]
        if len(tr_idx) == 0 or len(te_idx) == 0:
            continue

        base_counts = np.bincount(y_arr[tr_idx], minlength=K).astype(np.float64)
        base_p = (base_counts + 0.5) / (base_counts.sum() + 0.5 * K)

        if not levels_rev:
            probs = base_p[y_arr[te_idx]]
            total_bits += -float(np.sum(np.log2(np.clip(probs, 1e-12, 1.0))))
            total_n += len(te_idx)
            continue

        # Inner 3-fold split on training indices by outer fold id (group-preserving)
        tr_other_folds = [f for f in uniq_f if f != fold]
        inner_groups = [tr_other_folds[i::min(3, len(tr_other_folds))] for i in range(min(3, len(tr_other_folds)))]

        # Precompute inner train/val splits
        inner_splits = []
        for grp in inner_groups:
            val_mask = np.isin(f_arr[tr_idx], grp)
            in_tr = tr_idx[~val_mask]
            in_va = tr_idx[val_mask]
            if len(in_tr) > 0 and len(in_va) > 0:
                ibc = np.bincount(y_arr[in_tr], minlength=K).astype(np.float64)
                ibp = (ibc + 0.5) / (ibc.sum() + 0.5 * K)
                inner_splits.append((in_tr, in_va, ibp))

        # Tune alpha sequentially from coarsest level to finest level
        chosen_alphas = []
        # Maintain current inner validation predictions per split
        cur_va_preds = [np.tile(ibp, (len(in_va), 1)) for _, in_va, ibp in inner_splits]

        for lvl_keys in levels_rev:
            # Build count tables per inner split
            split_tbls = []
            for in_tr, in_va, _ in inner_splits:
                tbl = collections.defaultdict(lambda: np.zeros(K, dtype=np.float64))
                for idx in in_tr:
                    tbl[lvl_keys[idx]][y_arr[idx]] += 1.0
                # Map each val item to (counts, tot) or None
                va_c = []
                for idx in in_va:
                    c = tbl.get(lvl_keys[idx])
                    va_c.append((c, float(c.sum())) if c is not None else None)
                split_tbls.append(va_c)

            best_a = alpha_grid[0]
            best_loss = float("inf")
            for a in alpha_grid:
                loss = 0.0
                cnt = 0
                for s_i, (_, in_va, _) in enumerate(inner_splits):
                    prev_p = cur_va_preds[s_i]
                    va_c = split_tbls[s_i]
                    for j, idx in enumerate(in_va):
                        item = va_c[j]
                        if item is not None:
                            c, tot = item
                            p = (c[y_arr[idx]] + a * prev_p[j, y_arr[idx]]) / (tot + a)
                        else:
                            p = prev_p[j, y_arr[idx]]
                        loss += -math.log2(max(float(p), 1e-12))
                        cnt += 1
                if cnt > 0 and loss < best_loss:
                    best_loss = loss
                    best_a = a
            chosen_alphas.append(best_a)

            # Update cur_va_preds with best_a for next finer level
            for s_i, (_, in_va, _) in enumerate(inner_splits):
                prev_p = cur_va_preds[s_i]
                va_c = split_tbls[s_i]
                new_p = prev_p.copy()
                for j in range(len(in_va)):
                    item = va_c[j]
                    if item is not None:
                        c, tot = item
                        new_p[j] = (c + best_a * prev_p[j]) / (tot + best_a)
                cur_va_preds[s_i] = new_p

        # Fit full training fold tables and evaluate on outer test fold
        level_tables = []
        for lvl_keys in levels_rev:
            tbl = collections.defaultdict(lambda: np.zeros(K, dtype=np.float64))
            for idx in tr_idx:
                tbl[lvl_keys[idx]][y_arr[idx]] += 1.0
            level_tables.append(tbl)

        for idx in te_idx:
            p_vec = base_p
            for lvl_keys, tbl, a in zip(levels_rev, level_tables, chosen_alphas):
                c = tbl.get(lvl_keys[idx])
                if c is not None:
                    tot = c.sum()
                    p_vec = (c + a * p_vec) / (tot + a)
            prob = max(float(p_vec[y_arr[idx]]), 1e-12)
            total_bits += -math.log2(prob)
            total_n += 1

    return total_bits / total_n if total_n > 0 else float("nan")

def compute_section_cv_metrics(
    lines: List[dict],
    seed: int = 20261218,
    rejoin_pairs: set = None,
) -> dict:
    """
    Compute 5-fold folio-grouped CV metrics on Line 2+, lines >= 5, interior Pos 3..N-2
    using EVA Prefix-11 target and EVA Suffix-18 predictor, plus within-line vs across-line wrap.
    """
    work_lines = []
    for L in lines:
        toks = L["raw"]
        if rejoin_pairs:
            merged = []
            i = 0
            while i < len(toks):
                if i + 1 < len(toks) and (toks[i], toks[i + 1]) in rejoin_pairs:
                    merged.append(toks[i] + toks[i + 1])
                    i += 2
                else:
                    merged.append(toks[i])
                    i += 1
            toks = merged
        work_lines.append((L, toks))

    folios = [L["folio"] for L, _ in work_lines]
    fmap = assign_folio_folds(folios, n_folds=5, seed=seed)

    # Interior transitions (Line 2+, N >= 5, Pos 3..N-2 -> indices 2..N-2)
    w_prev, s_prev, p_prev, p_curr, f_int = [], [], [], [], []
    # All within-line transitions
    ws_prev, wp_curr, wf_in = [], [], []
    # Across-line wrap transitions within same paragraph
    as_prev, ap_curr, af_wr = [], [], []

    by_para = collections.defaultdict(list)
    for L, toks in work_lines:
        by_para[L["para_id"]].append((L, toks))
        N = len(toks)
        fold = fmap[L["folio"]]
        for i in range(1, N):
            if is_readable(toks[i - 1]) and is_readable(toks[i]):
                ws_prev.append(suffix_eva(toks[i - 1]))
                wp_curr.append(pre11(toks[i]))
                wf_in.append(fold)
        if L["k"] >= 1 and N >= 5:
            for i in range(2, N - 1):
                if is_readable(toks[i - 1]) and is_readable(toks[i]):
                    w_prev.append(toks[i - 1])
                    s_prev.append(suffix_eva(toks[i - 1]))
                    p_prev.append(pre11(toks[i - 1]))
                    p_curr.append(pre11(toks[i]))
                    f_int.append(fold)

    for pid, plines in by_para.items():
        for j in range(1, len(plines)):
            L0, t0 = plines[j - 1]
            L1, t1 = plines[j]
            if t0 and t1 and is_readable(t0[-1]) and is_readable(t1[0]):
                as_prev.append(suffix_eva(t0[-1]))
                ap_curr.append(pre11(t1[0]))
                af_wr.append(fmap[L1["folio"]])

    # Within vs Across CV gain
    h0_in = eval_backoff_cv([], wp_curr, wf_in)
    hs_in = eval_backoff_cv([ws_prev], wp_curr, wf_in)
    within_gain = h0_in - hs_in

    h0_wr = eval_backoff_cv([], ap_curr, af_wr)
    hs_wr = eval_backoff_cv([as_prev], ap_curr, af_wr)
    across_gain = h0_wr - hs_wr
    retention = (across_gain / within_gain) if (within_gain and abs(within_gain) > 1e-6) else float("nan")

    # Interior CV metrics
    h0 = eval_backoff_cv([], p_curr, f_int)
    h_suf = eval_backoff_cv([s_prev], p_curr, f_int)
    h_pre = eval_backoff_cv([p_prev], p_curr, f_int)
    h_mk1 = eval_backoff_cv([w_prev, s_prev], p_curr, f_int)

    suf_gain = h0 - h_suf
    pre_gain = h0 - h_pre
    mk1_gain = h0 - h_mk1
    residue = mk1_gain - suf_gain
    suf_share = (suf_gain / mk1_gain * 100.0) if (mk1_gain and mk1_gain > 1e-6) else float("nan")
    pre_share = (pre_gain / mk1_gain * 100.0) if (mk1_gain and mk1_gain > 1e-6) else float("nan")

    return {
        "n_lines": len(work_lines),
        "n_folios": len(set(folios)),
        "n_tokens": sum(len([w for w in toks if is_readable(w)]) for _, toks in work_lines),
        "n_interior": len(p_curr),
        "within_cv_bits": round(within_gain, 4),
        "across_cv_bits": round(across_gain, 4),
        "wrap_retention_pct": round(retention * 100.0, 2) if not math.isnan(retention) else None,
        "mk1_cv_bits": round(mk1_gain, 4),
        "suffix_cv_bits": round(suf_gain, 4),
        "suffix_share_pct": round(suf_share, 2) if not math.isnan(suf_share) else None,
        "residue_bits": round(residue, 4),
        "prefix_prev_share_pct": round(pre_share, 2) if not math.isnan(pre_share) else None,
    }


# =============================================================================
# 3. Law 1: Hard Line-Break Reset (Transition Lifts)
# =============================================================================

def compute_wrap_lifts(lines: List[dict]) -> dict:
    by_para = collections.defaultdict(list)
    in_pairs, wr_pairs = [], []
    for L in lines:
        by_para[L["para_id"]].append(L)
        toks = L["raw"]
        for i in range(1, len(toks)):
            if is_readable(toks[i - 1]) and is_readable(toks[i]):
                in_pairs.append((toks[i - 1], toks[i]))
    for plines in by_para.values():
        for j in range(1, len(plines)):
            t0, t1 = plines[j - 1]["raw"], plines[j]["raw"]
            if t0 and t1 and is_readable(t0[-1]) and is_readable(t1[0]):
                wr_pairs.append((t0[-1], t1[0]))

    def rule_stats(pairs, pred_a, pred_b):
        n = len(pairs)
        a_tot = sum(1 for u, _ in pairs if pred_a(u))
        b_tot = sum(1 for _, v in pairs if pred_b(v))
        ab = sum(1 for u, v in pairs if pred_a(u) and pred_b(v))
        a_nb = a_tot - ab
        na_b = b_tot - ab
        na_nb = n - a_tot - b_tot + ab
        rate = ab / a_tot if a_tot else 0.0
        base = b_tot / n if n else 0.0
        lift = rate / base if base else 0.0
        pval = fisher_exact_two_sided(ab, a_nb, na_b, na_nb)
        return {"n_pairs": n, "rate_pct": round(rate * 100.0, 2), "base_pct": round(base * 100.0, 2),
                "lift": round(lift, 3), "p": float(f"{pval:.3e}")}

    return {
        "within_y_to_qo": rule_stats(in_pairs, ends_y_dy, lambda v: v.startswith("qo")),
        "wrap_y_to_qo": rule_stats(wr_pairs, ends_y_dy, lambda v: v.startswith("qo")),
        "within_lrn_to_ochsh": rule_stats(in_pairs, ends_lrn, starts_ochsh),
        "wrap_lrn_to_ochsh": rule_stats(wr_pairs, ends_lrn, starts_ochsh),
    }


# =============================================================================
# 4. Law 3: Right-Margin -m Compression & Width Correlation
# =============================================================================

def compute_margin_m_and_width(lines: List[dict], include_width: bool = True) -> dict:
    pos1_m = pos1_tot = int_m = int_tot = 0
    folio_widths = collections.defaultdict(list)
    for L in lines:
        toks = L["readable"]
        if not toks:
            continue
        line_chars = sum(len(w) for w in toks) + max(0, len(toks) - 1)
        folio_widths[L["folio"]].append(line_chars)
        if len(toks) >= 2:
            pos1_tot += 1
            if toks[-1].endswith("m"):
                pos1_m += 1
            for w in toks[:-1]:
                int_tot += 1
                if w.endswith("m"):
                    int_m += 1

    pval = fisher_exact_two_sided(pos1_m, pos1_tot - pos1_m, int_m, int_tot - int_m)
    out = {
        "pos1_m": pos1_m,
        "pos1_n": pos1_tot,
        "pos1_m_pct": round(100.0 * pos1_m / pos1_tot, 2) if pos1_tot else 0.0,
        "interior_m": int_m,
        "interior_n": int_tot,
        "interior_m_pct": round(100.0 * int_m / int_tot, 2) if int_tot else 0.0,
        "fisher_p": float(f"{pval:.3e}"),
    }

    if include_width:
        f_med = {f: float(np.median(ws)) for f, ws in folio_widths.items() if ws}
        rem_list, len_list = [], []
        for L in lines:
            toks = L["readable"]
            if L["k"] >= 1 and len(toks) >= 5 and L["folio"] in f_med:
                prefix_chars = sum(len(w) for w in toks[:-1]) + len(toks) - 1
                rem = f_med[L["folio"]] - prefix_chars
                rem_list.append(rem)
                len_list.append(len(toks[-1]))
        if len(rem_list) >= 10:
            rho, rp = spearman_corr(rem_list, len_list)
            out["width_rho"] = round(float(rho), 4)
            out["width_rho_p"] = float(f"{rp:.3e}")
            out["width_n_lines"] = len(rem_list)
    return out


# =============================================================================
# 5. Law 4: Optional-Space Splitting (Fused Bigrams & Tier-3 Rejoining)
# =============================================================================

def compute_optional_spaces(lines: List[dict], all_vocab: set, seed: int = 20261218) -> dict:
    # Count interior bigrams (Line 2+, N >= 5) and unigrams to score excess bigrams by PMI-weighted count
    bi = collections.Counter()
    uni = collections.Counter()
    tot_bi = 0
    for L in lines:
        toks = L["raw"]
        if L["k"] >= 1 and len(toks) >= 5:
            for i in range(1, len(toks)):
                if is_readable(toks[i - 1]) and is_readable(toks[i]):
                    bi[(toks[i - 1], toks[i])] += 1
                    uni[toks[i - 1]] += 1
                    uni[toks[i]] += 1
                    tot_bi += 1

    # Score directional excess bigrams (count >= 4, obs > exp)
    scored = []
    tot_u = sum(uni.values()) or 1
    for (a, b), c in bi.items():
        if c < 4:
            continue
        exp = (uni[a] / tot_u) * (uni[b] / tot_u) * tot_bi
        excess = c * math.log2(max(c / max(exp, 1e-9), 1.0))
        scored.append((excess, c, a, b))
    scored.sort(reverse=True)
    top50 = [(a, b) for _, _, a, b in scored[:50]]
    fused_top50 = sum(1 for a, b in top50 if (a + b) in all_vocab)

    # Control: random sample of non-top50 interior bigrams with count >= 2
    pool = [(a, b) for (a, b), c in bi.items() if c >= 2 and (a, b) not in set(top50)]
    rng = np.random.default_rng(seed)
    n_draws = 500
    ctrl_counts = []
    for _ in range(n_draws):
        idx = rng.choice(len(pool), size=min(50, len(pool)), replace=False)
        ctrl_counts.append(sum(1 for k in idx if (pool[k][0] + pool[k][1]) in all_vocab))
    ctrl_mean = float(np.mean(ctrl_counts))
    pval = (sum(1 for x in ctrl_counts if x >= fused_top50) + 1) / (n_draws + 1)

    # Tier-3 rejoining: all pairs occurring >= 2 times whose concatenation exists in corpus vocabulary
    tier3_pairs = {(a, b) for (a, b), c in bi.items() if c >= 2 and (a + b) in all_vocab}
    base_cv = compute_section_cv_metrics(lines, seed=seed, rejoin_pairs=None)
    rejoin_cv = compute_section_cv_metrics(lines, seed=seed, rejoin_pairs=tier3_pairs)

    return {
        "top50_fused_count": fused_top50,
        "top50_fused_pct": round(100.0 * fused_top50 / max(len(top50), 1), 1),
        "control_fused_mean": round(ctrl_mean, 2),
        "control_fused_pct": round(100.0 * ctrl_mean / max(len(top50), 1), 1),
        "perm_p": round(float(pval), 4),
        "tier3_pair_types": len(tier3_pairs),
        "residue_before_bits": base_cv["residue_bits"],
        "residue_after_tier3_bits": rejoin_cv["residue_bits"],
        "residue_reduction_pct": round(
            100.0 * (base_cv["residue_bits"] - rejoin_cv["residue_bits"]) / max(base_cv["residue_bits"], 1e-9), 1
        ),
        "suffix_share_after_tier3_pct": rejoin_cv["suffix_share_pct"],
    }


# =============================================================================
# 6. Law 5: Scribal Hand Cadence Split & Bare-Prefix Bottleneck
# =============================================================================

def compute_lag_cadence(lines: List[dict], n_shuf: int = 50, seed: int = 20261218) -> dict:
    """
    Lag-1 and lag-2 same-prefix rate minus within-line shuffle mean (Pos 2..N-1 held interior,
    Line 2+, lines >= 5), decomposed into Group A {qo,ch,sh} and Group B {ol,d,y,ot,other}.
    """
    seqs = []
    for L in lines:
        toks = L["raw"]
        if L["k"] >= 1 and len(toks) >= 5:
            interior = [pre11(w) for w in toks[1:-1] if is_readable(w)]
            if len(interior) >= 3:
                seqs.append(interior)

    def lag_rates(seq_list, lag):
        tot = 0
        same_all = same_a = same_b = 0
        by_p = collections.Counter()
        for s in seq_list:
            for i in range(len(s) - lag):
                tot += 1
                if s[i] == s[i + lag]:
                    same_all += 1
                    p = s[i]
                    by_p[p] += 1
                    if p in GROUP_A:
                        same_a += 1
                    if p in GROUP_B_BRIEF:
                        same_b += 1
        if tot == 0:
            return 0.0, 0.0, 0.0, {}
        return same_all / tot, same_a / tot, same_b / tot, {k: v / tot for k, v in by_p.items()}

    obs1, obs1_a, obs1_b, obs1_p = lag_rates(seqs, 1)
    obs2, obs2_a, obs2_b, obs2_p = lag_rates(seqs, 2)

    rng = np.random.default_rng(seed)
    sh1, sh1_a, sh1_b = [], [], []
    sh2, sh2_a, sh2_b = [], [], []
    sh1_p = collections.defaultdict(list)

    for _ in range(n_shuf):
        shuf_seqs = [list(rng.permutation(s)) for s in seqs]
        r1, r1a, r1b, r1p = lag_rates(shuf_seqs, 1)
        r2, r2a, r2b, _ = lag_rates(shuf_seqs, 2)
        sh1.append(r1); sh1_a.append(r1a); sh1_b.append(r1b)
        sh2.append(r2); sh2_a.append(r2a); sh2_b.append(r2b)
        for p in ("qo", "ch", "sh"):
            sh1_p[p].append(r1p.get(p, 0.0))

    return {
        "n_lines": len(seqs),
        "lag1_minus_shuf": round(obs1 - float(np.mean(sh1)), 4),
        "lag1_groupA_qo_ch_sh": round(obs1_a - float(np.mean(sh1_a)), 4),
        "lag1_groupB_ol_d_y_ot_other": round(obs1_b - float(np.mean(sh1_b)), 4),
        "lag1_ch": round(obs1_p.get("ch", 0.0) - float(np.mean(sh1_p["ch"])), 4),
        "lag1_sh": round(obs1_p.get("sh", 0.0) - float(np.mean(sh1_p["sh"])), 4),
        "lag1_qo": round(obs1_p.get("qo", 0.0) - float(np.mean(sh1_p["qo"])), 4),
        "lag2_minus_shuf": round(obs2 - float(np.mean(sh2)), 4),
        "lag2_groupA_qo_ch_sh": round(obs2_a - float(np.mean(sh2_a)), 4),
        "lag2_groupB_ol_d_y_ot_other": round(obs2_b - float(np.mean(sh2_b)), 4),
    }


def compute_q20_bottleneck(q20_lines: List[dict], seed: int = 20261218) -> dict:
    # Split EVA 'other' by first character (top chars >= 1% of 'other' + other:rare -> 20 classes)
    oc = collections.Counter()
    for L in q20_lines:
        for w in L["readable"]:
            if pre11(w) == "other":
                oc[w[0]] += 1
    tot_o = sum(oc.values()) or 1
    keep_chars = {c for c, n in oc.most_common(10) if n >= 0.01 * tot_o}

    def head20(w: str) -> str:
        p = pre11(w)
        if p != "other":
            return p
        return "other:" + (w[0] if w[0] in keep_chars else "rare")

    fmap = assign_folio_folds([L["folio"] for L in q20_lines], n_folds=5, seed=seed)
    s_prev, t11, t20, folds = [], [], [], []
    for L in q20_lines:
        toks = L["raw"]
        if L["k"] >= 1 and len(toks) >= 5:
            for i in range(2, len(toks) - 1):
                if is_readable(toks[i - 1]) and is_readable(toks[i]):
                    s_prev.append(suffix_eva(toks[i - 1]))
                    t11.append(pre11(toks[i]))
                    t20.append(head20(toks[i]))
                    folds.append(fmap[L["folio"]])

    g11 = eval_backoff_cv([], t11, folds) - eval_backoff_cv([s_prev], t11, folds)
    g20 = eval_backoff_cv([], t20, folds) - eval_backoff_cv([s_prev], t20, folds)
    return {
        "n_interior": len(s_prev),
        "n_classes_11": len(set(t11)),
        "n_classes_20": len(set(t20)),
        "keep_other_chars": sorted(keep_chars),
        "cv_gain_11class_bits": round(g11, 4),
        "cv_gain_20class_bits": round(g20, 4),
        "gain_lift_bits": round(g20 - g11, 4),
    }


# =============================================================================
# 7. Law 6: Fast Single-Seed Generative Verification (Model 4, 6c, 6f-1)
# =============================================================================

def weighted_choice(rng: np.random.Generator, items: List[str], weights: np.ndarray) -> str:
    w = weights / weights.sum()
    return items[int(rng.choice(len(items), p=w))]


def mutate_one_char(w: str, rng: np.random.Generator, alphabet: List[str]) -> str:
    if len(w) <= 1:
        return w
    pos = int(rng.integers(0, len(w)))
    ch = alphabet[int(rng.integers(0, len(alphabet)))]
    if ch == w[pos]:
        ch = alphabet[(alphabet.index(ch) + 1) % len(alphabet)]
    return w[:pos] + ch + w[pos + 1:]


def ed1_rate_and_ratio(lines: List[dict], seed: int = 20261218) -> Tuple[float, float]:
    def is_ed1(a: str, b: str) -> bool:
        if a == b or abs(len(a) - len(b)) > 1:
            return False
        if len(a) == len(b):
            return sum(x != y for x, y in zip(a, b)) == 1
        if len(a) > len(b):
            a, b = b, a
        i = j = diff = 0
        while i < len(a) and j < len(b):
            if a[i] == b[j]:
                i += 1; j += 1
            else:
                diff += 1; j += 1
                if diff > 1:
                    return False
        return True

    pairs = []
    words = []
    for L in lines:
        toks = L["readable"]
        words.extend(toks)
        for i in range(1, len(toks)):
            pairs.append((toks[i - 1], toks[i]))
    if not pairs:
        return 0.0, 1.0
    obs = sum(1 for a, b in pairs if is_ed1(a, b)) / len(pairs)
    rng = np.random.default_rng(seed)
    perm = rng.permutation(len(words))
    shuf_ed1 = sum(1 for i in range(1, len(perm)) if is_ed1(words[perm[i - 1]], words[perm[i]])) / max(len(perm) - 1, 1)
    return round(obs * 100.0, 2), round(obs / max(shuf_ed1, 1e-9), 2)


def prefix_tvd_pos1(lines: List[dict]) -> float:
    c_int = collections.Counter()
    c_p1 = collections.Counter()
    for L in lines:
        toks = L["readable"]
        if L["k"] >= 1 and len(toks) >= 5:
            c_p1[pre11(toks[-1])] += 1
            for w in toks[2:-1]:
                c_int[pre11(w)] += 1
    ti, tp = sum(c_int.values()) or 1, sum(c_p1.values()) or 1
    return round(0.5 * sum(abs(c_p1[k] / tp - c_int[k] / ti) for k in PRE11_LIST), 4)


def run_model4_hybrid(currier_b_lines: List[dict], seed: int = 20261218) -> dict:
    """
    Single-seed Model 4 Hybrid (1-sheet suffix->word table + light local 1-letter
    near-copy self-citation + reactive width-aware Pos -1 -m margin rule) on Currier B skeleton.
    """
    rng = np.random.default_rng(seed)
    pos1_openers = collections.Counter()
    suf_to_words = collections.defaultdict(collections.Counter)
    pos_last_m = collections.Counter()
    pos_last_nonm = collections.Counter()
    folio_med_chars = collections.defaultdict(list)
    chars = collections.Counter()

    for L in currier_b_lines:
        toks = L["readable"]
        if not toks:
            continue
        folio_med_chars[L["folio"]].append(sum(len(w) for w in toks) + len(toks) - 1)
        pos1_openers[toks[0]] += 1
        for w in toks:
            chars.update(w)
        for i in range(1, len(toks)):
            suf_to_words[suffix_eva(toks[i - 1])][toks[i]] += 1
        if len(toks) >= 2:
            if toks[-1].endswith("m"):
                pos_last_m[toks[-1]] += 1
            else:
                pos_last_nonm[toks[-1]] += 1

    f_med = {f: float(np.median(v)) for f, v in folio_med_chars.items()}
    alphabet = [c for c, _ in chars.most_common(18)]

    def prep(ctr):
        items = list(ctr.keys())
        w = np.array([ctr[k] for k in items], dtype=np.float64)
        return items, w / w.sum()

    open_it, open_p = prep(pos1_openers)
    suf_tbl = {s: prep(c) for s, c in suf_to_words.items()}
    all_words_it, all_words_p = prep(collections.Counter(w for L in currier_b_lines for w in L["readable"]))
    m_it, m_p = prep(pos_last_m)
    nm_it, nm_p = prep(pos_last_nonm)

    syn_lines = []
    for L in currier_b_lines:
        n_tok = len(L["readable"])
        if n_tok == 0:
            continue
        gen = [open_it[int(rng.choice(len(open_it), p=open_p))]]
        for pos in range(1, n_tok):
            if pos == n_tok - 1 and n_tok >= 2:
                # Width-aware right-margin rule: fire -m when near/at folio median width
                cur_chars = sum(len(w) for w in gen) + len(gen)
                if not L["is_para_end"] and cur_chars >= f_med.get(L["folio"], 55.0) - 7.5 and rng.random() < 0.42:
                    w = m_it[int(rng.choice(len(m_it), p=m_p))]
                else:
                    w = nm_it[int(rng.choice(len(nm_it), p=nm_p))]
            else:
                # Light local scribe self-citation (1-letter tweak or exact repeat) with p=0.032
                u = rng.random()
                if u < 0.017:
                    w = mutate_one_char(gen[-1], rng, alphabet)
                elif u < 0.025:
                    w = gen[-1]
                else:
                    s_prev = suffix_eva(gen[-1])
                    if s_prev in suf_tbl:
                        it, pr = suf_tbl[s_prev]
                        w = it[int(rng.choice(len(it), p=pr))]
                    else:
                        w = all_words_it[int(rng.choice(len(all_words_it), p=all_words_p))]
            gen.append(w)
        syn_lines.append({**L, "raw": gen, "readable": gen})

    cv = compute_section_cv_metrics(syn_lines, seed=seed)
    ed1_pct, ed1_rat = ed1_rate_and_ratio(syn_lines, seed=seed)
    marg = compute_margin_m_and_width(syn_lines, include_width=True)
    toks = [w for L in syn_lines for w in L["readable"]]
    vc = collections.Counter(toks)
    n_tok = len(toks)
    n_types = len(vc)
    hapax_pct = round(100.0 * sum(1 for c in vc.values() if c == 1) / max(n_types, 1), 1)
    h0 = round(-sum((c / n_tok) * math.log2(c / n_tok) for c in vc.values()), 2)

    return {
        "n_tokens": n_tok,
        "n_types": n_types,
        "hapax_pct": hapax_pct,
        "H0_bits": h0,
        "within_cv_bits": cv["within_cv_bits"],
        "across_cv_bits": cv["across_cv_bits"],
        "suffix_share_pct": cv["suffix_share_pct"],
        "residue_bits": cv["residue_bits"],
        "ed1_pct": ed1_pct,
        "ed1_ratio": ed1_rat,
        "pos1_m_pct": marg["pos1_m_pct"],
        "width_rho": marg.get("width_rho"),
        "tvd_pos1": prefix_tvd_pos1(syn_lines),
    }


def run_model6_section(
    sec_lines: List[dict],
    use_20class: bool,
    eps: float,
    lam: float,
    seed: int = 20261218,
) -> dict:
    """
    Single-seed factorized morpheme-slot generator:
      - Model 6c (Q13 Balneo, use_20class=False, eps=0.48, lam=0.68)
      - Model 6f-1 (Q20 Stars, use_20class=True, eps=0.60, lam=0.85)
    """
    rng = np.random.default_rng(seed)

    # Target head function
    if use_20class:
        oc = collections.Counter(w[0] for L in sec_lines for w in L["readable"] if pre11(w) == "other")
        tot_o = sum(oc.values()) or 1
        keep_chars = {c for c, n in oc.most_common(10) if n >= 0.01 * tot_o}

        def head_fn(w: str) -> str:
            p = pre11(w)
            return p if p != "other" else ("other:" + (w[0] if w[0] in keep_chars else "rare"))
    else:
        head_fn = pre11

    openers = collections.Counter()
    suf_to_h = collections.defaultdict(collections.Counter)
    jnt_to_h = collections.defaultdict(collections.Counter)
    bare_to_h = collections.defaultdict(collections.Counter)
    h_to_w = collections.defaultdict(collections.Counter)
    pos_last_by_bin = collections.defaultdict(collections.Counter)
    para_palettes = []

    folio_med = collections.defaultdict(list)
    by_para = collections.defaultdict(list)
    for L in sec_lines:
        by_para[L["para_id"]].append(L)
        toks = L["readable"]
        if toks:
            folio_med[L["folio"]].append(sum(len(w) for w in toks) + len(toks) - 1)
    f_med = {f: float(np.median(v)) for f, v in folio_med.items()}

    for plines in by_para.values():
        pc = collections.Counter(pre11(w) for L in plines for w in L["readable"])
        top3 = {k for k, _ in pc.most_common(3)}
        if top3:
            para_palettes.append(top3)

    for L in sec_lines:
        toks = L["readable"]
        if not toks:
            continue
        openers[toks[0]] += 1
        for i, w in enumerate(toks):
            h_to_w[head_fn(w)][w] += 1
            if i >= 1:
                pw = toks[i - 1]
                h = head_fn(w)
                suf_to_h[suffix_eva(pw)][h] += 1
                jnt_to_h[(pre11(pw), suffix_eva(pw))][h] += 1
                if pw in BARE_PARTICLES:
                    bare_to_h[pw][h] += 1
        if L["k"] >= 1 and len(toks) >= 5:
            rem = f_med.get(L["folio"], 55.0) - (sum(len(w) for w in toks[:-1]) + len(toks) - 1)
            wbin = 0 if rem < 4 else (1 if rem < 9 else 2)
            pos_last_by_bin[(wbin, suffix_eva(toks[-2]))][toks[-1]] += 1
            pos_last_by_bin[(wbin, "*")][toks[-1]] += 1

    open_it = list(openers.keys())
    open_p = np.array([openers[k] for k in open_it], dtype=np.float64)
    open_p /= open_p.sum()

    h_w_prep = {}
    for h, ctr in h_to_w.items():
        it = list(ctr.keys())
        pr = np.array([ctr[k] for k in it], dtype=np.float64)
        h_w_prep[h] = (it, pr / pr.sum())

    all_h = sorted(h_to_w.keys())

    syn_lines = []
    for pid, plines in by_para.items():
        pal = para_palettes[int(rng.integers(0, len(para_palettes)))] if para_palettes else set()
        for L in plines:
            n_tok = len(L["readable"])
            if n_tok == 0:
                continue
            gen = [open_it[int(rng.choice(len(open_it), p=open_p))]]
            for pos in range(1, n_tok):
                pw = gen[-1]
                if pos == n_tok - 1 and L["k"] >= 1 and n_tok >= 5:
                    rem = f_med.get(L["folio"], 55.0) - (sum(len(w) for w in gen) + len(gen))
                    wbin = 0 if rem < 4 else (1 if rem < 9 else 2)
                    ctr = pos_last_by_bin.get((wbin, suffix_eva(pw)))
                    if not ctr or sum(ctr.values()) < 3:
                        ctr = pos_last_by_bin.get((wbin, "*"))
                    if ctr:
                        it = list(ctr.keys())
                        pr = np.array([ctr[k] for k in it], dtype=np.float64)
                        gen.append(weighted_choice(rng, it, pr))
                        continue

                # Choose next head class
                if pw in bare_to_h and sum(bare_to_h[pw].values()) >= 5:
                    dist = bare_to_h[pw]
                elif (pre11(pw), suffix_eva(pw)) in jnt_to_h and sum(jnt_to_h[(pre11(pw), suffix_eva(pw))].values()) >= 5:
                    dist = jnt_to_h[(pre11(pw), suffix_eva(pw))]
                else:
                    dist = suf_to_h.get(suffix_eva(pw), collections.Counter({h: 1 for h in all_h}))

                hs = list(dist.keys())
                wts = np.array([dist[h] for h in hs], dtype=np.float64)
                prev_p11 = pre11(pw)
                for idx_h, h in enumerate(hs):
                    h_p11 = "other" if h.startswith("other:") else h
                    if pal and h_p11 not in pal:
                        wts[idx_h] *= eps
                    if h_p11 == prev_p11:
                        wts[idx_h] *= lam
                if wts.sum() <= 0:
                    wts = np.ones(len(hs), dtype=np.float64)
                chosen_h = weighted_choice(rng, hs, wts)
                it, pr = h_w_prep[chosen_h]
                gen.append(it[int(rng.choice(len(it), p=pr))])

            syn_lines.append({**L, "raw": gen, "readable": gen})

    cv = compute_section_cv_metrics(syn_lines, seed=seed)
    marg = compute_margin_m_and_width(syn_lines, include_width=True)
    cad = compute_lag_cadence(syn_lines, n_shuf=30, seed=seed)
    return {
        "within_cv_bits": cv["within_cv_bits"],
        "across_cv_bits": cv["across_cv_bits"],
        "mk1_cv_bits": cv["mk1_cv_bits"],
        "suffix_share_pct": cv["suffix_share_pct"],
        "residue_bits": cv["residue_bits"],
        "prefix_prev_share_pct": cv["prefix_prev_share_pct"],
        "tvd_pos1": prefix_tvd_pos1(syn_lines),
        "width_rho": marg.get("width_rho"),
        "lag1_minus_shuf": cad["lag1_minus_shuf"],
        "lag2_minus_shuf": cad["lag2_minus_shuf"],
    }


# =============================================================================
# 8. Main Driver
# =============================================================================

def main():
    t0 = time.time()
    ap = argparse.ArgumentParser(description="Voynich Manuscript Single-Seed Replication Benchmark")
    ap.add_argument("--input", default="ZL3b-n.txt", help="Path to raw ZL3b-n.txt (default: ./ZL3b-n.txt)")
    ap.add_argument("--output", default=os.path.join("results", "replication_benchmark_results.json"), help="Output JSON path (default: results/replication_benchmark_results.json)")
    ap.add_argument("--seed", type=int, default=20261218, help="Single fixed random seed")
    args = ap.parse_args()

    if not os.path.isfile(args.input):
        sys.exit(
            f"Input transcription not found: {args.input}\n"
            "Download ZL3b-n.txt (see README.md) and pass it with --input path/to/ZL3b-n.txt"
        )
    lines, pages_meta = parse_zl3b(args.input)
    all_vocab = {w for L in lines for w in L["readable"]}
    total_tokens = sum(len(L["readable"]) for L in lines)

    # Partition corpus into canonical sections
    prose_all = [L for L in lines if L["cat"] == "P"]
    currier_b = [L for L in prose_all if L["L"] == "B"]
    currier_a = [L for L in prose_all if L["L"] == "A"]
    q13_balneo = [L for L in currier_b if L["Q"] == "M"]  # f75-f84, Hand 2
    q20_stars = [L for L in currier_b if L["Q"] == "T"]   # f103-f116, Hand 3
    herbal_a = [L for L in currier_a if L["I"] == "H"]
    herbal_b_all = [L for L in currier_b if L["I"] == "H"]
    herbal_b_early = [L for L in herbal_b_all if int(re.sub(r"\D", "", L["folio"])) <= 66]
    herbal_b_late = [L for L in herbal_b_all if int(re.sub(r"\D", "", L["folio"])) >= 94]

    astro_pages = {p for p in pages_meta if re.match(r"^f(67|68|69|70r|70v1)", p)}
    astro_all = [L for L in lines if L["page"] in astro_pages]
    astro_spokes = [L for L in astro_all if L["cat"] == "R"]
    astro_prose = [L for L in astro_all if L["cat"] == "P"]

    fros_lines = [L for L in lines if L["page"] == "fRos"]
    rosette_surr_prose = [L for L in lines if re.match(r"^f(85|86)", L["page"]) and L["cat"] == "P"]

    def inv(subset):
        return {
            "pages": len(set(L["page"] for L in subset)),
            "folios": len(set(L["folio"] for L in subset)),
            "lines": len(subset),
            "tokens": sum(len(L["readable"]) for L in subset),
            "hands": dict(collections.Counter(L["H"] for L in subset)),
        }

    inventory = {
        "whole_manuscript_all_loci": inv(lines),
        "currier_b_prose": inv(currier_b),
        "currier_a_prose": inv(currier_a),
        "q13_balneo_hand2": inv(q13_balneo),
        "q20_stars_hand3": inv(q20_stars),
        "herbal_a": inv(herbal_a),
        "herbal_b_f26_f66": inv(herbal_b_early),
        "herbal_b_f94_f95": inv(herbal_b_late),
        "astrological_f67_f70v1": inv(astro_all),
        "rosettes_fRos": inv(fros_lines),
        "rosettes_surrounding_f85_f86_prose": inv(rosette_surr_prose),
    }

    # Law 1 & Law 2: CV metrics + wrap lifts
    law1_lifts = {
        "currier_b": compute_wrap_lifts(currier_b),
        "currier_a": compute_wrap_lifts(currier_a),
    }
    law2_cv = {
        "currier_b_pooled": compute_section_cv_metrics(currier_b, seed=args.seed),
        "currier_a_pooled": compute_section_cv_metrics(currier_a, seed=args.seed),
        "q13_balneo_hand2": compute_section_cv_metrics(q13_balneo, seed=args.seed),
        "q20_stars_hand3": compute_section_cv_metrics(q20_stars, seed=args.seed),
        "herbal_a": compute_section_cv_metrics(herbal_a, seed=args.seed),
        "herbal_b_f26_f66": compute_section_cv_metrics(herbal_b_early, seed=args.seed),
        "herbal_b_pooled": compute_section_cv_metrics(herbal_b_all, seed=args.seed),
    }

    # Law 3: Right-margin -m compression & width correlation
    law3_margin = {
        "currier_b": compute_margin_m_and_width(currier_b, True),
        "currier_a": compute_margin_m_and_width(currier_a, True),
        "q13_balneo": compute_margin_m_and_width(q13_balneo, True),
        "q20_stars": compute_margin_m_and_width(q20_stars, True),
        "herbal_b_f26_f66": compute_margin_m_and_width(herbal_b_early, True),
        "herbal_b_f94_f95": compute_margin_m_and_width(herbal_b_late, True),
        "astro_spokes": compute_margin_m_and_width(astro_spokes, False),
        "astro_prose": compute_margin_m_and_width(astro_prose, False),
        "rosettes_surrounding_prose": compute_margin_m_and_width(rosette_surr_prose, False),
    }

    # Law 4: Optional-space splitting
    law4_spaces = compute_optional_spaces(currier_b, all_vocab, seed=args.seed)

    # Law 5: Scribal hand cadence split & Q20 bare-prefix bottleneck
    law5_cadence = {
        "q13_balneo_hand2": compute_lag_cadence(q13_balneo, n_shuf=50, seed=args.seed),
        "q20_stars_hand3": compute_lag_cadence(q20_stars, n_shuf=50, seed=args.seed),
        "q20_bare_prefix_bottleneck": compute_q20_bottleneck(q20_stars, seed=args.seed),
    }

    # Law 6: Single-seed generative verification (Model 4, 6c, 6f-1)
    law6_models = {
        "model4_hybrid_currier_b": run_model4_hybrid(currier_b, seed=args.seed),
        "model6c_q13_balneo": run_model6_section(q13_balneo, use_20class=False, eps=0.48, lam=0.68, seed=args.seed),
        "model6f1_q20_stars": run_model6_section(q20_stars, use_20class=True, eps=0.60, lam=0.85, seed=args.seed),
    }

    elapsed = round(time.time() - t0, 2)
    results = {
        "meta": {
            "input": os.path.basename(args.input),
            "seed": args.seed,
            "total_readable_tokens": total_tokens,
            "runtime_sec": elapsed,
        },
        "inventory": inventory,
        "law1_line_break_reset": law1_lifts,
        "law2_suffix_channel_dominance": law2_cv,
        "law3_right_margin_m_and_width": law3_margin,
        "law4_optional_spaces": law4_spaces,
        "law5_hand_cadence_and_bottleneck": law5_cadence,
        "law6_single_seed_models": law6_models,
    }

    out_dir = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(out_dir, exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=2)

    # Clean stdout summary
    print("=" * 76)
    print(f"VOYNICH SINGLE-SEED REPLICATION BENCHMARK (seed={args.seed}, {elapsed:.2f}s)")
    print("=" * 76)
    print(f"Input: {args.input} | Total readable tokens: {total_tokens:,}")
    print("\n[Law 1] Hard Line-Break Reset (Currier B):")
    b1 = law1_lifts["currier_b"]
    print(f"  -y/-dy -> qo-:      within {b1['within_y_to_qo']['rate_pct']}% ({b1['within_y_to_qo']['lift']}x) vs wrap {b1['wrap_y_to_qo']['rate_pct']}% ({b1['wrap_y_to_qo']['lift']}x, p={b1['wrap_y_to_qo']['p']})")
    print(f"  -l/-r/-n -> o/ch/sh: within {b1['within_lrn_to_ochsh']['rate_pct']}% ({b1['within_lrn_to_ochsh']['lift']}x) vs wrap {b1['wrap_lrn_to_ochsh']['rate_pct']}% ({b1['wrap_lrn_to_ochsh']['lift']}x, p={b1['wrap_lrn_to_ochsh']['p']})")
    print(f"  5-fold folio CV:    Within +{law2_cv['currier_b_pooled']['within_cv_bits']:.4f} bits vs Across {law2_cv['currier_b_pooled']['across_cv_bits']:+.4f} bits")

    print("\n[Law 2] Single-Section Suffix Channel Dominance (5-fold folio CV, EVA-11):")
    for k in ("currier_b_pooled", "currier_a_pooled", "q13_balneo_hand2", "q20_stars_hand3", "herbal_a", "herbal_b_f26_f66"):
        m = law2_cv[k]
        print(f"  {k:20s}: Within +{m['within_cv_bits']:.4f} | Mk1 +{m['mk1_cv_bits']:.4f} | SufShare {m['suffix_share_pct']}% | Residue +{m['residue_bits']:.4f}")

    print("\n[Law 3] Reactive Right-Margin -m Compression & Width Correlation:")
    for k in ("currier_b", "q13_balneo", "q20_stars", "herbal_b_f26_f66", "herbal_b_f94_f95", "astro_spokes", "astro_prose", "rosettes_surrounding_prose"):
        m = law3_margin[k]
        wr = f" | width rho={m['width_rho']:+.3f}" if "width_rho" in m else ""
        print(f"  {k:26s}: Pos-1 {m['pos1_m_pct']:5.1f}% vs int {m['interior_m_pct']:4.1f}% (p={m['fisher_p']}){wr}")

    print("\n[Law 4] Optional-Space Splitting (Currier B):")
    print(f"  Top-50 directional bigrams fused: {law4_spaces['top50_fused_count']}/50 ({law4_spaces['top50_fused_pct']}%) vs null {law4_spaces['control_fused_mean']} ({law4_spaces['control_fused_pct']}%), p={law4_spaces['perm_p']}")
    print(f"  Tier-3 rejoining ({law4_spaces['tier3_pair_types']} pairs): Residue +{law4_spaces['residue_before_bits']:.4f} -> +{law4_spaces['residue_after_tier3_bits']:.4f} (-{law4_spaces['residue_reduction_pct']}%)")

    print("\n[Law 5] Scribal Hand Cadence Split & Q20 Bare-Prefix Bottleneck:")
    c13, c20 = law5_cadence["q13_balneo_hand2"], law5_cadence["q20_stars_hand3"]
    bn = law5_cadence["q20_bare_prefix_bottleneck"]
    print(f"  Q13 (Hand 2): lag-1 {c13['lag1_minus_shuf']:+.4f} (GrpA {c13['lag1_groupA_qo_ch_sh']:+.4f}, GrpB {c13['lag1_groupB_ol_d_y_ot_other']:+.4f}) | lag-2 {c13['lag2_minus_shuf']:+.4f}")
    print(f"  Q20 (Hand 3): lag-1 {c20['lag1_minus_shuf']:+.4f} (GrpA {c20['lag1_groupA_qo_ch_sh']:+.4f}, GrpB {c20['lag1_groupB_ol_d_y_ot_other']:+.4f}) | lag-2 {c20['lag2_minus_shuf']:+.4f}")
    print(f"  Q20 bottleneck CV: 11-class +{bn['cv_gain_11class_bits']:.4f} -> 20-class +{bn['cv_gain_20class_bits']:.4f} bits (+{bn['gain_lift_bits']:.4f})")

    print("\n[Law 6] Single-Seed Generative Verification:")
    m4 = law6_models["model4_hybrid_currier_b"]
    m6c = law6_models["model6c_q13_balneo"]
    m6f = law6_models["model6f1_q20_stars"]
    print(f"  Model 4 (B):    types={m4['n_types']} hapax={m4['hapax_pct']}% H0={m4['H0_bits']} | Within +{m4['within_cv_bits']:.4f} Across {m4['across_cv_bits']:+.4f} | ED1={m4['ed1_ratio']}x | -m={m4['pos1_m_pct']}%")
    print(f"  Model 6c (Q13): Within +{m6c['within_cv_bits']:.4f} Mk1 +{m6c['mk1_cv_bits']:.4f} SufShare {m6c['suffix_share_pct']}% Residue +{m6c['residue_bits']:.4f} TVD-1 {m6c['tvd_pos1']}")
    print(f"  Model 6f-1(Q20):Within +{m6f['within_cv_bits']:.4f} Mk1 +{m6f['mk1_cv_bits']:.4f} SufShare {m6f['suffix_share_pct']}% Residue +{m6f['residue_bits']:.4f} TVD-1 {m6f['tvd_pos1']}")
    print(f"\nSaved JSON: {args.output}")


if __name__ == "__main__":
    main()
