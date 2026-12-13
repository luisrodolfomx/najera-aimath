"""
zero_test.py -- prototype zero recognition for exp-log constants.

Class handled: constants built from rational numbers, algebraic numbers given
exactly as sympy expressions (radicals, I, CRootOf), the field operations
+ - * /, exp, and the principal branch of log. Powers with rational exponents
of transcendental arguments are rewritten as exp(q*log(x)) (principal branch),
following Richardson's convention; powers of algebraic leaves stay exact.

Procedure (a restricted re-implementation of the scheme described in
Richardson, "A simplified method of recognizing zero among elementary
constants", ISSAC 1995; "How to recognize zero", J. Symbolic Comput. 24 (1997);
"Zero tests for constants in simple scientific computation", Math. Comput. Sci.
1 (2007), as summarised in Karimov, Nieuwveld, Ouaknine, Vahanwala, Worrell,
"Algorithmic applications of Schanuel's conjecture", 2025, Sec. 2):

  1. Evaluate the expression with certified complex ball arithmetic at
     precision p. If the ball excludes 0, answer NONZERO (unconditional).
  2. Model the value as a rational function eta(E) in generators g_j, one per
     exp/log node (the "output" of the node), with algebraic coefficients.
     If eta(E) is identically zero (exact arithmetic over the algebraic
     numbers), answer ZERO (unconditional).
  3. Search with PSLQ for integer relations among the exp-arguments / log-values
     alpha_j (and i*pi = log(-1)). Every candidate relation is verified
     symbolically (certificate of type 1: sum c_j eta(A_j) == 0; of type 2:
     prod eta(B_j)^c_j == +-1, which fixes the relation up to a multiple of
     i*pi that the ball pins down). A verified relation eliminates one
     generator. Go to 1 with the same precision.
  4. If nothing happened, double the precision.

Steps 1 to 3 are unconditionally correct. Schanuel's conjecture (claimed as a
theorem by OpenAI's openai/math preprint of 11 Dec 2026, human review pending)
is what guarantees termination: if no integer relation exists among the alphas,
the generators are algebraically independent, so a zero value forces
eta(E) == 0, which step 2 detects; if a relation exists, its minimal instance
has a symbolic certificate, so step 3 makes progress. See the memo.

Certification caveats (documented gaps, see README/memo): the ball arithmetic
propagates input errors with rigorous Lipschitz bounds, but the error of
mpmath's own evaluation of exp/log at the ball centre is covered by a fixed
guard term 2^(8-prec)*|f| rather than by a proven bound (Arb/python-flint was
not available). Sympy's exact algebraic arithmetic is trusted.

Author: prototype written for the paper-aimath-provenance project, 2026-12-13.
"""
from __future__ import annotations

import sys
import time
from dataclasses import dataclass, field
from fractions import Fraction
from typing import Dict, List, Optional, Tuple

import mpmath
from mpmath import mp, mpf, mpc
import sympy as sp

__all__ = [
    "Expr", "Q", "A", "exp", "log", "sqrt", "root", "I", "IPI", "PI", "E",
    "decide", "Result", "parse", "Ball",
]

# ---------------------------------------------------------------------------
# 1. Certified complex ball arithmetic on top of mpmath
# ---------------------------------------------------------------------------

class BallError(Exception):
    """Raised when an operation cannot be certified at the current precision
    (ball contains 0 for a division or log, ball meets the branch cut)."""


@dataclass
class Ball:
    c: mpc          # centre
    r: mpf          # radius, r >= 0; the true value v satisfies |v - c| <= r

    def contains_zero(self) -> bool:
        return abs(self.c) <= self.r

    def excludes_zero(self) -> bool:
        return abs(self.c) > self.r

    def __repr__(self) -> str:
        return f"Ball({mpmath.nstr(self.c, 20)}, r={mpmath.nstr(self.r, 5)})"


def _u() -> mpf:
    """Bound on relative rounding error of one mpmath operation at mp.prec."""
    return mpf(2) ** (1 - mp.prec)


def _guard() -> mpf:
    """Guard factor covering mpmath's internal error for exp/log/root at the
    centre.  This is the one non-rigorous constant of the prototype."""
    return mpf(2) ** (8 - mp.prec)


def _up(x: mpf) -> mpf:
    """Inflate a radius slightly to absorb rounding in the radius arithmetic."""
    return x * (1 + mpf(2) ** (6 - mp.prec))


def b_exact(x) -> Ball:
    return Ball(mpc(x), mpf(0))


def b_rational(p: int, q: int) -> Ball:
    if q == 1 and abs(p) < 2 ** (mp.prec - 2):
        return Ball(mpc(p), mpf(0))
    c = mpf(p) / mpf(q)
    return Ball(mpc(c), _up(abs(c) * _u() * 2))


def b_add(a: Ball, b: Ball) -> Ball:
    c = a.c + b.c
    return Ball(c, _up(a.r + b.r + abs(c) * _u()))


