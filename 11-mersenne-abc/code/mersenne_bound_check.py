"""Numerical companion of the article "An explicit lower bound for the largest
prime factor of 2^n - 1 after the 2026 abc claim".

Inputs (produced by the two stdlib parsers run under ``python -I``):
  results/cunningham_base2.json   base-2 Cunningham tables (29 November 2026 edition)
  results/oeis_a005420.json       OEIS A005420 b-file, P(2^n - 1) for 2 <= n <= 1212

What it does.
  1. Rebuilds Phi_d(2) for every d <= NMAX exactly and checks the table entry:
     every listed factor divides Phi_d(2), the product of the listed factors
     times the unprinted cofactor equals Phi_d(2), the cofactor has the number of
     digits the table announces, every factor is prime (sympy.isprime: proven
     below 2^64, Baillie-PSW above), and every factor is either congruent to
     1 mod d or divides d.
  2. Computes P(2^n - 1) = max over d | n of P(Phi_d(2)) and compares with OEIS.
  3. Compares P(2^n - 1) with the shapes n^{2-eps} (eps = 0.1, 0.5), n^2,
     Stewart's n exp(log n / (104 log log n)), Schinzel's 2n + 1, and, for prime
     exponents, the explicit corollary shape (log 2 / 16) p^2 / log p.
  4. Checks the Fermat-Euler congruences q = 1 (mod 2p), q = +-1 (mod 8) for every
     prime factor q of 2^p - 1, p prime.
  5. Checks numerically the inequality phi(n) > n / (e^gamma log log n + 3 / log log n)
     for 3 <= n <= PHI_LIMIT (a sanity check of the quoted theorem, not a proof).

Run from this directory:  python mersenne_bound_check.py
"""
import json
import math
import os
import sys
import time

from sympy import isprime, divisors, factorint
from sympy.functions.combinatorial.numbers import mobius

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
NMAX = 1212
PHI_LIMIT = 2_000_000
EULER_GAMMA = 0.5772156649015329


