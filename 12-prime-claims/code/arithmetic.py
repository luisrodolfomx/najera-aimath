"""Arithmetic behind article 12 (claims about primes after the 2026 proofs).

Run:  python papers/12_prediccion_primos/code/arithmetic.py
Needs: Python 3, sympy, mpmath (no other dependency). Writes arithmetic_results.json
next to this file. Every number quoted in paper/main.md Sections 3 and 4 comes from here
or from the sources cited there; the script prints the derivation of each.
"""
import json
import math
import os
import random
import time

import mpmath
from sympy import factorint, isprime, primepi, primerange, randprime

LN2 = math.log(2)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}
random.seed(20261213)


def li(x):
    """Logarithmic integral as a float (mpmath)."""
    return float(mpmath.li(x))


def section(title):
    print("\n" + "=" * 78 + "\n" + title + "\n" + "=" * 78)


# ---------------------------------------------------------------- A. Bach bases
section("A. Prime bases below Bach's bound 2 ln^2 n, n = 2^bits (exact counts)")
OUT["bach_bases"] = {}
for bits in (128, 256, 1024, 2048, 4096, 32768):
    bound = 2 * (bits * LN2) ** 2
    t0 = time.time()
    count = int(primepi(int(bound)))
    crude = bound / math.log(bound)
    OUT["bach_bases"][bits] = {"bound": bound, "primes_below_bound": count,
                               "crude_x_over_ln_x": round(crude)}
    print(f"{bits:>6} bits: 2 ln^2 n = {bound:,.1f}; pi(bound) = {count:,} "
          f"(x/ln x would give {crude:,.0f}); {time.time()-t0:.1f}s")

# -------------------------------------------------------- B. Mersenne arithmetic
section("B. Lucas-Lehmer against a general deterministic test on M_82589933")
p = 82_589_933                      # exponent of the 51st known Mersenne prime (Dec 2018)
ll_squarings = p - 2                 # s_0 = 4, s_k = s_{k-1}^2 - 2, test s_{p-2}
ln_n = p * LN2                       # ln(2^p - 1) to within 2^-p
bound = 2 * ln_n ** 2
bases = li(bound)                    # pi(bound) ~ li(bound); exact count infeasible here
sq_per_base = p - 1                  # n - 1 = 2^p - 2 has p bits: at least p-1 squarings
general_squarings = bases * sq_per_base
ratio = general_squarings / ll_squarings
ll_days = 14.0
general_years = ll_days * ratio / 365.25
universe_years = 1.38e10
OUT["mersenne"] = {"p": p, "lucas_lehmer_squarings": ll_squarings, "ln_n": ln_n,
                   "bach_bound": bound, "bases_li": bases, "squarings_per_base": sq_per_base,
                   "general_squarings": general_squarings, "ratio": ratio,
                   "log10_ratio": math.log10(ratio), "general_years_if_LL_14_days": general_years,
                   "ages_of_universe": general_years / universe_years}
print(f"Lucas-Lehmer squarings: {ll_squarings:,}")
print(f"ln n = {ln_n:.4e}; 2 ln^2 n = {bound:.4e}; li(bound) = {bases:.3e} prime bases")
print(f"squarings per base >= {sq_per_base:,}; total >= {general_squarings:.3e}")
print(f"ratio = {ratio:.3e} = 10^{math.log10(ratio):.2f}")
print(f"if Lucas-Lehmer takes {ll_days:.0f} days, the general test takes {general_years:.2e} years "
      f"= {general_years/universe_years:.0f} ages of the universe (1.38e10 yr)")

# --------------------------------------------------------------- C. GNFS scaling
section("C. Heuristic GNFS cost L_n[1/3, (64/9)^(1/3)] with the o(1) dropped")
c = (64 / 9) ** (1 / 3)


def gnfs(bits):
    lnn = bits * LN2
    return math.exp(c * lnn ** (1 / 3) * math.log(lnn) ** (2 / 3))


OUT["gnfs"] = {}
for bits in (512, 829, 1024, 2048, 4096):
    OUT["gnfs"][bits] = gnfs(bits)
    print(f"{bits:>5} bits: L = {gnfs(bits):.2e}")
