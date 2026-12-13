"""
stress.py -- limit probes for the prototype (not part of the unit suite).
Reproduces the S1..S14 lines quoted in the memo. Run: python stress.py
"""
import math
import time

import sympy as sp

from zero_test import A, I, IPI, PI, Q, decide, exp, log

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


def sumlogs(ps):
    acc = Q(0)
    for p in ps:
        acc = acc + log(p)
    return acc


def sqrt_sum(xs):
    acc = Q(0)
    for n in xs:
        acc = acc + A(sp.sqrt(n))
    return acc


CASES = [
    ("S1 reducible constraint with generators: exp((log4+2e)/2) - 2exp(e)",
     lambda: exp((log(4) + 2 * exp(1)) / 2) - 2 * exp(exp(1)), 400),
    ("S2 relation among 7 logs of primes", lambda: sumlogs(PRIMES[:6]) - log(math.prod(PRIMES[:6])), 400),
    ("S3 relation among 11 logs of primes", lambda: sumlogs(PRIMES[:10]) - log(math.prod(PRIMES[:10])), 400),
    ("S4 perturbed identity exp(log2+log3)-6+1e-50", lambda: exp(log(2) + log(3)) - 6 + Q(1, 10 ** 50), 400),
    ("S5 13 square roots, syntactic cancellation",
     lambda: sqrt_sum([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]) - sqrt_sum(list(reversed([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]))), 100),
    ("S6 budget exhaustion: exp(1e-300)-1-1e-300 (~5e-601), budget 400", lambda: exp(Q(1, 10 ** 300)) - 1 - Q(1, 10 ** 300), 400),
    ("S7 same with budget 1300", lambda: exp(Q(1, 10 ** 300)) - 1 - Q(1, 10 ** 300), 1300),
    ("S8 log(exp(4i)) - 4i  (other branch: nonzero)", lambda: log(exp(4 * I)) - 4 * I, 400),
    ("S9 log(exp(4i)) - 4i + 2 i pi  (zero)", lambda: log(exp(4 * I)) - 4 * I + 2 * IPI, 400),
    ("S10 log(log(exp(exp(1)))) - 1", lambda: log(log(exp(exp(1)))) - 1, 400),
    ("S11 (2^(sqrt2/2))^2 - 2^sqrt2", lambda: exp(A(sp.sqrt(2)) / 2 * log(2)) ** 2 - exp(A(sp.sqrt(2)) * log(2)), 400),
    ("S12 e^pi - (-1)^(-i)", lambda: exp(PI) - exp(-I * IPI), 400),
    ("S13 i^i - e^(-pi/2)", lambda: exp(I * log(I)) - exp(-PI / 2), 400),
    ("S14 e^pi - 23.14069263277927 (1e-16)", lambda: exp(PI) - Q(2314069263277927, 10 ** 14), 400),
]

if __name__ == "__main__":
    for name, f, budget in CASES:
        t = time.time()
        r = decide(f(), max_dps=budget)
        print(f"{r.status:9s} {time.time() - t:7.2f}s dps={r.dps:4d} {name}")
        for rel in r.relations[:3]:
            print("      ", rel[:140])
        if r.note:
            print("       note:", r.note)
