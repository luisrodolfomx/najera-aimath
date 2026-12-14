"""
Miller-Bach-Najera-N: Miller's strong test over every prime base a < 2 (ln n)^2,
for integers n of any size.

Layer A (certified: RH and GRH for Dirichlet L-functions, Alpoge and Claude,
20 November 2026).  Miller (1976) proved the test correct "assuming the Extended
Riemann Hypothesis"; Bach (1990, Theorem 2) made the witness bound explicit with
constant 2.  Nothing here is a new theorem.  The name labels a configuration:
Miller's algorithm, Bach's constant, this implementation's base enumeration and
its measurements.  It generalises `ntgrh.miller_bach` of article 1 (which stops
at 2^128 and carries fast paths) by dropping the fast paths and sieving the base
set on demand.

Python 3 standard library plus SymPy for the exact base count (sympy.primepi).
gmpy2 was not available on the author's machine; `pow` is the native one.
"""
import bisect
import math
import time
from typing import Iterable, List, Optional, Tuple

try:
    from sympy import primepi as _primepi
except ImportError:  # pragma: no cover
    _primepi = None


def bach_bound(n: int) -> float:
    """2 (ln n)^2, natural logarithm (Bach 1990, Theorem 2)."""
    return 2.0 * math.log(n) ** 2


def bach_bound_bits(bits: int) -> float:
    """2 (ln 2^bits)^2 = 2 (bits ln 2)^2: the bound for every n < 2^bits."""
    return 2.0 * (bits * math.log(2)) ** 2


def exact_base_count_bits(bits: int) -> int:
    """pi(floor(2 (bits ln 2)^2)): number of prime bases Miller-Bach needs for
    every n below 2^bits.  Exact, through sympy.primepi.  Article 1 reports 1,836
    at 128 bits; this function returns 1,836 there (checked in bench_curve.py)."""
    if _primepi is None:
        raise RuntimeError("sympy is needed for the exact count")
    return int(_primepi(int(bach_bound_bits(bits))))


def sieve(limit: int) -> List[int]:
    """All primes below `limit` (Eratosthenes on a bytearray)."""
    if limit < 3:
        return []
    flags = bytearray([1]) * limit
    flags[0] = flags[1] = 0
    for i in range(2, math.isqrt(limit - 1) + 1):
        if flags[i]:
            flags[i * i::i] = bytes(len(range(i * i, limit, i)))
    return [i for i, f in enumerate(flags) if f]


_cache = {"limit": 0, "primes": []}


def bach_bases(n: int) -> List[int]:
    """All primes a < 2 (ln n)^2.  The sieve is extended and cached on demand."""
    bound = bach_bound(n)
    limit = int(bound) + 1
    if limit > _cache["limit"]:
        _cache["primes"] = sieve(limit)
        _cache["limit"] = limit
    primes = _cache["primes"]
    k = bisect.bisect_left(primes, limit)
    while k > 0 and primes[k - 1] >= bound:
        k -= 1
    return primes[:k]


def _decompose(n: int) -> Tuple[int, int]:
    d, s = n - 1, 0
    while d & 1 == 0:
        d >>= 1
        s += 1
    return d, s


def strong_probable_prime(n: int, a: int, d: int, s: int) -> bool:
    """One round of Miller's strong test (base a already reduced, a != 0)."""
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


def miller_bach_general(n: int, bases: Optional[Iterable[int]] = None,
                        info: Optional[dict] = None) -> bool:
    """Deterministic primality of any n >= 2 under layer A.

    Runs the strong test over every prime a < 2 (ln n)^2 (or over `bases` when
    given, for sampled benchmarks, in which case the verdict is NOT a proof of
    primality and `info['complete']` is False).  Stops at the first witness.
    """
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False
    complete = bases is None
    if bases is None:
        bases = bach_bases(n)
    d, s = _decompose(n)
    executed = 0
    t0 = time.perf_counter()
    verdict = True
    for a in bases:
        a %= n
        if a == 0:
            continue
        executed += 1
        if not strong_probable_prime(n, a, d, s):
            verdict = False
            break
    if info is not None:
        info.update(bases_executed=executed, seconds=time.perf_counter() - t0,
                    complete=complete, bound=bach_bound(n))
    return verdict


if __name__ == "__main__":
    for bits in (64, 128, 256, 512, 1024, 2048, 4096, 8192):
        print(bits, f"{bach_bound_bits(bits):.1f}", exact_base_count_bits(bits))