rsa250_core_years = 2700.0           # public record, 829 bits, February 2020 (see paper)
scale = gnfs(2048) / gnfs(829)
OUT["gnfs"]["scale_829_to_2048"] = scale
OUT["gnfs"]["core_years_2048_by_scaling"] = rsa250_core_years * scale
print(f"L(2048)/L(829) = {scale:.2e}; 2,700 core-years x that = "
      f"{rsa250_core_years*scale:.2e} core-years")

# Deterministic primality at 2048 bits, in modular multiplications and word operations
bits = 2048
nb = OUT["bach_bases"][2048]["primes_below_bound"]
modmuls_per_base = bits + bits / 2    # squarings plus about one multiply per two bits
modmuls = nb * modmuls_per_base
word_ops = modmuls * (bits / 64) ** 2  # schoolbook 2048 x 2048 in 64-bit words
OUT["primality_2048"] = {"bases": nb, "modmuls": modmuls, "word_ops_schoolbook": word_ops,
                         "ratio_gnfs_L_over_word_ops": gnfs(2048) / word_ops}
print(f"2048-bit primality: {nb:,} bases x {modmuls_per_base:.0f} modmuls = {modmuls:.2e} modmuls"
      f" = {word_ops:.2e} word operations (schoolbook)")
print(f"GNFS L(2048) / primality word ops = {gnfs(2048)/word_ops:.1e}")

# ----------------------------------------------- D. The CMS interval at 10^8 bits
section("D. The interval [x, x + (22/25) sqrt(x) ln x] around x = 2^(10^8)")


def cms_interval(bits):
    lnx = bits * LN2
    log10_len = math.log10(22 / 25) + 0.5 * bits * math.log10(2) + math.log10(lnx)
    log10_expected_primes = log10_len - math.log10(lnx)    # length / ln x
    # candidates coprime to 2*3*5*7: 48/210 of the integers
    log10_sieved = log10_len + math.log10(48 / 210)
    bach_bound = 2 * lnx ** 2
    bases = li(bach_bound)
    return {"bits": bits, "ln_x": lnx, "log10_length": log10_len,
            "log10_expected_primes": log10_expected_primes,
            "log10_candidates_coprime_210": log10_sieved,
            "bach_bound": bach_bound, "bases_per_candidate": bases,
            "squarings_per_candidate": bases * bits}


OUT["cms"] = {}
for bits in (64, 128, 10 ** 8):
    r = cms_interval(bits)
    OUT["cms"][bits] = r
    if bits <= 128:
        print(f"{bits} bits: interval length = 10^{r['log10_length']:.2f} = "
              f"{10**r['log10_length']:.2e} integers; expected primes {10**r['log10_expected_primes']:.2e}")
    else:
        print(f"10^8 bits: ln x = {r['ln_x']:.3e}")
        print(f"  interval length = 10^{r['log10_length']:,.0f} integers "
              f"(a number of {int(r['log10_length'])+1:,} decimal digits)")
        print(f"  expected primes inside = 10^{r['log10_expected_primes']:,.0f}; the theorem promises >= 1")
        print(f"  candidates coprime to 210 = 10^{r['log10_candidates_coprime_210']:,.0f}")
        print(f"  deterministic test per candidate: {r['bases_per_candidate']:.2e} bases x "
              f"{bits:.0e} squarings = {r['squarings_per_candidate']:.2e} squarings of 10^8-bit numbers")
universe_ns = universe_years * 365.25 * 86400 * 1e9
OUT["cms"]["universe_age_ns"] = universe_ns
print(f"  age of the universe in nanoseconds: {universe_ns:.1e} = 10^{math.log10(universe_ns):.1f}")

# ------------------------------------------- E. Miller's test on an RSA-type modulus
section("E. Miller's test on an RSA-type modulus: composite verdicts vs factors revealed")
P = randprime(2 ** 63, 2 ** 64)
Q = randprime(2 ** 63, 2 ** 64)
while Q == P:
    Q = randprime(2 ** 63, 2 ** 64)
N = P * Q
print(f"n = p*q with p, q 64-bit primes; n has {N.bit_length()} bits")


