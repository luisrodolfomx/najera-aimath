"""
cases.py -- shared test cases for the zero_test prototype and for the sympy
comparison. Each case has an id, a description, a builder for the prototype
expression, a builder for the equivalent sympy expression, and the expected
status (ZERO, NONZERO, UNDEFINED).

Random cases are generated deterministically (seed 2026). Their expected
status is fixed by construction: the "random zero" family applies exact
identities (exp(a+b) = exp(a) exp(b), log(ab) = log a + log b for a, b > 0,
exp(log a) = a, log(exp a) = a for real a) to random sub-expressions; the
"random nonzero" family consists of random trees whose value, evaluated by the
certified ball arithmetic at 60 digits, is at least 1e-20 in absolute value.
"""
from __future__ import annotations

import random
from fractions import Fraction

import sympy as sp

import zero_test as zt
from zero_test import A, E, I, IPI, PI, Q, exp, log, root, sqrt


def _ratio(p, q):
    return sp.Rational(p, q)


def _sqrt_sum(ns):
    acc = Q(0)
    for n in ns:
        acc = acc + A(sp.sqrt(n))
    return acc


GRAHAM_PLUS = [1000001, 1000025, 1000031, 1000084, 1000087, 1000134, 1000158, 1000182, 1000198]
GRAHAM_MINUS = [1000002, 1000018, 1000042, 1000066, 1000113, 1000116, 1000169, 1000175, 1000199]
SQRT2_62 = 141421356237309504880168872420969807856967187537694807317667974
EPI_46 = 231406926327792690057290863679485473802661062426
LOG3_LOG2_60 = 158496250072115618145373894394781650875981440769248106045575