def b_neg(a: Ball) -> Ball:
    return Ball(-a.c, a.r)


def b_sub(a: Ball, b: Ball) -> Ball:
    return b_add(a, b_neg(b))


def b_mul(a: Ball, b: Ball) -> Ball:
    c = a.c * b.c
    ma, mb = abs(a.c), abs(b.c)
    r = ma * b.r + mb * a.r + a.r * b.r + 4 * _u() * ma * mb
    return Ball(c, _up(r))


def b_inv(a: Ball) -> Ball:
    m = abs(a.c)
    if m <= a.r:
        raise BallError("division by a ball containing zero")
    c = 1 / a.c
    r = a.r / (m * (m - a.r)) + 4 * _u() * abs(c)
    return Ball(c, _up(r))


def b_div(a: Ball, b: Ball) -> Ball:
    return b_mul(a, b_inv(b))


def b_conj(a: Ball) -> Ball:
    return Ball(mpmath.conj(a.c), a.r)


def b_exp(a: Ball) -> Ball:
    c = mp.exp(a.c)
    m = abs(c)
    # |exp(c+d) - exp(c)| <= |exp(c)| (exp(|d|) - 1)
    r = m * mp.expm1(a.r) + _guard() * m
    return Ball(c, _up(r))


def _meets_cut(a: Ball) -> bool:
    """True if the closed disc meets the closed negative real axis (-inf, 0]."""
    if a.r == 0:
        return a.c == 0
    x, y = a.c.real, a.c.imag
    if x <= 0:
        return abs(y) <= a.r
    return abs(a.c) <= a.r


def b_log(a: Ball) -> Ball:
    """Principal logarithm. Requires the disc to avoid the branch cut unless
    the centre is exact (r == 0), where the principal value is well defined."""
    if a.c == 0 and a.r == 0:
        raise BallError("log of exact zero")
    if _meets_cut(a):
        raise BallError("log of a ball meeting the branch cut")
    c = mp.log(a.c)
    if a.r == 0:
        return Ball(c, _up(_guard() * (1 + abs(c))))
    t = a.r / abs(a.c)              # t < 1 is guaranteed by _meets_cut
    # |log(c+d) - log(c)| = |log(1 + d/c)| <= -log(1 - t)
    r = -mp.log(1 - t) + _guard() * (1 + abs(c))
    return Ball(c, _up(r))


def b_root(a: Ball, n: int) -> Ball:
    """Principal n-th root exp(log(a)/n); same branch conditions as b_log."""
    if n == 1:
        return a
    if a.c == 0 and a.r == 0:
        return Ball(mpc(0), mpf(0))
    if _meets_cut(a):
        raise BallError("root of a ball meeting the branch cut")
    c = mp.exp(mp.log(a.c) / n)
    m = abs(c)
    if a.r == 0:
        return Ball(c, _up(_guard() * m))
    t = a.r / abs(a.c)
    # |(c+d)^(1/n) - c^(1/n)| = |c^(1/n)| |(1+d/c)^(1/n) - 1| <= |c^(1/n)| (1 - (1-t)^(1/n))
    r = m * (1 - mp.exp(mp.log(1 - t) / n)) + _guard() * m
    return Ball(c, _up(r))


def b_ipow(a: Ball, n: int) -> Ball:
    if n == 0:
        return b_exact(1)
    if n < 0:
        return b_inv(b_ipow(a, -n))
    result = None
    base = a
    while n:
        if n & 1:
            result = base if result is None else b_mul(result, base)
        n >>= 1
        if n:
            base = b_mul(base, base)
    return result


def b_neg_one_pow(q: Fraction) -> Ball:
    """(-1)^q = exp(i*pi*q), principal value, for rational q."""
    c = mp.exp(mpc(0, mp.pi * mpf(q.numerator) / q.denominator))
    return Ball(c, _up(8 * _u() + _guard()))


# ---------------------------------------------------------------------------
# 2. Balls for exact algebraic sympy expressions (and for sympy expressions in
#    generator symbols, given balls for the symbols)
# ---------------------------------------------------------------------------

