"""
implicit_algebraic.py -- algebraic numbers given implicitly, as a root of an
integer polynomial inside an isolating interval (real root) or an isolating
rectangle (complex root), for the exp-log zero test of note 8.

The prototype (src/prototypes/zero_test/zero_test.py) accepts exact algebraic
numbers as sympy expressions, including sympy.CRootOf, but it has no entry
point that takes "polynomial + isolating interval", and sympy's own
Poly(..., extension=True) does not reduce every CRootOf correctly (observed:
Poly(r**2 - 2, d, extension=True).is_zero is False for r = CRootOf(x**2 - 2, 1)).
This module adds both:

  implicit_root(poly, interval)  -> Expr leaf (an exact CRootOf, certified to be
                                    the unique root of poly in the interval)
  is_zero_with_roots(e, gens, cons) -> exact zero test for rational functions
                                    in generator symbols whose coefficients may
                                    contain CRootOf atoms: every CRootOf is
                                    replaced by a symbol t_i constrained by a
                                    polynomial that vanishes at the root (its
                                    minimal polynomial over Q, refined over the
                                    field of the previous roots when sympy can
                                    factor there), and the constraint machinery
                                    of the prototype does the rest.

Soundness: a True answer of is_zero_with_roots means the value is zero, whatever
the irreducibility of the constraints (reduction only uses f_i(t_i) = 0 with a
nonzero leading coefficient). Completeness needs the constraints to be minimal
polynomials over the tower Q(t_1, ..., t_{i-1}); sympy factors over explicit
algebraic extensions, which is what refine_over_previous tries. When the
factorisation fails the Q-minimal polynomial is kept and a [gap] note is logged.

Run `python test_implicit_algebraic.py` for the tests.
"""
from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple, Union

import sympy as sp

from prototype_path import add_prototype_to_path

add_prototype_to_path()
import zero_test as zt  # noqa: E402

X = sp.Symbol("x")
Rat = Union[int, Fraction, sp.Rational]

# node id -> ImplicitRoot, so certificates can record how a leaf was defined
REGISTRY: Dict[int, "ImplicitRoot"] = {}
GAP_LOG: List[str] = []


class ImplicitRoot:
    """A root of an integer polynomial isolated by an interval or rectangle."""

    def __init__(self, poly: sp.Poly, interval: Tuple[sp.Rational, ...], rootof: sp.Basic, expr: zt.Expr):
        self.poly = poly
        self.interval = interval
        self.rootof = rootof
        self.expr = expr

    @property
    def is_real(self) -> bool:
        return len(self.interval) == 2

    def describe(self) -> dict:
        return {
            "polynomial": [int(c) for c in self.poly.all_coeffs()],
            "variable": str(self.poly.gens[0]),
            "interval": [str(v) for v in self.interval],
            "kind": "real" if self.is_real else "complex",
            "rootof": sp.srepr(self.rootof),
            "node": self.expr.id,
        }


def _to_poly(poly) -> sp.Poly:
    if isinstance(poly, sp.Poly):
        p = poly
    elif isinstance(poly, (list, tuple)):
        p = sp.Poly(list(poly), X)
    else:
        e = sp.sympify(poly)
        syms = sorted(e.free_symbols, key=str)
        if len(syms) > 1:
            raise ValueError("polynomial must be univariate")
        p = sp.Poly(e, syms[0] if syms else X)
    if not p.domain.is_ZZ and not p.domain.is_QQ:
        raise ValueError(f"polynomial must have rational coefficients, got domain {p.domain}")
    p = p.clear_denoms()[1]
    p = sp.Poly(p.as_expr(), p.gens[0], domain="ZZ")
    if p.degree() < 1:
        raise ValueError("polynomial must have positive degree")
    return p


def _rat(v: Rat) -> sp.Rational:
    if isinstance(v, Fraction):
        return sp.Rational(v.numerator, v.denominator)
    r = sp.sympify(v)
    if not r.is_Rational:
        raise ValueError(f"interval endpoints must be rational, got {v!r}")
    return r


def _mpf_to_rational(x) -> sp.Rational:
    """Exact rational value of an mpmath float (sign, mantissa, exponent)."""
    sign, man, exp, _bc = x._mpf_
    r = sp.Rational(int(man)) * sp.Integer(2) ** int(exp)
    return -r if sign else r


def _point_box(r: sp.Basic, dps: int) -> Tuple[sp.Rational, sp.Rational, sp.Rational, sp.Rational]:
    """Exact rational box containing the algebraic number r: the certified ball
    of the prototype at dps digits, with centre and radius read off exactly."""
    if r.is_Rational:
        return (r, r, sp.Integer(0), sp.Integer(0))
    from mpmath import mp
    with mp.workdps(dps):
        b = zt.sym_ball(r)
        re, im, rad = _mpf_to_rational(b.c.real), _mpf_to_rational(b.c.imag), _mpf_to_rational(b.r)
    return (re - rad, re + rad, im - rad, im + rad)


def _box_inside(box, rect) -> bool:
    a, b, c, d = rect
    return a < box[0] and box[1] < b and c < box[2] and box[3] < d


def _box_disjoint(box, rect) -> bool:
    a, b, c, d = rect
    return box[1] < a or box[0] > b or box[3] < c or box[2] > d


