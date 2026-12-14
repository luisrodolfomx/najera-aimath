"""Route (i) of article 17: Miller's test with Bach's bound on random candidates.

Exact count of prime bases pi(2 ln^2 n) for n = 2^bits - 1; measured cost of one
modular exponentiation at each size; a full run of the test on a 512-bit and a
1024-bit prime; the time of generation by random search at 512 bits; and the
extrapolation (base count x measured exponentiation cost) at 2048 and 4096 bits,
which is reported as an estimate, never as a measurement.

Correctness of the test for every n rests on layer A (Bach 1990 under GRH for
Dirichlet L-functions, certified in 2026); see the article.

Run:  python bach_route.py            (writes bach_route.json next to this file)
"""
import json
import math
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0] = flags[1] = 0
    for i in range(2, math.isqrt(limit) + 1):
        if flags[i]:
            flags[i * i::i] = bytearray(len(range(i * i, limit + 1, i)))
    return [i for i, f in enumerate(flags) if f]


def bach_bound(n):
    return 2.0 * math.log(n) ** 2


def strong_test(n, a, d, s):
    """Strong probable-prime test to base a; n - 1 = 2^s d."""
    x = pow(a, d, n)
    if x == 1 or x == n - 1:
        return True
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return True
    return False


def miller_bach(n, primes):
    """Deterministic under layer A.  Returns (verdict, bases_used)."""
    if n < 2:
        return False, 0
    if n in (2, 3):
        return True, 0
    if n % 2 == 0:
        return False, 0
    bound = bach_bound(n)
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    used = 0
    for a in primes:
        if a >= bound:
            break
        if a >= n:
            break
        used += 1
        if not strong_test(n, a, d, s):
            return False, used
    return True, used


def random_odd(bits, rng):
    return rng.getrandbits(bits) | (1 << (bits - 1)) | 1


def time_pow(bits, reps, rng):
    n = random_odd(bits, rng)
    bases = [rng.randrange(2, n - 1) for _ in range(reps)]
    t0 = time.perf_counter()
    for a in bases:
        pow(a, n - 1, n)
    return (time.perf_counter() - t0) / reps


def generate_route_i(bits, primes, small, rng):
    """Random odd candidates, trial division by the primes below 2^16, then the full test."""
    t0 = time.perf_counter()
    candidates = 0
    survivors = 0
    while True:
        n = random_odd(bits, rng)
        candidates += 1
        if any(n % p == 0 for p in small):
            continue
        survivors += 1
        ok, used = miller_bach(n, primes)
        if ok:
            return n, used, candidates, survivors, time.perf_counter() - t0


def main():
    rng = random.Random(2026)
    out = {"python": sys.version.split()[0], "rows": []}
    # exact base counts
    limit = int(bach_bound(2 ** 4096)) + 1
    print(f"sieving to {limit:,} ...", flush=True)
    t0 = time.perf_counter()
    primes = sieve(limit)
    print(f"  {len(primes):,} primes in {time.perf_counter()-t0:.1f} s", flush=True)
    small = [p for p in primes if p < 1 << 16]

    def count(bits):
        b = bach_bound(2 ** bits - 1)
        # binary search for the number of primes below b
        lo, hi = 0, len(primes)
        while lo < hi:
            mid = (lo + hi) // 2
            if primes[mid] < b:
                lo = mid + 1
            else:
                hi = mid
        return b, lo

    for bits in (128, 256, 512, 1024, 2048, 3072, 4096):
        b, c = count(bits)
        pw = time_pow(bits, 50 if bits <= 1024 else (20 if bits <= 2048 else 8), rng)
        row = {"bits": bits, "bound": round(b, 1), "prime_bases": c, "pow_seconds": pw,
               "estimated_test_seconds": c * pw}
        out["rows"].append(row)
        print(f"{bits} bits: bound {b:,.1f}, {c:,} prime bases, pow {pw*1000:.3f} ms, "
              f"estimated full test {c*pw:,.1f} s", flush=True)

    # measured: full test on a 512-bit and a 1024-bit prime, and generation at 512 bits
    measured = {}
    for bits in (512, 1024):
        n, used, cands, surv, gen_s = generate_route_i(bits, primes, small, rng)
        t0 = time.perf_counter()
        ok, used2 = miller_bach(n, primes)
        test_s = time.perf_counter() - t0
        measured[str(bits)] = {"n_bits": n.bit_length(), "bases_executed": used2,
                               "full_test_seconds": test_s, "generation_seconds": gen_s,
                               "candidates": cands, "survivors_of_trial_division": surv,
                               "n": str(n)}
        print(f"{bits} bits: generation {gen_s:.1f} s ({cands} candidates, {surv} survived trial "
              f"division), full test on the prime {test_s:.1f} s with {used2:,} bases", flush=True)
    out["measured"] = measured
    # partial run at 2048 bits: the first 200 bases on a probable prime from random search
    n = random_odd(2048, rng)
    while any(n % p == 0 for p in small) or not all(strong_test(n, a, (n - 1) >> ((n - 1) & -(n - 1)).bit_length() - 1, ((n - 1) & -(n - 1)).bit_length() - 1) for a in (2, 3, 5, 7, 11)):
        n = random_odd(2048, rng)
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    t0 = time.perf_counter()
    for a in primes[:200]:
        strong_test(n, a, d, s)
    partial = time.perf_counter() - t0
    b, c = count(2048)
    out["partial_2048"] = {"bases_run": 200, "seconds": partial, "per_base": partial / 200,
                           "extrapolated_full_test_seconds": partial / 200 * c}
    print(f"2048 bits: 200 strong tests in {partial:.2f} s -> {partial/200*1000:.2f} ms per base, "
          f"x {c:,} bases = {partial/200*c/60:.1f} min (extrapolation)", flush=True)
    with open(os.path.join(HERE, "bach_route.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
