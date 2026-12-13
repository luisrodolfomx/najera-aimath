"""
Export the data files of the article to ../data/:
  bach_bases_128.csv        the 1,836 prime bases a < 2 (128 ln 2)^2
  bases_by_bits.csv         bound and base count per bit size
  bounds_table.csv          component, bound, constant, hypothesis, layer, source
  psi_values.csv            psi_1 .. psi_13 with the first witness
  worst_case_numbers.csv    numeric worst cases for next_prime, linnik, prime_count
  test_vectors_u128.csv     n < 2^128 with expected primality (for cpp/test_ntgrh.cpp)
Run:  python bench/export_data.py   (from code/)
"""
import csv
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ntgrh  # noqa: E402
from ntgrh import (BOUNDS, FIRST_PRIMES, PRIMES_BACH_128, PSI, bach_bases, bach_bound,  # noqa: E402
                   is_prime_128, is_spsp, linnik_bound, next_prime_bound, ntt_prime,
                   prime_count_bounds)

import sympy  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data")
os.makedirs(DATA, exist_ok=True)
RNG = random.Random(20261213)


def write_csv(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)
    print("wrote", name, len(rows), "rows")


def main():
    write_csv("bach_bases_128.csv", ["index", "prime"],
              [(i + 1, p) for i, p in enumerate(PRIMES_BACH_128)])
    with open(os.path.join(DATA, "bach_bases_128_count.txt"), "w") as fh:
        fh.write(f"count={len(PRIMES_BACH_128)}\nbound=2*(128*ln2)^2={bach_bound((1 << 128) - 1):.6f}\n"
                 f"largest={PRIMES_BACH_128[-1]}\n")

    rows = []
    for bits in (32, 48, 64, 81, 82, 96, 112, 128, 160, 192, 256):
        n = (1 << bits) - 1
        rows.append((bits, f"{bach_bound(n):.1f}", len(bach_bases(n))))
    write_csv("bases_by_bits.csv", ["bits", "two_ln2_n", "prime_bases"], rows)

    write_csv("bounds_table.csv",
              ["component", "algorithm", "bound", "constant", "hypothesis_in_source_words", "layer", "source", "verification_mark"],
              [(b["component"], b["algorithm"], b["bound"], b["constant"], b["hypothesis"], b["layer"], b["source"], b["mark"]) for b in BOUNDS])

    rows = []
    for m, psi in PSI.items():
        witness = next(a for a in FIRST_PRIMES if not is_spsp(psi, a))
        rows.append((m, psi, f"{math.log2(psi):.2f}", len(str(psi)), witness,
                     "*".join(str(p) if e == 1 else f"{p}^{e}" for p, e in sorted(sympy.factorint(psi).items()))))
    write_csv("psi_values.csv", ["m", "psi_m", "log2", "digits", "first_prime_witness", "factorization"], rows)

    rows = []
    for bits in (32, 64, 96, 128):
        x = 1 << bits
        rows.append(("next_prime", f"2^{bits}", f"{next_prime_bound(x):.3e}", f"{math.log(x):.1f}",
                     "candidates in [x, x + (22/25) sqrt(x) ln x]; heuristic column = ln x"))
    for k in (20, 23, 24, 26, 27, 32, 57, 64):
        q = 1 << k
        lls, bs = linnik_bound(q)
        rows.append(("linnik_prime / ntt_prime", f"q=2^{k}", f"{lls / q:.3e}", f"{k * math.log(2) / 2:.1f}",
                     "candidates c with c*2^k+1 <= (phi(q) ln q)^2 (LLS 2015 Cor 1.2); heuristic column = ln(q)/2"))
    for x in (10 ** 12, 10 ** 18, 1 << 64):
        lo, hi = prime_count_bounds(x)
        rows.append(("prime_count_bounds", str(x), f"{hi - lo:.3e}", "", f"width of the Schoenfeld interval; lo={lo} hi={hi}"))
    write_csv("worst_case_numbers.csv", ["function", "argument", "certified_worst_case", "heuristic", "note"], rows)

    # test vectors for the C++ header (all < 2^128)
    vec = []

    def add(n, comment):
        if n >= 1 << 128 or n < 0:
            return
        e = is_prime_128(n)
        s = sympy.isprime(n)
        assert e == s, (n, e, s)
        vec.append((n, int(e), comment))

    for n in list(range(0, 60)) + [561, 1105, 1729, 2047, 1373653, 25326001, 3215031751]:
        add(n, "small")
    for m, psi in PSI.items():
        add(psi, f"psi_{m}")
        add(psi - 2, f"psi_{m}-2")
        add(psi + 2, f"psi_{m}+2")
    for e in (32, 63, 64, 81, 96, 127, 128):
        for d in (-1, 0, 1, 13, -59, -159, -173):
            add((1 << e) + d, f"2^{e}{d:+d}")
    add(1195068768795265792518361315725116351898245581 % (1 << 128), "arnault46 mod 2^128 (random-like)")
    # Chernick Carmichael numbers near 2^127
    k = int(round((2 ** 126 / 1296) ** (1 / 3)))
    found = 0
    while found < 10:
        f = (6 * k + 1, 12 * k + 1, 18 * k + 1)
        if all(sympy.isprime(t) for t in f):
            add(f[0] * f[1] * f[2], "chernick_carmichael")
            found += 1
        k += 1
    for _ in range(100):
        p = sympy.randprime(1 << 63, 1 << 64)
        q = sympy.randprime(1 << 63, 1 << 64)
        add(p * q, "semiprime_64x64")
    for _ in range(300):
        add(RNG.getrandbits(64) | 1, "random_odd_64")
    for _ in range(300):
        add(RNG.getrandbits(128) | 1 | (1 << 127), "random_odd_128")
    for _ in range(100):
        add(sympy.randprime(1 << 127, 1 << 128), "random_prime_128")
    for _ in range(50):
        add(sympy.randprime(1 << 81, 1 << 82), "random_prime_82")
    for bits, kk in ((30, 23), (62, 57), (64, 32), (96, 64), (128, 64), (128, 100)):
        add(ntt_prime(bits, kk), f"ntt_prime({bits},{kk})")
    adv = os.path.join(DATA, "seven_base_adversaries.txt")
    if os.path.exists(adv):
        with open(adv) as fh:
            for line in fh:
                if line.strip() and not line.startswith("#"):
                    add(int(line.split(",")[0]), "seven_base_adversary")
    write_csv("test_vectors_u128.csv", ["n", "is_prime", "comment"], vec)


if __name__ == "__main__":
    main()
