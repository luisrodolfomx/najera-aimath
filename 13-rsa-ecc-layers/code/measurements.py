"""Measurements for article 13 (RSA, ECC and the three trust layers).

Run: python measurements.py [OUTDIR]
Writes OUTDIR/measurements.txt (default ../data). Standard library plus sympy and mpmath.
Every number quoted in the article's Sections 3 and 5 is produced here, with a fixed seed.

Sections:
  A. Miller's strong test on an RSA-type modulus: verdicts vs factors revealed (2000 bases).
  B. The same machinery with a multiple of lambda(n) known (e*d - 1): factors at once.
  C. Pollard p-1 on a smooth-p-1 modulus and on an RSA-type modulus.
  D. L-notation estimates for GNFS and the cost of Miller-Bach primality at RSA sizes.
  E. Lucas-Lehmer vs a general test on M_82589933.
  F. CSIDH-512: the prime, the discriminant, Bach's and Grenie-Molteni's generator bounds,
     and the arithmetic of the CSI-FiSh class number (factor 3 from the conductor, Euler product).
"""
import math
import os
import random
import sys
import time

import sympy
from sympy import isprime, primerange, primepi, jacobi_symbol, nextprime, factorint
from mpmath import mp, mpf, log as mlog, exp as mexp, li

mp.dps = 30
OUT = []


def say(s=""):
    print(s)
    OUT.append(s)


def random_prime(bits, rng):
    while True:
        c = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        if isprime(c):
            return c


def miller_sequence_factor(n, a, d, s):
    """Run the strong test for base a. Return (verdict, factor): verdict 'composite' or 'probable prime',
    factor a nontrivial divisor if the sequence exposed a nontrivial square root of 1, else None."""
    x = pow(a, d, n)
    if x == 1 or x == n - 1:
        return "probable prime", None
    for _ in range(s - 1):
        y = (x * x) % n
        if y == 1:
            g = math.gcd(x - 1, n)
            return "composite", (g if 1 < g < n else None)
        if y == n - 1:
            return "probable prime", None
        x = y
    return "composite", None


def section_a(rng):
    say("## A. Miller's strong test on an RSA-type modulus")
    p = random_prime(64, rng)
    q = random_prime(63, rng)
    n = p * q
    say(f"p = {p} ({p.bit_length()} bits), q = {q} ({q.bit_length()} bits), n = p*q has {n.bit_length()} bits")
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    comp = 0
    revealed = 0
    bases = 2000
    for _ in range(bases):
        a = rng.randrange(2, n - 1)
        v, f = miller_sequence_factor(n, a, d, s)
        if v == "composite":
            comp += 1
        if f is not None:
            revealed += 1
    say(f"bases tried: {bases}; verdict 'composite': {comp}/{bases}; bases whose sequence exposed a factor: {revealed}/{bases}")
    g1 = math.gcd(p - 1, n - 1)
    say(f"gcd(p-1, n-1) = {g1}, gcd(q-1, n-1) = {math.gcd(q - 1, n - 1)}: a base can expose a factor only if a^(n-1) = 1 mod p or mod q, "
        f"probability about gcd(p-1,n-1)/(p-1) = {g1 / (p - 1):.2e}")
    return p, q, n


def section_b(rng, p, q, n):
    say("")
    say("## B. The same machinery with a multiple of lambda(n): e*d - 1")
    e = 65537
    lam = sympy.lcm(p - 1, q - 1)
    dpriv = pow(e, -1, int(lam))
    k = e * dpriv - 1  # multiple of lambda(n)
    t, s = k, 0
    while t % 2 == 0:
        t //= 2
        s += 1
    tries = 0
    found = None
    while found is None:
        tries += 1
        a = rng.randrange(2, n - 1)
        x = pow(a, t, n)
        if x in (1, n - 1):
            continue
        for _ in range(s):
            y = (x * x) % n
            if y == 1:
                g = math.gcd(x - 1, n)
                if 1 < g < n:
                    found = g
                break
            x = y
    say(f"e = {e}, d = private exponent, e*d - 1 = 2^{s} * odd; random bases until a factor appeared: {tries}; factor found = {found} "
        f"({'p' if found == p else 'q' if found == q else '?'})")
    say("Reference: Miller (1976) gives the reduction; Coron and May (2007) make it deterministic. The input is the private key.")


