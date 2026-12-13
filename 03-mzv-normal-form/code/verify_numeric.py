"""
verify_numeric.py -- check numerically that zeta(k) equals the Hoffman
combination produced by a reducer.

Reads results/<reducer>_wNN.json (written by reduce_confluence.py or
reduce_eds.py) and, for every admissible index of weight <= --full (default 8)
and a random sample of --sample indices for larger weights (default: all up to
weight 10, sample above), computes

    |zeta(k) - sum_b N(k)_b zeta(b)|

with mpmath at --dps digits (default 60; the evaluator carries 10 guard
digits).  Prints a table: weight, indices checked, max discrepancy, time.
"""
from __future__ import annotations

import argparse
import json
import os
import random
import time
from fractions import Fraction

import mpmath

import mzv_core as core


def load(reducer: str, N: int, resdir: str):
    path = os.path.join(resdir, "%s_w%02d.json" % (reducer, N))
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def parse_index(s: str):
    return tuple(int(x) for x in s.split(",")) if s else ()


def verify(reducer: str, N: int, resdir: str, dps: int, full_upto: int, sample: int, seed: int = 1):
    data = load(reducer, N, resdir)
    if data is None:
        return None
    hoff = [tuple(b) for b in data["hoffman"]]
    coords = {parse_index(k): [Fraction(c) for c in v] for k, v in data["coords"].items()}
    keys = sorted(coords.keys())
    if N > full_upto and sample < len(keys):
        rng = random.Random(seed + N)
        keys = rng.sample(keys, sample)
    t0 = time.time()
    with mpmath.workdps(dps + 10):
        hv = [core.mzv_numeric(b, dps) for b in hoff]
        worst = mpmath.mpf(0)
        worst_k = None
        for k in keys:
            lhs = core.mzv_numeric(k, dps)
            rhs = mpmath.mpf(0)
            for c, v in zip(coords[k], hv):
                if c:
                    rhs += mpmath.mpf(c.numerator) / c.denominator * v
            err = abs(lhs - rhs)
            if err > worst:
                worst, worst_k = err, k
    return {
        "weight": N,
        "checked": len(keys),
        "total": len(coords),
        "max_err": worst,
        "worst_index": worst_k,
        "time": time.time() - t0,
        "reducer": reducer,
    }


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--reducer", default="confluence", help="confluence | eds")
    ap.add_argument("--wmin", type=int, default=2)
    ap.add_argument("--wmax", type=int, default=12)
    ap.add_argument("--dps", type=int, default=60)
    ap.add_argument("--full", type=int, default=10, help="check every index up to this weight")
    ap.add_argument("--sample", type=int, default=40, help="sample size above --full")
    ap.add_argument("--resdir", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "results"))
    args = ap.parse_args(argv)
    print("reducer=%s  dps=%d  (tolerance for a pass: 1e-%d)" % (args.reducer, args.dps, args.dps - 5))
    print("| weight | indices checked / total | max |zeta(k) - Hoffman combination| | worst index | time (s) |")
    print("|---|---|---|---|---|")
    overall = mpmath.mpf(0)
    for N in range(args.wmin, args.wmax + 1):
        r = verify(args.reducer, N, args.resdir, args.dps, args.full, args.sample)
        if r is None:
            continue
        overall = max(overall, r["max_err"])
        print("| %d | %d / %d | %s | %s | %.1f |" % (
            N, r["checked"], r["total"], mpmath.nstr(r["max_err"], 5), r["worst_index"], r["time"]))
    tol = mpmath.mpf(10) ** (-(args.dps - 5))
    print("overall max discrepancy: %s  -> %s" % (mpmath.nstr(overall, 5), "PASS" if overall < tol else "FAIL"))


if __name__ == "__main__":
    main()
