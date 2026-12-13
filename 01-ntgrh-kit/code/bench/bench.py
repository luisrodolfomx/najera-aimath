"""
Benchmark is_prime_128 against sympy.isprime (strong BPSW above 2^64) and against
the 7-base test extended naively above 2^64 (no guarantee there).

Inputs (fixed seed, saved to ../data/ so cpp/bench_ntgrh.cpp uses the same):
  bench_odd128.txt     1,000 random odd 128-bit integers (top bit set)
  bench_primes128.txt  1,000 random 128-bit primes (sympy.randprime, re-verified)
  bench_odd64.txt / bench_primes64.txt   the same at 64 bits, for the crossover
Outputs: bench_python.csv (ms per call), bench_breakdown.csv (bases executed).
Run:  python bench/bench.py   (from code/)
"""
import csv
import os
import random
import statistics
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ntgrh import BASES_7, _decompose, _spsp, is_prime_128  # noqa: E402

import sympy  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data")
RNG = random.Random(20261213)
N = 1000


def seven_base_naive(n):
    """Strong test to the 7 bases for any odd n > 2.  Deterministic only below 2^64."""
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n & 1 == 0:
        return False
    d, s = _decompose(n)
    for a in BASES_7:
        a %= n
        if a == 0:
            continue
        if not _spsp(n, a, d, s):
            return False
    return True


def load_or_make(name, maker):
    path = os.path.join(DATA, name)
    if os.path.exists(path):
        with open(path) as fh:
            return [int(x) for x in fh if x.strip()]
    xs = maker()
    with open(path, "w") as fh:
        fh.write("\n".join(map(str, xs)) + "\n")
    return xs


def timeit(fn, xs):
    times = []
    for x in xs:
        t = time.perf_counter()
        fn(x)
        times.append(time.perf_counter() - t)
    return times


def main():
    os.makedirs(DATA, exist_ok=True)
    sets = {
        "odd128": load_or_make("bench_odd128.txt", lambda: [RNG.getrandbits(128) | 1 | (1 << 127) for _ in range(N)]),
        "primes128": load_or_make("bench_primes128.txt", lambda: [sympy.randprime(1 << 127, 1 << 128) for _ in range(N)]),
        "odd64": load_or_make("bench_odd64.txt", lambda: [RNG.getrandbits(64) | 1 | (1 << 63) for _ in range(N)]),
        "primes64": load_or_make("bench_primes64.txt", lambda: [sympy.randprime(1 << 63, 1 << 64) for _ in range(N)]),
    }
    for p in sets["primes128"] + sets["primes64"]:
        assert is_prime_128(p) and sympy.isprime(p)
    methods = {
        "ntgrh.is_prime_128": is_prime_128,
        "sympy.isprime (BPSW)": sympy.isprime,
        "7-base naive": seven_base_naive,
    }
    rows = []
    print(f"{'method':<24}{'set':<12}{'mean ms':>10}{'median ms':>12}{'max ms':>10}{'total s':>10}")
    for sname, xs in sets.items():
        for mname, fn in methods.items():
            ts = timeit(fn, xs)
            ms = [t * 1000 for t in ts]
            rows.append((mname, sname, len(xs), f"{statistics.mean(ms):.4f}", f"{statistics.median(ms):.4f}",
                         f"{max(ms):.4f}", f"{sum(ts):.3f}"))
            print(f"{mname:<24}{sname:<12}{statistics.mean(ms):>10.4f}{statistics.median(ms):>12.4f}{max(ms):>10.3f}{sum(ts):>10.3f}")
        # agreement checks
        a = [is_prime_128(x) for x in xs]
        b = [sympy.isprime(x) for x in xs]
        c = [seven_base_naive(x) for x in xs]
        print(f"   agreement kit/sympy: {sum(i == j for i, j in zip(a, b))}/{len(xs)};  "
              f"kit/7-base: {sum(i == j for i, j in zip(a, c))}/{len(xs)};  primes in set: {sum(a)}")
    with open(os.path.join(DATA, "bench_python.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["method", "set", "calls", "mean_ms", "median_ms", "max_ms", "total_s"])
        w.writerows(rows)

    # breakdown: how many bases is_prime_128 actually executes
    brows = []
    for sname in ("odd128", "odd64"):
        hist = {}
        for x in sets[sname]:
            info = {}
            is_prime_128(x, info)
            key = (info["path"], info["bases_executed"], "prime" if is_prime_128(x) else "composite")
            hist[key] = hist.get(key, 0) + 1
        print(f"\nbreakdown {sname} (path, bases executed, verdict): count")
        for key in sorted(hist, key=lambda k: (k[0], k[1])):
            print(f"   {key[0]:<8}{key[1]:>6}  {key[2]:<10}{hist[key]:>6}")
            brows.append((sname, key[0], key[1], key[2], hist[key]))
    with open(os.path.join(DATA, "bench_breakdown.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["set", "path", "bases_executed", "verdict", "count"])
        w.writerows(brows)
    print("\nPython", sys.version.split()[0], "sympy", sympy.__version__)


if __name__ == "__main__":
    main()