def pollard_pm1(n, B):
    a = 2
    for pr in primerange(2, B + 1):
        pe = pr
        while pe * pr <= B:
            pe *= pr
        a = pow(a, pe, n)
    g = math.gcd(a - 1, n)
    return g


def smooth_prime(bits, B, rng):
    """A prime p with p-1 B-smooth: build p-1 as a product of small primes."""
    small = list(primerange(3, B + 1))
    while True:
        m = 2
        while m.bit_length() < bits - 1:
            m *= rng.choice(small)
        p = m + 1
        if p.bit_length() == bits and isprime(p):
            return p


def section_c(rng):
    say("")
    say("## C. Pollard p-1")
    B1 = 3000
    p = smooth_prime(108, B1, rng)
    q = random_prime(108, rng)
    n = p * q
    t0 = time.perf_counter()
    g = pollard_pm1(n, B1)
    t1 = time.perf_counter()
    lp = max(factorint(p - 1))
    say(f"smooth case: p ({p.bit_length()} bits) with p-1 {B1}-smooth (largest prime factor of p-1: {lp}), q random {q.bit_length()}-bit prime, "
        f"n has {n.bit_length()} bits; Pollard p-1 with B = {B1}: gcd = {'nontrivial factor' if 1 < g < n else 'trivial'}, {t1 - t0:.3f} s")
    p2 = random_prime(133, rng)
    q2 = random_prime(133, rng)
    n2 = p2 * q2
    B2 = 20000
    t0 = time.perf_counter()
    g2 = pollard_pm1(n2, B2)
    t1 = time.perf_counter()
    lp2 = max(factorint(p2 - 1, limit=10**7))
    lq2 = max(factorint(q2 - 1, limit=10**7))
    say(f"RSA-type case: p, q random {p2.bit_length()}-bit primes, n has {n2.bit_length()} bits; Pollard p-1 with B = {B2}: "
        f"gcd = {'nontrivial factor' if 1 < g2 < n2 else 'trivial'}, {t1 - t0:.3f} s; largest prime factor of p-1 has {lp2.bit_length()} bits, of q-1 has {lq2.bit_length()} bits "
        f"(factorint limited to 1e7; a cofactor reported as a factor is a probable prime)")


def L(bits, alpha, c):
    ln_n = mpf(bits) * mlog(2)
    return mexp(c * ln_n ** alpha * mlog(ln_n) ** (1 - alpha))


def section_d():
    say("")
    say("## D. GNFS operation estimates L_n[1/3, (64/9)^(1/3)] against Miller-Bach primality at RSA sizes")
    c = (mpf(64) / 9) ** (mpf(1) / 3)
    say("bits | GNFS L_n[1/3,(64/9)^(1/3)] | prime bases pi(2 ln^2 n) | ratio GNFS / bases | Python ms per modexp (measured) | estimated minutes for all bases")
    rng = random.Random(7)
    for bits in (512, 768, 829, 896, 1024, 2048, 4096):
        gn = L(bits, mpf(1) / 3, c)
        lnn = bits * math.log(2)
        bases = int(primepi(int(2 * lnn * lnn)))
        # measure one modular exponentiation at this size
        n = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        a = rng.randrange(2, n - 1)
        reps = 5 if bits >= 2048 else 20
        t0 = time.perf_counter()
        for _ in range(reps):
            pow(a, n - 1, n)
        ms = (time.perf_counter() - t0) / reps * 1000
        minutes = bases * ms / 1000 / 60
        say(f"{bits} | {float(gn):.2e} | {bases:,} | {float(gn / bases):.2e} | {ms:.3f} | {minutes:.1f}")
    say("The ratio takes one modular exponentiation as the unit on the primality side; an exponentiation is about 1.5 log2 n modular multiplications, "
        "so the ratio in multiplications is smaller by a factor of about 10^3 at 2048 bits. The L-estimate omits the o(1) and all constants.")


def section_e():
    say("")
    say("## E. Lucas-Lehmer vs a general deterministic test on M_82589933")
    pexp = 82589933
    ll = pexp - 2
    ln_m = pexp * math.log(2)
    x = 2 * ln_m * ln_m
    # pi(x) by li(x) (RH-grade error irrelevant at this precision)
    bases = li(mpf(x))
    squarings = bases * (pexp - 1)  # one exponent of about p bits per base
    say(f"Lucas-Lehmer squarings: p - 2 = {ll:,}")
    say(f"Bach bases pi(2 ln^2 M) ~ li({x:.3e}) = {float(bases):.3e}; each base costs about p - 1 = {pexp - 1:,} squarings")
    say(f"general test squarings ~ {float(squarings):.3e}; ratio general / Lucas-Lehmer = {float(squarings / ll):.3e} = 10^{float(mlog(squarings / ll, 10)):.1f}")


