"""
reduce_eds.py -- reduction to the Hoffman basis by the regularized double
shuffle relations plus duality  (fallback and cross-check for
reduce_confluence.py).

STATUS LABEL: this reducer is CONDITIONAL on the completeness of
(extended double shuffle + duality) in the weight considered, i.e. on the
Ihara-Kaneko-Zagier conjecture in that weight.  Zero output certifies
equality (the relations used are theorems); a nonzero output certifies
inequality only together with the Hoffman basis theorem (hypothesis (C) of
the note) AND the completeness of these relations in that weight, which is
what the rank check below tests numerically-free but cannot prove in
general.  See Section 4 of the note.

Relations generated in weight w (all with integer coefficients, on the
2^{w-2} admissible words of weight w, Hirose's convention w(k) = e_1 e_0^{k_1-1} ...):

  (FDS)  stuffle(k, l) - w(k) sh w(l)            k, l admissible nonempty, |k|+|l| = w
  (EDS)  reg_sh(w_1 sh w_0 - w_1 * w_0),
         w_1 a nonempty NON-admissible index (ends in 1), w_0 admissible nonempty,
         |w_1| + |w_0| = w   (Ihara-Kaneko-Zagier 2006, Theorem 2).  The higher
         T^i-coefficients of Z^sh_T are relations of weight w - i and are not used.
  (DUAL) w(k) - tau(w(k))                        k admissible of weight w

Linear algebra: the rank of the relation space modulo p = 2^31 - 1 (numpy)
selects a maximal independent subset of rows; that subset is solved
exactly over Q (Fractions, or multi-modular + rational reconstruction with
exact verification for n > 300); finally EVERY generated relation is checked
to reduce to zero exactly under the resulting Hoffman expressions, which
proves rank_Q(all relations) = size of the subset.
"""
from __future__ import annotations

import argparse
import json
import os
import time
from fractions import Fraction
from typing import Dict, List, Tuple

import mzv_core as core
from mzv_core import (Index, Poly, Word, admissible_indices, compositions, depth, dual_word,
                      hoffman_indices, is_hoffman, poly_add, shuffle_words, stuffle, word_of_index)
from reduce_confluence import solve_exact, solve_modular_numpy

P_MOD = 2147483647


# ---------------------------------------------------------------------------
# Shuffle regularization with respect to trailing e_1
# ---------------------------------------------------------------------------


def reg_components(w: Word) -> Dict[int, Poly]:
    """Write the word w = u' y e_1^n (y != e_1) as
         w = sum_{i=0}^{n} X_i sh e_1^i   with  X_i = (-1)^{n-i} (u' sh e_1^{n-i}) y,
    and return {i: X_i}.  X_0 = reg_sh(w).  (Derivation: u'y(1-tx)^{-1} =
    [(u' sh exp_sh(-tx)) y] sh exp_sh(tx) in the shuffle algebra.)
    For w = e_1^n (no y): w = 1 sh e_1^n, i.e. {n: {(): 1}}."""
    n = 0
    L = len(w)
    while n < L and w[L - 1 - n] == 1:
        n += 1
    u = w[:L - n]
    if not u:
        return {n: {(): 1}}
    up, y = u[:-1], u[-1]
    out: Dict[int, Poly] = {}
    for i in range(n + 1):
        sign = -1 if (n - i) % 2 else 1
        comp: Poly = {}
        for x, c in shuffle_words(up, (1,) * (n - i)).items():
            comp[x + (y,)] = comp.get(x + (y,), 0) + sign * c
        out[i] = comp
    return out


def reg_components_poly(p: Poly) -> Dict[int, Poly]:
    out: Dict[int, Poly] = {}
    for w, c in p.items():
        for i, comp in reg_components(w).items():
            poly_add(out.setdefault(i, {}), comp, c)
    return {i: q for i, q in out.items() if q}


def all_indices(w: int) -> List[Index]:
    """All indices (compositions) of weight w, admissible or not."""
    return list(compositions(w))


# ---------------------------------------------------------------------------
# Relation generation
# ---------------------------------------------------------------------------


