"""Independent re-derivation of Sections 3, 4 and 6 of the article
"An explicit lower bound for the largest prime factor of 2^n - 1 after the
2026 abc claim" (paper/main.md, version 0.5).

Written by a second agent without reusing code or text from
mersenne_bound_check.py.  Every constant of Theorem 6, Corollary 7, Lemma 8,
Proposition 9, Corollary 10 and Lemma 11 is recomputed here, the mechanics of
inequality (1) is tested against real factorizations of a^m - 1 (SymPy
factorint, m <= 60) with the *tightest* abc multiplier each triple admits, the
numbers of Section 6 are recomputed from the raw OEIS b-file and from direct
factorization (n <= 60), and the two abc multipliers (manuscript tow_6 and Lean
cutoff) are compared through iterated log_2.

Run from the code/ directory:  python independent_check.py
Writes results/independent_check.json.
"""
import json
import math
import os
import re
import sys
import time
from fractions import Fraction

import mpmath
from sympy import cyclotomic_poly, divisors, factorint, isprime, primerange, totient
from sympy.abc import x as X

mpmath.mp.dps = 120
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
DOWN = os.path.join(HERE, "..", "downloads")
LOG2 = mpmath.log(2)
OUT = {}
FAILURES = []


def report(section, ok, msg):
    tag = "OK  " if ok else "FAIL"
    print("[%s] %s: %s" % (tag, section, msg))
    if not ok:
        FAILURES.append((section, msg))


def phi_a(m, a):
    """Phi_m(a) exactly via SymPy's cyclotomic polynomial (not via the Moebius product)."""
    return int(cyclotomic_poly(m, X).subs(X, a))


def rad(fac):
    r = 1
    for q in fac:
        r *= q
    return r


# ----------------------------------------------------------------------------
# A. Lemma 2: the constant 147/512
# ----------------------------------------------------------------------------
def check_lemma2():
    sec = "Lemma 2"
    # 147/512 = (1/2)(3/4)(7/8)(1 - sum_{d>=4} 2^-d) = (1/2)(3/4)(7/8)(7/8)
    c = Fraction(1, 2) * Fraction(3, 4) * Fraction(7, 8) * (1 - Fraction(1, 8))
    report(sec, c == Fraction(147, 512), "(1/2)(3/4)(7/8)(1 - 1/8) = %s; claimed 147/512" % c)
    report(sec, Fraction(147, 512) > Fraction(1, 4), "147/512 = %.6f > 1/4" % float(c))
    # the true infinite product prod_{d>=1}(1 - 2^-d) = (1/2; 1/2)_inf
    prod = mpmath.qp(mpmath.mpf(1) / 2)  # q-Pochhammer (a;q)_inf with a = q = 1/2
    report(sec, prod >= mpmath.mpf(147) / 512,
           "prod_{d>=1}(1-2^-d) = %s >= 147/512 = %.9f" % (mpmath.nstr(prod, 15), 147 / 512))
    # brute force: Phi_m(a) >= (147/512) a^phi(m) > a^phi(m)/4 >= a^(phi(m)-2), exact integers
    worst = (Fraction(10), None, None)
    bad = []
    for a in range(2, 8):
        for m in range(2, 201):
            v = phi_a(m, a)
            ph = int(totient(m))
            ratio = Fraction(v, a ** ph)
            if ratio < worst[0]:
                worst = (ratio, a, m)
            if not (v * 512 >= 147 * a ** ph and 4 * v > a ** ph and v >= a ** (ph - 2) if ph >= 2 else True):
                bad.append((a, m))
            if ph < 2 and not (v * 512 >= 147 * a ** ph and 4 * v > a ** ph):
                bad.append((a, m))
    report(sec, not bad, "exact check of Phi_m(a) >= (147/512) a^phi(m) > a^phi(m)/4 for 2<=a<=7, 2<=m<=200: "
                         "violations %s; min Phi_m(a)/a^phi(m) = %.6f at (a,m)=(%d,%d)"
           % (bad, float(worst[0]), worst[1], worst[2]))
    # the chain a^phi(m)/4 >= a^(phi(m)-2) needs phi(m) >= 2 or is read as a^phi(m) * a^-2;
    # a^2 >= 4 always holds for a >= 2 (the paper's justification)
    report(sec, all(a * a >= 4 for a in range(2, 100)), "a^2 >= 4 for a >= 2")
    OUT["lemma2"] = {"product_1_minus_2_pow_minus_d": mpmath.nstr(prod, 20), "constant": "147/512",
                     "min_ratio_brute": [str(worst[0]), worst[1], worst[2]]}


# ----------------------------------------------------------------------------
# B. Lemmas 1, 3, 4, 5 and Theorem 6 against real factorizations
# ----------------------------------------------------------------------------
def tow_log2_K_bracket(a, m, delta, logK):
    """Right side of (1) divided by m, i.e. the bracket, with natural logs (mpmath)."""
    ph = int(totient(m))
    return (ph - 3 - mpmath.mpf(m) * delta / (1 + delta)) * mpmath.log(a) - mpmath.log(m) - logK / (1 + delta)


