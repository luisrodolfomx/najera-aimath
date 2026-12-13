"""
ntgrh.py  --  Najera Toolkit (NT-GRH): deterministic number-theory primitives for
competitive programming whose worst-case bounds are unconditional after the proofs
of RH and of GRH for Dirichlet L-functions (Alpoge and Claude, 20 November 2026).

Pure Python 3 (standard library only).  Reference implementation; a C++17 header
with the same base list lives in cpp/ntgrh.hpp.

TRUST LAYERS (declared once here, used in every docstring below)
----------------------------------------------------------------
Layer A  (certified).  RH and GRH for Dirichlet L-functions of every modulus and
         every character.  Lean archive of Alpoge and Claude, 20 Nov 2026.  RH was
         certified by the Lean FRO and the Mathlib Initiative (21 Nov 2026: "both
         the statement and the proof of the Riemann Hypothesis are correct").  The
         Dirichlet GRH theorems (`LFunction_ne_zero_of_half_lt_re`,
         `LFunction_eq_zero_re`, quantified over every modulus N and every
         `DirichletCharacter`) rest on the independent kernel replays of Sutherland
         and Rubinstein, not on the FRO communique.  EVERY correctness and
         worst-case claim in this file uses layer A only.
Layer O  (claimed, Lean-checked, no human review).  OpenAI, 11-12 Dec 2026:
         ERH for Dedekind zeta functions and existential statements for Hecke and
         Artin L-functions.  Needed for factoring polynomials over extension fields
         via Kummer theory (Adleman-Lenstra, Huang, Ronyai, Evdokimov).  NOT USED.
Layer X  (claimed, no Lean).  OpenAI families 142 and 029 (4 Oct 2026).  NOT USED.

The name "Miller-Bach-Najera-128" denotes a configuration, nothing more: Miller's
algorithm (1976), Bach's witness bound (1990, Theorem 2, constant 2), and this
implementation's base list, fast paths and benchmarks.  No new theorem is claimed.

Bounds and the exact hypothesis in the source's words are collected in BOUNDS at
the bottom of the file (exported to data/bounds_table.csv).
"""
from __future__ import annotations

import bisect
import math
from decimal import Decimal, getcontext
from typing import Dict, Iterable, List, Optional, Tuple

__all__ = [
    "is_prime_128", "miller_bach", "is_spsp", "bach_bound", "bach_bases",
    "PRIMES_BACH_128", "BASES_7", "PSI", "jacobi", "least_qnr", "sqrt_mod",
    "pollard_rho", "factorize", "primitive_root", "least_primitive_root",
    "ntt_prime", "next_prime", "next_prime_bound", "prime_count_bounds",
    "linnik_prime", "linnik_bound", "li", "BOUNDS", "LAYER_A", "LAYER_O", "LAYER_X",
]

LAYER_A = ("A: certified. RH and GRH for Dirichlet L-functions, Alpoge and Claude, "
           "20 Nov 2026 (Lean FRO and Mathlib certification of RH, 21 Nov 2026; "
           "Dirichlet GRH via the replays of Sutherland and Rubinstein).")
LAYER_O = ("O: claimed with Lean, no human review. OpenAI, 11-12 Dec 2026, ERH for "
           "Dedekind zeta functions and existential Hecke/Artin statements. Not used.")
LAYER_X = "X: claimed without Lean. OpenAI families 142 and 029, 4 Oct 2026. Not used."

TWO64 = 1 << 64
TWO128 = 1 << 128

# ----------------------------------------------------------------------------
# Sieve and constant tables
# ----------------------------------------------------------------------------

def sieve(limit: int) -> List[int]:
    """All primes p <= limit (Eratosthenes, bytearray)."""
    if limit < 2:
        return []
    s = bytearray([1]) * (limit + 1)
    s[0] = s[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(range(i * i, limit + 1, i)))
    return [i for i in range(limit + 1) if s[i]]


def bach_bound(n: int) -> float:
    """2 (ln n)^2.  Bach 1990, Theorem 2 (natural logarithm).

    Layer A.  Hypothesis in the source's words (as quoted by Jerabek 2016,
    Theorem 2.5, for quadratic characters; memo antecedentes/01 [S]): "If chi is a
    nonprincipal quadratic character with modulus n, there exists 0 < a < 2(ln n)^2
    such that chi(a) != 1" under GRH.  General nonprincipal characters: memo
    antecedentes/09, section 3.1.
    """
    if n < 2:
        raise ValueError("n must be >= 2")
    return 2.0 * math.log(n) ** 2


