"""Skeleton of the OpenAI manuscript "Subset Sum in Time O(2^{0.49n})"
(OAI:Subset-Sum-in-Time-2-power-0-49n-October-4-2026), for small n.

WHAT IS IMPLEMENTED FAITHFULLY (section numbers refer to the paper)
  2.1  Isolation transform: c_i = C a_i + u_i, targets t_s = C t + s, N0 in [12n, 24n).
  2.2  Capped preliminary search: distinct-sum meet-in-the-middle on a random half,
       cap B_n = 2^{0.489985 n}, outcomes YES / NO / CONTINUE.
  2.3  Random prime P in [2^{alpha n}, 2^{1+alpha n}), alpha = 0.51772, by trial division.
  5    Alias extraction: block M of size m = 2*round(0.0567 n / 2) (at least 2), flip set F,
       masks X, Y on M with |X| = k, |Y| = m/2 - k, balanced left/right split (5.6),
       small prime P' in [2^{beta m}, 2^{1+beta m}) and residue filter j, the
       exact-integer exclusion (pairs with unreduced sum == t_s are never visited),
       disjointness test after exclusion, flip undone, alias verified and deduplicated.
  6.1  Decision rule: B_s = V_{t_s mod P} - sum over aliases of e_P(theta(I)); YES iff
       |B_s| >= 1/2 for some s.

WHAT IS NOT IMPLEMENTED (and why)
  3, 4 The modular checksum estimator (Theorem 4.1): locality-sensitive block tables,
       2^{O(sqrt n)} patterns with grid step eps/4 = 2.5e-9, Chebyshev coverage that
       needs block sizes above 1e16. Replaced here by an EXACT oracle that enumerates
       all 2^n subsets (numpy). This oracle is what makes the skeleton 2^n, so the
       skeleton can only be used as a correctness arbiter for the combinatorial parts,
       never as a timing comparison for the full algorithm.
  The paper's n^10 trials per (s, q) are replaced by a `trials` parameter shared by
  all targets (same law per target; see notes/algorithm_summary.md).
  The filtered lists are produced by direct enumeration (2^l records) rather than by
  the paper's two-stage meet-in-the-middle (2^{m + max(l,r)/2}); same lists, different
  setup cost.

Also included: `naive_frequency_estimate`, the uniform Fourier-frequency sampler the
paper rejects in Section 1.3 because E|J(k)|^2 = 2^n; used to show why Section 4 is needed.
"""
import math
import random
from math import comb, log2

import numpy as np

ALPHA = 0.51772      # prime size exponent          [paper (3.4), Section 5]
GAMMA = 0.48996      # list / sample budget exponent [paper (3.4)]
BETA = 0.48925       # small-modulus exponent        [paper (5.3)]
M_FRAC = 0.0567      # block size m ~ 0.0567 n       [paper (5.3)]
PRE_EXP = 0.489985   # preliminary list cap exponent [paper Prop. 2.4]


# ----------------------------------------------------------------------------- utilities
def is_prime(x):
    if x < 2:
        return False
    if x % 2 == 0:
        return x == 2
    r = math.isqrt(x)
    f = 3
    while f <= r:
        if x % f == 0:
            return False
        f += 2
    return True


def random_prime_in(lo, hi, rng, tries=None):
    """Uniform prime in [lo, hi) by rejection (paper, Section 6.2). None on failure."""
    tries = tries or 1000
    for _ in range(tries):
        x = rng.randrange(lo, hi)
        if is_prime(x):
            return x
    return None


def mask_sum(vals, mask):
    return sum(v for i, v in enumerate(vals) if mask >> i & 1)


# ----------------------------------------------------------------------------- 2.1 isolation
def isolate(a, t, rng):
    """Return (c, u, C, N0). Targets are t_s = C t + s, 0 <= s <= n N0."""
    n = len(a)
    N0 = 1
    while N0 < 12 * n:
        N0 *= 2
    assert 12 * n <= N0 < 24 * n
    u = [rng.randint(1, N0) for _ in range(n)]
    C = 1 + n * N0
    c = [C * ai + ui for ai, ui in zip(a, u)]
    return c, u, C, N0


# ----------------------------------------------------------------------------- 2.2 preliminary
def distinct_sums_capped(vals, cap):
    sums = [0]
    for x in vals:
        shifted = [s + x for s in sums]
        merged = sorted(set(sums) | set(shifted))
        if len(merged) > cap:
            return None
        sums = merged
    return sums