def check_theorem6(bases=(2, 3, 5, 6, 7, 10), mmax=60, digit_cap=30):
    sec = "Thm 6 mechanics"
    t0 = time.time()
    deltas = [mpmath.mpf(1) / 2, mpmath.mpf(1), mpmath.mpf(2), mpmath.mpf(1) / 10]
    hypK = [1, 10, 10 ** 6]
    rows = []
    lemma1_bad, lemma3_bad, lemma4_bad, lemma5_bad, thm6_bad = [], [], [], [], []
    thm6_hyp = {str(K): {"tested": 0, "hyp_true": 0, "ineq_holds_given_hyp": 0, "nonvacuous": 0,
                         "ineq_fails_hyp_false": 0, "ineq_fails_hyp_true": []} for K in hypK}
    cache = {}
    n_instances = 0
    for a in bases:
        for m in range(2, mmax + 1):
            ph = int(totient(m))
            if ph * math.log10(a) > digit_cap:
                continue
            # factor every Phi_d(a), d | m (cached), to get the full factorization of a^m - 1
            facs = {}
            for d in divisors(m):
                if (a, d) not in cache:
                    cache[(a, d)] = factorint(phi_a(d, a))  # d = 1 gives Phi_1(a) = a - 1
                facs[d] = cache[(a, d)]
            fm = facs[m]
            Phim = phi_a(m, a)
            # Lemma 1
            for q in fm:
                if not (m % q == 0 or q % m == 1):
                    lemma1_bad.append((a, m, q))
            # full factorization of a^m - 1
            allp = {}
            for d, f in facs.items():
                for q, e in f.items():
                    allp[q] = allp.get(q, 0) + e
            N = a ** m - 1
            assert rad({q: 1 for q in allp}) and all(N % q == 0 for q in allp)
            prodcheck = 1
            for q, e in allp.items():
                prodcheck *= q ** e
            assert prodcheck == N, (a, m)
            radN = rad(allp)
            sN = Fraction(N, radN)
            P = max(allp) if allp else 1
            radPhi = rad(fm)
            # Lemma 3: rad(Phi_m(a)) >= Phi_m(a) / s(a^m - 1)
            if not Fraction(radPhi) >= Fraction(Phim) / sN:
                lemma3_bad.append((a, m))
            # Lemma 5: rad(Phi_m(a)) <= m P^((P-1)/m), P = P(a^m - 1) >= P(Phi_m(a))
            lhs5 = mpmath.log(radPhi)
            rhs5 = mpmath.log(m) + mpmath.mpf(P - 1) / m * mpmath.log(P)
            if not lhs5 <= rhs5 + mpmath.mpf(10) ** -40:
                lemma5_bad.append((a, m))
            cnt1 = sum(1 for q in fm if q % m == 1)
            if cnt1 > (P - 1) // m:
                lemma5_bad.append((a, m, "count"))
            n_instances += 1
            for delta in deltas:
                # tightest multiplier that makes (B) true on the triple (a^m - 1, 1, a^m)
                radABC = radN * rad(factorint(a))
                logKmin = m * mpmath.log(a) - (1 + delta) * mpmath.log(radABC)
                # Lemma 4 with K = K_min (exact hypothesis): rad(a^m-1) >= a^(m/(1+d)-1) K^(-1/(1+d)).
                # Substituting K_min^(1/(1+d)) = a^(m/(1+d)) / radABC, the first display is exactly
                # rad(a^m-1) >= rad(a^m-1) rad(a) / a, i.e. rad(a) <= a, and the second display
                # s(a^m-1) < a^(1+m d/(1+d)) K_min^(1/(1+d)) is exactly (a^m - 1) rad(a) < a^(m+1).
                # Both are checked as exact integer inequalities (a floating comparison fails at a=10,
                # m=60 where the margin is 10^-60), and the first also in floating point.
                rada = rad(factorint(a))
                if not rada <= a:
                    lemma4_bad.append((a, m, str(delta)))
                if not (a ** m - 1) * rada < a ** (m + 1):
                    lemma4_bad.append((a, m, str(delta), "s"))
                rhs4 = (mpmath.mpf(m) / (1 + delta) - 1) * mpmath.log(a) - logKmin / (1 + delta)
                if not mpmath.log(radN) >= rhs4 - mpmath.mpf(10) ** -40:
                    lemma4_bad.append((a, m, str(delta), "float"))
                # Theorem 6 with K = K_min: must hold, sharpest possible test of the proof
                lhs = (P - 1) * mpmath.log(P)
                rhs = m * tow_log2_K_bracket(a, m, delta, logKmin)
                row = {"a": a, "m": m, "delta": str(delta), "P": P, "phi": ph,
                       "log_Kmin": float(logKmin), "lhs": float(lhs), "rhs_Kmin": float(rhs),
                       "holds_Kmin": bool(lhs >= rhs), "slack_Kmin": float(lhs - rhs)}
                if not lhs >= rhs:
                    thm6_bad.append((a, m, str(delta), float(lhs), float(rhs)))
                # hypothetical K in {1, 10, 1e6}
                for K in hypK:
                    logK = mpmath.log(K)
                    rhsK = m * tow_log2_K_bracket(a, m, delta, logK)
                    hyp_true = logK >= logKmin  # (B) with this K holds on the triple
                    st = thm6_hyp[str(K)]
                    st["tested"] += 1
                    if rhsK > 0:
                        st["nonvacuous"] += 1
                    if hyp_true:
                        st["hyp_true"] += 1
                        if lhs >= rhsK:
                            st["ineq_holds_given_hyp"] += 1
                        else:
                            st["ineq_fails_hyp_true"].append((a, m, str(delta)))
                    elif lhs < rhsK:
                        st["ineq_fails_hyp_false"] += 1
                    row["rhs_K%d" % K] = float(rhsK)
                    row["hyp_true_K%d" % K] = bool(hyp_true)
                    row["holds_K%d" % K] = bool(lhs >= rhsK)
                rows.append(row)
    report("Lemma 1", not lemma1_bad, "primes of Phi_m(a) divide m or are 1 mod m, %d instances (a,m): violations %s"
           % (n_instances, lemma1_bad))
    report("Lemma 3", not lemma3_bad, "rad(Phi_m(a)) >= Phi_m(a)/s(a^m-1), exact: violations %s" % lemma3_bad)
    report("Lemma 4", not lemma4_bad, "both displays with the tightest K on each triple: violations %s" % lemma4_bad)
    report("Lemma 5", not lemma5_bad, "rad(Phi_m(a)) <= m P^((P-1)/m) and #{q = 1 mod m} <= (P-1)/m: violations %s"
           % lemma5_bad)
    report(sec, not thm6_bad, "(1) with the tightest admissible K on each triple, %d (a,m,delta) instances: violations %s"
           % (len(rows), thm6_bad))
    for K in hypK:
        st = thm6_hyp[str(K)]
        report(sec, not st["ineq_fails_hyp_true"],
               "hypothetical K=%g: (B) true on %d/%d triples; (1) holds on all of those: %s; non-vacuous RHS in %d; "
               "(1) fails only where (B) itself fails on the triple: %d cases"
               % (K, st["hyp_true"], st["tested"], not st["ineq_fails_hyp_true"], st["nonvacuous"],
                  st["ineq_fails_hyp_false"]))
    nonvac = [r for r in rows if r["rhs_Kmin"] > 0]
    tight = min(rows, key=lambda r: r["slack_Kmin"])
    print("      non-vacuous instances with K_min: %d; tightest slack lhs-rhs = %.3f at (a,m,delta)=(%d,%d,%s); %.1f s"
          % (len(nonvac), tight["slack_Kmin"], tight["a"], tight["m"], tight["delta"], time.time() - t0))
    OUT["theorem6"] = {"instances": len(rows), "violations_Kmin": thm6_bad, "hypothetical": thm6_hyp,
                       "nonvacuous_Kmin": len(nonvac), "tightest": tight,
                       "lemma_violations": {"L1": lemma1_bad, "L3": lemma3_bad, "L4": lemma4_bad, "L5": lemma5_bad}}
    OUT["theorem6_rows"] = rows