# All primes below 2 (128 ln 2)^2 = 15743.47...; i.e. all prime bases a < 2 (ln n)^2
# for every n < 2^128.  Length asserted at import time (memo 09 says 1,836).
_BACH_LIMIT_128 = int(bach_bound(TWO128 - 1)) + 1          # 15744
PRIMES_BACH_128: List[int] = sieve(_BACH_LIMIT_128)
assert PRIMES_BACH_128[-1] < bach_bound(TWO128 - 1)
BACH_BASE_COUNT_128 = len(PRIMES_BACH_128)
assert BACH_BASE_COUNT_128 == 1836, BACH_BASE_COUNT_128

# Seven-base set for n < 2^64 (Jim Sinclair, 2011; checked against the Feitsma /
# Galway list of base-2 strong pseudoprimes below 2^64).  Unconditional but
# computational: the underlying enumeration was never published or replicated
# (Greathouse, pari-users, July 2024; memo 09 section 3.1).
BASES_7: Tuple[int, ...] = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)

# psi_m = smallest strong pseudoprime to the first m prime bases.
# m = 1..4 Pomerance-Selfridge-Wagstaff 1980; 5..8 Jaeschke 1993; 9..11 Jiang-Deng
# 2014; 12..13 Sorenson-Webster 2017 (Math. Comp. 86, 985-1003; arXiv 1509.00864).
# Values 1..11 and 12..13 are taken from memo 09 (which read the ar5iv text) [S];
# the abstract of 1509.00864 (verified directly) defines psi_m and announces
# psi_12 and psi_13 without printing them.  tests/test_ntgrh.py checks each value
# is composite and a strong pseudoprime to exactly the claimed bases.
PSI: Dict[int, int] = {
    1: 2047,
    2: 1373653,
    3: 25326001,
    4: 3215031751,
    5: 2152302898747,
    6: 3474749660383,
    7: 341550071728321,
    8: 341550071728321,
    9: 3825123056546413051,
    10: 3825123056546413051,
    11: 3825123056546413051,
    12: 318665857834031151167461,
    13: 3317044064679887385961981,
}
FIRST_PRIMES: Tuple[int, ...] = tuple(sieve(50))      # 2 .. 47 (15 primes)

_SMALL_PRIMES: List[int] = sieve(1000)
_SMALL_PRIME_SET = frozenset(_SMALL_PRIMES)
_PRIMORIAL_1000 = math.prod(_SMALL_PRIMES)

_sieve_cache: Dict[str, List[int]] = {"limit": [_BACH_LIMIT_128], "primes": PRIMES_BACH_128}


def bach_bases(n: int) -> List[int]:
    """All primes a < 2 (ln n)^2: the witness set of Miller's test under layer A.

    For n < 2^128 this is a prefix of PRIMES_BACH_128 (1,836 primes at most).
    For larger n the sieve is extended and cached.
    """
    bound = bach_bound(n)
    limit = int(bound) + 1
    if limit > _sieve_cache["limit"][0]:
        _sieve_cache["primes"] = sieve(limit)
        _sieve_cache["limit"][0] = limit
    primes = _sieve_cache["primes"]
    k = bisect.bisect_left(primes, limit)
    # a < bound strictly; drop a possible last prime equal to limit when bound is
    # not an integer (int(bound)+1 may exceed bound by less than 1).
    while k > 0 and primes[k - 1] >= bound:
        k -= 1
    return primes[:k]


# ----------------------------------------------------------------------------
# Miller's strong test
# ----------------------------------------------------------------------------

def _decompose(n: int) -> Tuple[int, int]:
    """n - 1 = d * 2^s with d odd."""
    d = n - 1
    s = 0
    while d & 1 == 0:
        d >>= 1
        s += 1
    return d, s


def _spsp(n: int, a: int, d: int, s: int) -> bool:
    """True iff n is a strong probable prime to base a (a already reduced, a != 0)."""
    x = pow(a, d, n)
    if x == 1 or x == n - 1:
        return True
    for _ in range(s - 1):
        x = x * x % n
        if x == n - 1:
            return True
        if x == 1:
            return False
    return False


def is_spsp(n: int, a: int) -> bool:
    """Strong probable prime test of odd n > 2 to base a (Miller 1976 / Rabin 1980 step)."""
    if n < 3 or n & 1 == 0:
        raise ValueError("n must be odd and > 2")
    a %= n
    if a == 0:
        return True
    d, s = _decompose(n)
    return _spsp(n, a, d, s)