def phi2(d):
    """Phi_d(2) exactly, from Phi_d(x) = prod_{e | d} (x^e - 1)^{mu(d/e)}."""
    num, den = 1, 1
    for e in divisors(d):
        mu = mobius(d // e)
        if mu == 1:
            num *= (1 << e) - 1
        elif mu == -1:
            den *= (1 << e) - 1
    assert num % den == 0
    return num // den


def table_entry(cun, d):
    """Return the Cunningham entry (dict) holding the factors of Phi_d(2)."""
    T_minus = next(k for k in cun if k.startswith("Table 2-"))
    T_odd = next(k for k in cun if k.startswith("Table 2+(odd)"))
    T_lm = next(k for k in cun if k.startswith("Table 2LM"))
    T_4k = next(k for k in cun if k.startswith("Table 2+(4k)"))
    if d == 1:
        return {"factors": [], "intrinsic": [], "P_digits": [], "C_digits": [], "source": "Phi_1(2) = 1"}
    if d % 2 == 1:
        e = dict(cun[T_minus][str(d)]); e["source"] = "2-, n=%d" % d
        return e
    n = d // 2
    if n % 2 == 1:
        e = dict(cun[T_odd][str(n)]); e["source"] = "2+(odd), n=%d" % n
        return e
    if n % 4 == 2:
        L = cun[T_lm].get(str(n) + "L")
        M = cun[T_lm].get(str(n) + "M")
        if L is None:  # n = 2 and n = 6 are single lines in Table 2LM
            e = dict(cun[T_lm][str(n)]); e["source"] = "2LM, n=%d" % n
            return e
        return {"factors": L["factors"] + M["factors"], "intrinsic": L["intrinsic"] + M["intrinsic"],
                "P_digits": L["P_digits"] + M["P_digits"], "C_digits": L["C_digits"] + M["C_digits"],
                "L_P_digits": L["P_digits"], "M_P_digits": M["P_digits"], "h": n // 2,
                "source": "2LM, n=%dL and %dM" % (n, n)}
    e = dict(cun[T_4k][str(n)]); e["source"] = "2+(4k), n=%d" % n
    return e


def main():
    t0 = time.time()
    cun = json.load(open(os.path.join(RES, "cunningham_base2.json"), encoding="utf-8"))
    oeis = {int(k): int(v) for k, v in json.load(open(os.path.join(RES, "oeis_a005420.json"), encoding="utf-8")).items()}

    # 1. rebuild and verify Phi_d(2)
    Pphi = {}          # d -> largest prime factor of Phi_d(2)
    checks = {"entries": 0, "big_cofactors": 0, "max_cofactor_digits": 0, "bpsw_only": 0,
              "congruence_failures": [], "incomplete": []}
    for d in range(1, NMAX + 1):
        e = table_entry(cun, d)
        val = phi2(d)
        if e["C_digits"]:
            checks["incomplete"].append(d)
            continue
        prod = 1
        for f in e["factors"]:
            assert val % f == 0, (d, f)
            assert isprime(f), (d, f)
            if f.bit_length() > 64:
                checks["bpsw_only"] += 1
            if not (f % d == 1 or d % f == 0):
                checks["congruence_failures"].append((d, f))
            prod *= f
        assert val % prod == 0, d
        cof = val // prod
        primes = list(e["factors"])
        # unprinted prime cofactors: one per table line; an LM entry has an L line and an M line,
        # with 2^(2h)+1 = L*M, L = 2^h - 2^k + 1, M = 2^h + 2^k + 1, h = 2k - 1 (footer of Table 2LM)
        if "h" in e:
            h = e["h"]; k = (h + 1) // 2
            Lval = (1 << h) - (1 << k) + 1
            Mval = (1 << h) + (1 << k) + 1
            parts = [(math.gcd(cof, Lval), e["L_P_digits"]), (math.gcd(cof, Mval), e["M_P_digits"])]
            assert parts[0][0] * parts[1][0] == cof, d
        else:
            parts = [(cof, e["P_digits"])]
        for c, digs in parts:
            if c != 1:
                assert len(digs) == 1, (d, e)
                assert len(str(c)) == digs[0], (d, len(str(c)), digs)
                assert isprime(c), d
                checks["big_cofactors"] += 1
                checks["bpsw_only"] += 1
                checks["max_cofactor_digits"] = max(checks["max_cofactor_digits"], len(str(c)))
                if not (c % d == 1 or d % c == 0):
                    checks["congruence_failures"].append((d, c))
                primes.append(c)
            else:
                assert not digs, (d, e)
        Pphi[d] = max(primes) if primes else 1
        checks["entries"] += 1
    print("verified %d cyclotomic values Phi_d(2), d <= %d; %d unprinted prime cofactors (largest %d digits); "
          "%d primality verdicts rest on Baillie-PSW; congruence failures: %s; incomplete: %s; %.1f s"
          % (checks["entries"], NMAX, checks["big_cofactors"], checks["max_cofactor_digits"],
             checks["bpsw_only"], checks["congruence_failures"], checks["incomplete"], time.time() - t0))

    # 2. P(2^n - 1) and comparison with OEIS
    P = {}
    mism = []
    for n in range(2, NMAX + 1):
        P[n] = max(Pphi[d] for d in divisors(n))
        if n in oeis and oeis[n] != P[n]:
            mism.append(n)
    print("P(2^n-1) computed for 2 <= n <= %d; OEIS A005420 terms available: %d; mismatches: %s"
          % (NMAX, len([n for n in oeis if n <= NMAX]), mism))

    # 3. comparison with the bound shapes
    def stewart(n):
        return n * math.exp(math.log(n) / (104 * math.log(math.log(n))))

    summary = {}
    rows = []
    for n in range(2, NMAX + 1):
        p = P[n]
        lg = math.log(p)
        row = {"n": n, "P": str(p), "digits": len(str(p)),
               "logP_over_logn": lg / math.log(n),
               "ratio_n2": math.exp(lg - 2 * math.log(n)),
               "ratio_n19": math.exp(lg - 1.9 * math.log(n)),
               "ratio_n15": math.exp(lg - 1.5 * math.log(n)),
               "ratio_stewart": math.exp(lg - math.log(stewart(n))) if n >= 3 else None,
               "schinzel_ok": p >= 2 * n + 1}
        rows.append(row)
    for key, label in [("ratio_n19", "n^1.9 (eps=0.1)"), ("ratio_n15", "n^1.5 (eps=0.5)"), ("ratio_n2", "n^2")]:
        fails = [r["n"] for r in rows if r[key] < 1]
        mn = min(rows, key=lambda r: r[key])
        mn_big = min((r for r in rows if r["n"] > 100), key=lambda r: r[key])
        summary[key] = {"label": label, "n_failing": fails, "count_failing": len(fails),
                        "min_ratio": mn[key], "argmin": mn["n"],
                        "min_ratio_n_gt_100": mn_big[key], "argmin_n_gt_100": mn_big["n"],
                        "largest_failing_n": max(fails) if fails else None}
        print("%-18s fails for %d values of n <= %d: %s; min ratio %.4g at n=%d; min over n>100: %.4g at n=%d"
              % (label, len(fails), NMAX, fails[:40] + (["..."] if len(fails) > 40 else []), mn[key], mn["n"],
                 mn_big[key], mn_big["n"]))
    st_fail = [r["n"] for r in rows if r["ratio_stewart"] is not None and r["ratio_stewart"] < 1]
    sch_fail = [r["n"] for r in rows if not r["schinzel_ok"]]
    print("Stewart shape n*exp(log n/(104 log log n)) fails for n in:", st_fail)
    print("Schinzel 2n+1 fails for n in:", sch_fail)
    summary["stewart_failing"] = st_fail
    summary["schinzel_failing"] = sch_fail
    summary["min_logP_over_logn_n_gt_100"] = min((r for r in rows if r["n"] > 100), key=lambda r: r["logP_over_logn"])
    summary["max_logP_over_logn"] = max(rows, key=lambda r: r["logP_over_logn"])

    # 4. prime exponents: corollary shape and Fermat-Euler congruences
    prime_rows = []
    cong_fail = []
    for p in range(2, NMAX + 1):
        if not isprime(p):
            continue
        q = P[p]
        shape = (math.log(2) / 16) * p * p / math.log(p) if p > 2 else None
        prime_rows.append({"p": p, "P": str(q), "digits": len(str(q)),
                           "ratio_corollary": (math.exp(math.log(q) - math.log(shape)) if shape else None),
                           "ratio_p2": math.exp(math.log(q) - 2 * math.log(p))})
        if p > 2:
            e = table_entry(cun, p)
            fac = list(e["factors"])
            val = phi2(p)
            prod = 1
            for f in fac:
                prod *= f
            if val // prod != 1:
                fac.append(val // prod)
            for f in fac:
                if f % (2 * p) != 1 or f % 8 not in (1, 7):
                    cong_fail.append((p, f))
    mn = min((r for r in prime_rows if r["ratio_corollary"]), key=lambda r: r["ratio_corollary"])
    mn2 = min(prime_rows, key=lambda r: r["ratio_p2"])
    print("prime exponents p <= %d: %d; min P/( (log2/16) p^2/log p ) = %.4g at p=%d; min P/p^2 = %.4g at p=%d; "
          "Fermat-Euler congruence failures: %s" % (NMAX, len(prime_rows), mn["ratio_corollary"], mn["p"],
                                                    mn2["ratio_p2"], mn2["p"], cong_fail))
    summary["primes"] = {"count": len(prime_rows), "min_ratio_corollary": mn["ratio_corollary"], "argmin": mn["p"],
                         "min_ratio_p2": mn2["ratio_p2"], "argmin_p2": mn2["p"], "congruence_failures": cong_fail,
                         "composite_mersenne_count": sum(1 for r in prime_rows if int(r["P"]) != (1 << r["p"]) - 1)}

    # 5. Rosser-Schoenfeld Theorem 15 with constant 3, numerically
    t1 = time.time()
    N = PHI_LIMIT
    phi = list(range(N + 1))
    for p in range(2, N + 1):
        if phi[p] == p:  # p prime
            for k in range(p, N + 1, p):
                phi[k] -= phi[k] // p
    worst = (0.0, 0)
    viol = []
    for n in range(3, N + 1):
        ll = math.log(math.log(n))
        bound = n / (math.exp(EULER_GAMMA) * ll + 3 / ll)
        if phi[n] <= bound:
            viol.append(n)
        r = bound / phi[n]
        if r > worst[0]:
            worst = (r, n)
    n0 = 223092870
    f = factorint(n0)
    ratio0 = 1.0
    for p in f:
        ratio0 *= p / (p - 1)
    ll0 = math.log(math.log(n0))
    print("phi(n) > n/(e^gamma loglog n + 3/loglog n) checked for 3 <= n <= %d: violations %s; tightest at n=%d (bound/phi = %.5f); "
          "n=223092870: n/phi(n)=%.5f vs e^gamma loglog n + 2.50637/loglog n = %.5f and + 3/loglog n = %.5f; %.1f s"
          % (N, viol, worst[1], worst[0], ratio0, math.exp(EULER_GAMMA) * ll0 + 2.50637 / ll0,
             math.exp(EULER_GAMMA) * ll0 + 3 / ll0, time.time() - t1))
    summary["rosser_schoenfeld_check"] = {"limit": N, "violations": viol, "tightest_n": worst[1], "tightest_ratio": worst[0],
                                          "n_223092870_ratio": ratio0,
                                          "bound_2_50637": math.exp(EULER_GAMMA) * ll0 + 2.50637 / ll0,
                                          "bound_3": math.exp(EULER_GAMMA) * ll0 + 3 / ll0}

    json.dump({"summary": summary, "checks": checks, "rows": rows, "prime_rows": prime_rows},
              open(os.path.join(RES, "results.json"), "w", encoding="utf-8"), indent=1, default=str)
    print("results written to results/results.json; total %.1f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