# ----------------------------------------------------------------------------
# C. Corollary 7 constants
# ----------------------------------------------------------------------------
def check_cor7():
    sec = "Cor 7"
    N = 1 + math.ceil(1 / 0.5)
    report(sec, N == 3, "N = 1 + ceil(1/(1/2)) = %d, so K_{1/2} = tow_6(3e15), L = log2 K = tow_5(3e15)" % N)
    # bracket algebra at a=2, delta=1/2: m*delta/(1+delta) = m/3 ; log K/(1+delta) = (2/3) L log 2
    d = Fraction(1, 2)
    report(sec, d / (1 + d) == Fraction(1, 3) and 1 / (1 + d) == Fraction(2, 3), "delta/(1+delta)=1/3, 1/(1+delta)=2/3")
    # phi >= m/2 and L <= m/11: m/2 - m/3 - (2/3)(m/11) = 7m/66
    coef = Fraction(1, 2) - Fraction(1, 3) - Fraction(2, 3) * Fraction(1, 11)
    report(sec, coef == Fraction(7, 66), "coefficient of m log 2 after phi>=m/2, L<=m/11: %s (claimed 7/66)" % coef)
    gap = Fraction(7, 66) - Fraction(1, 16)
    report(sec, gap == Fraction(46, 1056), "7/66 - 1/16 = %s (claimed 46/1056)" % gap)
    f = lambda m: float(gap) * m * math.log(2) - 3 * math.log(2) - math.log(m)
    m0 = next(m for m in range(2, 10000) if all(f(k) >= 0 for k in range(m, 2000)))
    report(sec, f(300) >= 0, "at m=300: (46/1056) m log2 = %.3f vs 3 log2 + log m = %.3f (paper: 9.06 vs 7.78); "
                             "inequality holds for all integers m >= %d; derivative %.4f - 1/m > 0 for m >= 300"
           % (float(gap) * 300 * math.log(2), 3 * math.log(2) + math.log(300), m0, float(gap) * math.log(2)))
    # smallest c such that L <= m/c still gives coefficient > 1/16 : 1/6 - 2/(3c) > 1/16 -> c > 6.4
    cmin = Fraction(2, 3) / (Fraction(1, 6) - Fraction(1, 16))
    report(sec, cmin < 11, "any c > %s in 'm >= cL' works; 11 is admissible (not optimal)" % cmin)
    # (t-1) log t increasing for t >= 1 and value at t = X/log X below X, for a sweep of X
    bad = []
    for e in range(1, 200):
        Xv = mpmath.mpf(2) ** (e / 4)
        if Xv <= mpmath.e:
            continue
        t = Xv / mpmath.log(Xv)
        if not (t - 1) * mpmath.log(t) < Xv:
            bad.append(float(Xv))
    report(sec, not bad, "(X/logX - 1) log(X/log X) < X for X in 2^(e/4), e<200, X>e: violations %s" % bad)
    report(sec, math.log(math.log(2) / 16) < 0, "log(log 2 / 16) = %.4f < 0 so log X < 2 log m" % math.log(math.log(2) / 16))
    report(sec, 2 * 16 == 32, "32 = 2 * 16 from log X < 2 log m")
    # end-to-end with a HYPOTHETICAL small L: for L = 30 (11L = 330), every m in [330, 5000] with phi(m) >= m/2
    # has bracket >= (m/16) log 2 when K = 2^L, delta = 1/2
    L = 30
    bad2 = []
    for m in range(11 * L, 5001):
        ph = int(totient(m))
        if 2 * ph < m:
            continue
        B = (ph - 3 - m / 3) * math.log(2) - math.log(m) - (2 / 3) * L * math.log(2)
        if B < (m / 16) * math.log(2):
            bad2.append(m)
    report(sec, not bad2, "hypothetical L=30: bracket >= (m/16) log 2 for all m in [330, 5000] with phi(m) >= m/2: violations %s"
           % bad2)
    OUT["cor7"] = {"N": N, "coef": str(coef), "gap": str(gap), "smallest_m_for_gap_ineq": m0, "cmin": str(cmin)}