HANDCRAFTED = [
    # ---- zero identities --------------------------------------------------
    ("Z01", "exp(log 2 + log 3) - 6", "ZERO",
     lambda: exp(log(2) + log(3)) - 6,
     lambda: sp.exp(sp.log(2) + sp.log(3)) - 6),
    ("Z02", "e^{i pi} + 1", "ZERO",
     lambda: exp(I * PI) + 1,
     lambda: sp.exp(sp.I * sp.pi) + 1),
    ("Z03", "log(e^2) - 2", "ZERO",
     lambda: log(exp(2)) - 2,
     lambda: sp.log(sp.exp(2)) - 2),
    ("Z04", "2^(1/2) * 2^(1/2) - 2  (roots as exp(log/2))", "ZERO",
     lambda: exp(log(2) / 2) * exp(log(2) / 2) - 2,
     lambda: sp.exp(sp.log(2) / 2) * sp.exp(sp.log(2) / 2) - 2),
    ("Z05", "exp(log sqrt2 + log sqrt3) - sqrt6", "ZERO",
     lambda: exp(log(A(sp.sqrt(2))) + log(A(sp.sqrt(3)))) - A(sp.sqrt(6)),
     lambda: sp.exp(sp.log(sp.sqrt(2)) + sp.log(sp.sqrt(3))) - sp.sqrt(6)),
    ("Z06", "log(-1)^2 + pi^2", "ZERO",
     lambda: IPI * IPI + PI * PI,
     lambda: sp.log(-1) ** 2 + sp.pi ** 2),
    ("Z07", "exp(i pi/2) - i", "ZERO",
     lambda: exp(IPI / 2) - I,
     lambda: sp.exp(sp.I * sp.pi / 2) - sp.I),
    ("Z08", "log 2 + log 3 - log 6", "ZERO",
     lambda: log(2) + log(3) - log(6),
     lambda: sp.log(2) + sp.log(3) - sp.log(6)),
    ("Z09", "log(1+sqrt2) + log(sqrt2-1)", "ZERO",
     lambda: log(A(1 + sp.sqrt(2))) + log(A(sp.sqrt(2) - 1)),
     lambda: sp.log(1 + sp.sqrt(2)) + sp.log(sp.sqrt(2) - 1)),
    ("Z10", "e^{2 pi i} - 1", "ZERO",
     lambda: exp(2 * IPI) - 1,
     lambda: sp.exp(2 * sp.pi * sp.I) - 1),
    ("Z11", "log(e^{3 pi i}) - i pi   (branch)", "ZERO",
     lambda: log(exp(3 * IPI)) - IPI,
     lambda: sp.log(sp.exp(3 * sp.pi * sp.I)) - sp.I * sp.pi),
    ("Z12", "exp(log(4)/2) - 2   (reducible root)", "ZERO",
     lambda: exp(log(4) / 2) - 2,
     lambda: sp.exp(sp.log(4) / 2) - 2),
    ("Z13", "exp(3)^2 - exp(2)^3   (algebraic over generators)", "ZERO",
     lambda: exp(3) * exp(3) - exp(2) * exp(2) * exp(2),
     lambda: sp.exp(3) ** 2 - sp.exp(2) ** 3),
    ("Z14", "sqrt2 + sqrt3 - sqrt(5 + 2 sqrt6)   (Yap)", "ZERO",
     lambda: A(sp.sqrt(2)) + A(sp.sqrt(3)) - A(sp.sqrt(5 + 2 * sp.sqrt(6))),
     lambda: sp.sqrt(2) + sp.sqrt(3) - sp.sqrt(5 + 2 * sp.sqrt(6))),
    ("Z15", "log(-e) - 1 - i pi   (cut, transcendental argument)", "ZERO",
     lambda: log(-exp(1)) - 1 - IPI,
     lambda: sp.log(-sp.E) - 1 - sp.I * sp.pi),
    ("Z16", "log(exp(e)) - e   (nested)", "ZERO",
     lambda: log(exp(exp(1))) - exp(1),
     lambda: sp.log(sp.exp(sp.E)) - sp.E),
    ("Z17", "exp(i pi/3) - (1 + i sqrt3)/2", "ZERO",
     lambda: exp(IPI / 3) - A((1 + sp.I * sp.sqrt(3)) / 2),
     lambda: sp.exp(sp.I * sp.pi / 3) - (1 + sp.I * sp.sqrt(3)) / 2),
    ("Z18", "log(i) - i pi/2", "ZERO",
     lambda: log(I) - IPI / 2,
     lambda: sp.log(sp.I) - sp.I * sp.pi / 2),
    ("Z19", "log(e + e^2) - 1 - log(1 + e)", "ZERO",
     lambda: log(exp(1) + exp(2)) - 1 - log(1 + exp(1)),
     lambda: sp.log(sp.E + sp.E ** 2) - 1 - sp.log(1 + sp.E)),
    ("Z20", "exp(log(-3)) + 3   (cut, algebraic argument)", "ZERO",
     lambda: exp(log(-3)) + 3,
     lambda: sp.exp(sp.log(-3)) + 3),
    ("Z21", "exp(exp(exp(0))) - exp(exp(1))   (depth 3)", "ZERO",
     lambda: exp(exp(exp(Q(0)))) - exp(exp(1)),
     lambda: sp.exp(sp.exp(sp.exp(0))) - sp.exp(sp.exp(1))),
    ("Z22", "(1+i)^2 - 2i", "ZERO",
     lambda: A((1 + sp.I) ** 2) - 2 * I,
     lambda: (1 + sp.I) ** 2 - 2 * sp.I),
    ("Z23", "cbrt(2)^3 - 2   (cube root as exp(log/3))", "ZERO",
     lambda: exp(log(2) / 3) ** 3 - 2,
     lambda: sp.exp(sp.log(2) / 3) ** 3 - 2),
    ("Z24", "log(-e^2/(1+i)) - 2 + log(1+i) - i pi", "ZERO",
     lambda: log(-exp(2) / (1 + I)) - 2 + log(1 + I) - IPI,
     lambda: sp.log(-sp.E ** 2 / (1 + sp.I)) - 2 + sp.log(1 + sp.I) - sp.I * sp.pi),
    ("Z25", "exp(1) exp(-1) - 1", "ZERO",
     lambda: exp(1) * exp(-1) - 1,
     lambda: sp.exp(1) * sp.exp(-1) - 1),
    ("Z26", "exp(3 log 2) - 8", "ZERO",
     lambda: exp(3 * log(2)) - 8,
     lambda: sp.exp(3 * sp.log(2)) - 8),
    ("Z27", "log(2) log(3) - log(3) log(2) + (e^{i pi} + 1) log(5)", "ZERO",
     lambda: log(2) * log(3) - log(3) * log(2) + (exp(IPI) + 1) * log(5),
     lambda: sp.log(2) * sp.log(3) - sp.log(3) * sp.log(2) + (sp.exp(sp.I * sp.pi) + 1) * sp.log(5)),
    ("Z28", "exp(log(-sqrt2)) + sqrt2", "ZERO",
     lambda: exp(log(A(-sp.sqrt(2)))) + A(sp.sqrt(2)),
     lambda: sp.exp(sp.log(-sp.sqrt(2))) + sp.sqrt(2)),
    # ---- nonzero, close to zero -------------------------------------------
    ("N01", "e^{pi sqrt163} - 744 - 640320^3   (~ -7.5e-13)", "NONZERO",
     lambda: exp(PI * A(sp.sqrt(163))) - 744 - 640320 ** 3,
     lambda: sp.exp(sp.pi * sp.sqrt(163)) - 744 - 640320 ** 3),
    ("N02", "e^{pi sqrt58} - 24591257752   (~ -1.8e-7)", "NONZERO",
     lambda: exp(PI * A(sp.sqrt(58))) - 24591257752,
     lambda: sp.exp(sp.pi * sp.sqrt(58)) - 24591257752),
    ("N03", "e^{pi sqrt67} - 147197952744   (~ -1.3e-7)", "NONZERO",
     lambda: exp(PI * A(sp.sqrt(67))) - 147197952744,
     lambda: sp.exp(sp.pi * sp.sqrt(67)) - 147197952744),
    ("N04", "e^pi - pi - 20   (~ -9e-4)", "NONZERO",
     lambda: exp(PI) - PI - 20,
     lambda: sp.exp(sp.pi) - sp.pi - 20),
    ("N05", "3 log 2 - log(8 + 1e-30)   (~ -1.3e-31)", "NONZERO",
     lambda: 3 * log(2) - log(Q(8 * 10 ** 30 + 1, 10 ** 30)),
     lambda: 3 * sp.log(2) - sp.log(_ratio(8 * 10 ** 30 + 1, 10 ** 30))),
    ("N06", "exp(1e-20) - 1 - 1e-20   (~ 5e-41)", "NONZERO",
     lambda: exp(Q(1, 10 ** 20)) - 1 - Q(1, 10 ** 20),
     lambda: sp.exp(_ratio(1, 10 ** 20)) - 1 - _ratio(1, 10 ** 20)),
    ("N07", "Graham's 18 square roots   (~ 1e-37)", "NONZERO",
     lambda: _sqrt_sum(GRAHAM_PLUS) - _sqrt_sum(GRAHAM_MINUS),
     lambda: sum(sp.sqrt(n) for n in GRAHAM_PLUS) - sum(sp.sqrt(n) for n in GRAHAM_MINUS)),
    ("N08", "exp(log 2 + 1e-30) - 2   (~ 2e-30)", "NONZERO",
     lambda: exp(log(2) + Q(1, 10 ** 30)) - 2,
     lambda: sp.exp(sp.log(2) + _ratio(1, 10 ** 30)) - 2),
    ("N09", "sqrt2 - 62-digit rational   (~ 1e-63)", "NONZERO",
     lambda: A(sp.sqrt(2)) - Q(SQRT2_62, 10 ** 62),
     lambda: sp.sqrt(2) - _ratio(SQRT2_62, 10 ** 62)),
    ("N10", "pi - 22/7", "NONZERO",
     lambda: PI - Q(22, 7),
     lambda: sp.pi - _ratio(22, 7)),
    ("N11", "e^pi - 46-digit rational   (~ 1e-47)", "NONZERO",
     lambda: exp(PI) - Q(EPI_46, 10 ** 46),
     lambda: sp.exp(sp.pi) - _ratio(EPI_46, 10 ** 46)),
    ("N12", "1e30 log(1 + 1e-30) - 1   (~ -5e-31)", "NONZERO",
     lambda: Q(10 ** 30) * log(Q(10 ** 30 + 1, 10 ** 30)) - 1,
     lambda: 10 ** 30 * sp.log(_ratio(10 ** 30 + 1, 10 ** 30)) - 1),
    ("N13", "e^{pi sqrt22} - 2508952   (~ -1.8e-3)", "NONZERO",
     lambda: exp(PI * A(sp.sqrt(22))) - 2508952,
     lambda: sp.exp(sp.pi * sp.sqrt(22)) - 2508952),
    ("N14", "exp(e) - exp(e + 1e-40)   (~ -1.5e-39)", "NONZERO",
     lambda: exp(exp(1)) - exp(exp(1) + Q(1, 10 ** 40)),
     lambda: sp.exp(sp.E) - sp.exp(sp.E + _ratio(1, 10 ** 40))),
    ("N15", "log3/log2 - 60-digit rational   (~ 1e-60)", "NONZERO",
     lambda: log(3) / log(2) - Q(LOG3_LOG2_60, 10 ** 59),
     lambda: sp.log(3) / sp.log(2) - _ratio(LOG3_LOG2_60, 10 ** 59)),
    # ---- undefined ------------------------------------------------------------
    ("U01", "1 / (exp(1) - exp(1))", "UNDEFINED",
     lambda: 1 / (exp(1) - exp(1)),
     lambda: 1 / (sp.exp(1) - sp.exp(1))),
    ("U02", "log(e^{i pi} + 1)", "UNDEFINED",
     lambda: log(exp(IPI) + 1),
     lambda: sp.log(sp.exp(sp.I * sp.pi) + 1)),
]