def generate_relations(w: int) -> List[Tuple[str, Poly]]:
    rels: List[Tuple[str, Poly]] = []
    # (FDS)
    for a in range(2, w - 1):
        b = w - a
        if b < 2 or b < a:
            continue
        for k in admissible_indices(a):
            for l in admissible_indices(b):
                if a == b and l < k:
                    continue
                rel: Poly = {}
                for m, c in stuffle(k, l).items():
                    poly_add(rel, {word_of_index(m): c})
                poly_add(rel, shuffle_words(word_of_index(k), word_of_index(l)), -1)
                if rel:
                    rels.append(("FDS stuffle(%s,%s) - shuffle" % (k, l), rel))
    # (EDS) with non-admissible w_1
    for a in range(1, w - 1):
        b = w - a
        if b < 2:
            continue
        non_adm = [k for k in all_indices(a) if k[-1] == 1]
        for k1 in non_adm:
            for k0 in admissible_indices(b):
                X: Poly = dict(shuffle_words(word_of_index(k1), word_of_index(k0)))
                for m, c in stuffle(k1, k0).items():
                    poly_add(X, {word_of_index(m): c}, -1)
                comp = reg_components_poly(X).get(0, {})
                if comp:
                    rels.append(("EDS reg_sh(w1=%s sh/* w0=%s)" % (k1, k0), comp))
    # (DUAL)
    seen = set()
    for k in admissible_indices(w):
        wk = word_of_index(k)
        dw = dual_word(wk)
        if wk == dw or (dw, wk) in seen:
            continue
        seen.add((wk, dw))
        rels.append(("DUAL %s" % (k,), {wk: 1, dw: -1}))
    return rels


# ---------------------------------------------------------------------------
# Rank mod p and greedy selection of independent rows (numpy)
# ---------------------------------------------------------------------------


def select_independent_mod_p(rows: List[List[int]], ncols: int, p: int = P_MOD) -> List[int]:
    import numpy as np

    basis = np.zeros((0, ncols), dtype=np.int64)
    pivots: List[int] = []
    chosen: List[int] = []
    for ridx, row in enumerate(rows):
        v = np.array(row, dtype=np.int64) % p
        for bi, pc in enumerate(pivots):
            if v[pc]:
                v = (v - v[pc] * basis[bi]) % p
        nz = np.nonzero(v)[0]
        if len(nz) == 0:
            continue
        pc = int(nz[0])
        inv = pow(int(v[pc]), p - 2, p)
        v = (v * inv) % p
        basis = np.vstack([basis, v[None, :]])
        pivots.append(pc)
        chosen.append(ridx)
    return chosen


# ---------------------------------------------------------------------------
# Reduction in one weight
# ---------------------------------------------------------------------------