def sym_ball(e: sp.Basic, symmap: Optional[Dict[sp.Symbol, Ball]] = None) -> Ball:
    """Certified ball for a sympy expression built from Integer/Rational, I,
    Add, Mul, Pow with integer or rational exponent, conjugate, CRootOf, and
    Symbols listed in symmap."""
    if symmap is None:
        symmap = {}
    if isinstance(e, sp.Integer):
        return b_rational(int(e), 1)
    if isinstance(e, sp.Rational):
        return b_rational(int(e.p), int(e.q))
    if e is sp.I:
        return Ball(mpc(0, 1), mpf(0))
    if isinstance(e, sp.Symbol):
        if e in symmap:
            return symmap[e]
        raise BallError(f"no ball for symbol {e}")
    if isinstance(e, sp.Add):
        acc = None
        for t in e.args:
            b = sym_ball(t, symmap)
            acc = b if acc is None else b_add(acc, b)
        return acc
    if isinstance(e, sp.Mul):
        acc = None
        for t in e.args:
            b = sym_ball(t, symmap)
            acc = b if acc is None else b_mul(acc, b)
        return acc
    if isinstance(e, sp.Pow):
        base, ex = e.args
        if isinstance(ex, sp.Integer):
            return b_ipow(sym_ball(base, symmap), int(ex))
        if isinstance(ex, sp.Rational):
            q = Fraction(int(ex.p), int(ex.q))
            if base.is_negative is True and base.is_real is True:
                # exact negative real base: (-a)^q = (-1)^q * a^q, no cut issue
                pos = sym_ball(-base, symmap)
                return b_mul(b_neg_one_pow(q), b_ipow(b_root(pos, q.denominator), q.numerator))
            return b_ipow(b_root(sym_ball(base, symmap), q.denominator), q.numerator)
        raise BallError(f"unsupported exponent {ex}")
    if isinstance(e, sp.conjugate):
        return b_conj(sym_ball(e.args[0], symmap))
    if isinstance(e, sp.CRootOf):
        tol = sp.Rational(1, 2) ** (mp.prec)
        approx = e.eval_rational(tol)
        re, im = approx.as_real_imag()
        c = mpc(mpf(int(re.p)) / int(re.q), mpf(int(im.p)) / int(im.q))
        return Ball(c, _up(2 * mpf(tol) + 4 * _u() * abs(c)))
    if e is sp.S.ImaginaryUnit:
        return Ball(mpc(0, 1), mpf(0))
    raise BallError(f"unsupported sympy node {type(e).__name__}: {e}")


def algebraic_degree_estimate(e: sp.Basic) -> int:
    """Crude upper bound on the degree of the number field generated by the
    algebraic constants in e: product of root indices and CRootOf degrees."""
    d = 1
    for p in e.atoms(sp.Pow):
        ex = p.exp
        if isinstance(ex, sp.Rational) and not isinstance(ex, sp.Integer):
            d *= int(ex.q)
    for r in e.atoms(sp.CRootOf):
        d *= sp.degree(r.expr, r.poly.gens[0]) if hasattr(r, "poly") else 2
    if e.has(sp.I):
        d *= 2
    return d


# ---------------------------------------------------------------------------
# 3. Expression DAG (hash-consed)
# ---------------------------------------------------------------------------

_TABLE: Dict[tuple, "Expr"] = {}
_NODES: List["Expr"] = []


def _is_algebraic_sympy(v: sp.Basic) -> bool:
    bad = v.atoms(sp.Function) - v.atoms(sp.conjugate) - v.atoms(sp.CRootOf)
    if bad:
        return False
    for p in v.atoms(sp.Pow):
        if not isinstance(p.exp, sp.Rational):
            return False
    return not (v.has(sp.pi) or v.has(sp.E) or v.has(sp.Symbol))


class Expr:
    """Immutable node of the expression DAG. kind in
    {'alg','add','sub','mul','div','exp','log'}."""
    __slots__ = ("kind", "args", "value", "id", "__weakref__")

    def __new__(cls, kind: str, args: Tuple["Expr", ...] = (), value=None):
        key = (kind, tuple(a.id for a in args), value)
        node = _TABLE.get(key)
        if node is not None:
            return node
        node = object.__new__(cls)
        node.kind, node.args, node.value = kind, args, value
        node.id = len(_NODES)
        _NODES.append(node)
        _TABLE[key] = node
        return node

    # -- construction helpers -------------------------------------------
    @staticmethod
    def wrap(x) -> "Expr":
        if isinstance(x, Expr):
            return x
        if isinstance(x, bool):
            raise TypeError("bool is not a number")
        if isinstance(x, int):
            return Expr("alg", (), sp.Integer(x))
        if isinstance(x, Fraction):
            return Expr("alg", (), sp.Rational(x.numerator, x.denominator))
        if isinstance(x, sp.Basic):
            return A(x)
        raise TypeError(f"cannot wrap {x!r}; floats are not exact")

    def __add__(self, o): return Expr("add", (self, Expr.wrap(o)))
    def __radd__(self, o): return Expr("add", (Expr.wrap(o), self))
    def __sub__(self, o): return Expr("sub", (self, Expr.wrap(o)))
    def __rsub__(self, o): return Expr("sub", (Expr.wrap(o), self))
    def __mul__(self, o): return Expr("mul", (self, Expr.wrap(o)))
    def __rmul__(self, o): return Expr("mul", (Expr.wrap(o), self))
    def __truediv__(self, o): return Expr("div", (self, Expr.wrap(o)))
    def __rtruediv__(self, o): return Expr("div", (Expr.wrap(o), self))
    def __neg__(self): return Expr("mul", (Expr.wrap(-1), self))

    def __pow__(self, q):
        if isinstance(q, int):
            q = Fraction(q)
        if not isinstance(q, Fraction):
            raise TypeError("exponent must be int or Fraction")
        if self.kind == "alg":
            return Expr("alg", (), sp.Pow(self.value, sp.Rational(q.numerator, q.denominator)))
        if q.denominator == 1:
            n = q.numerator
            if n == 0:
                return Expr.wrap(1)
            r = self
            for _ in range(abs(n) - 1):
                r = r * self
            return r if n > 0 else Expr.wrap(1) / r
        return exp(log(self) * Expr.wrap(q))

    def __hash__(self): return self.id
    def __eq__(self, o): return self is o

    def __repr__(self) -> str:
        return to_str(self)

    @property
    def is_transcendental_node(self) -> bool:
        return self.kind in ("exp", "log")


