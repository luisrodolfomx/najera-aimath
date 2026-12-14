"""
What the proofs do not buy: the arithmetic behind Section 5.

1. Mersenne.  Lucas-Lehmer on M_p costs p - 2 squarings modulo M_p; Miller-Bach
   on the same number costs pi(2 (p ln 2)^2) exponentiations of p-bit exponent,
   i.e. about p squarings each.  The ratio is the number of bases.
2. Factoring.  Miller's test on an RSA-type modulus n = p q with two 64-bit
   primes: how many of the first 2,000 prime bases prove n composite, and how
   many expose a factor (a nontrivial square root of 1).  Then the same with a
   multiple of lambda(n) in hand (Miller 1976; Coron and May 2007).
3. GNFS.  L_n[1/3, (64/9)^(1/3)] at 2048 bits, scaled from RSA-250.
"""
import math
import random
import sys
import os

import sympy
from sympy import primepi, randprime, nextprime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mbn import _decompose  # noqa: E402

LN2 = math.log(2)


def li_estimate(x):
    """pi(x) ~ x / (ln x - 1), used only where sympy.primepi is out of reach."""
    return x / (math.log(x) - 1)


def mersenne(p):
    ll = p - 2
    x = 2 * (p * LN2) ** 2
    bases = li_estimate(x)
    total_sq = bases * p
    print(f"M_{p}: {p * LN2 / math.log(10):,.0f} decimal digits")
    print(f"  Lucas-Lehmer squarings: {ll:,}")
    print(f"  Bach bound 2 ln^2 n = {x:.3e}; bases ~ pi(x) ~ {bases:.3e} (x/(ln x - 1) estimate)")
    print(f"  Miller-Bach squarings ~ bases * p = {total_sq:.3e}")
    print(f"  ratio = {total_sq / ll:.3e}  ({math.log10(total_sq / ll):.1f} orders of magnitude)")


def miller_factor_attempt(n, bases, d, s):
    """Run the strong test; report (composite_verdicts, factors_found)."""
    comp = fact = 0
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue                      # strong liar for this base
        witness = True
        for _ in range(s - 1):
            y = x * x % n
            if y == 1:                    # x is a nontrivial sqrt of 1
                g = math.gcd(x - 1, n)
                if 1 < g < n:
                    fact += 1
                break
            x = y
            if x == n - 1:
                witness = False
                break
        if witness:
            comp += 1
    return comp, fact


def rsa_experiment(seed=20261213, nbases=2000):
    sympy.core.random.seed(seed)
    p = randprime(2 ** 63, 2 ** 64)
    q = randprime(2 ** 63, 2 ** 64)
    n = p * q
    bases = list(sympy.primerange(2, sympy.prime(nbases) + 1))
    assert len(bases) == nbases
    d, s = _decompose(n)
    comp, fact = miller_factor_attempt(n, bases, d, s)
    print(f"n = p q, {n.bit_length()} bits; {nbases} prime bases through n - 1 = d 2^{s}:")
    print(f"  composite verdicts {comp}/{nbases}, factors exposed {fact}/{nbases}")
    # with lambda(n) known (what an RSA private exponent gives: e d - 1 is a multiple of lambda)
    lam = (p - 1) * (q - 1) // math.gcd(p - 1, q - 1)
    d2, s2 = _decompose(lam + 1)          # lam = d2 * 2^s2
    rng = random.Random(seed)
    tries = 0
    found = None
    while found is None:
        tries += 1
        a = rng.randrange(2, n - 1)
        x = pow(a, d2, n)
        for _ in range(s2):
            if x == 1:
                break
            g = math.gcd(x - 1, n)
            if 1 < g < n:
                found = g
                break
            x = x * x % n
    assert found in (p, q)
    print(f"  with a multiple of lambda(n): factor found after {tries} random base(s)")
    return comp, fact, tries


def gnfs(bits):
    ln_n = bits * LN2
    c = (64 / 9) ** (1 / 3)
    return math.exp(c * ln_n ** (1 / 3) * math.log(ln_n) ** (2 / 3))


if __name__ == "__main__":
    print("== Mersenne ==")
    mersenne(82589933)
    mersenne(136279841)
    print("\n== Factoring via Miller ==")
    rsa_experiment()
    print("\n== GNFS L[1/3, (64/9)^(1/3)] (o(1) dropped) ==")
    for b in (829, 1024, 2048, 4096):
        print(f"  {b} bits: {gnfs(b):.3e}")
    print(f"  ratio 2048/829 (RSA-250 had 829 bits): {gnfs(2048) / gnfs(829):.3e}")
    print(f"  ratio 4096/2048: {gnfs(4096) / gnfs(2048):.3e}")