def implicit_root(poly, interval: Sequence[Rat], max_refine: int = 60) -> zt.Expr:
    """Return the exact algebraic leaf for the unique root of `poly` inside
    `interval`.

    interval = (a, b)        : real root with a < root < b, a and b rational, a, b not roots
    interval = (a, b, c, d)  : complex root with a < Re < b, c < Im < d

    Raises ValueError if the interval does not isolate exactly one root.
    """
    p = _to_poly(poly)
    ends = tuple(_rat(v) for v in interval)
    if len(ends) == 2:
        a, b = ends
        if not a < b:
            raise ValueError("need a < b")
        if p.eval(a) == 0 or p.eval(b) == 0:
            raise ValueError("an endpoint is a root; shrink the interval")
        n = p.count_roots(a, b)
        if n != 1:
            raise ValueError(f"interval ({a}, {b}) contains {n} real roots, need exactly 1")
        rect = (a, b, sp.Integer(-1), sp.Integer(1))
    elif len(ends) == 4:
        a, b, c, d = ends
        if not (a < b and c < d):
            raise ValueError("need a < b and c < d")
        rect = (a, b, c, d)
    else:
        raise ValueError("interval must have 2 (real) or 4 (complex) rational endpoints")

    # all roots of p, as sympy exact roots (rational roots come back as numbers)
    roots = [sp.rootof(p.as_expr(), p.gens[0], k) for k in range(p.degree())]
    dps = 20
    chosen: Optional[int] = None
    for _ in range(max_refine):
        inside, undecided = [], []
        for k, r in enumerate(roots):
            if len(ends) == 2 and not (r.is_real is True or r.is_Rational):
                continue  # complex roots are not in a real interval
            box = _point_box(r, dps)
            if _box_inside(box, rect):
                inside.append(k)
            elif not _box_disjoint(box, rect):
                undecided.append(k)
        if not undecided:
            if len(inside) != 1:
                raise ValueError(f"rectangle {rect} contains {len(inside)} roots, need exactly 1")
            chosen = inside[0]
            break
        dps *= 2
    if chosen is None:
        raise ValueError("could not separate the roots from the boundary of the rectangle (a root on the boundary?)")
    r = roots[chosen]
    # zt.A rejects CRootOf because the bound variable of its polynomial trips the
    # has(Symbol) check of the prototype; the leaf is built directly (the value
    # is an exact algebraic number by construction).
    leaf = zt.Expr("alg", (), r)
    REGISTRY[leaf.id] = ImplicitRoot(p, ends, r, leaf)
    return leaf


# ---------------------------------------------------------------------------
# exact zero test with CRootOf atoms
# ---------------------------------------------------------------------------

def _root_key(r: sp.CRootOf):
    return (sp.degree(r.expr, r.poly.gens[0]), str(r.expr), int(r.index))


def _factor_vanishing_at(f: sp.Basic, t: sp.Symbol, r: sp.CRootOf, previous: Dict[sp.CRootOf, sp.Symbol]) -> sp.Basic:
    """Factor f(t) over Q(previous roots) and keep the factor that vanishes at
    t = r, chosen with certified balls. Returns f itself if nothing can be
    decided (sound, possibly incomplete)."""
    ext = list(previous.keys())
    if not ext:
        return f
    try:
        _, factors = sp.factor_list(f, t, extension=ext)
    except Exception as exc:  # sympy cannot always factor over CRootOf extensions
        GAP_LOG.append(f"factorisation over {ext} failed ({type(exc).__name__}); Q-minimal polynomial kept for {r}")
        return f
    if len(factors) <= 1:
        return f
    from mpmath import mp
    for dps in (30, 60, 120, 240):
        with mp.workdps(dps):
            hits = []
            for fac, _mult in factors:
                try:
                    b = zt.sym_ball(fac.subs(t, r))
                except zt.BallError:
                    return f
                if b.contains_zero():
                    hits.append(fac)
            if len(hits) == 1:
                return hits[0]
    GAP_LOG.append(f"could not select the factor of {f} vanishing at {r}; Q-minimal polynomial kept")
    return f


def root_constraints(roots: List[sp.CRootOf]) -> Tuple[Dict[sp.CRootOf, sp.Symbol], List[Tuple[sp.Symbol, sp.Basic]]]:
    """Symbols t_i and constraints f_i(t_i, t_<i) = 0 for the given roots, in order."""
    subs: Dict[sp.CRootOf, sp.Symbol] = {}
    cons: List[Tuple[sp.Symbol, sp.Basic]] = []
    for i, r in enumerate(roots):
        t = sp.Symbol(f"t{i}")
        f = r.poly.as_expr().subs(r.poly.gens[0], t)
        f = _factor_vanishing_at(f, t, r, dict(subs))
        f = f.xreplace(subs)
        subs[r] = t
        cons.append((t, sp.expand(f)))
    return subs, cons


def is_zero_with_roots(e: sp.Basic, gens: List[sp.Symbol],
                       cons: Optional[List[Tuple[sp.Symbol, sp.Basic]]] = None) -> Optional[bool]:
    """Exact zero test for a rational function in `gens` with algebraic
    coefficients that may contain CRootOf atoms. Same contract as
    zero_test.is_zero_symbolic: True is sound, False means 'not syntactically
    zero', None means the test was skipped."""
    cons = list(cons or [])
    roots = set(e.atoms(sp.CRootOf))
    for _g, m in cons:
        roots |= set(m.atoms(sp.CRootOf))
    if not roots:
        return zt.is_zero_symbolic(e, gens, cons)
    ordered = sorted(roots, key=_root_key)
    subs, tcons = root_constraints(ordered)
    e2 = e.xreplace(subs)
    cons2 = tcons + [(g, m.xreplace(subs)) for g, m in cons]
    tsyms = [subs[r] for r in ordered]
    return zt.is_zero_symbolic(e2, tsyms + list(gens), cons2)


def describe_roots_in(nodes) -> List[dict]:
    """Implicit-root records for the leaves among `nodes` that were created by implicit_root."""
    out = []
    for n in nodes:
        rec = REGISTRY.get(n.id)
        if rec is not None:
            out.append(rec.describe())
    return out
