"""
The cost curve, measured.  For each bit size: the exact number of prime bases
pi(floor(2 (bits ln 2)^2)), the wall time of Miller-Bach on one random prime of
that size (complete, or a sample of evenly spaced bases extrapolated to the full
set, flagged as such), and the time of sympy.isprime (BPSW) on the same prime.

Usage (from this folder):
    python bench_curve.py                       # 64..1024 complete, 2048/4096/8192 sampled
    python bench_curve.py --bits 2048 --frac 1  # one size, complete, with checkpoints
Outputs: ../data/bench_curve.jsonl (one JSON object per size, appended),
         ../data/primes_by_bits.txt (the primes used; fixed seed),
         ../data/progress_<bits>.txt (checkpoints for long runs).
"""
import argparse
import json
import math
import os
import statistics
import sys
import time

import sympy
from sympy import primepi, randprime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mbn import _decompose, bach_bases, bach_bound, bach_bound_bits, strong_probable_prime  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
os.makedirs(DATA, exist_ok=True)
SEED = 20261213
DEFAULT_FRAC = {64: 1.0, 128: 1.0, 256: 1.0, 512: 1.0, 1024: 1.0, 2048: 0.10, 4096: 0.005, 8192: 0.00013}


def get_prime(bits):
    """One random prime in [2^(bits-1), 2^bits), fixed seed, stored for reuse."""
    path = os.path.join(DATA, "primes_by_bits.txt")
    store = {}
    if os.path.exists(path):
        for line in open(path):
            if line.strip():
                b, p = line.split()
                store[int(b)] = int(p)
    if bits not in store:
        sympy.core.random.seed(SEED + bits)
        store[bits] = randprime(2 ** (bits - 1), 2 ** bits)
        with open(path, "w") as fh:
            for b in sorted(store):
                fh.write(f"{b} {store[b]}\n")
    return store[bits]


def bench_size(bits, frac, checkpoint_every=2000):
    p = get_prime(bits)
    bound = bach_bound(p)
    assert bound <= bach_bound_bits(bits)
    exact_bits = int(primepi(int(bach_bound_bits(bits))))   # every n < 2^bits
    bases = bach_bases(p)                                   # this n only
    assert len(bases) == int(primepi(int(bound))), (len(bases), primepi(int(bound)))
    total = len(bases)
    if frac >= 1.0:
        sample = bases
    else:
        m = max(50, int(round(total * frac)))
        step = total / m
        sample = [bases[int(i * step)] for i in range(m)]
    d, s = _decompose(p)
    prog = os.path.join(DATA, f"progress_{bits}.txt")
    t0 = time.perf_counter()
    done = 0
    for a in sample:
        if not strong_probable_prime(p, a % p, d, s):
            raise AssertionError(f"witness {a} for a sympy prime at {bits} bits")
        done += 1
        if done % checkpoint_every == 0:
            with open(prog, "a") as fh:
                fh.write(f"{done}/{len(sample)} bases, {time.perf_counter() - t0:.1f} s\n")
    t_sample = time.perf_counter() - t0
    per_base = t_sample / len(sample)
    t_full = t_sample if frac >= 1.0 else per_base * total
    # BPSW on the same prime (sympy.isprime), best of 7 as median
    reps = 7
    ts = []
    for _ in range(reps):
        t1 = time.perf_counter()
        assert sympy.isprime(p)
        ts.append(time.perf_counter() - t1)
    row = dict(bits=bits, prime_bits=p.bit_length(), bound_bits=round(bach_bound_bits(bits), 1),
               bases_exact_for_all_n_below_2_bits=exact_bits, bases_for_this_prime=total,
               bases_timed=len(sample), fraction=round(len(sample) / total, 6),
               seconds_sampled=round(t_sample, 3), ms_per_base=round(per_base * 1e3, 4),
               seconds_bach_full=round(t_full, 2), measured_complete=(frac >= 1.0),
               ms_bpsw_median=round(statistics.median(ts) * 1e3, 4),
               python=sys.version.split()[0], sympy=sympy.__version__,
               timestamp=time.strftime("%Y-%m-%d %H:%M:%S"))
    with open(os.path.join(DATA, "bench_curve.jsonl"), "a") as fh:
        fh.write(json.dumps(row) + "\n")
    print(json.dumps(row), flush=True)
    return row


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--bits", type=int, nargs="*")
    ap.add_argument("--frac", type=float)
    args = ap.parse_args()
    sizes = args.bits or [64, 128, 256, 512, 1024, 2048, 4096, 8192]
    for b in sizes:
        f = args.frac if args.frac is not None else DEFAULT_FRAC.get(b, 0.01)
        bench_size(b, f)
