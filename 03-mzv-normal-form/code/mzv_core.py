"""
mzv_core.py -- words, indices, products and a numerical evaluator for
multiple zeta values (MZVs).

Conventions (Hirose, arXiv:2610.23719, Section 1.1):
  * An index k = (k_1, ..., k_d) is admissible if d = 0 or k_d >= 2.
  * zeta(k) = sum_{0 < n_1 < ... < n_d} n_1^{-k_1} ... n_d^{-k_d}.
  * Words live in Z<e_0, e_1>; letters are the integers 0 and 1.
    w(k) = e_1 e_0^{k_1 - 1} ... e_1 e_0^{k_d - 1}, w(()) = empty word ().
  * Weight = sum of entries = length of the word; depth = number of e_1.
  * Iterated-integral reading: zeta(k) = I(0; w(k); 1) with
    omega_0 = dt/t, omega_1 = dt/(1 - t), first letter = innermost
    (smallest) integration variable.  With this sign convention the
    word carries +zeta(k); Hirose's zeta^cf(k) = (-1)^d [w(k)] uses
    omega_1 = dt/(t - 1) instead.  Both are handled in reduce_*.py.

Polynomials in words are dicts {word_tuple: coefficient}; coefficients are
Python ints or fractions.Fraction.  Only the standard library and mpmath
are used.
"""
from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
from itertools import product as iproduct
from typing import Dict, Iterable, List, Tuple

import mpmath

Word = Tuple[int, ...]
Index = Tuple[int, ...]
Poly = Dict[Word, object]

# ---------------------------------------------------------------------------
# Indices and words
# ---------------------------------------------------------------------------


def word_of_index(k: Index) -> Word:
    """w(k) = e_1 e_0^{k_1-1} ... e_1 e_0^{k_d-1}."""
    out: List[int] = []
    for ki in k:
        if ki < 1:
            raise ValueError("index entries must be positive")
        out.append(1)
        out.extend([0] * (ki - 1))
    return tuple(out)


def index_of_word(w: Word) -> Index:
    """Inverse of word_of_index.  Requires w to start with e_1 (or be empty)."""
    if not w:
        return ()
    if w[0] != 1:
        raise ValueError("word must begin with e_1 to encode an index: %r" % (w,))
    k: List[int] = []
    for a in w:
        if a == 1:
            k.append(1)
        elif a == 0:
            k[-1] += 1
        else:
            raise ValueError("letter %r is not 0/1" % (a,))
    return tuple(k)


def is_admissible_index(k: Index) -> bool:
    return len(k) == 0 or (all(x >= 1 for x in k) and k[-1] >= 2)


def is_admissible_word(w: Word) -> bool:
    return len(w) == 0 or (w[0] == 1 and w[-1] == 0)


def weight(k: Index) -> int:
    return sum(k)


def depth(k: Index) -> int:
    return len(k)


def compositions(n: int) -> Iterable[Index]:
    """All compositions of n (ordered tuples of positive integers)."""
    if n == 0:
        yield ()
        return
    for first in range(1, n + 1):
        for rest in compositions(n - first):
            yield (first,) + rest


def admissible_indices(w: int) -> List[Index]:
    """All admissible indices of weight w (2^{w-2} of them for w >= 2)."""
    if w == 0:
        return [()]
    if w == 1:
        return []
    # compositions of w-1, then add 1 to the last part
    out = []
    for c in compositions(w - 1):
        out.append(c[:-1] + (c[-1] + 1,))
    return out


def hoffman_indices(w: int) -> List[Index]:
    """All indices of weight w with entries in {2, 3}, in the order used
    throughout (lexicographic in the generating recursion)."""
    if w == 0:
        return [()]
    if w < 2:
        return []
    out = []
    for first in (2, 3):
        if first <= w:
            for rest in hoffman_indices(w - first):
                out.append((first,) + rest)
    return out


def hoffman_dimension(w: int) -> int:
    """d_w: coefficient of X^w in 1/(1 - X^2 - X^3)."""
    d = [1, 0, 1]
    while len(d) <= w:
        d.append(d[-2] + d[-3])
    return d[w]