def section_f():
    say("")
    say("## F. CSIDH-512 and the CSI-FiSh class number")
    ells = list(primerange(3, 374))  # first 73 odd primes: 3..373
    assert len(ells) == 73, len(ells)
    ells.append(587)
    p = 4
    for l in ells:
        p *= l
    p -= 1
    say(f"p = 4 * (3*5*...*373) * 587 - 1 has {p.bit_length()} bits; p mod 8 = {p % 8}; isprime(p) = {isprime(p)}")
    disc = -4 * p  # discriminant of Z[sqrt(-p)]
    ln_d = math.log(abs(disc))
    say(f"discriminant of Z[sqrt(-p)]: -4p, ln|D| = {ln_d:.2f}; Bach 12 ln^2|D| = {12 * ln_d ** 2:,.0f}; Grenie-Molteni 4.01 ln^2|D| = {4.01 * ln_d ** 2:,.0f}; "
        f"largest prime in the CSIDH factor base: 587")
    # Class number of the order from CSI-FiSh (value transcribed from the paper; checked below)
    N_str = os.environ.get("CSIFISH_N", "")
    # Euler product estimate of h(O_K), K = Q(sqrt(-p)), d_K = -p (p = 3 mod 4):  h = sqrt(p)/pi * L(1, chi_{-p})
    # chi_{-p}(2) = Kronecker symbol (-p/2): -p = 5 mod 8 -> -1
    bound = 2_000_000
    prod = mpf(1)
    chi2 = -1 if (-p) % 8 in (3, 5) else 1
    prod *= 1 / (1 - mpf(chi2) / 2)
    for q in primerange(3, bound):
        chi = jacobi_symbol(-p % q, q)
        prod *= 1 / (1 - mpf(chi) / q)
    hK = mp.sqrt(p) / mp.pi * prod
    say(f"Euler product for L(1, chi_-p) over primes < {bound:,}: {float(prod):.6f}; analytic estimate h(O_K) ~ {mp.nstr(hK, 12)} (this truncation has no proven error bound without GRH for the Dirichlet L-function, layer A)")
    say(f"conductor of Z[sqrt(-p)] in O_K is 2, and 2 is inert in K (chi(2) = {chi2}), so h(Z[sqrt(-p)]) = h(O_K) * (2 - chi(2)) / [O_K^*:O^*] = 3 h(O_K) (Cox, Theorem 7.24)")
    say(f"analytic estimate for h(Z[sqrt(-p)]) ~ {mp.nstr(3 * hK, 12)}; log2 ~ {float(mlog(3 * hK, 2)):.3f}")
    if N_str:
        N = int(N_str)
        quoted = [3, 37, 1407181, 51593604295295867744293584889, 31599414504681995853008278745587832204909]
        prod_q = 1
        for f in quoted:
            prod_q *= f
        say(f"CSI-FiSh N = {N} ({N.bit_length()} bits, log2 = {math.log2(N):.3f}); product of the quoted prime factors equals N: {prod_q == N}; "
            f"each quoted factor passes isprime: {all(isprime(f) for f in quoted)}; N mod 3 = {N % 3}")
        say(f"N / (analytic estimate 3 h(O_K)) = {mp.nstr(mpf(N) / (3 * hK), 10)}")


def main(outdir):
    rng = random.Random(20261213)
    t0 = time.perf_counter()
    only_f = os.environ.get("ONLY_F") == "1"
    if not only_f:
        p, q, n = section_a(rng)
        section_b(rng, p, q, n)
        section_c(rng)
        section_d()
        section_e()
    section_f()
    say("")
    say(f"total time {time.perf_counter() - t0:.1f} s; sympy {sympy.__version__}; Python {sys.version.split()[0]}; seed 20261213")
    os.makedirs(outdir, exist_ok=True)
    name = "measurements_sectionF.txt" if only_f else "measurements.txt"
    with open(os.path.join(outdir, name), "w", encoding="utf-8") as fh:
        fh.write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data"))
