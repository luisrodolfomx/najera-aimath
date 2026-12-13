"""
Search for composites n > 2^64 that are strong pseudoprimes to all seven bases
2, 325, 9375, 28178, 450775, 9780504, 1795265022 (the set that is deterministic
below 2^64).  Such numbers show why the set cannot be extended "naively".

Construction: n = p (2p - 1) with p and q = 2p - 1 prime.  Write p - 1 = 2^t m,
m odd; then n - 1 = (p - 1)(2p + 1) = 2^t * m(2p+1) and a^{m(2p+1)} == a^{3m} both
mod p and mod q, so a is a strong liar iff the 2-power orders of a^m mod p and of
a^m mod q coincide and do not exceed 2^t.  With p == 3 (mod 4) one has q == 5
(mod 8), so 2 is NEVER a liar (a first run with that family tried 1,120,435
prime pairs in 1,500 s and found nothing).  With p == 5 (mod 8): t = 2,
q == 1 (mod 8), and heuristically about 3/16 of the bases lie, so about one
prime pair in (16/3)^7 ~ 1.2e5 fools all seven bases.
Output: data/seven_base_adversaries.txt (n, p, q).

Run:  python bench/find_7base_adversary.py [count] [seconds]
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ntgrh import BASES_7, is_prime_128, is_spsp  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data")


def main(count=3, seconds=900):
    t0 = time.time()
    found = []
    p = (1 << 33) | 5                     # p == 5 (mod 8), n = p(2p-1) > 2^67
    tried_pairs = 0
    while len(found) < count and time.time() - t0 < seconds:
        q = 2 * p - 1
        if is_prime_128(p) and is_prime_128(q):
            tried_pairs += 1
            n = p * q
            if all(is_spsp(n, a) for a in BASES_7):
                found.append((n, p, q))
                print(f"found n={n} = {p} * {q}  (bits {n.bit_length()})", flush=True)
        p += 8
    os.makedirs(DATA, exist_ok=True)
    with open(os.path.join(DATA, "seven_base_adversaries.txt"), "w") as fh:
        fh.write("# n,p,q : n = p*q > 2^64 composite, strong pseudoprime to the 7 bases "
                 "2,325,9375,28178,450775,9780504,1795265022; q = 2p-1\n")
        fh.write(f"# search: p from 2^33+5 step 8 (p == 5 mod 8); prime pairs tried {tried_pairs}; "
                 f"time {time.time() - t0:.0f}s\n")
        for n, p, q in found:
            fh.write(f"{n},{p},{q}\n")
    print(f"done: {len(found)} found, {tried_pairs} prime pairs, {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3,
         int(sys.argv[2]) if len(sys.argv) > 2 else 900)