def to_str(e: Expr) -> str:
    if e.kind == "alg":
        s = str(e.value)
        return f"({s})" if (" " in s or "/" in s) and not s.startswith("(") else s
    if e.kind in ("exp", "log"):
        return f"{e.kind}({to_str(e.args[0])})"
    op = {"add": "+", "sub": "-", "mul": "*", "div": "/"}[e.kind]
    return f"({to_str(e.args[0])} {op} {to_str(e.args[1])})"


def Q(p: int, q: int = 1) -> Expr:
    """Exact rational constant."""
    f = Fraction(p, q)
    return Expr("alg", (), sp.Rational(f.numerator, f.denominator))


def A(v) -> Expr:
    """Exact algebraic constant given as a sympy expression (radicals, I,
    CRootOf, rationals)."""
    v = sp.sympify(v)
    if not _is_algebraic_sympy(v):
        raise ValueError(f"not an exact algebraic sympy expression: {v}")
    return Expr("alg", (), v)


def exp(x) -> Expr:
    return Expr("exp", (Expr.wrap(x),))


def log(x) -> Expr:
    return Expr("log", (Expr.wrap(x),))


def root(x, n: int) -> Expr:
    return Expr.wrap(x) ** Fraction(1, n)


def sqrt(x) -> Expr:
    return root(x, 2)


I = A(sp.I)
IPI = log(Q(-1))          # i*pi, the privileged generator (node id fixed at import)
PI = IPI / I              # pi = log(-1)/i
E = exp(Q(1))


def conj(e: Expr) -> Expr:
    """Syntactic complex conjugate. Valid when every log argument inside e
    avoids the branch cut (which the decision procedure checks before use)."""
    if e.kind == "alg":
        return Expr("alg", (), sp.conjugate(e.value))
    if e.kind in ("exp", "log"):
        return Expr(e.kind, (conj(e.args[0]),))
    return Expr(e.kind, (conj(e.args[0]), conj(e.args[1])))


def reachable(e: Expr) -> List[Expr]:
    """All nodes reachable from e, in increasing id (topological) order."""
    seen = {}
    stack = [e]
    while stack:
        n = stack.pop()
        if n.id in seen:
            continue
        seen[n.id] = n
        stack.extend(n.args)
    return [seen[k] for k in sorted(seen)]


# ---------------------------------------------------------------------------
# 4. Exact symbolic zero test over the algebraic numbers
# ---------------------------------------------------------------------------

_DUMMY = sp.Symbol("_zt_dummy")
SYMBOLIC_DEGREE_CAP = 4096


def is_zero_symbolic(expr: sp.Basic, gens: List[sp.Symbol],
                     constraints: Optional[List[Tuple[sp.Symbol, sp.Basic]]] = None) -> Optional[bool]:
    """Exact test whether a rational function in gens with algebraic
    coefficients is identically zero, optionally modulo polynomial constraints
    (g, m(g, earlier gens)) applied by pseudo-remainder from the last
    generator backwards. Returns True (identically zero), False (not identically
    zero as a rational function), or None (test skipped: too expensive or
    unsupported). True is sound. False is only "not syntactically zero"; the
    caller never concludes NONZERO from it."""
    try:
        if algebraic_degree_estimate(expr) > SYMBOLIC_DEGREE_CAP:
            return None
        num, _den = sp.fraction(sp.together(expr))
        num = sp.expand(num)
        if constraints:
            for g, m in reversed(constraints):
                if num.has(g):
                    mnum, _ = sp.fraction(sp.together(m))
                    num = sp.expand(sp.prem(num, sp.expand(mnum), g))
        if num == 0:
            return True
        poly_gens = [g for g in gens if num.has(g)] or [_DUMMY]
        return bool(sp.Poly(num, *poly_gens, extension=True).is_zero)
    except (sp.polys.polyerrors.PolynomialError, sp.polys.polyerrors.CoercionFailed,
            sp.polys.polyerrors.NotAlgebraic, NotImplementedError, ValueError, TypeError) as exc:  # pragma: no cover
        _log_debug(f"symbolic test skipped: {type(exc).__name__}: {exc}")
        return None