# ----------------------------------------------------------------------------
# D. Lemma 8
# ----------------------------------------------------------------------------
def check_lemma8(nmax=200000):
    sec = "Lemma 8"
    ll = lambda n: mpmath.log(mpmath.log(n))
    report(sec, ll(1619) >= 2 and ll(1618) < 2, "loglog(1618) = %s < 2 <= loglog(1619) = %s"
           % (mpmath.nstr(ll(1618), 12), mpmath.nstr(ll(1619), 12)))
    report(sec, all(int(totient(q ** k)) * 2 >= q ** k for q in primerange(2, 50) for k in range(1, 8)),
           "(i) phi(q^k) >= q^k/2 for prime powers")
    # (ii) brute force with a smallest-prime-factor sieve
    spf = list(range(nmax + 1))
    for p in range(2, int(nmax ** 0.5) + 1):
        if spf[p] == p:
            for k in range(p * p, nmax + 1, p):
                if spf[k] == k:
                    spf[k] = p
    bad = []
    tested = 0
    for n in range(1619, nmax + 1):
        logn = math.log(n)
        lln = math.log(logn)
        # factor n
        f = {}
        t = n
        while t > 1:
            p = spf[t]
            f[p] = f.get(p, 0) + 1
            t //= p
        S = 1
        for p, e in f.items():
            if p <= logn:
                S *= p ** e
        m = n // S
        for eps in (0.1, 0.3, 0.5, 0.9):
            if S <= n ** eps:
                tested += 1
                ph_m = m
                om = 0
                for p in f:
                    if p > logn:
                        ph_m = ph_m // p * (p - 1)
                        om += 1
                ok = (m >= n ** (1 - eps) - 1e-9 and om < logn / lln and ph_m >= m * (1 - 1 / lln) - 1e-9
                      and 2 * ph_m >= m and m >= 2)
                if not ok:
                    bad.append((n, eps))
    report(sec, not bad, "(ii) for 1619 <= n <= %d and eps in {.1,.3,.5,.9}: %d cases with S <= n^eps; m >= n^(1-eps), "
                         "omega(m) < log n/loglog n, phi(m) >= m(1-1/loglog n) >= m/2: violations %s" % (nmax, tested, bad))
    # the 6^k remark: divisors m of 6^k with m >= n^(1-eps), eps < log2/log6, all have phi(m)/m = 1/3
    bad6 = []
    for k in range(2, 12):
        n = 6 ** k
        eps = math.log(2) / math.log(6) - 1e-9
        for m in divisors(n):
            if m >= n ** (1 - eps) and Fraction(int(totient(m)), m) != Fraction(1, 3):
                bad6.append((k, m))
    report(sec, not bad6, "n=6^k, eps<log2/log6: every divisor m >= n^(1-eps) has phi(m)/m = 1/3: violations %s" % bad6)
    report(sec, Fraction(1, 3) > Fraction(1, 2) / (1 + Fraction(1, 2)) - 1e-12 and Fraction(1, 3) == Fraction(1, 2) / Fraction(3, 2),
           "phi/m = 1/3 > delta/(1+delta) iff delta < 1/2 (equality at delta = 1/2)")
    OUT["lemma8"] = {"loglog1618": mpmath.nstr(ll(1618), 12), "loglog1619": mpmath.nstr(ll(1619), 12), "tested": tested}


