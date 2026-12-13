"""
reduce_confluence.py -- Hirose's reduction of admissible words to Hoffman
words modulo confluence relations (arXiv:2610.23719, Sections 1.3, 2, 5, 6).

Implemented objects (names follow the paper):

  partial(alpha, beta, p)   algebraic differential operator  d_{alpha,beta}  (Def. 7)
  T01(v)                    the map T^{01} : W_F^{(0)} -> W_F^{(1)}            (Sec. 5)
  doubling(p)               Delta : e_a -> e_a e_0                            (Sec. 4)
  D_r                       d_{z_{r-1},0} ... d_{z_1,0} d_{z_0,0}             (Sec. 6)
  pi_collapse(p)            pi : e_{z_s} -> e_z                               (Sec. 6)
  V(k), R(k)                V(k) = e_{c_1} e_0^{a_1-1} ... ,  R(k) = pi D_r Delta T01 V(k)
  phi_tensor(w)             phi_{tensor,{z}} by the recursion (2.2)
  phi_shuffle(p)            mult_sh o phi_tensor
  lam(p)                    lambda = (z -> 1) o reg_{e_z}  on A_z^{-1}  (Hirose-Sato Def. 19,
                            and (2.3) of Hirose; see the docstring of lam)
  cf_prime(p)               cf'(w) = tau_infty(lambda(w)) - lambda(phi_sh(w))
  reduce_weight(N)          relations cf'(R(k)) for k non-Hoffman, matrices M_N, M'_N,
                            exact solve over Q, Hoffman coordinates N(k).

Letters: 0 = e_0, 1 = e_1, Z = 2 = e_z (the single auxiliary letter of A_z),
AUX0 + s = e_{z_s} (the labels z_0, ..., z_r of Section 6).

Sign conventions.  Hirose's word [w(k)] evaluates to (-1)^{depth(k)} zeta(k)
(omega_1 = dt/(t-1)).  The function eval_hirose() applies exactly this map,
so every element of I_CF must evaluate numerically to 0.  The Hoffman
coordinates returned by reduce_weight() are for the plain numbers:
zeta(k) = sum_b N(k)_b zeta(b), with
N(k)_b = -(-1)^{depth(k)+depth(b)} (M_N^{-1} M'_N)_{k,b}   (Hirose, Section 1.3).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from fractions import Fraction
from functools import lru_cache
from typing import Dict, List, Tuple

import mzv_core as core
from mzv_core import (Index, Poly, Word, admissible_indices, depth, hoffman_indices,
                      is_hoffman, odd_count, poly_add, shuffle_words, tau_infty,
                      word_of_index)

Z = 2          # the auxiliary letter e_z of A_z
AUX0 = 10      # e_{z_s} is the label AUX0 + s


def is_aux(a: int) -> bool:
    return a >= Z


# ---------------------------------------------------------------------------
# Algebraic differential operators (Definition 7)
# ---------------------------------------------------------------------------


def partial_word(alpha: int, beta: int, w: Word) -> Poly:
    """d_{alpha,beta}(e_{a_1}...e_{a_n}) = sum_i ( [ {a_i,a_{i+1}} = {alpha,beta} ]
    - [ {a_{i-1},a_i} = {alpha,beta} ] ) e_{a_1} ... (hat e_{a_i}) ... e_{a_n},
    with the boundary labels (a_0, a_{n+1}) = (0, 1)."""
    if alpha == beta:
        raise ValueError("labels must be distinct")
    pair = frozenset((alpha, beta))
    out: Poly = {}
    n = len(w)
    for i in range(n):
        cur = w[i]
        left = w[i - 1] if i > 0 else 0
        right = w[i + 1] if i + 1 < n else 1
        c = (1 if frozenset((cur, right)) == pair else 0) - (1 if frozenset((left, cur)) == pair else 0)
        if c:
            key = w[:i] + w[i + 1:]
            v = out.get(key, 0) + c
            if v == 0:
                out.pop(key, None)
            else:
                out[key] = v
    return out


def partial(alpha: int, beta: int, p: Poly) -> Poly:
    out: Poly = {}
    for w, c in p.items():
        poly_add(out, partial_word(alpha, beta, w), c)
    return out


# ---------------------------------------------------------------------------
# T^{01} : W_F^{(0)} -> W_F^{(1)}   (Section 5)
#   T01(1) = 1,   T01(v) = - sum_{a in {1} u F} e_a T01( d_{a,0} v )
# ---------------------------------------------------------------------------


@lru_cache(maxsize=None)
def _T01_word(v: Word) -> Tuple[Tuple[Word, int], ...]:
    if not v:
        return (((), 1),)
    labels = {1} | {a for a in v if is_aux(a)}
    out: Dict[Word, int] = {}
    for a in sorted(labels):
        d = partial_word(a, 0, v)
        for u, c in d.items():
            for w, c2 in _T01_word(u):
                key = (a,) + w
                val = out.get(key, 0) - c * c2
                if val == 0:
                    out.pop(key, None)
                else:
                    out[key] = val
    return tuple(out.items())


def T01(p: Poly) -> Poly:
    out: Poly = {}
    for v, c in p.items():
        for w, c2 in _T01_word(v):
            val = out.get(w, 0) + c * c2
            if val == 0:
                out.pop(w, None)
            else:
                out[w] = val
    return out


# ---------------------------------------------------------------------------
# Delta, D_r, pi   (Sections 4 and 6)
# ---------------------------------------------------------------------------


def doubling(p: Poly) -> Poly:
    out: Poly = {}
    for w, c in p.items():
        key = tuple(x for a in w for x in (a, 0))
        out[key] = out.get(key, 0) + c
    return out


def apply_D(p: Poly, r: int) -> Poly:
    """D_r = d_{z_{r-1},0} ... d_{z_1,0} d_{z_0,0}: apply d_{z_0,0} first."""
    for s in range(r):
        p = partial(AUX0 + s, 0, p)
    return p


def pi_collapse(p: Poly) -> Poly:
    out: Poly = {}
    for w, c in p.items():
        key = tuple(Z if is_aux(a) else a for a in w)
        val = out.get(key, 0) + c
        if val == 0:
            out.pop(key, None)
        else:
            out[key] = val
    return out


# ---------------------------------------------------------------------------
# V(k) and R(k)   (Section 6)
# ---------------------------------------------------------------------------


def V_word(k: Index) -> Word:
    """V(k) = e_{c_1} e_0^{a_1-1} ... e_{c_d} e_0^{a_d-1}, a_i = ceil(k_i/2),
    c_i = z_s for j_s < i <= j_{s+1} where j_1<...<j_r are the odd positions."""
    d = len(k)
    odd_pos = [i for i in range(1, d + 1) if k[i - 1] % 2 == 1]  # 1-based
    r = len(odd_pos)
    j = [0] + odd_pos + [d]
    c: List[int] = [0] * (d + 1)
    for s in range(r + 1):
        for i in range(j[s] + 1, j[s + 1] + 1):
            c[i] = AUX0 + s
    out: List[int] = []
    for i in range(1, d + 1):
        a_i = (k[i - 1] + (k[i - 1] % 2)) // 2
        out.append(c[i])
        out.extend([0] * (a_i - 1))
    return tuple(out)


def R_poly(k: Index) -> Poly:
    """R(k) = pi D_r Delta T^{01} V(k) in A_z^0."""
    r = odd_count(k)
    p = T01({V_word(k): 1})
    p = doubling(p)
    p = apply_D(p, r)
    p = pi_collapse(p)
    return p


# ---------------------------------------------------------------------------
# phi_tensor, phi_shuffle   (Definition 8, recursion (2.2), Section 2.3)
# ---------------------------------------------------------------------------


def Const_word(w: Word) -> bool:
    return all(not is_aux(a) for a in w)


@lru_cache(maxsize=None)
def _phi_tensor_word(w: Word) -> Tuple[Tuple[Tuple[Word, Word], int], ...]:
    """phi_tensor(w) = Const(w) (x) 1 + phi(d_{1,0} w) e_0 + phi(d_{1,z} w) e_z."""
    out: Dict[Tuple[Word, Word], int] = {}
    if Const_word(w):
        out[(w, ())] = 1
    for b in (0, Z):
        d = partial_word(1, b, w)
        for u, c in d.items():
            for (x, y), c2 in _phi_tensor_word(u):
                key = (x, y + (b,))
                val = out.get(key, 0) + c * c2
                if val == 0:
                    out.pop(key, None)
                else:
                    out[key] = val
    return tuple(out.items())


def phi_tensor(p: Poly) -> Dict[Tuple[Word, Word], object]:
    out: Dict[Tuple[Word, Word], object] = {}
    for w, c in p.items():
        for key, c2 in _phi_tensor_word(w):
            val = out.get(key, 0) + c * c2
            if val == 0:
                out.pop(key, None)
            else:
                out[key] = val
    return out


def phi_shuffle(p: Poly) -> Poly:
    out: Poly = {}
    for (u, v), c in phi_tensor(p).items():
        for w, m in core._shuffle_words(u, v):
            val = out.get(w, 0) + c * m
            if val == 0:
                out.pop(w, None)
            else:
                out[w] = val
    return out


# ---------------------------------------------------------------------------
# lambda   (Hirose (2.3); Hirose-Sato, Definition 19)
# ---------------------------------------------------------------------------


def lam_word(w: Word) -> Poly:
    """lambda on A_z^{-1} (words whose last non-e_z letter is e_0, or e_z^m):
    shuffle-regularize the trailing e_z's (reg_{e_z}(u' e_0 e_z^m) =
    (-1)^m (u' sh e_z^m) e_0), take the constant term, then set e_z -> e_1.

    Hirose-Sato define lambda on all of A_z^0 through a further map N that
    handles words whose last non-e_z letter is e_1; those words never occur in
    R(k) or phi_sh(R(k)) (Hirose, proof of Prop. 6(i)), so this function
    raises on them instead of guessing."""
    m = 0
    n = len(w)
    while m < n and w[n - 1 - m] == Z:
        m += 1
    u = w[:n - m]
    if not u:
        return {(): 1} if m == 0 else {}
    if u[-1] != 0:
        raise NotImplementedError("lambda outside A_z^{-1}: word %r" % (w,))
    if m == 0:
        return {tuple(1 if a == Z else a for a in u): 1}
    sign = -1 if m % 2 else 1
    out: Poly = {}
    for x, c in shuffle_words(u[:-1], (Z,) * m).items():
        key = tuple(1 if a == Z else a for a in x) + (0,)
        out[key] = out.get(key, 0) + sign * c
    return {k: v for k, v in out.items() if v != 0}


def lam(p: Poly) -> Poly:
    out: Poly = {}
    for w, c in p.items():
        poly_add(out, lam_word(w), c)
    return out


def cf_prime(p: Poly) -> Poly:
    """cf'(w) = tau_infty(lambda(w)) - lambda(phi_sh(w))  in I_CF."""
    out = tau_infty(lam(p))
    poly_add(out, lam(phi_shuffle(p)), -1)
    return out


def cf_plain(p: Poly) -> Poly:
    """cf(w) = lambda(w - phi_sh(w))  (Hirose-Sato confluence relation)."""
    out = lam(p)
    poly_add(out, lam(phi_shuffle(p)), -1)
    return out


def eval_hirose(p: Poly, dps: int = 60):
    """sum_w c_w (-1)^{#e_1 in w} zeta(w): Hirose's evaluation map on A^0."""
    import mpmath
    with mpmath.workdps(dps + 10):
        total = mpmath.mpf(0)
        for w, c in p.items():
            s = -1 if sum(1 for a in w if a == 1) % 2 else 1
            cc = Fraction(c)
            total += s * mpmath.mpf(cc.numerator) / cc.denominator * core.iterated_integral_numeric(w, dps)
        return +total


# ---------------------------------------------------------------------------
# Exact linear algebra over Q
# ---------------------------------------------------------------------------


def solve_exact(M: List[List[int]], B: List[List[int]]) -> List[List[Fraction]]:
    """Solve M Y = B over Q by Gauss-Jordan elimination with Fractions.
    M is n x n (must be invertible), B is n x m.  Returns Y as n x m."""
    n = len(M)
    m = len(B[0]) if B else 0
    A = [[Fraction(x) for x in M[i]] + [Fraction(x) for x in B[i]] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            raise ValueError("matrix M_N is singular over Q")
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        if pv != 1:
            inv = 1 / pv
            A[col] = [x * inv for x in A[col]]
        rowc = A[col]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                rowr = A[r]
                A[r] = [a - f * b for a, b in zip(rowr, rowc)]
    return [row[n:] for row in A]


def solve_modular_numpy(M: List[List[int]], B: List[List[int]], check: bool = True):
    """Solve M Y = B over Q by several primes + CRT + rational reconstruction
    (numpy for the modular elimination), then verify M Y = B exactly.
    Used for the larger weights where Fraction elimination is slow."""
    import numpy as np

    n = len(M)
    m = len(B[0])
    primes = [2147483647, 2147483629, 2147483587, 2147483579, 2147483563,
              2147483549, 2147483543, 2147483497, 2147483489, 2147483477,
              2147483423, 2147483399, 2147483353, 2147483323, 2147483269,
              2147483249, 2147483237, 2147483179, 2147483171, 2147483137]
    Mnp = np.array(M, dtype=np.int64)
    Bnp = np.array(B, dtype=np.int64)
    residues = []
    used = []
    for p in primes:
        A = np.concatenate([Mnp % p, Bnp % p], axis=1).astype(np.int64)
        ok = True
        for col in range(n):
            nz = np.nonzero(A[col:, col])[0]
            if len(nz) == 0:
                ok = False
                break
            piv = col + int(nz[0])
            if piv != col:
                A[[col, piv]] = A[[piv, col]]
            inv = pow(int(A[col, col]), p - 2, p)
            A[col] = (A[col] * inv) % p
            f = A[:, col].copy()
            f[col] = 0
            nzr = np.nonzero(f)[0]
            if len(nzr):
                A[nzr] = (A[nzr] - (f[nzr, None] * A[col][None, :]) % p) % p
        if not ok:
            continue
        residues.append(A[:, n:].astype(object))
        used.append(p)
        # try rational reconstruction after each new prime
        if len(used) >= 2:
            Y = _crt_rational(residues, used, n, m)
            if Y is not None:
                if not check:
                    return Y, used
                if _verify_solution(M, B, Y):
                    return Y, used
    raise ValueError("rational reconstruction failed with %d primes" % len(used))


def _crt_rational(residues, primes, n, m):
    from math import isqrt

    mod = 1
    for p in primes:
        mod *= p
    # CRT coefficients
    coeffs = []
    for p in primes:
        Mi = mod // p
        coeffs.append(Mi * pow(Mi % p, p - 2, p))
    bound = isqrt(mod // 2)
    Y = []
    for i in range(n):
        row = []
        for j in range(m):
            x = 0
            for t, p in enumerate(primes):
                x += int(residues[t][i, j]) * coeffs[t]
            x %= mod
            fr = _rational_reconstruct(x, mod, bound)
            if fr is None:
                return None
            row.append(fr)
        Y.append(row)
    return Y


def _rational_reconstruct(a: int, mod: int, bound: int):
    """Find p/q with a*q = p mod `mod`, |p| <= bound, 0 < q <= bound."""
    r0, r1 = mod, a
    s0, s1 = 0, 1
    while r1 > bound:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
    if s1 == 0 or abs(s1) > bound:
        return None
    if s1 < 0:
        r1, s1 = -r1, -s1
    fr = Fraction(r1, s1)
    if (fr.denominator * a - fr.numerator) % mod != 0:
        return None
    return fr


def _verify_solution(M, B, Y) -> bool:
    n = len(M)
    m = len(B[0])
    for i in range(n):
        Mi = M[i]
        nzs = [(j, Mi[j]) for j in range(n) if Mi[j]]
        for c in range(m):
            s = sum(Fraction(v) * Y[j][c] for j, v in nzs)
            if s != B[i][c]:
                return False
    return True


# ---------------------------------------------------------------------------
# The reduction in one weight
# ---------------------------------------------------------------------------


def word_str(w: Word) -> str:
    return "".join({0: "0", 1: "1", Z: "z"}.get(a, "z%d" % (a - AUX0)) for a in w)


def reduce_weight(N: int, verbose: bool = True, method: str = "auto") -> dict:
    """Return a dict with Hoffman coordinates for every admissible index of
    weight N, the relations cf'(R(k)) used, and diagnostics."""
    t0 = time.time()
    adm = admissible_indices(N)
    hoff = hoffman_indices(N)
    non = [k for k in adm if not is_hoffman(k)]
    non.sort(key=lambda k: (odd_count(k), k))  # nondecreasing o(k), Section 1.3
    words_all = [word_of_index(k) for k in adm]
    col = {w: i for i, w in enumerate(words_all)}
    n_non = len(non)
    d = len(hoff)
    relations: Dict[Index, Poly] = {}
    t_rel = time.time()
    max_terms_R = 0
    for idx, k in enumerate(non):
        R = R_poly(k)
        max_terms_R = max(max_terms_R, len(R))
        rel = cf_prime(R)
        for w in rel:
            if len(w) != N or not core.is_admissible_word(w):
                raise RuntimeError("cf'(R(%r)) contains a bad word %r" % (k, w))
        relations[k] = rel
        if verbose and (idx + 1) % max(1, n_non // 8) == 0:
            print("    weight %d: %d/%d relations built (%.1fs)" % (N, idx + 1, n_non, time.time() - t_rel), flush=True)
    t_rel = time.time() - t_rel

    # Matrices M_N (non x non) and M'_N (non x hoffman), rows/cols in the order of `non`/`hoff`.
    non_col = {word_of_index(k): i for i, k in enumerate(non)}
    hoff_col = {word_of_index(b): i for i, b in enumerate(hoff)}
    M = [[0] * n_non for _ in range(n_non)]
    Mp = [[0] * d for _ in range(n_non)]
    for i, k in enumerate(non):
        for w, c in relations[k].items():
            if w in non_col:
                M[i][non_col[w]] = int(c)
            else:
                Mp[i][hoff_col[w]] = int(c)

    # Diagnostic: lower triangular mod 2 with unit diagonal (Prop. 6 / Sec. 1.3).
    tri_ok = True
    bad = []
    for i, k in enumerate(non):
        for j, b in enumerate(non):
            if odd_count(b) >= odd_count(k):
                expect = 1 if i == j else 0
                if (M[i][j] - expect) % 2 != 0:
                    tri_ok = False
                    bad.append((k, b, M[i][j]))
    nnz = sum(1 for row in M for x in row if x)
    maxabs = max([abs(x) for row in M for x in row] + [abs(x) for row in Mp for x in row] + [0])

    t_solve = time.time()
    if n_non == 0:
        Y = []
        primes_used = []
    else:
        use_modular = (method == "modular") or (method == "auto" and n_non > 300)
        if use_modular:
            Y, primes_used = solve_modular_numpy(M, Mp)
        else:
            Y = solve_exact(M, Mp)
            primes_used = []
    t_solve = time.time() - t_solve

    coords: Dict[Index, List[Fraction]] = {}
    for b in hoff:
        v = [Fraction(0)] * d
        v[hoff_col[word_of_index(b)]] = Fraction(1)
        coords[b] = v
    for i, k in enumerate(non):
        v = []
        for j, b in enumerate(hoff):
            s = -1 if (depth(k) + depth(b)) % 2 else 1
            v.append(-s * Y[i][j])
        coords[k] = v
    max_den = max([c.denominator for v in coords.values() for c in v] + [1])
    max_num = max([abs(c.numerator) for v in coords.values() for c in v] + [0])
    out = {
        "weight": N,
        "n_admissible": len(adm),
        "n_hoffman": d,
        "n_non_hoffman": n_non,
        "hoffman": hoff,
        "coords": coords,
        "relations": relations,
        "triangular_mod2": tri_ok,
        "triangular_violations": bad[:10],
        "M_nnz": nnz,
        "M_max_abs_entry": maxabs,
        "max_terms_R": max_terms_R,
        "max_denominator": max_den,
        "max_numerator": max_num,
        "time_relations": t_rel,
        "time_solve": t_solve,
        "time_total": time.time() - t0,
        "solver": ("modular+CRT, primes=%s, verified exactly" % (primes_used,)) if primes_used else "exact Fraction Gauss-Jordan",
    }
    return out


def coords_to_json(res: dict) -> dict:
    return {
        "weight": res["weight"],
        "reducer": "confluence (Hirose arXiv:2610.23719, Sec. 6): cf'(R(k)), M_N, M'_N",
        "hoffman": [list(b) for b in res["hoffman"]],
        "coords": {",".join(map(str, k)): [str(c) for c in v] for k, v in res["coords"].items()},
        "relations": {",".join(map(str, k)): {word_str(w): int(c) for w, c in rel.items()}
                      for k, rel in res["relations"].items()},
        "diagnostics": {kk: res[kk] for kk in ("n_admissible", "n_hoffman", "n_non_hoffman", "triangular_mod2",
                                                "M_nnz", "M_max_abs_entry", "max_terms_R", "max_denominator",
                                                "max_numerator", "time_relations", "time_solve", "time_total",
                                                "solver")},
    }


def selftest_relations(wmax: int = 6, dps: int = 50) -> None:
    """Check numerically that cf'(R(k)) and cf(R(k)) evaluate to 0 under
    Hirose's evaluation map, and reproduce the Hirose-Sato worked example."""
    import mpmath

    # Hirose-Sato, Remark after Def. 22: w = e_z e_1 e_0
    w = (Z, 1, 0)
    ps = phi_shuffle({w: 1})
    expected = dict(shuffle_words((1, 0), (Z,)))
    expected[(Z, 0, 0)] = expected.get((Z, 0, 0), 0) + 1
    expected[(Z, 0, Z)] = expected.get((Z, 0, Z), 0) - 1
    assert ps == expected, (ps, expected)
    rel = cf_plain({w: 1})
    assert rel == {(1, 1, 0): -1, (1, 0, 0): -1}, rel
    print("  Hirose-Sato worked example (w = e_z e_1 e_0) reproduced: cf(w) = -e_1e_1e_0 - e_1e_0e_0")
    # V(8,5,8,10) example from Section 6
    assert V_word((8, 5, 8, 10)) == (AUX0, 0, 0, 0, AUX0, 0, 0, AUX0 + 1, 0, 0, 0, AUX0 + 1, 0, 0, 0, 0)
    print("  V(8,5,8,10) matches the paper's example")
    worst = mpmath.mpf(0)
    count = 0
    for N in range(2, wmax + 1):
        for k in admissible_indices(N):
            if is_hoffman(k):
                continue
            R = R_poly(k)
            for ww in R:
                assert ww[0] != 0 and ww[-1] != 1, ("R(k) not in A_z^0", k, ww)
            rel = cf_prime(R)
            val = abs(eval_hirose(rel, dps))
            worst = max(worst, val)
            count += 1
    print("  %d relations cf'(R(k)), weights 2..%d: max |numerical value| = %s" % (count, wmax, mpmath.nstr(worst, 5)))
    assert worst < mpmath.mpf(10) ** (-dps + 5)


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--wmin", type=int, default=2)
    ap.add_argument("--wmax", type=int, default=10)
    ap.add_argument("--outdir", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "results"))
    ap.add_argument("--method", default="auto", choices=["auto", "exact", "modular"])
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args(argv)
    if args.selftest:
        selftest_relations()
        return
    os.makedirs(args.outdir, exist_ok=True)
    for N in range(args.wmin, args.wmax + 1):
        res = reduce_weight(N, method=args.method)
        print("weight %2d: adm=%4d hoff=%2d non=%4d | tri_mod2=%s | M nnz=%d maxabs=%d | maxden=%d maxnum=%d | "
              "rel %.1fs solve %.1fs total %.1fs | %s" % (
                  N, res["n_admissible"], res["n_hoffman"], res["n_non_hoffman"], res["triangular_mod2"],
                  res["M_nnz"], res["M_max_abs_entry"], res["max_denominator"], res["max_numerator"],
                  res["time_relations"], res["time_solve"], res["time_total"], res["solver"]), flush=True)
        if not res["triangular_mod2"]:
            print("   WARNING mod-2 triangularity violated, e.g. %s" % (res["triangular_violations"][:3],))
        path = os.path.join(args.outdir, "confluence_w%02d.json" % N)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(coords_to_json(res), f, indent=0)
        print("   -> %s" % path, flush=True)


if __name__ == "__main__":
    main()