def is_hoffman(k: Index) -> bool:
    return all(x in (2, 3) for x in k)


def odd_count(k: Index) -> int:
    return sum(1 for x in k if x % 2 == 1)


# ---------------------------------------------------------------------------
# Polynomial helpers
# ---------------------------------------------------------------------------


def poly_add(acc: Poly, p: Poly, scale=1) -> Poly:
    """acc += scale * p (in place), dropping zeros."""
    for w, c in p.items():
        v = acc.get(w, 0) + scale * c
        if v == 0:
            acc.pop(w, None)
        else:
            acc[w] = v
    return acc


def poly_scale(p: Poly, s) -> Poly:
    return {w: s * c for w, c in p.items() if s * c != 0}


def poly_concat(p: Poly, q: Poly) -> Poly:
    out: Poly = {}
    for u, a in p.items():
        for v, b in q.items():
            w = u + v
            out[w] = out.get(w, 0) + a * b
    return {w: c for w, c in out.items() if c != 0}


# ---------------------------------------------------------------------------
# Shuffle product of words (any alphabet)
# ---------------------------------------------------------------------------


@lru_cache(maxsize=None)
def _shuffle_words(u: Word, v: Word) -> Tuple[Tuple[Word, int], ...]:
    if not u:
        return ((v, 1),)
    if not v:
        return ((u, 1),)
    out: Dict[Word, int] = {}
    for w, c in _shuffle_words(u[1:], v):
        key = (u[0],) + w
        out[key] = out.get(key, 0) + c
    for w, c in _shuffle_words(u, v[1:]):
        key = (v[0],) + w
        out[key] = out.get(key, 0) + c
    return tuple(out.items())


def shuffle_words(u: Word, v: Word) -> Poly:
    """u sh v as a dict word -> multiplicity."""
    return dict(_shuffle_words(tuple(u), tuple(v)))


def shuffle_poly(p: Poly, q: Poly) -> Poly:
    out: Poly = {}
    for u, a in p.items():
        for v, b in q.items():
            for w, c in _shuffle_words(u, v):
                val = out.get(w, 0) + a * b * c
                if val == 0:
                    out.pop(w, None)
                else:
                    out[w] = val
    return out


# ---------------------------------------------------------------------------
# Stuffle (quasi-shuffle, harmonic) product of indices
# ---------------------------------------------------------------------------


@lru_cache(maxsize=None)
def _stuffle(k: Index, l: Index) -> Tuple[Tuple[Index, int], ...]:
    if not k:
        return ((l, 1),)
    if not l:
        return ((k, 1),)
    out: Dict[Index, int] = {}
    # zeta(k) zeta(l) as sums over 0<n_1<...: the quasi-shuffle is symmetric
    # under reversal, so we recurse on the first entries.
    for m, c in _stuffle(k[1:], l):
        key = (k[0],) + m
        out[key] = out.get(key, 0) + c
    for m, c in _stuffle(k, l[1:]):
        key = (l[0],) + m
        out[key] = out.get(key, 0) + c
    for m, c in _stuffle(k[1:], l[1:]):
        key = (k[0] + l[0],) + m
        out[key] = out.get(key, 0) + c
    return tuple(out.items())


def stuffle(k: Index, l: Index) -> Dict[Index, int]:
    """zeta(k) zeta(l) = sum_m c_m zeta(m)  (Hoffman's quasi-shuffle)."""
    return dict(_stuffle(tuple(k), tuple(l)))


def stuffle_words(u: Word, v: Word) -> Poly:
    """Stuffle expressed on words (both must encode indices)."""
    out: Poly = {}
    for m, c in _stuffle(index_of_word(u), index_of_word(v)):
        out[word_of_index(m)] = c
    return out


# ---------------------------------------------------------------------------
# Duality
# ---------------------------------------------------------------------------


def dual_word(w: Word) -> Word:
    """tau(w): reverse the word and swap e_0 <-> e_1.  zeta(w) = zeta(tau w)."""
    return tuple(1 - a for a in reversed(w))


def dual_index(k: Index) -> Index:
    return index_of_word(dual_word(word_of_index(k)))