def _miller(n: int, bases: Iterable[int]) -> Tuple[bool, int]:
    """Run the strong test over `bases`.  Returns (passed_all, bases_executed).
    Stops at the first witness (a base that proves n composite)."""
    d, s = _decompose(n)
    executed = 0
    for a in bases:
        a %= n
        if a == 0:
            continue
        executed += 1
        if not _spsp(n, a, d, s):
            return False, executed
    return True, executed


def miller_bach(n: int, info: Optional[dict] = None) -> bool:
    """Miller's deterministic test with Bach's bound and no fast path.

    Layer A.  Correct for every n >= 2: every odd composite n has a prime witness
    a < 2 (ln n)^2 (Miller 1976 under "ERH"; Bach 1990 Theorem 2 with constant 2;
    prime bases suffice by multiplicativity of characters: the liars of a composite
    lie in a proper subgroup of the units, a nontrivial character of the quotient
    is 1 on every liar, and the least a with chi(a) != 1 is prime).  Running time
    O((ln n)^2 / ln ln n) modular exponentiations, i.e. O~((log n)^4) bit
    operations with schoolbook multiplication.  Used by the tests to exercise the
    Bach path on small n; is_prime_128 is the production entry point.
    """
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n & 1 == 0:
        return False
    bases = bach_bases(n)
    ok, executed = _miller(n, bases)
    if info is not None:
        info.update(path="bach", bound=bach_bound(n), bases_available=len(bases),
                    bases_executed=executed)
    return ok


def is_prime_128(n: int, info: Optional[dict] = None) -> bool:
    """Deterministic primality test, worst case certified for every n < 2^128.

    Decision procedure (each step is unconditional):
      1. n < 2 -> False; n <= 1000 -> table.
      2. gcd with the primorial of the primes below 1000 -> composite if > 1.
      3. n < 2^64: strong test to the 7 bases of Sinclair 2011 (checked against the
         Feitsma/Galway list; computational, never replicated: see BASES_7).
      4. n < psi_12 = 318665857834031151167461: strong test to the first 12 primes.
         n < psi_13 = 3317044064679887385961981: first 13 primes (Sorenson and
         Webster 2017; definition of psi_m verified in the arXiv abstract, values
         from memo 09 [S]).
      5. Otherwise: strong test to every prime a < 2 (ln n)^2 (Bach 1990 Theorem 2
         under GRH for Dirichlet characters, layer A).  For n < 2^128 at most the
         1,836 primes below 15,744; the prefix actually used is adaptive in n.
         For n >= 2^128 the base list is sieved on demand (same theorem, more
         memory).

    Worst case for n < 2^128: at most 1,836 modular exponentiations, each
    O(log n) multiplications of 128-bit integers.  A composite is rejected at the
    first witness; for random composites this is base 2 in nearly every case.

    `info`, if a dict is given, receives: path, bases_executed, bases_available,
    bound (2 ln^2 n when relevant).
    """
    if n < 2:
        if info is not None:
            info.update(path="trivial", bases_executed=0, bases_available=0)
        return False
    if n <= 1000:
        if info is not None:
            info.update(path="table", bases_executed=0, bases_available=0)
        return n in _SMALL_PRIME_SET
    if math.gcd(n, _PRIMORIAL_1000) != 1:
        if info is not None:
            info.update(path="trial", bases_executed=0, bases_available=0)
        return False
    if n < TWO64:
        bases: Iterable[int] = BASES_7
        path = "7-base"
        bound = None
    elif n < PSI[12]:
        bases = FIRST_PRIMES[:12]
        path = "psi12"
        bound = None
    elif n < PSI[13]:
        bases = FIRST_PRIMES[:13]
        path = "psi13"
        bound = None
    else:
        bases = bach_bases(n)
        path = "bach"
        bound = bach_bound(n)
    ok, executed = _miller(n, bases)
    if info is not None:
        info.update(path=path, bases_executed=executed,
                    bases_available=len(bases) if hasattr(bases, "__len__") else None,
                    bound=bound)
    return ok


# ----------------------------------------------------------------------------
# Quadratic non-residues and square roots
# ----------------------------------------------------------------------------

