"""Baseline for article 17: probable-prime generation as practised (Miller-Rabin).

Random odd candidates of the requested size, trial division by the primes below
2^16, then t rounds of the strong probable-prime test with random bases.  The
round counts follow FIPS 186-5 Table B.1 for p and q (1024 bits: 4 and 5 rounds;
1536 bits: 3 and 4; 2048 bits: 2 and 4); 512 and 4096 bits are outside the table
and are run with 4 rounds for comparison only.  Also times sympy.randprime (BPSW).

Run:  python baseline_probable.py   (writes baseline_probable.json next to this file)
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


SMALL = sieve(1 << 16)


def strong_test(n, a):
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    x = pow(a, d, n)
    if x == 1 or x == n - 1:
        return True
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return True
    return False


def probable_prime(bits, rounds, rng):
    candidates = 0
    modexps = 0
    while True:
        n = rng.getrandbits(bits) | (1 << (bits - 1)) | 1
        candidates += 1
        if any(n % p == 0 for p in SMALL):
            continue
        ok = True
        for _ in range(rounds):
            a = rng.randrange(2, n - 1)
            modexps += 1
            if not strong_test(n, a):
                ok = False
                break
        if ok:
            return n, candidates, modexps


def main():
    rng = random.Random(17)
    out = {"python": sys.version.split()[0], "rows": []}
    plan = [(512, 4, 5), (1024, 4, 5), (1024, 5, 5), (1536, 3, 5), (1536, 4, 5),
            (2048, 2, 5), (2048, 4, 5), (4096, 4, 3)]
    for bits, rounds, reps in plan:
        times = []
        cands = []
        mods = []
        for _ in range(reps):
            t0 = time.perf_counter()
            n, c, m = probable_prime(bits, rounds, rng)
            times.append(time.perf_counter() - t0)
            cands.append(c)
            mods.append(m)
        row = {"bits": bits, "rounds": rounds, "reps": reps, "mean_seconds": sum(times) / reps,
               "min_seconds": min(times), "max_seconds": max(times),
               "mean_candidates": sum(cands) / reps, "mean_modexps": sum(mods) / reps}
        out["rows"].append(row)
        print(f"{bits} bits, {rounds} rounds: mean {row['mean_seconds']:.3f} s "
              f"(min {row['min_seconds']:.3f}, max {row['max_seconds']:.3f}), "
              f"{row['mean_candidates']:.0f} candidates, {row['mean_modexps']:.1f} modexps", flush=True)
    try:
        import sympy
        out["sympy"] = {"version": sympy.__version__, "rows": []}
        for bits, reps in ((512, 5), (1024, 5), (2048, 3), (4096, 2)):
            t0 = time.perf_counter()
            for _ in range(reps):
                sympy.randprime(1 << (bits - 1), 1 << bits)
            sec = (time.perf_counter() - t0) / reps
            out["sympy"]["rows"].append({"bits": bits, "mean_seconds": sec})
            print(f"sympy.randprime {bits} bits: {sec:.3f} s", flush=True)
    except ImportError:
        out["sympy"] = None
    with open(os.path.join(HERE, "baseline_probable.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