def tau_infty(p: Poly) -> Poly:
    """Hirose's anti-automorphism tau_infty: e_0 -> -e_1, e_1 -> -e_0."""
    out: Poly = {}
    for w, c in p.items():
        s = -1 if len(w) % 2 else 1
        key = dual_word(w)
        out[key] = out.get(key, 0) + s * c
    return {w: c for w, c in out.items() if c != 0}


# ---------------------------------------------------------------------------
# Numerical evaluation (Hoelder convolution at 1/2)
# ---------------------------------------------------------------------------
#
#  I(0; w; 1) = sum_{w = uv} I(0; u; 1/2) I(1/2; v; 1)
#  I(1/2; v; 1) = I(0; tau(v); 1/2)      (t -> 1 - t)
#  I(0; e_1 e_0^{a_1-1} ... e_1 e_0^{a_m-1}; 1/2) = Li_{a_1,...,a_m}(1/2)
#  with Li_{a}(z) = sum_{0<n_1<...<n_m} z^{n_m} / (n_1^{a_1} ... n_m^{a_m}).
#  All series converge like 2^{-n}; a_m = 1 is allowed.
# ---------------------------------------------------------------------------

_LI_CACHE: Dict[Tuple[Index, int], object] = {}


def _nterms(dps: int, depth_: int) -> int:
    # 2^{-N} N^{depth} < 10^{-(dps+8)}
    import math

    N = int(math.ceil((dps + 8) * math.log2(10))) + 10
    while N * math.log(2) - depth_ * math.log(N) < (dps + 8) * math.log(10):
        N += 10
    return N


def li_half(a: Index, dps: int):
    """Li_{a_1,...,a_m}(1/2) to `dps` digits (mpmath, working precision dps+10)."""
    key = (tuple(a), dps)
    if key in _LI_CACHE:
        return _LI_CACHE[key]
    if not a:
        val = mpmath.mpf(1)
        _LI_CACHE[key] = val
        return val
    with mpmath.workdps(dps + 10):
        N = _nterms(dps, len(a))
        # S[n] = sum over 0<n_1<...<n_j = n of prod n_i^{-a_i} (j-th layer)
        # built layer by layer with partial sums.
        inv = [None] + [mpmath.mpf(1) / n for n in range(1, N + 1)]
        layer = [mpmath.mpf(0)] * (N + 1)  # layer[n] for current depth
        # depth 1: sum_{n_1 = n} n^{-a_1}
        for n in range(1, N + 1):
            layer[n] = inv[n] ** a[0]
        for j in range(1, len(a)):
            # new[n] = (sum_{m<n} layer[m]) * n^{-a_j}
            new = [mpmath.mpf(0)] * (N + 1)
            acc = mpmath.mpf(0)
            for n in range(1, N + 1):
                new[n] = acc * inv[n] ** a[j]
                acc += layer[n]
            layer = new
        half = mpmath.mpf(1) / 2
        p = mpmath.mpf(1)
        total = mpmath.mpf(0)
        for n in range(1, N + 1):
            p *= half
            total += layer[n] * p
        val = +total
    _LI_CACHE[key] = val
    return val


def iterated_integral_numeric(w: Word, dps: int = 60):
    """I(0; w; 1) for an admissible word w (starts with e_1, ends with e_0)."""
    w = tuple(w)
    if not w:
        return mpmath.mpf(1)
    if not is_admissible_word(w):
        raise ValueError("word must be admissible: %r" % (w,))
    with mpmath.workdps(dps + 10):
        total = mpmath.mpf(0)
        n = len(w)
        for j in range(0, n + 1):
            u, v = w[:j], w[j:]
            left = li_half(index_of_word(u), dps) if u else mpmath.mpf(1)
            right = li_half(index_of_word(dual_word(v)), dps) if v else mpmath.mpf(1)
            total += left * right
        return +total


def mzv_numeric(k: Index, dps: int = 60):
    """zeta(k_1, ..., k_d) = sum_{0<n_1<...<n_d} prod n_i^{-k_i}, to `dps` digits."""
    k = tuple(k)
    if not is_admissible_index(k):
        raise ValueError("index must be admissible (last entry >= 2): %r" % (k,))
    return iterated_integral_numeric(word_of_index(k), dps)