# ---------------------------------------------------------------------------
# random cases
# ---------------------------------------------------------------------------

class _Pair:
    """A sub-expression kept in both representations."""
    def __init__(self, z, s, real_positive=False, real=False):
        self.z, self.s, self.real_positive, self.real = z, s, real_positive or False, real or real_positive


def _rand_leaf(rng: random.Random) -> _Pair:
    k = rng.randrange(4)
    if k == 0:
        p, q = rng.randint(1, 9), rng.randint(1, 9)
        return _Pair(Q(p, q), sp.Rational(p, q), True)
    if k == 1:
        n = rng.choice([2, 3, 5, 6, 7])
        return _Pair(A(sp.sqrt(n)), sp.sqrt(n), True)
    if k == 2:
        p, q = rng.randint(1, 3), rng.randint(1, 3)
        return _Pair(exp(Q(p, q)), sp.exp(sp.Rational(p, q)), True)
    n = rng.randint(2, 9)
    return _Pair(log(Q(n)), sp.log(n), True)


def _rand_tree(rng: random.Random, depth: int) -> _Pair:
    if depth == 0 or rng.random() < 0.3:
        return _rand_leaf(rng)
    op = rng.choice(["add", "mul", "div", "exp", "log", "add", "mul"])
    a = _rand_tree(rng, depth - 1)
    if op == "exp":
        return _Pair(exp(a.z), sp.exp(a.s), a.real_positive, a.real)
    if op == "log":
        if not a.real_positive:
            return a
        return _Pair(log(a.z), sp.log(a.s), False, True)
    b = _rand_tree(rng, depth - 1)
    if op == "add":
        return _Pair(a.z + b.z, a.s + b.s, a.real_positive and b.real_positive, a.real and b.real)
    if op == "mul":
        return _Pair(a.z * b.z, a.s * b.s, a.real_positive and b.real_positive, a.real and b.real)
    return _Pair(a.z / b.z, a.s / b.s, a.real_positive and b.real_positive, a.real and b.real)