_DEBUG = False


def _log_debug(msg: str) -> None:
    if _DEBUG:
        print("  [zero_test]", msg, file=sys.stderr)


# ---------------------------------------------------------------------------
# 5. The decision procedure
# ---------------------------------------------------------------------------

@dataclass
class Result:
    status: str                      # 'ZERO' | 'NONZERO' | 'UNDEFINED' | 'UNDECIDED'
    expr: str
    dps: int = 0
    center: str = ""
    radius: str = ""
    relations: List[str] = field(default_factory=list)
    certificate: str = ""
    seconds: float = 0.0
    note: str = ""

    def __str__(self) -> str:
        s = f"{self.status}  {self.expr}  [dps={self.dps}, {self.seconds:.3f}s]"
        if self.certificate:
            s += f"\n  certificate: {self.certificate}"
        for r in self.relations:
            s += f"\n  relation: {r}"
        if self.note:
            s += f"\n  note: {self.note}"
        return s


_CACHE: Dict[int, Result] = {}


def gsym(node: Expr) -> sp.Symbol:
    return sp.Symbol(f"g{node.id}")


def _alpha_str(node: Expr) -> str:
    if node is IPI:
        return "i*pi"
    return to_str(node.args[0]) if node.kind == "exp" else to_str(node)


class _Decider:
    def __init__(self, expr: Expr, max_dps: int, start_dps: int):
        self.expr = expr
        self.max_dps = max_dps
        self.start_dps = start_dps
        self.nodes = reachable(expr)
        self.extra_nodes: List[Expr] = []
        self.subst: Dict[int, sp.Basic] = {}
        self.cons: List[Tuple[sp.Symbol, sp.Basic]] = []
        self.eliminated: set = set()
        self.relations: List[str] = []
        self.sym_to_node: Dict[sp.Symbol, Expr] = {}
        self.eta_memo: Dict[int, sp.Basic] = {}
        self.ball_memo: Dict[int, Optional[Ball]] = {}
        self.cut_failures: List[Expr] = []
        self.note = ""

    # -- bookkeeping ------------------------------------------------------
    def reset_memo(self) -> None:
        self.eta_memo.clear()
        self.ball_memo.clear()
        self.cut_failures = []

    def all_nodes(self) -> List[Expr]:
        return self.nodes + self.extra_nodes

    def active(self) -> List[Expr]:
        """Live generators: i*pi first, then the transcendental nodes that have
        not been eliminated, ordered so that a node comes after every live
        node whose symbol occurs in its (resolved) argument. The last node of
        any prefix can therefore be eliminated without creating a cycle."""
        rest = [n for n in self.all_nodes()
                if n.is_transcendental_node and n is not IPI and n.id not in self.eliminated]
        depth: Dict[int, int] = {}

        def d(n: Expr) -> int:
            if n.id in depth:
                return depth[n.id]
            depth[n.id] = 0
            md = 0
            for s in self.resolve(self.eta(n.args[0])).free_symbols:
                m = self.sym_to_node.get(s)
                if m is not None and m is not n and m is not IPI and m.id not in self.eliminated:
                    md = max(md, d(m) + 1)
            depth[n.id] = md
            return md

        rest.sort(key=lambda n: (d(n), n.id))
        return [IPI] + rest

    def gens(self) -> List[sp.Symbol]:
        out = [gsym(n) for n in self.all_nodes() if n.is_transcendental_node]
        if gsym(IPI) not in out:
            out.append(gsym(IPI))
        return out

    def _sym(self, node: Expr) -> sp.Symbol:
        s = gsym(node)
        self.sym_to_node[s] = node
        return s

    # -- symbolic model ---------------------------------------------------
    def resolve(self, e: sp.Basic) -> sp.Basic:
        for _ in range(64):
            reps = {}
            for s in e.free_symbols:
                n = self.sym_to_node.get(s)
                if n is not None and n.id in self.subst:
                    reps[s] = self.subst[n.id]
            if not reps:
                return e
            e = e.xreplace(reps)
        raise RuntimeError("substitution cycle")

    def eta(self, node: Expr) -> sp.Basic:
        m = self.eta_memo.get(node.id)
        if m is not None:
            return m
        if node.kind == "alg":
            v = node.value
        elif node.kind in ("exp", "log"):
            v = self.resolve(self.subst[node.id]) if node.id in self.subst else self._sym(node)
        else:
            a, b = self.eta(node.args[0]), self.eta(node.args[1])
            v = {"add": a + b, "sub": a - b, "mul": a * b, "div": a / b}[node.kind]
        self.eta_memo[node.id] = v
        return v

    def eta_A(self, node: Expr) -> sp.Basic:
        """Symbolic model of alpha(node): the exp argument or the log value."""
        if node is IPI:
            return self._sym(IPI)
        return self.eta(node.args[0]) if node.kind == "exp" else self.eta(node)

    def eta_B(self, node: Expr) -> sp.Basic:
        """Symbolic model of beta(node) = exp(alpha(node))."""
        if node is IPI:
            return sp.Integer(-1)
        return self.eta(node) if node.kind == "exp" else self.eta(node.args[0])

    def gen_free(self, e: sp.Basic) -> bool:
        return not any(s in self.sym_to_node or s.name.startswith("g") for s in e.free_symbols)

    def cons_resolved(self) -> List[Tuple[sp.Symbol, sp.Basic]]:
        return [(g, self.resolve(m)) for g, m in self.cons]

    def zero_sym(self, e: sp.Basic) -> Optional[bool]:
        return is_zero_symbolic(self.resolve(e), self.gens(), self.cons_resolved())

    # -- certified evaluation --------------------------------------------
    def ball(self, node: Expr) -> Optional[Ball]:
        if node.id in self.ball_memo:
            return self.ball_memo[node.id]
        b: Optional[Ball]
        try:
            b = self._ball(node)
        except BallError as exc:
            if node.kind == "log" and "branch cut" in str(exc):
                self.cut_failures.append(node)
            b = None
        self.ball_memo[node.id] = b
        return b

    def _ball_of_sympy(self, e: sp.Basic) -> Optional[Ball]:
        symmap = {}
        for s in e.free_symbols:
            n = self.sym_to_node.get(s)
            if n is None:
                raise BallError(f"unknown symbol {s}")
            nb = self.ball(n)
            if nb is None:
                return None
            symmap[s] = nb
        return sym_ball(e, symmap)

    def _ball(self, node: Expr) -> Optional[Ball]:
        if node.kind == "alg":
            return sym_ball(node.value)
        if node.is_transcendental_node:
            if node.id in self.subst:
                return self._ball_of_sympy(self.eta(node))
            arg = node.args[0]
            arg_eta = self.eta(arg)
            if self.gen_free(arg_eta):
                ab = sym_ball(arg_eta)         # exact argument: radius 0 or tiny
            else:
                ab = self.ball(arg)
            if ab is None:
                return None
            return b_exp(ab) if node.kind == "exp" else b_log(ab)
        a, b = self.ball(node.args[0]), self.ball(node.args[1])
        if a is None or b is None:
            return None
        return {"add": b_add, "sub": b_sub, "mul": b_mul, "div": b_div}[node.kind](a, b)

    # -- exactification: nodes whose argument became an exact algebraic ---
    def exactify(self) -> bool:
        changed_any = False
        for _ in range(16):
            changed = False
            for n in self.active():
                if n is IPI:
                    continue
                arg_eta = self.resolve(self.eta(n.args[0]))
                if not self.gen_free(arg_eta):
                    continue
                if n.kind == "exp":
                    if is_zero_symbolic(arg_eta, []) is True:
                        self._eliminate(n, sp.Integer(1), f"exp(0) = 1 at {to_str(n)}")
                        changed = True
                else:
                    if is_zero_symbolic(arg_eta - 1, []) is True:
                        self._eliminate(n, sp.Integer(0), f"log(1) = 0 at {to_str(n)}")
                        changed = True
                    elif is_zero_symbolic(arg_eta + 1, []) is True:
                        self._eliminate(n, self._sym(IPI), f"log(-1) = i*pi at {to_str(n)}")
                        changed = True
                    elif arg_eta.is_real is True and arg_eta.is_negative is True:
                        new = log(Expr("alg", (), sp.simplify(-arg_eta)))
                        if new not in self.all_nodes():
                            self.extra_nodes.append(new)
                        self._eliminate(n, self._sym(new) + self._sym(IPI),
                                        f"log(-a) = log(a) + i*pi at {to_str(n)}, a = {-arg_eta}")
                        changed = True
            if not changed:
                break
            changed_any = True
        return changed_any

    def _eliminate(self, node: Expr, value: sp.Basic, why: str) -> None:
        self.subst[node.id] = value
        self.eliminated.add(node.id)
        self.relations.append(why)
        self.eta_memo.clear()
        self.ball_memo.clear()

    # -- relation search ----------------------------------------------------
    def alpha_ball(self, node: Expr) -> Optional[Ball]:
        if node is IPI:
            return Ball(mpc(0, mp.pi), _up(4 * _u() * mp.pi))
        return self.ball(node.args[0]) if node.kind == "exp" else self.ball(node)

    def pslq_candidates(self, vec: List[Ball], dps: int) -> List[List[int]]:
        k = len(vec)
        digits = dps * 3 // 4
        maxcoeff = 10 ** max(2, min(12, digits // (2 * k)))
        maxr = max(b.r for b in vec)
        tol = max(mpf(10) ** (-digits), maxr * k * maxcoeff * 4)
        if tol > mpf(10) ** (-(dps // 4)):
            return []
        all_real = all(abs(b.c.imag) <= b.r for b in vec)
        vectors = []
        if all_real:
            vectors.append([b.c.real for b in vec])
        else:
            for lam in (1 / mp.sqrt(3), mp.pi / 7, mp.sqrt(2) / 5):
                vectors.append([b.c.real + lam * b.c.imag for b in vec])
        out = []
        for v in vectors:
            if any(x == 0 for x in v):
                continue
            try:
                rel = mpmath.pslq(v, tol=tol, maxcoeff=maxcoeff, maxsteps=4000)
            except (ValueError, ZeroDivisionError):
                rel = None
            if rel and any(rel) and rel not in out:
                out.append([int(c) for c in rel])
        return out

    def certify(self, nodes: List[Expr], alphas: List[Ball], c: List[int]) -> Optional[List[int]]:
        # type 1: linear certificate on the argument side
        S1 = sum((ci * self.eta_A(n) for n, ci in zip(nodes, c) if ci), sp.Integer(0))
        if self.zero_sym(S1) is True:
            return list(c)
        # type 2: multiplicative certificate on the value side, modulo i*pi
        P = sp.Integer(1)
        for n, ci in zip(nodes, c):
            if ci:
                P = P * self.eta_B(n) ** ci
        z_plus = self.zero_sym(P - 1) is True
        z_minus = (not z_plus) and (self.zero_sym(P + 1) is True)
        if not (z_plus or z_minus):
            return None
        S = None
        for b, ci in zip(alphas, c):
            if ci:
                t = b_mul(b_exact(ci), b)
                S = t if S is None else b_add(S, t)
        if S is None or S.r >= mp.pi / 2:
            return None
        m = int(mp.nint(S.c.imag / mp.pi))
        if (m % 2 == 0) != z_plus:
            return None
        if abs(S.c - mpc(0, m * mp.pi)) > S.r:
            return None
        c2 = list(c)
        c2[0] -= m                     # index 0 is always i*pi
        return c2 if any(c2) else None

    def apply(self, nodes: List[Expr], c: List[int]) -> bool:
        j = max(i for i, ci in enumerate(c) if ci)
        if j == 0:
            return False
        node, cj = nodes[j], c[j]
        others = [(nodes[i], c[i]) for i in range(len(c)) if i != j and c[i]]
        desc = " + ".join(f"({ci})*[{_alpha_str(n)}]" for n, ci in zip(nodes, c) if ci) + " = 0"
        if node.kind == "log":
            value = -sum((ci * self.eta_A(n) for n, ci in others), sp.Integer(0)) / cj
            self._eliminate(node, self.resolve(value), desc + f"  => eliminate log node {to_str(node)}")
            return True
        R = sp.Integer(1)
        for n, ci in others:
            R = R * self.eta_B(n) ** (-ci)
        if cj == 1:
            self._eliminate(node, self.resolve(R), desc + f"  => {to_str(node)} = product of the others")
            return True
        if cj == -1:
            self._eliminate(node, self.resolve(1 / R), desc + f"  => {to_str(node)} = 1/product of the others")
            return True
        n_root = abs(cj)
        Rp = self.resolve(R if cj > 0 else 1 / R)
        target = self.ball(node)
        if target is None:
            return False
        if self.gen_free(Rp):
            cands = [(-1) ** sp.Rational(2 * k, n_root) * Rp ** sp.Rational(1, n_root) for k in range(n_root)]
            hits = []
            for cand in cands:
                try:
                    cb = sym_ball(cand)
                except BallError:
                    return False
                if abs(cb.c - target.c) <= cb.r + target.r:
                    hits.append(cand)
            if len(hits) != 1:
                return False                      # 0: inconsistent, >1: need precision
            self._eliminate(node, hits[0], desc + f"  => {to_str(node)} = {hits[0]} (algebraic, {n_root}-th root)")
            return True
        g = self._sym(node)
        m = g ** n_root - Rp
        mnum, _ = sp.fraction(sp.together(m))
        mnum = sp.expand(mnum)
        chosen = mnum
        try:
            _, factors = sp.factor_list(mnum)
            if len(factors) > 1:
                hits = []
                for f, _mult in factors:
                    fb = self._ball_of_sympy(f)
                    if fb is None or fb.contains_zero():
                        hits.append(f)
                if len(hits) == 1:
                    chosen = hits[0]
        except (sp.polys.polyerrors.PolynomialError, NotImplementedError):
            pass
        self.cons.append((g, chosen))
        self.eliminated.add(node.id)
        self.relations.append(desc + f"  => {to_str(node)} algebraic over the others: {chosen} = 0")
        self.eta_memo.clear()
        self.ball_memo.clear()
        return True

    def search_relations(self, dps: int) -> bool:
        act = self.active()
        alphas: List[Ball] = []
        for n in act:
            b = self.alpha_ball(n)
            if b is None:
                break
            alphas.append(b)
        for k in range(2, len(alphas) + 1):
            for c in self.pslq_candidates(alphas[:k], dps):
                c2 = self.certify(act[:k], alphas[:k], c)
                if c2 is not None and self.apply(act[:k], c2):
                    return True
        return False

    # -- branch cuts -----------------------------------------------------------
    def handle_cuts(self) -> Optional[str]:
        """For a log whose argument ball meets the cut, decide whether the
        argument is exactly real; if so rewrite log(a) = log(-a) + i*pi."""
        for n in sorted(self.cut_failures, key=lambda x: x.id):
            a = n.args[0]
            ab = self.ball(a)
            if ab is None or ab.c.real + ab.r >= 0:
                continue
            im = (a - conj(a)) / (2 * I)
            sub = decide(im, max_dps=self.max_dps, start_dps=self.start_dps)
            if sub.status == "ZERO":
                new = log(-a)
                if new not in self.all_nodes():
                    self.extra_nodes.append(new)
                self._eliminate(n, self._sym(new) + self._sym(IPI),
                                f"argument of {to_str(n)} proven real and negative: log(a) = log(-a) + i*pi")
                return "progress"
            if sub.status == "UNDECIDED":
                return "undecided"
        return None

    # -- main loop -----------------------------------------------------------
    def run(self) -> Result:
        t0 = time.time()
        name = to_str(self.expr)
        for n in self.nodes:
            child = n.args[1] if n.kind == "div" else (n.args[0] if n.kind == "log" else None)
            if child is None:
                continue
            sub = decide(child, max_dps=self.max_dps, start_dps=self.start_dps)
            if sub.status == "ZERO":
                return Result("UNDEFINED", name, seconds=time.time() - t0,
                              note=f"{'division by' if n.kind == 'div' else 'log of'} zero: {to_str(child)}")
            if sub.status in ("UNDECIDED", "UNDEFINED"):
                return Result("UNDECIDED", name, seconds=time.time() - t0,
                              note=f"well-definedness of {to_str(child)} undecided: {sub.status}")
        dps = self.start_dps
        while dps <= self.max_dps:
            with mp.workdps(dps):
                self.reset_memo()
                self.exactify()
                b = self.ball(self.expr)
                if b is not None and b.excludes_zero():
                    return Result("NONZERO", name, dps, mpmath.nstr(b.c, 25), mpmath.nstr(b.r, 5),
                                  list(self.relations), f"ball excludes 0 at {dps} digits",
                                  time.time() - t0, self.note)
                z = self.zero_sym(self.eta(self.expr))
                if z is True:
                    return Result("ZERO", name, dps, mpmath.nstr(b.c, 25) if b else "", mpmath.nstr(b.r, 5) if b else "",
                                  list(self.relations), "symbolic model identically zero over the algebraic numbers",
                                  time.time() - t0, self.note)
                if self.search_relations(dps):
                    continue
                if self.cut_failures:
                    h = self.handle_cuts()
                    if h == "progress":
                        continue
                    if h == "undecided":
                        return Result("UNDECIDED", name, dps, relations=list(self.relations),
                                      seconds=time.time() - t0, note="branch cut: imaginary part undecided")
            dps *= 2
        return Result("UNDECIDED", name, dps // 2, relations=list(self.relations),
                      seconds=time.time() - t0, note=f"precision budget {self.max_dps} digits exhausted")


def decide(e: Expr, max_dps: int = 800, start_dps: int = 30, verbose: bool = False) -> Result:
    """Decide whether the exp-log constant e is zero.

    Returns a Result with status ZERO, NONZERO (both certified), UNDEFINED
    (division by zero or log of zero inside e) or UNDECIDED (budget exhausted;
    under Schanuel this happens only for lack of budget)."""
    global _DEBUG
    _DEBUG = verbose
    if e.id in _CACHE:
        r = _CACHE[e.id]
        if r.status != "UNDECIDED" or r.dps >= max_dps:
            return r
    r = _Decider(e, max_dps, start_dps).run()
    _CACHE[e.id] = r
    return r


# ---------------------------------------------------------------------------
# 6. Tiny front end
# ---------------------------------------------------------------------------

def parse(s: str) -> Expr:
    """Build an Expr from a Python-syntax string. Rationals must be written
    Q(p, q); algebraic numbers A(sympy_expression); floats are rejected."""
    ns = {"exp": exp, "log": log, "sqrt": sqrt, "root": root, "Q": Q, "A": A,
          "I": I, "PI": PI, "E": E, "IPI": IPI, "Fraction": Fraction, "sp": sp,
          "__builtins__": {}}
    v = eval(s, ns)       # noqa: S307  (inputs come from the local user)
    return Expr.wrap(v)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        print('usage: python zero_test.py "<expression>" [max_dps]')
        sys.exit(0)
    budget = int(sys.argv[2]) if len(sys.argv) > 2 else 800
    print(decide(parse(sys.argv[1]), max_dps=budget))