def poly_numeric(p: Poly, dps: int = 60):
    """Evaluate sum c_w zeta(w) for a polynomial in admissible words."""
    with mpmath.workdps(dps + 10):
        total = mpmath.mpf(0)
        for w, c in p.items():
            c = Fraction(c)
            total += mpmath.mpf(c.numerator) / c.denominator * iterated_integral_numeric(w, dps)
        return +total


# ---------------------------------------------------------------------------
# Self-test
# ---------------------------------------------------------------------------


def _selftest(dps: int = 60) -> None:
    import time

    t0 = time.time()
    # counting
    for w in range(2, 13):
        assert len(admissible_indices(w)) == 2 ** (w - 2), w
        assert len(hoffman_indices(w)) == hoffman_dimension(w), w
    assert [hoffman_dimension(w) for w in range(2, 13)] == [1, 1, 1, 2, 2, 3, 4, 5, 7, 9, 12]
    # word <-> index
    for w in range(2, 9):
        for k in admissible_indices(w):
            assert index_of_word(word_of_index(k)) == k
            assert is_admissible_word(word_of_index(k))
    # shuffle/stuffle sanity: zeta(2)^2 = 2 zeta(2,2) + zeta(4) (stuffle)
    assert stuffle((2,), (2,)) == {(2, 2): 2, (4,): 1}
    # shuffle: e_1e_0 sh e_1e_0 = 2 e_1e_0e_1e_0 + 4 e_1e_1e_0e_0
    assert shuffle_words((1, 0), (1, 0)) == {(1, 0, 1, 0): 2, (1, 1, 0, 0): 4}
    # duality: (2,1) <-> (3)
    assert dual_index((1, 2)) == (3,) and dual_index((3,)) == (1, 2)
    with mpmath.workdps(dps + 10):
        pi = mpmath.pi
        z = lambda s: mpmath.zeta(s)
        checks = [
            ("zeta(2) = pi^2/6", mzv_numeric((2,), dps), pi ** 2 / 6),
            ("zeta(3) = mpmath zeta(3)", mzv_numeric((3,), dps), z(3)),
            ("zeta(1,2) = zeta(3)   [Euler; zeta(2,1) in the other convention]",
             mzv_numeric((1, 2), dps), z(3)),
            ("zeta(1,3) = zeta(4)/4", mzv_numeric((1, 3), dps), z(4) / 4),
            ("zeta(2,2) = 3 zeta(4)/4", mzv_numeric((2, 2), dps), 3 * z(4) / 4),
            ("zeta(1,1,2) = zeta(4)", mzv_numeric((1, 1, 2), dps), z(4)),
            ("zeta(2,3)+zeta(3,2) = zeta(2)zeta(3)-zeta(5)",
             mzv_numeric((2, 3), dps) + mzv_numeric((3, 2), dps), z(2) * z(3) - z(5)),
            ("zeta(2,2,2) = pi^6/5040", mzv_numeric((2, 2, 2), dps), pi ** 6 / 5040),
            ("duality zeta(1,1,1,2) = zeta(5)", mzv_numeric((1, 1, 1, 2), dps), z(5)),
            ("stuffle zeta(2)zeta(3) = zeta(2,3)+zeta(3,2)+zeta(5)",
             poly_numeric({word_of_index(m): c for m, c in stuffle((2,), (3,)).items()}, dps),
             z(2) * z(3)),
            ("shuffle e_1e_0 sh e_1e_0e_0 = zeta(2)zeta(3)",
             poly_numeric(shuffle_words((1, 0), (1, 0, 0)), dps), z(2) * z(3)),
        ]
        worst = mpmath.mpf(0)
        for name, a, b in checks:
            err = abs(a - b)
            worst = max(worst, err)
            print("  %-70s |diff| = %s" % (name, mpmath.nstr(err, 5)))
        print("  max |diff| over checks: %s  (dps=%d)" % (mpmath.nstr(worst, 5), dps))
        assert worst < mpmath.mpf(10) ** (-dps + 2), worst
    print("mzv_core selftest OK in %.2fs" % (time.time() - t0))


if __name__ == "__main__":
    _selftest()
