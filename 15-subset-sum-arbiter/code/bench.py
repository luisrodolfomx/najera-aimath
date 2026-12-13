"""Benchmark and correctness arbiter: skeleton of the 2^{0.49n} algorithm vs meet-in-the-middle.

Families (b = bit length):
  rand_n     random a_i with b = n bits (density ~1, zero deficiency)        [paper: polynomial-bit worst case]
  rand_half  random a_i with b = n/2 bits (dense, positive deficiency)
  ones       all a_i = 1 (maximal deficiency; Proposition 2.4 should decide)
  pow2       a_i = 2^i (all subset sums distinct)
  twovals    a_i in {x, y} (repeated integers, allowed by the paper)
Each family is run as a YES and a NO instance (label from MITM).
Reports: agreement, times, preliminary outcome, alias recall, visited pairs vs 2^{n/2},
isolation statistics, and the naive frequency estimator's error vs sqrt(2^n/N).
"""
import random
import sys
import time

import numpy as np

from mitm import mitm
from subset_sum_049 import (decide, isolate, exact_oracle, naive_frequency_estimate,
                            random_prime_in, ALPHA, deficiency)


def make_instance(fam, n, want_yes, rng):
    if fam == "rand_n":
        a = [rng.getrandbits(n) | 1 for _ in range(n)]
    elif fam == "rand_half":
        a = [rng.getrandbits(n // 2) | 1 for _ in range(n)]
    elif fam == "ones":
        a = [1] * n
    elif fam == "pow2":
        a = [1 << i for i in range(n)]
    elif fam == "twovals":
        x, y = rng.getrandbits(n) | 1, rng.getrandbits(n) | 1
        a = [x if rng.random() < 0.5 else y for _ in range(n)]
    else:
        raise ValueError(fam)
    for _ in range(200):
        if want_yes:
            t = sum(v for v in a if rng.random() < 0.5)
        else:
            if fam == "ones":
                t = n + 1
            elif fam == "pow2":
                t = 1 << n
            else:
                t = rng.randrange(0, sum(a) + 1)
        ans, _ = mitm(a, t)
        if ans == want_yes:
            return a, t
    return a, t


def main(ns, trials_by_n, families, seed=2026):
    rng = random.Random(seed)
    rows = []
    print("| n | family | label | mitm | skeleton | agree | t_mitm (s) | t_skel (s) | preliminary | alias recall | visited pairs | 2^(n/2) | max abs B_hat | isolated bins |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for n in ns:
        for fam in families:
            for want_yes in (True, False):
                a, t = make_instance(fam, n, want_yes, rng)
                t0 = time.perf_counter(); ref, _ = mitm(a, t); tm = time.perf_counter() - t0
                t0 = time.perf_counter(); ans, d = decide(a, t, rng, trials=trials_by_n[n]); ts = time.perf_counter() - t0
                st = d.get("alias_stats", {})
                row = dict(n=n, fam=fam, label="YES" if ref else "NO", mitm=ref, skel=ans,
                           agree=(ref == ans), tm=tm, ts=ts, pre=d.get("preliminary"),
                           recall=d.get("alias_recall"), visited=st.get("visited_pairs"),
                           half=2 ** (n // 2), Bhat=d.get("max_abs_Bhat"), iso=d.get("isolated_bins"),
                           genuine=d.get("all_saved_genuine"))
                rows.append(row)
                rec = "" if row["recall"] is None else f"{row['recall']:.4f}"
                vis = "" if row["visited"] is None else f"{row['visited']:,}"
                bh = "" if row["Bhat"] is None else f"{row['Bhat']:.3f}"
                iso = "" if row["iso"] is None else str(row["iso"])
                print(f"| {n} | {fam} | {row['label']} | {ref} | {ans} | {'ok' if row['agree'] else 'DISAGREE'} | {tm:.4f} | {ts:.2f} | {row['pre']} | {rec} | {vis} | {row['half']} | {bh} | {iso} |", flush=True)
    print()
    print("Deficiency d(V) of a random half, by family (paper (2.2); Prop. 2.4 fires when E d(V) > 0.01004 n):")
    for n in ns:
        for fam in families:
            a, t = make_instance(fam, n, True, rng)
            c, u, C, N0 = isolate(a, t, rng)
            V = rng.sample(range(n), n // 2)
            print(f"  n={n} {fam:10s} d(V)={deficiency([c[i] for i in V]):.3f}  threshold 0.01004n={0.01004*n:.3f}  cap 2^(0.489985n)={int(2**(0.489985*n))}  2^(n/2)={2**(n//2)}")
    print()
    print("Isolation lemma (2.1): fraction of YES instances (rand_n) with some transformed bin of size exactly 1 (paper: >= 11/12):")
    for n in (12, 14, 16):
        hits = 0; reps = 40
        for _ in range(reps):
            a, t = make_instance("rand_n", n, True, rng)
            c, u, C, N0 = isolate(a, t, rng)
            P = random_prime_in(int(2 ** (ALPHA * n)), int(2 ** (1 + ALPHA * n)), rng)
            theta = [rng.randrange(P) for _ in range(n)]
            V, B, cnt_exact, cnt_res = exact_oracle(c, P, theta, C, t, N0)
            hits += int((cnt_exact == 1).any())
        print(f"  n={n}: {hits}/{reps} = {hits/reps:.3f}")
    print()
    print("Naive uniform-frequency estimator of V_tau (the one the paper rejects, Section 1.3): |error| vs predicted RMS sqrt(2^n/N)")
    for n in (12, 16, 20):
        a, t = make_instance("rand_n", n, True, rng)
        c, u, C, N0 = isolate(a, t, rng)
        P = random_prime_in(int(2 ** (ALPHA * n)), int(2 ** (1 + ALPHA * n)), rng)
        theta = [rng.randrange(P) for _ in range(n)]
        b = [ci % P for ci in c]
        V, B, cnt_exact, cnt_res = exact_oracle(c, P, theta, C, t, N0)
        tau = (C * t) % P
        for N in (2 ** (n // 2), 2 ** n):
            est = naive_frequency_estimate(b, theta, P, tau, N, rng)
            print(f"  n={n} N={N:8d}  |V_tau|={abs(V[tau]):.3f}  |est-V|={abs(est - V[tau]):.3f}  predicted RMS={np.sqrt(2.0**n / N):.3f}")


def recall_vs_trials(ns=(16, 18), trial_list=(8, 16, 32, 64), seed=99):
    """Alias recall and decision correctness as a function of the number of trials.
    Same instance and same (P, phases) across trial counts is not enforced; each run is fresh."""
    rng = random.Random(seed)
    print("| n | label | trials | alias recall | missing aliases | max abs B_hat | max abs (B_hat - B_exact) | skeleton | agree | t_skel (s) |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for n in ns:
        for want_yes in (False, True):
            a, t = make_instance("rand_n", n, want_yes, rng)
            for T in trial_list:
                t0 = time.perf_counter()
                ans, d = decide(a, t, rng, trials=T, use_preliminary=False)
                dt = time.perf_counter() - t0
                miss = d["true_aliases_total"] - d["found_aliases_total"]
                print(f"| {n} | {'YES' if want_yes else 'NO'} | {T} | {d['alias_recall']:.6f} | {miss:,} | {d['max_abs_Bhat']:.3f} | {d['identity_6_2_max_err']:.3e} | {ans} | {'ok' if ans == want_yes else 'DISAGREE'} | {dt:.1f} |", flush=True)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "recall":
        recall_vs_trials()
        sys.exit(0)
    ns = [int(x) for x in sys.argv[1:]] or [16, 18, 20, 22]
    trials_by_n = {16: 8, 18: 8, 20: 8, 22: 6, 24: 3}
    main(ns, trials_by_n, ["rand_n", "rand_half", "ones", "pow2", "twovals"])