def miller(n, a):
    """Strong test to base a. Returns (verdict, factor_or_None)."""
    if math.gcd(a, n) != 1:
        return "gcd", math.gcd(a, n)
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    x = pow(a, d, n)
    if x == 1 or x == n - 1:
        return "liar", None
    for _ in range(s):
        y = pow(x, 2, n)
        if y == 1:                          # x is a nontrivial square root of 1
            return "composite-sqrt", math.gcd(x - 1, n)
        if y == n - 1:
            return "liar", None
        x = y
    return "composite-fermat", None          # a^(n-1) != 1: no square root to exploit


counts = {"liar": 0, "composite-sqrt": 0, "composite-fermat": 0, "gcd": 0}
factors_found = 0
TRIALS = 2000
for _ in range(TRIALS):
    a = random.randrange(2, N - 1)
    v, g = miller(N, a)
    counts[v] += 1
    if g is not None and 1 < g < N:
        factors_found += 1
OUT["rsa_miller"] = {"bits": N.bit_length(), "trials": TRIALS, "counts": counts,
                     "composite_detected": TRIALS - counts["liar"], "factors_revealed": factors_found,
                     "gcd_p1_q1": math.gcd(P - 1, Q - 1)}
print(f"{TRIALS} random bases: composite detected {TRIALS-counts['liar']}, "
      f"factor revealed {factors_found}; verdict counts {counts}; gcd(p-1, q-1) = {math.gcd(P-1, Q-1)}")

# With a multiple of lambda(n): e*d - 1 (knowing the private exponent)
e = 65537
phi = (P - 1) * (Q - 1)
d_priv = pow(e, -1, phi)
k = e * d_priv - 1
t, s = k, 0
while t % 2 == 0:
    t //= 2
    s += 1
needed = None
for trial in range(1, 101):
    a = random.randrange(2, N - 1)
    x = pow(a, t, N)
    if x in (1, N - 1):
        continue
    for _ in range(s):
        y = pow(x, 2, N)
        if y == 1:
            g = math.gcd(x - 1, N)
            if 1 < g < N:
                needed = trial
            break
        if y == N - 1:
            break
        x = y
    if needed:
        break
OUT["rsa_lambda_multiple"] = {"bases_until_factor": needed}
print(f"with e*d - 1 known (a multiple of lambda(n)): factor found at base number {needed}")

# ----------------------------------------------------------- F. Pollard p-1
section("F. Pollard p-1: a smooth p-1 against an RSA-type prime")


def pollard_pm1(n, B1):
    a = 2
    for r in primerange(2, B1 + 1):
        pe = r
        while pe * r <= B1:
            pe *= r
        a = pow(a, pe, n)
    g = math.gcd(a - 1, n)
    return g if 1 < g < n else None


# build a 64-bit prime with p-1 built from primes below 10^4
while True:
    m = 2
    while m.bit_length() < 63:
        m *= randprime(2, 10 ** 4)
    if isprime(m + 1):
        P_smooth = m + 1
        break
N_smooth = P_smooth * Q
t0 = time.time()
g = pollard_pm1(N_smooth, 10 ** 4)
t_smooth = time.time() - t0
t0 = time.time()
g2 = pollard_pm1(N, 10 ** 6)
t_rsa = time.time() - t0
lpf_p = max(factorint(P - 1))
lpf_q = max(factorint(Q - 1))
OUT["pollard_pm1"] = {"smooth_found": g is not None and g == P_smooth, "t_smooth_s": t_smooth,
                      "rsa_found": g2 is not None, "t_rsa_s": t_rsa,
                      "largest_prime_factor_bits_p_minus_1": lpf_p.bit_length(),
                      "largest_prime_factor_bits_q_minus_1": lpf_q.bit_length()}
print(f"smooth p-1 (B1 = 10^4): factor found = {g == P_smooth} in {t_smooth:.3f}s")
print(f"RSA-type n (B1 = 10^6): factor found = {g2 is not None} in {t_rsa:.3f}s; "
      f"largest prime factor of p-1 has {lpf_p.bit_length()} bits, of q-1 {lpf_q.bit_length()} bits")

with open(os.path.join(HERE, "arithmetic_results.json"), "w", encoding="utf-8") as fh:
    json.dump(OUT, fh, indent=1, default=str)
print("\nwritten arithmetic_results.json")