# ----------------------------------------------------------------------------
# E. Proposition 9 and the Rosser-Schoenfeld input
# ----------------------------------------------------------------------------
def check_prop9(nmax=1000000):
    sec = "Prop 9"
    eg = mpmath.exp(mpmath.euler)
    # phi sieve
    phi = list(range(nmax + 1))
    for p in range(2, nmax + 1):
        if phi[p] == p:
            for k in range(p, nmax + 1, p):
                phi[k] -= phi[k] // p
    rs_bad, half_bad, dlt_bad = [], [], []
    for m in range(3, nmax + 1):
        u = math.log(math.log(m))
        den = math.exp(0.5772156649015329) * u + 3 / u
        if not phi[m] > m / den:
            rs_bad.append(m)
        dm = 1 / (2 * den)
        if not dm < 1:
            dlt_bad.append(m)
        if not m * dm / (1 + dm) < phi[m] / 2:
            half_bad.append(m)
    report("Rosser-Schoenfeld", not rs_bad, "phi(m) > m/(e^g loglog m + 3/loglog m) for 3 <= m <= %d: violations %s" % (nmax, rs_bad))
    report(sec, not dlt_bad and not half_bad, "(ii) delta(m) < 1 and m delta/(1+delta) < phi(m)/2 for 3 <= m <= %d: violations %s %s"
           % (nmax, dlt_bad, half_bad))
    # exceptional n = 223092870 of Theorem 15 with constant 2.50637
    n0 = 2 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23
    r0 = Fraction(1)
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
        r0 *= Fraction(p, p - 1)
    u0 = mpmath.log(mpmath.log(n0))
    b25 = eg * u0 + mpmath.mpf("2.50637") / u0
    b3 = eg * u0 + 3 / u0
    r0m = mpmath.mpf(r0.numerator) / r0.denominator
    report("Rosser-Schoenfeld", abs(float(r0) - 6.11291) < 5e-6 and abs(float(b25) - 6.11291) < 5e-6 and abs(float(b3) - 6.27990) < 5e-6,
           "n0=223092870: n/phi = %s, bound(2.50637) = %s, bound(3) = %s (paper: 6.11291, 6.11291, 6.27990); "
           "constant 2.50637 fails at n0: %s (n/phi - bound = %s)" % (mpmath.nstr(r0m, 8), mpmath.nstr(b25, 8), mpmath.nstr(b3, 8),
                                                                    r0m > b25, mpmath.nstr(r0m - b25, 5)))
    # (ii) arithmetic: 2^{2^v} > 1 + 1.45 v for v >= 1; log2(e) < 1.45
    bad = [v / 10 for v in range(10, 400)
           if not mpmath.mpf(2) ** (mpmath.mpf(2) ** (mpmath.mpf(v) / 10)) > 1 + mpmath.mpf("1.45") * v / 10]
    report(sec, not bad and math.log2(math.e) < 1.45, "2^(2^v) > 1 + 1.45 v for v >= 1 (sweep): violations %s; log2 e = %.5f < 1.45"
           % (bad, math.log2(math.e)))
    # N >= 2 e^g u and 2^(2 e^g 1e15 u) >= e^u
    bad = []
    for m in [3, 4, 10, 100, 10 ** 6, 10 ** 12, 10 ** 100]:
        u = mpmath.log(mpmath.log(m))
        den = eg * u + 3 / u
        N = 1 + mpmath.ceil(2 * den)
        if not N >= 2 * eg * u:
            bad.append(("N", m))
        if not 2 * eg * mpmath.mpf(10) ** 15 * u * LOG2 >= u:  # log of 2^(2 e^g 1e15 u) >= log e^u
            bad.append(("2^", m))
    report(sec, not bad, "N >= 2 e^gamma u and 2^(2 e^gamma 1e15 u) >= e^u on a sweep of m: violations %s" % bad)
    # the comparison log K > 2 phi(m) log 2 reduced to: 2^(2^(log m)) > 1 + log2(m) >= log2(2 phi(m)) for m >= 3
    # compare log2 of both sides: 2^(2^(log m)) > 1 + log2 m  <=>  2^(log m) > log2(1 + log2 m)
    bad = [m for m in range(3, 100000) if not 2 ** math.log(m) > math.log2(1 + math.log2(m))]
    report(sec, not bad, "2^(2^(log m)) > 1 + log2 m for 3 <= m < 1e5 (so 2^(2^(2^(e^u))) log2 > 2 phi(m) log 2): violations %s" % bad)
    # (i) primorials: RHS of (1) negative for fixed delta even with K = 1 (log K = 0)
    # The mechanism of (i): phi(m)/m < delta/(1+delta) makes the leading term negative whatever K is.
    # Report, for each delta, the first primorial m = prod_{q<=z} q with phi(m)/m below delta/(1+delta),
    # and confirm the bracket is then negative even with K = 1 (log K = 0).
    neg = {}
    for delta in (Fraction(1), Fraction(1, 2), Fraction(1, 10)):
        ratio = Fraction(1)
        mm = 1
        first = None
        for p in primerange(2, 2000):
            mm *= p
            ratio *= Fraction(p - 1, p)
            if ratio < delta / (1 + delta):
                first = (p, float(ratio), tow_log2_K_bracket(2, mm, mpmath.mpf(delta.numerator) / delta.denominator, mpmath.mpf(0)) < 0)
                break
        neg[str(delta)] = first
    report(sec, all(v is not None and v[2] for v in neg.values()),
           "(i) first primorial with phi(m)/m < delta/(1+delta), and bracket < 0 there even at K=1: "
           "delta=1: z=%d (phi/m=%.3f, neg=%s); delta=1/2: z=%d (%.3f, %s); delta=1/10: z=%d (%.4f, %s)"
           % (neg["1"][0], neg["1"][1], neg["1"][2], neg["1/2"][0], neg["1/2"][1], neg["1/2"][2],
              neg["1/10"][0], neg["1/10"][1], neg["1/10"][2]))
    # Lean thresholds quoted in Section 3.4: eta(1/2) = 1/4, eta(1) = 1/3, 64000/eta * 50
    e_half = Fraction(1, 2) / (1 + 2 * Fraction(1, 2))
    e_one = Fraction(1) / (1 + 2)
    report(sec, e_half == Fraction(1, 4) and e_one == Fraction(1, 3) and 64000 * 4 * 50 == 12_800_000 and 64000 * 3 * 50 == 9_600_000,
           "eta(1/2)=%s, eta(1)=%s; W^50 exponents 64000*4*50 = %d and 64000*3*50 = %d (paper: 12,800,000 and 9,600,000)"
           % (e_half, e_one, 64000 * 4 * 50, 64000 * 3 * 50))
    OUT["prop9"] = {"rs_violations": rs_bad, "n0_ratio": str(r0), "primorial_first_negative": neg}