def _random_zero(rng: random.Random, idx: int):
    a, b = _rand_tree(rng, 2), _rand_tree(rng, 2)
    kind = idx % 4
    if kind == 0:
        return ("exp(a+b) - exp(a) exp(b)", exp(a.z + b.z) - exp(a.z) * exp(b.z),
                sp.exp(a.s + b.s) - sp.exp(a.s) * sp.exp(b.s))
    if kind == 1:
        while not (a.real_positive and b.real_positive):
            a, b = _rand_tree(rng, 2), _rand_tree(rng, 2)
        return ("log(ab) - log a - log b  (a,b>0)", log(a.z * b.z) - log(a.z) - log(b.z),
                sp.log(a.s * b.s) - sp.log(a.s) - sp.log(b.s))
    if kind == 2:
        return ("exp(log a) - a", exp(log(a.z)) - a.z, sp.exp(sp.log(a.s)) - a.s)
    while not a.real:
        a = _rand_tree(rng, 2)
    return ("log(exp a) - a  (a real)", log(exp(a.z)) - a.z, sp.log(sp.exp(a.s)) - a.s)


def _random_nonzero(rng: random.Random):
    from mpmath import mp
    while True:
        a, b = _rand_tree(rng, 3), _rand_tree(rng, 3)
        z, s = a.z - b.z, a.s - b.s
        try:
            with mp.workdps(60):
                dec = zt._Decider(z, 60, 60)
                dec.reset_memo()
                ball = dec.ball(z)
        except Exception:
            continue
        if ball is not None and abs(ball.c) - ball.r > 1e-20:
            return ("random tree a - b", z, s)


def random_cases(n_zero: int = 6, n_nonzero: int = 6, seed: int = 2026):
    rng = random.Random(seed)
    out = []
    for i in range(n_zero):
        desc, z, s = _random_zero(rng, i)
        out.append((f"RZ{i+1:02d}", f"random zero: {desc}", "ZERO", (lambda z=z: z), (lambda s=s: s)))
    for i in range(n_nonzero):
        desc, z, s = _random_nonzero(rng)
        out.append((f"RN{i+1:02d}", f"random nonzero: {desc}", "NONZERO", (lambda z=z: z), (lambda s=s: s)))
    return out


def all_cases():
    return HANDCRAFTED + random_cases()


if __name__ == "__main__":
    for cid, desc, expected, zb, sb in all_cases():
        print(cid, expected, desc)
        print("    ", zt.to_str(zb()))