def jacobi(a: int, n: int) -> int:
    """Jacobi symbol (a/n) for odd n > 0.  O((log n)^2) bit operations."""
    if n <= 0 or n & 1 == 0:
        raise ValueError("n must be a positive odd integer")
    a %= n
    result = 1
    while a:
        while a & 1 == 0:
            a >>= 1
            if n & 7 in (3, 5):
                result = -result
        a, n = n, a
        if a & 3 == 3 and n & 3 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def least_qnr_bound(p: int) -> float:
    """Certified worst case for least_qnr(p), layer A.

    Bach 1990 Theorem 2: n_p < 2 (ln p)^2 for every odd prime p.
    Lamzouri, Li and Soundararajan 2015, Corollary 1.1 (q >= 5 prime): n_q < (ln q)^2.
    Returns the better of the two for the given p.
    """
    if p >= 5:
        return math.log(p) ** 2
    return 2.0 * math.log(p) ** 2


def least_qnr(p: int, info: Optional[dict] = None) -> int:
    """Least quadratic non-residue modulo an odd prime p (deterministic scan).

    Layer A.  Ankeny 1952 ("the least prime lying outside a proper subgroup H of
    (Z/qZ)* is O((log q)^2)" under GRH, as quoted by LLS 2015), made explicit by
    Bach 1990 (n_p < 2 ln^2 p) and LLS 2015 Cor. 1.1 (n_p < ln^2 p for p >= 5).
    Each candidate costs one Jacobi symbol, O((log p)^2); worst case O((log p)^4).
    """
    if p == 2:
        raise ValueError("every residue is a square mod 2")
    a = 2
    tested = 0
    while True:
        tested += 1
        if jacobi(a, p) == -1:
            if info is not None:
                info.update(candidates=tested, bound=least_qnr_bound(p))
            return a
        a += 1