# ----------------------------------------------------------------------------
# F. Corollary 10 constants and the GIMPS comparison
# ----------------------------------------------------------------------------
def check_cor10():
    sec = "Cor 10"
    N = 1 + math.ceil(1 / 1)
    report(sec, N == 2, "N = 1 + ceil(1) = %d -> K_1 = tow_6(2e15), log2 K_1 = tow_5(2e15), p_0 = 2 log2 K_1" % N)
    # bracket: (phi(p) - 3 - p/2) = p/2 - 4 ; (1/2) log K_1 = (1/2)(log2 K_1)(log 2) = (p0/4) log 2
    p = Fraction(1000003)  # symbolic stand-in: check identity as rational function at a sample p
    report(sec, (p - 1 - 3 - p / 2) == p / 2 - 4, "phi(p) - 3 - p delta/(1+delta) = p/2 - 4 at delta = 1")
    p0 = Fraction(2) * Fraction(777)  # p0 = 2 log2K  ->  (1/2) log2K = p0/4
    report(sec, Fraction(1, 2) * (p0 / 2) == p0 / 4, "(1/2) log K_1 = (p_0/4) log 2 when p_0 = 2 log2 K_1")
    report(sec, Fraction(1, 2) - Fraction(1, 4) == Fraction(1, 4), "p >= p_0 gives p/2 - p_0/4 >= p/4")
    g = lambda p: (p / 8 - 4) * math.log(2) - math.log(p)
    pmin = next(q for q in range(2, 5000) if all(g(k) >= 0 for k in range(q, 5000)))
    report(sec, g(100) >= 0, "(p/8 - 4) log 2 >= log p: at p=100 %.3f vs %.3f (paper 5.89 vs 4.61); holds for all p >= %d; "
                             "derivative log2/8 = %.4f > 1/p" % ((100 / 8 - 4) * math.log(2), math.log(100), pmin, math.log(2) / 8))
    report(sec, Fraction(1, 4) - Fraction(1, 8) == Fraction(1, 8), "(p/4 - 4) log2 - log p = (p/8) log2 + [(p/8 - 4) log 2 - log p] >= (p/8) log 2")
    report(sec, math.log(math.log(2) / 8) < 0 and 2 * 8 == 16, "log(log2/8) = %.4f < 0, so log X < 2 log p and 16 = 2*8"
           % math.log(math.log(2) / 8))
    # p^eps >= 16 log p / log 2 <=> (log2/16) p^2/log p >= p^(2-eps)
    ok = True
    for pp in (10 ** 3, 10 ** 6, 10 ** 12):
        for eps in (0.1, 0.3):
            lhs = (math.log(2) / 16) * pp ** 2 / math.log(pp) >= pp ** (2 - eps)
            rhs = pp ** eps >= 16 * math.log(pp) / math.log(2)
            ok &= (lhs == rhs)
    report(sec, ok, "equivalence 'P > p^(2-eps)' <-> 'p^eps >= 16 log p/log 2' on samples")
    # GIMPS comparison numbers
    vals = {}
    for pp, bits in ((1.2e8, 45), (1.5e8, 46), (1e9, 51)):
        v = (math.log(2) / 16) * pp ** 2 / math.log(pp)
        vals[str(pp)] = (v, bits, v < 2 ** bits)
    report(sec, all(v[2] for v in vals.values()), "shape at p=1.2e8: %.3g (<2^45: %s), 1.5e8: %.3g (<2^46: %s), 1e9: %.3g (<2^51: %s); "
                                                   "paper: 3.4e13, 5.2e13, 2.1e15"
           % (vals["120000000.0"][0], vals["120000000.0"][2], vals["150000000.0"][0], vals["150000000.0"][2],
              vals["1000000000.0"][0], vals["1000000000.0"][2]))
    # remark after Lemma 11: q = 2kp+1 > Y implies k > Y/(2p) - 1/(2p), not quite k > Y/(2p)
    print("      note: from q = 2kp + 1 > Y := (log2/16) p^2/log p one gets k > Y/(2p) - 1/(2p) = (log2/32) p/log p - 1/(2p);"
          " the text writes k > (log2/32) p/log p, off by 1/(2p) (prose remark, not a theorem)")
    OUT["cor10"] = {"N": N, "smallest_p_for_g": pmin, "gimps_values": vals}