def reduce_weight(w: int, verbose: bool = True, method: str = "auto") -> dict:
    t0 = time.time()
    adm = admissible_indices(w)
    hoff = hoffman_indices(w)
    non = [k for k in adm if not is_hoffman(k)]
    n_non, d = len(non), len(hoff)
    cols = [word_of_index(k) for k in non] + [word_of_index(b) for b in hoff]
    col = {c: i for i, c in enumerate(cols)}
    t_gen = time.time()
    rels = generate_relations(w)
    t_gen = time.time() - t_gen
    rows = []
    for name, rel in rels:
        r = [0] * len(cols)
        for ww, c in rel.items():
            if ww not in col:
                raise RuntimeError("relation %s has a non-admissible word %r" % (name, ww))
            r[col[ww]] = int(c)
        rows.append(r)
    t_sel = time.time()
    chosen = select_independent_mod_p(rows, len(cols))
    t_sel = time.time() - t_sel
    rank_p = len(chosen)
    expected = n_non
    result = {
        "weight": w, "n_admissible": len(adm), "n_hoffman": d, "n_non_hoffman": n_non,
        "n_relations_generated": len(rels), "rank_mod_p": rank_p, "expected_rank": expected,
        "time_generate": t_gen, "time_select": t_sel,
    }
    if rank_p != expected:
        result["status"] = "rank %d != 2^(w-2) - d_w = %d: no reduction to the Hoffman basis" % (rank_p, expected)
        result["time_total"] = time.time() - t0
        return result
    # Exact solve: A Y = -B, A = chosen rows restricted to non-Hoffman columns.
    A = [[rows[i][j] for j in range(n_non)] for i in chosen]
    B = [[-rows[i][n_non + j] for j in range(d)] for i in chosen]
    t_solve = time.time()
    use_mod = (method == "modular") or (method == "auto" and n_non > 300)
    if use_mod:
        Y, primes = solve_modular_numpy(A, B)
        solver = "modular+CRT primes=%s, verified exactly" % (primes,)
    else:
        Y = solve_exact(A, B)
        solver = "exact Fraction Gauss-Jordan"
    t_solve = time.time() - t_solve
    # Y[i][j]: word(non[i]) = sum_j Y[i][j] word(hoff[j]) modulo relations.
    coords: Dict[Index, List[Fraction]] = {}
    for j, b in enumerate(hoff):
        v = [Fraction(0)] * d
        v[j] = Fraction(1)
        coords[b] = v
    for i, k in enumerate(non):
        coords[k] = [Fraction(x) for x in Y[i]]
    # Exact completeness check: every generated relation must reduce to 0.
    t_chk = time.time()
    bad = 0
    for r in rows:
        acc = [Fraction(0)] * d
        for j in range(n_non):
            if r[j]:
                for t in range(d):
                    if Y[j][t]:
                        acc[t] += r[j] * Y[j][t]
        for t in range(d):
            acc[t] += r[n_non + t]
        if any(acc):
            bad += 1
    t_chk = time.time() - t_chk
    result.update({
        "status": "ok" if bad == 0 else "FAIL: %d relations do not reduce to zero" % bad,
        "rank_Q_exact": rank_p if bad == 0 else None,
        "relations_not_in_span": bad,
        "coords": coords,
        "hoffman": hoff,
        "chosen_relations": [(rels[i][0], rels[i][1]) for i in chosen],
        "solver": solver,
        "time_solve": t_solve, "time_check": t_chk, "time_total": time.time() - t0,
        "max_denominator": max(c.denominator for v in coords.values() for c in v),
        "max_numerator": max(abs(c.numerator) for v in coords.values() for c in v),
    })
    return result


def word_str(w: Word) -> str:
    return "".join(str(a) for a in w)


def to_json(res: dict) -> dict:
    out = {
        "weight": res["weight"],
        "reducer": "regularized double shuffle + duality (CONDITIONAL on completeness in this weight)",
        "diagnostics": {k: res[k] for k in res if k not in ("coords", "hoffman", "chosen_relations")},
    }
    if "coords" in res:
        out["hoffman"] = [list(b) for b in res["hoffman"]]
        out["coords"] = {",".join(map(str, k)): [str(c) for c in v] for k, v in res["coords"].items()}
        out["relations"] = [{"name": name, "poly": {word_str(w): int(c) for w, c in rel.items()}}
                            for name, rel in res["chosen_relations"]]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--wmin", type=int, default=2)
    ap.add_argument("--wmax", type=int, default=10)
    ap.add_argument("--method", default="auto", choices=["auto", "exact", "modular"])
    ap.add_argument("--outdir", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "results"))
    args = ap.parse_args(argv)
    os.makedirs(args.outdir, exist_ok=True)
    print("| weight | adm | d_w | relations generated | rank mod p | 2^(w-2)-d_w | all relations in span (exact) | max den | times gen/select/solve/check (s) |")
    print("|---|---|---|---|---|---|---|---|---|")
    for w in range(args.wmin, args.wmax + 1):
        res = reduce_weight(w, method=args.method)
        ok = res.get("status") == "ok"
        print("| %d | %d | %d | %d | %d | %d | %s | %s | %.1f / %.1f / %.1f / %.1f |" % (
            w, res["n_admissible"], res["n_hoffman"], res["n_relations_generated"], res["rank_mod_p"],
            res["expected_rank"], "yes" if ok else res.get("status"),
            res.get("max_denominator", "-"), res["time_generate"], res["time_select"],
            res.get("time_solve", 0.0), res.get("time_check", 0.0)), flush=True)
        path = os.path.join(args.outdir, "eds_w%02d.json" % w)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(to_json(res), f, indent=0)


if __name__ == "__main__":
    main()