def sqrt_mod(a: int, p: int) -> Optional[int]:
    """Square root of a modulo an odd prime p (Tonelli-Shanks), or None.

    Layer A: deterministic because the required non-residue comes from
    least_qnr(p), whose scan length is bounded by (ln p)^2 for p >= 5 (LLS 2015
    Cor. 1.1).  The algorithm itself (Tonelli 1891, Shanks 1973) needs no
    hypothesis.  Returns the root r with r <= p - r.  Cost O((log p)^2) modular
    multiplications plus the non-residue scan.
    """
    a %= p
    if p == 2:
        return a
    if a == 0:
        return 0
    if jacobi(a, p) != 1:
        return None
    if p & 3 == 3:
        r = pow(a, (p + 1) // 4, p)
        return min(r, p - r)
    q, s = _decompose(p)            # p - 1 = q 2^s
    z = least_qnr(p)
    c = pow(z, q, p)
    r = pow(a, (q + 1) // 2, p)
    t = pow(a, q, p)
    m = s
    while t != 1:
        i, tt = 0, t
        while tt != 1:
            tt = tt * tt % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        r = r * b % p
        c = b * b % p
        t = t * c % p
        m = i
    return min(r, p - r)


# ----------------------------------------------------------------------------
# Factoring (the one step without a certified worst case)
# ----------------------------------------------------------------------------

def pollard_rho(n: int) -> int:
    """A nontrivial factor of composite n (Pollard rho, Brent cycle finding).

    Fixed polynomial sequence x -> x^2 + c with c = 1, 2, 3, ...: the run is
    reproducible, but no proven polynomial worst case exists (heuristic
    O(n^{1/4})).  Layer: none needed, no hypothesis; the cost is simply unproven.
    """
    if n & 1 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        x = ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = math.gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1


def factorize(n: int) -> Dict[int, int]:
    """Prime factorization {p: e}.  Primality of factors by is_prime_128 (certified);
    splitting by pollard_rho (no certified cost)."""
    if n < 1:
        raise ValueError("n must be >= 1")
    out: Dict[int, int] = {}
    for p in _SMALL_PRIMES[:25]:          # primes < 100
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime_128(m):
            out[m] = out.get(m, 0) + 1
            continue
        f = pollard_rho(m)
        stack.append(f)
        stack.append(m // f)
    return dict(sorted(out.items()))


# ----------------------------------------------------------------------------
# Primitive roots
# ----------------------------------------------------------------------------

def primitive_root(p: int, factors: Optional[Dict[int, int]] = None,
                    info: Optional[dict] = None) -> int:
    """A primitive root modulo the prime p by the classical construction.

    For every q^e || p - 1 find the least a_q >= 2 with a_q^{(p-1)/q} != 1 (a q-th
    non-residue); return g = prod a_q^{(p-1)/q^e}, which has order p - 1.

    Layer A.  Bach 1990 Theorem 2 applied to a character of order q trivial on the
    q-th powers: the least a with chi(a) != 1 is < 2 (ln p)^2 (and is prime; Bach
    1997 lemma as recorded in memo 09, section 3.3 [S]).  Worst case at most
    2 omega(p-1) (ln p)^2 modular exponentiations once the factorization of p - 1
    is known.  Factoring p - 1 is the ONLY step without a certified bound; supply
    `factors` (as from factorize(p - 1)) to make the whole call certified.
    Returns a primitive root, not necessarily the least one.
    """
    if p == 2:
        return 1
    if factors is None:
        factors = factorize(p - 1)
    g = 1
    tested = 0
    for q, e in factors.items():
        exp = (p - 1) // q
        a = 2
        while pow(a, exp, p) == 1:
            a += 1
            tested += 1
        tested += 1
        g = g * pow(a, (p - 1) // q ** e, p) % p
    if info is not None:
        info.update(exponentiations=tested, omega=len(factors),
                    bound_exponentiations=2 * len(factors) * math.log(p) ** 2)
    return g


def least_primitive_root(p: int, factors: Optional[Dict[int, int]] = None) -> int:
    """Least primitive root modulo p by scanning g = 2, 3, ...

    Layer A for termination: Shoup 1992, Theorem 1.3 (character sums for Dirichlet
    characters) gives g(p) = O(r^4 (log r + 1)^4 log^2 p) with r = omega(p - 1) under
    GRH (statement as recorded by the assuming-rh catalogue, memo 01 [S]; the
    explicit constant is not available to us, so this function reports no
    numeric bound).  McGown, Trevino and Trudgian 2016: g(p) < sqrt(p) - 2 for
    p > 409 under GRH (explicit, exponential in the bit length).
    """
    if p == 2:
        return 1
    if factors is None:
        factors = factorize(p - 1)
    exps = [(p - 1) // q for q in factors]
    g = 2
    while True:
        if all(pow(g, e, p) != 1 for e in exps):
            return g
        g += 1


# ----------------------------------------------------------------------------
# NTT primes: p = c 2^k + 1
# ----------------------------------------------------------------------------

def ntt_prime(bits: int, k: int, info: Optional[dict] = None) -> Optional[int]:
    """Largest prime p = c 2^k + 1 < 2^bits (descending scan over c).

    Layer A for the guarantee of existence inside the window.  LLS 2015, Corollary
    1.2 ("P(a,q) <= (phi(q) log q)^2 for q > 3", under GRH for Dirichlet
    L-functions mod q): the least prime == 1 (mod 2^k) is at most
    (2^{k-1} k ln 2)^2, i.e. c <= 2^{k-2} (k ln 2)^2.  If the window
    c <= (2^bits - 1) >> k contains that value, the scan is guaranteed to succeed;
    `info['guaranteed']` records whether it does.  The scan is finite in every
    case (at most the window size).  Returns None if no such prime exists in the
    window.  Practical cost: tens of candidates (heuristic c-gaps about ln(2^bits)/2).
    """
    if k < 2 or bits <= k:
        raise ValueError("need k >= 2 and bits > k")
    cmax = ((1 << bits) - 1) >> k
    lls_c = 2 ** (k - 2) * (k * math.log(2)) ** 2
    tested = 0
    c = cmax
    while c >= 1:
        p = (c << k) + 1
        tested += 1
        if is_prime_128(p):
            if info is not None:
                info.update(c=c, candidates=tested, window=cmax,
                            lls_c_bound=lls_c, guaranteed=cmax >= lls_c)
            return p
        c -= 1
    if info is not None:
        info.update(c=None, candidates=tested, window=cmax, lls_c_bound=lls_c,
                    guaranteed=cmax >= lls_c)
    return None


# ----------------------------------------------------------------------------
# Next prime with a certified search length
# ----------------------------------------------------------------------------

def next_prime_bound(x: int) -> float:
    """(22/25) sqrt(x) ln x: certified length of the interval [x, x + bound] that
    contains a prime, for x >= 4.

    Layer A (RH).  Carneiro, Milinovich and Soundararajan 2019, Theorem 5: "Assume
    the Riemann hypothesis.  Then, for x >= 4, there is always a prime number in
    the interval [x, x + (22/25) sqrt(x) log x]."  (Comment. Math. Helv. 94,
    533-568; quote from the ar5iv text as recorded in memo retos/01 [V].)
    """
    if x < 4:
        raise ValueError("bound stated for x >= 4")
    return 0.88 * math.sqrt(x) * math.log(x)


def next_prime(x: int, info: Optional[dict] = None) -> int:
    """Least prime p > x.  Linear scan with is_prime_128.

    Layer A.  Worst case: at most ceil((22/25) sqrt(x) ln x) candidates for x >= 4
    (CMS 2019 Thm 5, see next_prime_bound).  Numerically: about 1.68e11 for
    x = 2^64 and 1.44e21 for x = 2^128.  The bound is a finite certified worst
    case, not a cost estimate: the heuristic search length is about ln x
    (44 and 89 for those x).
    """
    if x < 2:
        if info is not None:
            info.update(candidates=1, bound=None)
        return 2
    n = x + 1 if x & 1 == 0 else x + 2
    if x == 2:
        n = 3
    tested = 0
    while True:
        tested += 1
        if is_prime_128(n):
            if info is not None:
                info.update(candidates=tested,
                            bound=next_prime_bound(x) if x >= 4 else None)
            return n
        n += 2


# ----------------------------------------------------------------------------
# Prime counting with a certified interval (Schoenfeld 1976 under RH)
# ----------------------------------------------------------------------------

_EULER_GAMMA = Decimal("0.57721566490153286060651209008240243104215933593992359880576723")


def li(x, digits: int = 60) -> Decimal:
    """Logarithmic integral li(x) by Ramanujan's series, Decimal arithmetic.

    li(x) = gamma + ln ln x + sqrt(x) sum_{n>=1} (-1)^{n-1} (ln x)^n / (n! 2^{n-1})
            * sum_{k=0}^{floor((n-1)/2)} 1/(2k+1).
    Converges for x > 1; about 2 ln x + 20 terms suffice.
    """
    getcontext().prec = digits
    X = Decimal(x)
    L = X.ln()
    total = Decimal(0)
    inner = Decimal(0)
    term = Decimal(1)                      # (ln x)^n / (n! 2^{n-1}) built iteratively
    n = 0
    sign = 1
    while True:
        n += 1
        term = term * L / n
        if n > 1:
            term = term / 2
        if (n - 1) % 2 == 0:
            inner += Decimal(1) / (2 * ((n - 1) // 2) + 1)
        contrib = sign * term * inner
        total += contrib
        sign = -sign
        if n > 2 * int(L) + 10 and abs(contrib) < Decimal(10) ** (-(digits - 5)):
            break
    return _EULER_GAMMA + L.ln() + X.sqrt() * total


def prime_count_bounds(x: int) -> Tuple[int, int]:
    """Integers (lo, hi) with lo <= pi(x) <= hi, certified for x >= 2657.

    Layer A (RH).  Schoenfeld 1976, Corollary 1, inequality (6.18):
    |pi(x) - li(x)| < sqrt(x) ln x / (8 pi) for x >= 2657 under RH.  (Math. Comp.
    30, 337-360; constants and threshold as agreed by five secondary sources,
    memo retos/01 section 1(b) [S]; the AMS page was not readable.)  The interval
    has width about 2 sqrt(x) ln x / (8 pi): 6.0e10 at 2^64, 1.3e21 at 2^128; it
    is an error bound of the correct order (Littlewood 1914), not a way to
    compute pi(x).  For x < 2657 the exact value is returned by sieving.
    """
    if x < 2:
        return 0, 0
    if x < 2657:
        c = len(sieve(x))
        return c, c
    getcontext().prec = 60
    lix = li(x)
    X = Decimal(x)
    radius = X.sqrt() * X.ln() / (8 * Decimal("3.14159265358979323846264338327950288419716939937510582097494"))
    lo = lix - radius
    hi = lix + radius
    # strict inequalities: pi(x) > lo and pi(x) < hi
    lo_int = int(lo.to_integral_value(rounding="ROUND_FLOOR")) + 1
    hi_int = int(hi.to_integral_value(rounding="ROUND_CEILING")) - 1
    return lo_int, hi_int


# ----------------------------------------------------------------------------
# Least prime in an arithmetic progression
# ----------------------------------------------------------------------------

def _phi(q: int) -> int:
    f = factorize(q)
    out = 1
    for p, e in f.items():
        out *= (p - 1) * p ** (e - 1)
    return out


def linnik_bound(q: int) -> Tuple[float, float]:
    """(LLS bound, Bach-Sorenson bound) for the least prime == a (mod q), gcd(a,q)=1.

    Layer A.  LLS 2015 Cor. 1.2: P(a,q) <= (phi(q) log q)^2 for q > 3 ("we assume
    the truth of the Generalized Riemann Hypothesis" for the L(s, chi) mod q)
    [V via memo 01/09].  Bach and Sorenson 1996: P(a,q) <= 2 (q log q)^2 ("Under
    the assumption of the Generalized Riemann Hypothesis", as quoted by LLS) [S].
    Natural logarithms.  For q <= 3 the least prime is found by inspection.
    """
    if q <= 3:
        return float("nan"), float("nan")
    lq = math.log(q)
    return (_phi(q) * lq) ** 2, 2.0 * (q * lq) ** 2


def linnik_prime(a: int, q: int, info: Optional[dict] = None) -> int:
    """Least prime p == a (mod q), for gcd(a, q) = 1 and q >= 1.

    Layer A.  Worst case for q > 3: at most (phi(q) ln q)^2 / q candidates
    (LLS 2015 Cor. 1.2).  Linear scan with is_prime_128.
    """
    if q < 1:
        raise ValueError("q must be >= 1")
    a %= q
    if math.gcd(a, q) != 1:
        raise ValueError("a and q must be coprime")
    n = a if a > 1 else a + q
    if n < 2:
        n += q
    tested = 0
    while True:
        tested += 1
        if is_prime_128(n):
            if info is not None:
                lls, bs = linnik_bound(q)
                info.update(candidates=tested, lls_bound=lls, bach_sorenson_bound=bs)
            return n
        n += q


# ----------------------------------------------------------------------------
# Bound table (exported to data/bounds_table.csv by bench/export_data.py)
# ----------------------------------------------------------------------------

BOUNDS = [
    dict(component="is_prime_128 (n >= psi_13)", algorithm="Miller 1976 strong test, prime bases",
         bound="every odd composite n has a prime witness a < 2 (ln n)^2", constant="2",
         hypothesis='"If chi is a nonprincipal quadratic character with modulus n, there exists 0<a<2(ln n)^2 such that chi(a) != 1" under GRH (Bach 1990 Thm 2 as quoted by Jerabek 2016 Thm 2.5); Miller 1976: "assuming the Extended Riemann Hypothesis (ERH)" for L(s,chi), chi Legendre and Jacobi symbols plus one character',
         layer="A", source="Miller 1976 JCSS 13, 300-317; Bach 1990 Math. Comp. 55, 355-380, Thm 2", mark="[S] Bach via Jerabek; [V] Miller"),
    dict(component="is_prime_128 (n < 2^64)", algorithm="strong test to 7 fixed bases",
         bound="no composite < 2^64 passes the 7 bases", constant="bases 2, 325, 9375, 28178, 450775, 9780504, 1795265022",
         hypothesis="none (finite computation against the Feitsma/Galway list of base-2 strong pseudoprimes below 2^64; never published or replicated)",
         layer="unconditional, computational", source="Sinclair 2011 (miller-rabin.appspot.com); Feitsma and Galway list; Greathouse, pari-users July 2024", mark="[S]"),
    dict(component="is_prime_128 (n < psi_12, psi_13)", algorithm="strong test to the first 12 or 13 primes",
         bound="psi_12 = 318665857834031151167461, psi_13 = 3317044064679887385961981", constant="12 or 13 bases",
         hypothesis='none; "Let psi_m be the smallest strong pseudoprime to the first m prime bases" (abstract, verified)',
         layer="unconditional, computational", source="Sorenson and Webster 2017 Math. Comp. 86, 985-1003; arXiv 1509.00864", mark="[V] definition; [S] values via memo 09"),
    dict(component="least_qnr", algorithm="scan a = 2, 3, ... with Jacobi symbols",
         bound="n_p < 2 (ln p)^2; n_p < (ln p)^2 for p >= 5", constant="2; 1",
         hypothesis='Ankeny: "Assuming GRH ... the least prime lying outside a proper subgroup H of (Z/qZ)* is O((log q)^2)" (as quoted by LLS); LLS: "we assume the truth of the Generalized Riemann Hypothesis" for primitive L(s,chi) mod q',
         layer="A", source="Ankeny 1952 Ann. Math. 55; Bach 1990 Thm 2; LLS 2015 Math. Comp. 84, 2391-2412, Cor. 1.1", mark="[V] LLS; [S] Ankeny"),
    dict(component="sqrt_mod", algorithm="Tonelli-Shanks with least_qnr",
         bound="deterministic; non-residue scan < (ln p)^2 for p >= 5", constant="1",
         hypothesis="as least_qnr (the algorithm itself needs none)",
         layer="A", source="Tonelli 1891; Shanks 1973; LLS 2015 Cor. 1.1", mark="[V]"),
    dict(component="primitive_root (constructive)", algorithm="least q-th non-residue for each q | p-1, product of powers",
         bound="each a_q < 2 (ln p)^2; at most 2 omega(p-1) (ln p)^2 exponentiations", constant="2",
         hypothesis="Bach 1990 Thm 2 for a nonprincipal character of order q mod p under GRH; least q-th non-residue is prime (Bach 1997, memo 09 s.3.3)",
         layer="A (given the factorization of p-1)", source="Bach 1990; Bach 1997 Math. Comp. 66, 1719-1727", mark="[S]"),
    dict(component="least_primitive_root", algorithm="scan g = 2, 3, ...",
         bound="g(p) = O(r^4 (log r + 1)^4 log^2 p), r = omega(p-1); g(p) < sqrt(p) - 2 for p > 409", constant="not explicit (Shoup); explicit (MTT)",
         hypothesis='Shoup 1992 Thm 1.3, "proved in Section 6 from Proposition 4.1, a character sum estimate for Dirichlet characters" (assuming-rh catalogue); MTT 2016 "under GRH"',
         layer="A", source="Shoup 1992 Math. Comp. 58, 369-380, Thm 1.3; McGown, Trevino and Trudgian 2016 Funct. Approx. 55, 215-225", mark="[S] both"),
    dict(component="ntt_prime / linnik_prime", algorithm="linear scan over the progression",
         bound="P(a,q) <= (phi(q) log q)^2 for q > 3; P(a,q) <= 2 (q log q)^2", constant="1; 2",
         hypothesis='LLS: "we assume the truth of the Generalized Riemann Hypothesis" for L(s,chi) mod q; Bach-Sorenson: "Under the assumption of the Generalized Riemann Hypothesis" (as quoted by LLS)',
         layer="A", source="LLS 2015 Cor. 1.2 (+ corrigendum Math. Comp. 86, 2551-2554); Bach and Sorenson 1996 Math. Comp. 65, 1717-1735", mark="[V] LLS; [S] Bach-Sorenson"),
    dict(component="next_prime", algorithm="linear scan from x",
         bound="a prime in [x, x + (22/25) sqrt(x) ln x] for x >= 4", constant="22/25",
         hypothesis='"Assume the Riemann hypothesis. Then, for x >= 4, there is always a prime number in the interval [x, x + (22/25) sqrt(x) log x]"',
         layer="A (RH)", source="Carneiro, Milinovich and Soundararajan 2019 Comment. Math. Helv. 94, 533-568, Thm 5", mark="[V] via memo retos/01 (ar5iv)"),
    dict(component="prime_count_bounds", algorithm="li(x) by Ramanujan series, Decimal",
         bound="|pi(x) - li(x)| < sqrt(x) ln x / (8 pi) for x >= 2657", constant="1/(8 pi)",
         hypothesis="under RH (Schoenfeld 1976 Cor. 1, (6.18)); constants agreed by five secondary sources, primary not read",
         layer="A (RH)", source="Schoenfeld 1976 Math. Comp. 30, 337-360", mark="[S]"),
    dict(component="factorize / pollard_rho", algorithm="Pollard rho (Brent) + is_prime_128",
         bound="none proven (heuristic n^{1/4})", constant="-", hypothesis="none; cost unproven",
         layer="no hypothesis, no certified cost", source="Pollard 1975; Brent 1980", mark="[V] standard"),
]


if __name__ == "__main__":
    print("NT-GRH reference implementation")
    print("Bach limit for n < 2^128: 2 (128 ln 2)^2 =", bach_bound(TWO128 - 1))
    print("prime bases a < that bound:", BACH_BASE_COUNT_128, "(largest", PRIMES_BACH_128[-1], ")")
    for b in (32, 64, 81, 96, 128, 256):
        n = (1 << b) - 1
        print(f"  bits={b:>3}  2 ln^2 n = {bach_bound(n):>12.1f}  prime bases = {len(bach_bases(n))}")
    for b in (64, 128):
        x = 1 << b
        print(f"next_prime worst case for x = 2^{b}: {next_prime_bound(x):.3e} candidates")
    p = next_prime(1 << 127)
    print("next_prime(2^127) =", p)
    info = {}
    print("is_prime_128 ->", is_prime_128(p, info), info)
    print("prime_count_bounds(10**12) =", prime_count_bounds(10 ** 12), "(true value 37607912018)")
    print("ntt_prime(30, 23) =", ntt_prime(30, 23), "(expected 998244353)")
    print("linnik_prime(1, 2**23) =", linnik_prime(1, 1 << 23))