def deficiency(vals):
    """d(V) = |V| - log2 |Sigma(V)|, paper (2.2)."""
    return len(vals) - log2(len(distinct_sums_capped(vals, float("inf"))))


def preliminary_search(c, C, t, N0, rng):
    """Proposition 2.4. Returns ('YES'|'NO'|'CONTINUE', info)."""
    from bisect import bisect_left
    n = len(c)
    cap = int(2 ** (PRE_EXP * n))
    V = sorted(rng.sample(range(n), n // 2))
    Vset = set(V)
    side1 = [c[i] for i in V]
    side2 = [c[i] for i in range(n) if i not in Vset]
    L1 = distinct_sums_capped(side1, cap)
    if L1 is None:
        return "CONTINUE", dict(cap=cap, reason="side1 over cap")
    L2 = distinct_sums_capped(side2, cap)
    if L2 is None:
        return "CONTINUE", dict(cap=cap, reason="side2 over cap", len1=len(L1))
    lo, hi = C * t, C * t + n * N0
    for x in L1:
        k = bisect_left(L2, lo - x)
        if k < len(L2) and L2[k] + x <= hi:
            return "YES", dict(cap=cap, len1=len(L1), len2=len(L2))
    return "NO", dict(cap=cap, len1=len(L1), len2=len(L2))


# ----------------------------------------------------------------------------- 5 aliases
def _records(positions, wr_vals, wu_vals):
    """All subsets of `positions`: arrays (reduced weight, unreduced weight, mask)."""
    wr = np.zeros(1, dtype=np.int64)
    wu = np.zeros(1, dtype=np.int64)
    mk = np.zeros(1, dtype=np.int64)
    for p in positions:
        wr = np.concatenate([wr, wr + wr_vals[p]])
        wu = np.concatenate([wu, wu + wu_vals[p]])
        mk = np.concatenate([mk, mk | (1 << p)])
    return wr, wu, mk


def _masks_of_size(M, k, wr_vals, wu_vals):
    import itertools
    out = []
    for X in itertools.combinations(M, k):
        out.append((sum(wr_vals[i] for i in X), sum(wu_vals[i] for i in X),
                    sum(1 << i for i in X)))
    return out


def alias_extraction(c, C, t, N0, P, rng, trials=10, verbose=False):
    """Theorem 5.1 at small n. Returns (s_array, I_array) of deduplicated genuine aliases
    and a stats dict. Each alias I of target s satisfies c(I) == t_s (mod P), c(I) != t_s."""
    n = len(c)
    b = [ci % P for ci in c]
    m = max(2, 2 * round(M_FRAC * n / 2))
    nN0 = n * N0
    Ct = C * t
    Ct_mod = Ct % P
    stats = dict(m=m, trials=trials, visited_pairs=0, excluded_exact=0, left_kept=0,
                 right_kept=0, disjoint_pairs=0, saved=0, layers=0)
    found_s, found_I = [], []
    keys = np.zeros(0, dtype=np.int64)          # running deduplicated (s << n) | I

    def _fold():
        nonlocal keys, found_s, found_I
        if found_s:
            S_ = np.concatenate(found_s); I_ = np.concatenate(found_I)
            keys = np.union1d(keys, S_.astype(np.int64) * (1 << n) + I_)
            found_s, found_I = [], []

    for _trial in range(trials):
        _fold()
        M = sorted(rng.sample(range(n), m))
        Mset = set(M)
        Fmask = rng.getrandbits(n)
        bF = [(-b[i] if Fmask >> i & 1 else b[i]) for i in range(n)]
        cF = [(-c[i] if Fmask >> i & 1 else c[i]) for i in range(n)]
        sumF_b = sum(b[i] for i in range(n) if Fmask >> i & 1)
        sumF_c = sum(c[i] for i in range(n) if Fmask >> i & 1)
        rest = [i for i in range(n) if i not in Mset]
        for k in range(m // 2 + 1):
            stats["layers"] += 1
            # balanced split (5.6)
            l = round((n - m + log2(comb(m, m // 2 - k)) - log2(comb(m, k))) / 2)
            l = min(max(l, 0), n - m)
            Lpos, Rpos = rest[:l], rest[l:]
            # small prime and filter residue
            lo, hi = int(2 ** (BETA * m)), int(2 ** (1 + BETA * m))
            Pp = random_prime_in(lo, max(hi, lo + 1), rng) or 2
            j = rng.randrange(Pp)
            # left records (A subset of L, X subset of M, |X| = k), filtered by residue j
            wrA, wuA, mkA = _records(Lpos, bF, cF)
            Xs = _masks_of_size(M, k, bF, cF)
            left = []
            for xr, xu, xm in Xs:
                wr = wrA + xr
                keep = (wr % Pp) == j
                left.append((wr[keep], wuA[keep] + xu, mkA[keep], xm))
            # right records (B subset of R, Y subset of M, |Y| = m/2 - k). The paper keeps
            # those with residue T^F - j mod P' for each (s, q); when the O(n^2) targets
            # cover every residue mod P (true for n <= 33) that is every right record.
            wrB, wuB, mkB = _records(Rpos, bF, cF)
            Ys = _masks_of_size(M, m // 2 - k, bF, cF)
            wrR = np.concatenate([wrB + yr for yr, _, _ in Ys])
            wuR = np.concatenate([wuB + yu for _, yu, _ in Ys])
            mkR = np.concatenate([mkB for _ in Ys])
            ymR = np.concatenate([np.full(len(wrB), ym, dtype=np.int64) for _, _, ym in Ys])
            stats["right_kept"] += len(wrR)
            for wrL, wuL, mkL, xm in left:
                stats["left_kept"] += len(wrL)
                for idx in range(len(wrL)):
                    W = int(wrL[idx]) + wrR + sumF_b          # = sum_I b_i for the pair
                    res = W % P
                    s0 = (res - Ct_mod) % P                    # s == res - Ct (mod P)
                    unred = int(wuL[idx]) + wuR + sumF_c       # = sum_I c_i for the pair
                    jmax = (nN0 - 0) // P + 1
                    for jj in range(jmax):
                        s = s0 + jj * P
                        valid = s <= nN0
                        if not valid.any():
                            break
                        ts = Ct + s
                        exact = unred == ts
                        vis = valid & ~exact
                        stats["excluded_exact"] += int((valid & exact).sum())
                        stats["visited_pairs"] += int(vis.sum())
                        disjoint = (ymR & xm) == 0
                        sel = vis & disjoint
                        if sel.any():
                            stats["disjoint_pairs"] += int(sel.sum())
                            I = (mkL[idx] | mkR[sel] | xm | ymR[sel]) ^ Fmask
                            found_s.append(s[sel])
                            found_I.append(I)
    _fold()
    S = keys >> n
    I = keys & ((1 << n) - 1)
    stats["saved"] = len(S)
    return S, I, stats


# ----------------------------------------------------------------------------- oracle (stands in for Theorem 4.1)
def _subset_arrays(vals, n_low):
    """Doubling construction for the low n_low coordinates: array of 2^n_low sums."""
    arr = np.zeros(1, dtype=np.int64)
    for v in vals[:n_low]:
        arr = np.concatenate([arr, arr + v])
    return arr


def exact_oracle(c, P, theta, C, t, N0):
    """Enumerate all 2^n subsets. Returns
         V      : complex array over residues mod P, V[tau] = sum_{c(I) = tau mod P} e_P(theta(I))
         Bexact : complex array over s, exact bin phase sums  (paper (6.2))
         cnt_exact : int array over s, number of subsets with c(I) = t_s
         cnt_res   : int array over residues, number of subsets with c(I) = tau mod P
    """
    n = len(c)
    nN0 = n * N0
    n_low = min(n, 20)
    low_c = _subset_arrays(c, n_low)
    low_th = _subset_arrays(theta, n_low)
    high = range(n_low, n)
    V_re = np.zeros(P); V_im = np.zeros(P)
    cnt_res = np.zeros(P, dtype=np.int64)
    B_re = np.zeros(nN0 + 1); B_im = np.zeros(nN0 + 1)
    cnt_exact = np.zeros(nN0 + 1, dtype=np.int64)
    Ct = C * t
    for hm in range(1 << (n - n_low)):
        hc = sum(c[i] for k, i in enumerate(high) if hm >> k & 1)
        ht = sum(theta[i] for k, i in enumerate(high) if hm >> k & 1)
        sums = low_c + hc
        th = (low_th + ht) % P
        ang = 2 * np.pi * th / P
        cs, sn = np.cos(ang), np.sin(ang)
        res = sums % P
        V_re += np.bincount(res, weights=cs, minlength=P)
        V_im += np.bincount(res, weights=sn, minlength=P)
        cnt_res += np.bincount(res, minlength=P)
        idx = sums - Ct
        ok = (idx >= 0) & (idx <= nN0)
        if ok.any():
            B_re += np.bincount(idx[ok], weights=cs[ok], minlength=nN0 + 1)
            B_im += np.bincount(idx[ok], weights=sn[ok], minlength=nN0 + 1)
            cnt_exact += np.bincount(idx[ok], minlength=nN0 + 1)
    return V_re + 1j * V_im, B_re + 1j * B_im, cnt_exact, cnt_res


def naive_frequency_estimate(b, theta, P, tau, N, rng):
    """Uniform frequency sampling of (4.3): mean over N uniform k of
    e_P(-k tau) prod_i (1 + e_P(theta_i + k b_i)). Variance 2^n / N (paper, Section 1.3)."""
    n = len(b)
    ks = np.array([rng.randrange(P) for _ in range(N)], dtype=np.int64)
    acc = np.exp(-2j * np.pi * (ks * tau % P) / P)
    for i in range(n):
        acc = acc * (1 + np.exp(2j * np.pi * ((theta[i] + ks * b[i]) % P) / P))
    return acc.mean()


# ----------------------------------------------------------------------------- 6 the decision
def decide(a, t, rng, trials=10, use_preliminary=True, verbose=False):
    """Run the skeleton. Returns (answer: bool, diag: dict)."""
    n = len(a)
    diag = dict(n=n)
    c, u, C, N0 = isolate(a, t, rng)
    diag["targets"] = n * N0 + 1
    if use_preliminary:
        pre, info = preliminary_search(c, C, t, N0, rng)
        diag["preliminary"] = pre
        diag["preliminary_info"] = info
        if pre != "CONTINUE":
            diag["decided_by"] = "preliminary"
            return pre == "YES", diag
    lo, hi = int(2 ** (ALPHA * n)), int(2 ** (1 + ALPHA * n))
    P = random_prime_in(lo, hi, rng)
    diag["P"] = P
    S, I, st = alias_extraction(c, C, t, N0, P, rng, trials=trials, verbose=verbose)
    diag["alias_stats"] = st
    theta = [rng.randrange(P) for _ in range(n)]
    V, Bexact, cnt_exact, cnt_res = exact_oracle(c, P, theta, C, t, N0)
    nN0 = n * N0
    s_all = np.arange(nN0 + 1)
    tau_s = (C * t + s_all) % P
    # genuine-alias check of every saved record (the paper: "every saved record is a genuine alias")
    if len(I):
        cI = np.zeros(len(I), dtype=np.int64)
        thI = np.zeros(len(I), dtype=np.int64)
        for i in range(n):
            bit = (I >> i) & 1
            cI += bit * c[i]
            thI += bit * theta[i]
        ts = C * t + S
        genuine = np.all((cI % P) == (ts % P)) and np.all(cI != ts)
        diag["all_saved_genuine"] = bool(genuine)
        ph = np.exp(2j * np.pi * (thI % P) / P)
        alias_phase = np.zeros(nN0 + 1, dtype=complex)
        np.add.at(alias_phase, S, ph)
    else:
        diag["all_saved_genuine"] = True
        alias_phase = np.zeros(nN0 + 1, dtype=complex)
    true_alias_count = cnt_res[tau_s] - cnt_exact
    diag["true_aliases_total"] = int(true_alias_count.sum())
    diag["found_aliases_total"] = int(len(S))
    diag["alias_recall"] = (len(S) / true_alias_count.sum()) if true_alias_count.sum() else 1.0
    Bhat = V[tau_s] - alias_phase
    diag["max_abs_Bhat"] = float(np.abs(Bhat).max())
    diag["max_abs_Bexact"] = float(np.abs(Bexact).max())
    diag["isolated_bins"] = int((cnt_exact == 1).sum())
    diag["nonempty_bins"] = int((cnt_exact > 0).sum())
    diag["identity_6_2_max_err"] = float(np.abs(Bhat - Bexact).max())
    diag["decided_by"] = "checksum"
    return bool(np.abs(Bhat).max() >= 0.5), diag


if __name__ == "__main__":
    import sys, time
    from mitm import mitm
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    rng = random.Random(7)
    a = [rng.getrandbits(n) | 1 for _ in range(n)]
    t = sum(x for x in a if rng.random() < 0.5)
    t0 = time.perf_counter()
    ans, d = decide(a, t, rng, trials=10)
    dt = time.perf_counter() - t0
    ref, _ = mitm(a, t)
    print(f"n={n} skeleton={ans} mitm={ref} time={dt:.2f}s")
    for k, v in d.items():
        print(f"  {k}: {v}")