# ----------------------------------------------------------------------------
# G. Lemma 11 on real factorizations (independent of the Cunningham tables)
# ----------------------------------------------------------------------------
def check_lemma11(pmax=130):
    sec = "Lemma 11"
    bad = []
    n = 0
    for p in primerange(3, pmax + 1):
        for q in factorint(2 ** p - 1):
            n += 1
            if q % (2 * p) != 1 or q % 8 not in (1, 7):
                bad.append((p, q))
    report(sec, not bad, "q | 2^p - 1 => q = 1 mod 2p and q = +-1 mod 8, odd primes p <= %d (%d prime factors by factorint): violations %s"
           % (pmax, n, bad))
    # second supplementary law: (2/q) = 1 iff q = +-1 mod 8
    bad = [q for q in primerange(3, 20000) if (pow(2, (q - 1) // 2, q) == 1) != (q % 8 in (1, 7))]
    report(sec, not bad, "(2/q) = 1 iff q = +-1 (mod 8) for odd primes q < 20000: violations %s" % bad)
    OUT["lemma11"] = {"pmax": pmax, "factors_checked": n}


# ----------------------------------------------------------------------------
# H. The two abc multipliers, compared through iterated log_2
# ----------------------------------------------------------------------------
def check_abc_constants():
    sec = "abc constants"
    # manuscript: log2 K_1 = tow_5(2e15); iterated log2:  tow_4, tow_3, tow_2, tow_1 = 2^(2e15), then 2e15
    # Lean:       log2 K_1 = log2(3) * 2^(2^(3*2^9600000)); iterated log2 (exact where possible)
    #   l1 = log2(log2 3) + 2^(3*2^9600000)
    #   l2 = log2(l1) = 3*2^9600000 + log2(1 + log2(log2 3) * 2^(-3*2^9600000)) = 3*2^9600000 + ~0
    #   l3 = log2(3) + 9600000 = 9600001.585
    # manuscript after 3 iterated log2: tow_2(2e15) = 2^(2^(2e15)), whose log2 is 2^(2e15), whose log2 is 2e15 ~ 2^50.8
    lean_l3 = math.log2(3) + 9_600_000
    man_l3_log2_log2 = 2e15  # log2(log2(tow_2(2e15))) = 2e15
    report(sec, man_l3_log2_log2 > math.log2(math.log2(lean_l3)),
           "after 3 iterated log2: Lean = %.3f (~2^%.2f); manuscript = 2^(2^(2e15)), whose double log2 is 2e15 ~ 2^%.1f. "
           "Lean multiplier is smaller for delta = 1: True" % (lean_l3, math.log2(lean_l3), math.log2(2e15)))
    # tower depth as the paper counts it
    print("      manuscript: log2 K_1 = tow_5(2e15) = 2^2^2^2^2^(2e15) (five 2's above 2e15; paper calls log2 K_1 a four-level tower"
          " counting 2^2^2^2^(2^(2e15)) with base block 2^(2e15)); Lean: log2 K_1 = 1.585 * 2^2^(3*2^9600000) (three-level)")
    # the Lean constant written out in the paper: W = 2^ceil(64000(1+2d)/d); d=1 -> 192000; W^50 -> 2^9600000; D^3 -> 2^(3*2^9600000)
    W_exp = math.ceil(64000 * (1 + 2 * 1) / 1)
    report(sec, W_exp == 192000 and 50 * W_exp == 9_600_000, "W = 2^%d, W^50 = 2^%d, D = 2^(2^%d), D^3 = 2^(3*2^%d), T = 2^(D^3), K = 3^T"
           % (W_exp, 50 * W_exp, 50 * W_exp, 50 * W_exp))
    # transcription of the manuscript's statement and of the Lean definitions, by text search in the downloaded sources
    tex = open(os.path.join(DOWN, "abc383", "main.tex"), encoding="utf-8", errors="replace").read()
    lean = open(os.path.join(DOWN, "abc383", "EffectiveABC.lean"), encoding="utf-8", errors="replace").read()
    t_ok = (r"c\le\max\big\{\tow_6(10^{15}N),\,\rad(abc)^{1+\eps}\big\}" in tex
            and r"N=1+\lceil 1/\eps\rceil" in tex and r"K_\eps=\tow_6(10^{15}N)" in tex
            and r"\tow_0(t)=t" in tex and r"\tow_{j+1}(t)=2^{\tow_j(t)}" in tex)
    report(sec, t_ok, "manuscript main.tex contains the display, N = 1 + ceil(1/eps), K_eps = tow_6(10^15 N), tow_0, tow_{j+1}: %s" % t_ok)
    l_ok = all(s in lean for s in [
        "def eta (δ : ℝ) : ℝ := δ / (1 + 2 * δ)",
        "def wittLength (η : ℝ) : ℕ := 2 ^ ⌈64000 / η⌉₊",
        "def digitCount (η : ℝ) : ℕ := 2 ^ ((wittLength η) ^ 50)",
        "def heightThreshold (η : ℝ) : ℕ := 2 ^ ((digitCount η) ^ 3)",
        "def cutoff (δ : ℝ) : ℕ := 3 ^ heightThreshold (eta δ)",
        "def radical (n : ℕ) : ℕ := n.primeFactors.prod id",
        "(c : ℝ) ≤ (cutoff δ : ℝ) * (radical (a * b * c) : ℝ) ^ (1 + δ)"])
    report(sec, l_ok, "EffectiveABC.lean contains eta, wittLength, digitCount, heightThreshold, cutoff, radical and explicit_abc_bound as quoted: %s" % l_ok)
    n_sorry = lean.count("sorry")
    print("      note: the downloaded statement file EffectiveABC.lean has %d 'sorry' (statement-only file, as the article says);"
          " Effective_Main.lean has %d" % (n_sorry, open(os.path.join(DOWN, "abc383", "Effective_Main.lean"), encoding="utf-8", errors="replace").read().count("sorry")))
    OUT["abc_constants"] = {"lean_l3": lean_l3, "manuscript_l3": "2^(2^(2e15))", "tex_transcription_ok": t_ok, "lean_transcription_ok": l_ok}


# ----------------------------------------------------------------------------
# I. Section 6 recomputed from the raw OEIS b-file and from direct factorization
# ----------------------------------------------------------------------------
def check_section6():
    sec = "Section 6"
    P = {}
    for line in open(os.path.join(DOWN, "oeis", "b005420.txt"), encoding="utf-8", errors="replace"):
        m = re.match(r"^\s*(\d+)\s+(\d+)\s*$", line)
        if m:
            P[int(m.group(1))] = int(m.group(2))
    ns = sorted(n for n in P if 2 <= n <= 1212)
    report(sec, len(ns) == 1211 and ns[0] == 2 and ns[-1] == 1212, "OEIS b-file: %d terms for 2 <= n <= 1212" % len(ns))
    # direct factorization for n <= 60 (independent of both Cunningham and OEIS)
    bad = [n for n in range(2, 61) if max(factorint(2 ** n - 1)) != P[n]]
    report(sec, not bad, "P(2^n-1) by factorint for 2 <= n <= 60 agrees with OEIS: mismatches %s" % bad)
    lg = {n: math.log(P[n]) for n in ns}
    f19 = [n for n in ns if lg[n] < 1.9 * math.log(n)]
    f15 = [n for n in ns if lg[n] < 1.5 * math.log(n)]
    f2 = [n for n in ns if lg[n] < 2 * math.log(n)]
    r19 = {n: math.exp(lg[n] - 1.9 * math.log(n)) for n in ns}
    r2 = {n: math.exp(lg[n] - 2 * math.log(n)) for n in ns}
    mn19 = min(ns, key=lambda n: r19[n])
    mn2 = min(ns, key=lambda n: r2[n])
    report(sec, len(f19) == 18 and max(f19) == 60 and f19 == [2, 3, 4, 6, 8, 10, 11, 12, 14, 15, 18, 20, 24, 28, 30, 36, 48, 60],
           "P < n^1.9 fails for %d exponents %s" % (len(f19), f19))
    report(sec, len(f15) == 9 and f15 == [4, 6, 8, 10, 12, 18, 20, 28, 36], "P < n^1.5 fails for %d exponents %s" % (len(f15), f15))
    report(sec, len(f2) == 20 and set(f2) - set(f19) == {9, 21}, "P < n^2 fails for %d exponents; extra beyond Table 2: %s"
           % (len(f2), sorted(set(f2) - set(f19))))
    report(sec, mn19 == 12 and abs(r19[12] - 0.1157) < 5e-5, "min P/n^1.9 = %.4f at n = %d (paper 0.1157 at 12)" % (r19[mn19], mn19))
    report(sec, mn2 == 36 and abs(r2[36] - 0.084) < 5e-4, "min P/n^2 = %.4f at n = %d (paper 0.084 at 36)" % (r2[mn2], mn2))
    big = [n for n in ns if n > 60]
    a84 = min(big, key=lambda n: r19[n])
    big100 = [n for n in ns if n > 100]
    a102 = min(big100, key=lambda n: r19[n])
    report(sec, a84 == 84 and abs(r19[84] - 3.19) < 0.01 and a102 == 102 and abs(r19[102] - 20.0) < 0.1 and P[102] == 131071,
           "min P/n^1.9 over n>60: %.3f at n=%d (paper 3.19 at 84); over n>100: %.2f at n=%d, P=%d (paper 20 at 102, 131071)"
           % (r19[a84], a84, r19[a102], a102, P[102]))
    expo = {n: lg[n] / math.log(n) for n in big100}
    order = sorted(big100, key=lambda n: expo[n])
    below3 = [n for n in big100 if expo[n] < 3]
    med = sorted(expo.values())[len(expo) // 2] if len(expo) % 2 else (sorted(expo.values())[len(expo) // 2 - 1] + sorted(expo.values())[len(expo) // 2]) / 2
    mx = max(big100, key=lambda n: expo[n])
    report(sec, order[:4] == [102, 105, 210, 108] and abs(expo[102] - 2.548) < 5e-4 and sorted(below3) == sorted(order[:4])
           and abs(med - 22.8) < 0.05 and mx == 1063 and abs(expo[1063] - 102.7) < 0.05 and len(str(P[1063])) == 311,
           "n>100: smallest log P/log n = %.3f at %d, then %s; the only n>100 with P<n^3: %s; median %.2f; max %.1f at n=%d (P has %d digits)"
           % (expo[102], order[0], order[1:4], below3, med, expo[mx], mx, len(str(P[1063]))))
    stew = lambda n: n * math.exp(math.log(n) / (104 * math.log(math.log(n))))
    st_fail = [n for n in ns if n >= 3 and P[n] < stew(n)]
    sch_fail = [n for n in ns if P[n] < 2 * n + 1]
    report(sec, not st_fail and sch_fail == [2, 4, 6, 12] and abs(stew(1212) - 1256) < 2,
           "Stewart shape fails for %s (value at n=1212: %.2f; paper says 'about 1256'); Schinzel 2n+1 fails for %s"
           % (st_fail, stew(1212), sch_fail))
    # Table 2 rows
    tab2 = {n: (P[n], n ** 1.9, n ** 1.5, round(P[n] / n ** 2, 3)) for n in f19}
    paper_tab2 = {2: 3, 3: 7, 4: 5, 6: 7, 8: 17, 10: 31, 11: 89, 12: 13, 14: 127, 15: 151, 18: 73, 20: 41, 24: 241, 28: 127,
                  30: 331, 36: 109, 48: 673, 60: 1321}
    report(sec, all(tab2[n][0] == paper_tab2[n] for n in f19), "Table 2 column P(2^n-1) matches for all 18 rows")
    # Table 3 and prime exponents
    primes = list(primerange(2, 1213))
    mers = [p for p in primes if P[p] == 2 ** p - 1]
    report(sec, len(primes) == 197 and mers == [2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607] and len(primes) - len(mers) == 183,
           "%d primes <= 1212; Mersenne primes at %s; %d composite" % (len(primes), mers, len(primes) - len(mers)))
    shape = lambda p: (math.log(2) / 16) * p * p / math.log(p)
    tab3 = {p: (P[p], P[p] / p ** 2, P[p] / shape(p)) for p in (3, 5, 7, 11, 13, 23, 29)}
    paper3 = {3: (7, 0.778, 19.7), 5: (31, 1.240, 46.1), 7: (127, 2.592, 116), 11: (89, 0.736, 40.7), 13: (8191, 48.5, 2870),
              23: (178481, 337, 24400), 29: (2089, 2.48, 193)}
    ok = all(tab3[p][0] == paper3[p][0] and abs(tab3[p][1] - paper3[p][1]) / paper3[p][1] < 0.01
             and abs(tab3[p][2] - paper3[p][2]) / paper3[p][2] < 0.01 for p in paper3)
    report(sec, ok, "Table 3 rows match to the printed precision: %s" % {p: (v[0], round(v[1], 3), round(v[2], 1)) for p, v in tab3.items()})
    lr = lambda p: math.exp(math.log(P[p]) - math.log(shape(p)))  # P[p] can have hundreds of digits
    minr = min((p for p in primes if p > 2), key=lr)
    minp2 = min(primes, key=lambda p: math.log(P[p]) - 2 * math.log(p))
    report(sec, minp2 == 11 and abs(P[11] / 121 - 0.736) < 5e-4 and lr(minr) > 19,
           "min P/p^2 = %.3f at p=%d; min ratio to Cor 10 shape = %.2f at p=%d (>19)" % (P[11] / 121, minp2, lr(minr), minr))
    OUT["section6"] = {"fail_19": f19, "fail_15": f15, "fail_2": f2, "min_r19": (mn19, r19[mn19]), "min_r2": (mn2, r2[mn2]),
                       "median_expo_gt100": med, "max_expo": (mx, expo[mx]), "mersenne_primes": mers}


if __name__ == "__main__":
    t0 = time.time()
    check_lemma2()
    check_theorem6()
    check_cor7()
    check_lemma8()
    check_prop9()
    check_cor10()
    check_lemma11()
    check_abc_constants()
    check_section6()
    OUT["failures"] = FAILURES
    os.makedirs(RES, exist_ok=True)
    json.dump(OUT, open(os.path.join(RES, "independent_check.json"), "w", encoding="utf-8"), indent=1, default=str)
    print("\n%d failing checks; results/independent_check.json written; %.1f s" % (len(FAILURES), time.time() - t0))
    sys.exit(1 if FAILURES else 0)
