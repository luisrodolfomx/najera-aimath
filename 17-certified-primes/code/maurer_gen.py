"""Maurer's algorithm (1995) for provable primes, with an exportable certificate.

Article 17 of the series.  Standard library only (Python 3).

The generator builds a prime n of k bits as n = 2 R q + 1 where q is a prime
of about r k bits, r in [1/2, 1), produced by the same procedure recursively.
Because q > sqrt(n) and q is prime, Pocklington's criterion (1914) with one
witness a proves n prime from the primality of q.  The recursion bottoms out
at primes below 2^20, which the verifier re-checks by trial division.

The by-product is a chain of Pocklington steps, exported as JSON in the
format MBN-cert/0.1 (an extension of RN-cert/0.1 of article 8 to primality).
The independent verifier is verify_mbn.py in this folder; it imports nothing
from this file.

Run:  python maurer_gen.py --bits 512 --seed 1 --out ../certs/
      python maurer_gen.py --bench            (the table of the article)
"""
import argparse
import datetime
import json
import math
import os
import random
import sys
import time

FORMAT = "MBN-cert/0.1"
BASE_BITS = 20          # Maurer's parameter m: below this size, pick a random prime directly
TRIAL_BOUND = 1 << 16   # trial division by the primes below this bound before any exponentiation


def sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0] = flags[1] = 0
    for i in range(2, math.isqrt(limit) + 1):
        if flags[i]:
            flags[i * i::i] = bytearray(len(range(i * i, limit + 1, i)))
    return [i for i, f in enumerate(flags) if f]


SMALL_PRIMES = sieve(TRIAL_BOUND)


def is_prime_by_trial_division(n):
    """Unconditional test for n < 2^40 (used only for the base of the chain)."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7):
        if n % p == 0:
            return n == p
    d = 11
    step = (2, 4, 2, 4, 6, 2, 6, 4)   # wheel mod 30 starting at 11
    i = 0
    r = math.isqrt(n)
    while d <= r:
        if n % d == 0:
            return False
        d += step[i]
        i = (i + 1) & 7
    return True


def survives_trial_division(n):
    for p in SMALL_PRIMES:
        if p * p > n:
            return True
        if n % p == 0:
            return False
    return True


class Chain:
    """Collects the steps of the certificate, smallest prime first."""

    def __init__(self):
        self.steps = []
        self.exponentiations = 0

    def add(self, step):
        step["id"] = len(self.steps)
        self.steps.append(step)
        return step["id"]


def random_prime(k, rng, chain):
    """Maurer's RandomPrime(k): a provable prime of exactly k bits and the id of its step."""
    if k <= BASE_BITS:
        while True:
            n = rng.getrandbits(k) | (1 << (k - 1)) | 1
            if k == 1:
                n = 2
            if is_prime_by_trial_division(n):
                sid = chain.add({"n": str(n), "bits": n.bit_length(), "rule": "trial_division",
                                 "bound": math.isqrt(n)})
                return n, sid
    # relative size of q: Maurer's choice r = 2^(s-1), s uniform in [0, 1), subject to k - r k > m
    if k > 2 * BASE_BITS:
        while True:
            s = rng.random()
            r = 2.0 ** (s - 1.0)
            if k - r * k > BASE_BITS:
                break
    else:
        r = 0.5
    # floor(r k) + 1 bits, and at least ceil(k/2) + 1 so that q >= 2^(k/2) > sqrt(n) also for odd k
    qbits = max(int(r * k) + 1, (k + 1) // 2 + 1)
    q, qid = random_prime(qbits, rng, chain)
    I = (1 << (k - 1)) // (2 * q)
    trials = 0
    while True:
        R = rng.randint(I + 1, 2 * I)
        n = 2 * R * q + 1
        if n.bit_length() != k:
            continue
        trials += 1
        if not survives_trial_division(n):
            continue
        a = rng.randint(2, n - 2)
        chain.exponentiations += 1
        if pow(a, n - 1, n) != 1:
            continue
        chain.exponentiations += 1
        if math.gcd(pow(a, 2 * R, n) - 1, n) != 1:
            continue
        # Pocklington with F = q: q > sqrt(n) holds because q >= 2^(qbits-1) >= 2^(k/2) > sqrt(n)
        assert q * q > n
        sid = chain.add({"n": str(n), "bits": k, "rule": "pocklington",
                         "F": str(q), "R": str(2 * R),
                         "factors": [{"q": str(q), "e": 1, "step": qid}],
                         "witnesses": [{"q": str(q), "a": str(a)}],
                         "candidates_tried": trials})
        return n, sid


def generate(bits, seed):
    rng = random.Random(seed)
    chain = Chain()
    t0 = time.perf_counter()
    n, root = random_prime(bits, rng, chain)
    seconds = time.perf_counter() - t0
    cert = {
        "format": FORMAT,
        "procedure": "Maurer (1995) provable-prime generation with a Pocklington chain (article 17)",
        "generated": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "claim": {"statement": "n is prime", "n": str(n), "bits": n.bit_length()},
        "steps": chain.steps,
        "conclusion": {"type": "prime", "n": str(n), "root_step": root, "depth": len(chain.steps)},
        "hypotheses": {
            "this_certificate": "unconditional: Pocklington's criterion (1914) and trial division; "
                                "no Riemann-type hypothesis, no probabilistic step",
            "generator": "Maurer (1995); the output distribution is that of Maurer's algorithm, "
                         "discussed in Section 2 of the article; irrelevant to the validity of the certificate",
        },
        "generator": {"algorithm": "maurer_gen.py", "seed": seed, "base_bits": BASE_BITS,
                      "trial_division_bound": TRIAL_BOUND, "seconds": round(seconds, 6),
                      "modular_exponentiations": chain.exponentiations,
                      "python": sys.version.split()[0]},
    }
    return cert, seconds


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bits", type=int, default=512)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "certs"))
    ap.add_argument("--bench", action="store_true", help="generate 512, 1024, 2048, 4096 bits, several seeds")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    if args.bench:
        rows = []
        for bits in (512, 1024, 2048, 4096):
            for seed in range(1, 6):
                cert, sec = generate(bits, seed)
                path = os.path.join(args.out, f"maurer_{bits}_seed{seed}.json")
                with open(path, "w", encoding="utf-8") as f:
                    json.dump(cert, f, indent=1)
                size = os.path.getsize(path)
                rows.append((bits, seed, sec, size, cert["conclusion"]["depth"],
                             cert["generator"]["modular_exponentiations"]))
                print(f"{bits} bits seed {seed}: {sec:.3f} s, {size} bytes, depth {rows[-1][4]}, "
                      f"{rows[-1][5]} modexps", flush=True)
        with open(os.path.join(args.out, "bench_generate.csv"), "w", encoding="utf-8") as f:
            f.write("bits,seed,seconds,bytes,depth,modexps\n")
            for r in rows:
                f.write(",".join(str(x) for x in r) + "\n")
        return
    cert, sec = generate(args.bits, args.seed)
    path = os.path.join(args.out, f"maurer_{args.bits}_seed{args.seed}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(cert, f, indent=1)
    print(f"{args.bits} bits: {sec:.3f} s, {os.path.getsize(path)} bytes, "
          f"depth {cert['conclusion']['depth']}, written to {path}")


if __name__ == "__main__":
    main()
