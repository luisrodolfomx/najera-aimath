"""
Tests for ntgrh.py.  Run:  python tests/test_ntgrh.py   (from code/)

Cross-checks use sympy (isprime = trial division, deterministic Miller-Rabin
below 2^64, strong BPSW above; sympy's own docstring: "For n < 2^64 the answer is
definitive; larger n values have a small probability of actually being
pseudoprimes") and mpmath (li).  They are independent implementations used only
as oracles; agreement is evidence, not proof.  The certified statements are the
theorems cited in ntgrh.py.
"""
import math
import os
import random
import sys
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import ntgrh  # noqa: E402
from ntgrh import (BASES_7, PRIMES_BACH_128, PSI, bach_bases, bach_bound,  # noqa: E402
                   factorize, is_prime_128, is_spsp, jacobi, least_primitive_root,
                   least_qnr, least_qnr_bound, li, linnik_bound, linnik_prime,
                   miller_bach, next_prime, next_prime_bound, ntt_prime,
                   prime_count_bounds, primitive_root, sqrt_mod)

import sympy  # noqa: E402
import mpmath  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data")
RNG = random.Random(20261213)

# Arnault 1995 (Math. Comp. 64, 355-361): 46-digit composite, strong pseudoprime to
# every prime base <= 31 (recalled from memory, verified computationally below).
ARNAULT_46 = 1195068768795265792518361315725116351898245581

# Arnault 1995 (J. Symbolic Comput. 20, 151-161): 397-digit Carmichael number,
# "strong pseudoprime to every base less than 307" (Wikipedia, Strong pseudoprime;
# digits from FactorDB id 1100000000708885054, 13 Dec 2026).  Property verified below.
ARNAULT_397 = int(
    "2887148238050771212671429597130393991977609459279722700926516024197432303799152733116328983144639225941977803110929349655578418949441740933805615113979999421542416933972905423711002751042080134966731755152859226962916775325475044445856101949404200039904432116776619949629539250452698719329070373564032273701278453899126120309244841494728976885406024976768122077071687938121709811322297802059565867")

# OEIS A002997, first Carmichael numbers.
CARMICHAEL_SMALL = [561, 1105, 1729, 2465, 2821, 6601, 8911, 10585, 15841, 29341, 41041,
                    46657, 52633, 62745, 63973, 75361, 101101, 115921, 126217, 162401,
                    172081, 188461, 252601, 278545, 294409, 314821, 334153, 340561,
                    399001, 410041, 449065, 488881, 512461]

# Known values of pi(10^k) and pi(2^64) (OEIS A006880; pi(2^64) from the literature).
PI_KNOWN = {10 ** 4: 1229, 10 ** 6: 78498, 10 ** 9: 50847534, 10 ** 12: 37607912018,
            10 ** 15: 29844570422669, 10 ** 18: 24739954287740860,
            1 << 64: 425656284035217743}


def simple_sieve(limit):
    s = bytearray([1]) * (limit + 1)
    s[0] = s[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(range(i * i, limit + 1, i)))
    return s


def chernick(k):
    return (6 * k + 1) * (12 * k + 1) * (18 * k + 1)


def chernick_carmichaels(bits, count):
    """Carmichael numbers (6k+1)(12k+1)(18k+1) of about `bits` bits (sympy oracle)."""
    k = int(round((2 ** bits / 1296) ** (1 / 3)))
    out = []
    while len(out) < count:
        if all(sympy.isprime(f) for f in (6 * k + 1, 12 * k + 1, 18 * k + 1)):
            out.append(chernick(k))
        k += 1
    return out


class TestBaseList(unittest.TestCase):
    def test_count_and_bound(self):
        self.assertEqual(len(PRIMES_BACH_128), 1836)
        self.assertEqual(PRIMES_BACH_128[-1], 15739)
        self.assertLess(PRIMES_BACH_128[-1], bach_bound((1 << 128) - 1))
        self.assertEqual(len(list(sympy.primerange(2, 15744))), 1836)
        self.assertEqual(len(bach_bases((1 << 64) - 1)), 546)
        self.assertEqual(len(bach_bases((1 << 32) - 1)), 166)
        # adaptive prefix: every base is below the bound for that n
        for bits in (82, 90, 100, 127):
            n = (1 << bits) - 1
            bs = bach_bases(n)
            self.assertTrue(all(b < bach_bound(n) for b in bs))
            self.assertEqual(bs, [p for p in PRIMES_BACH_128 if p < bach_bound(n)])


class TestSmallRange(unittest.TestCase):
    LIMIT = 10 ** 6

    def test_is_prime_128_below_1e6(self):
        s = simple_sieve(self.LIMIT)
        bad = [n for n in range(self.LIMIT + 1) if is_prime_128(n) != bool(s[n])]
        self.assertEqual(bad, [])

    def test_miller_bach_below_1e6(self):
        s = simple_sieve(self.LIMIT)
        bad = [n for n in range(2, self.LIMIT + 1) if miller_bach(n) != bool(s[n])]
        self.assertEqual(bad, [])


class TestPsiBounds(unittest.TestCase):
    def test_psi_values(self):
        primes = list(sympy.primerange(2, 60))
        for m, psi in PSI.items():
            self.assertFalse(sympy.isprime(psi), m)
            self.assertFalse(is_prime_128(psi), m)
            self.assertFalse(miller_bach(psi), m)
            # strong pseudoprime to the first m prime bases
            self.assertTrue(all(is_spsp(psi, a) for a in primes[:m]), m)
            # and a witness among the next primes whenever psi_m < psi_{m+1}
            if m + 1 in PSI and PSI[m + 1] != psi:
                self.assertFalse(is_spsp(psi, primes[m]), m)

    def test_paths(self):
        info = {}
        is_prime_128(PSI[12], info)
        self.assertEqual(info["path"], "psi13")       # psi_12 < psi_13: 13 bases, 13th is the witness
        self.assertEqual(info["bases_executed"], 13)
        info = {}
        is_prime_128(PSI[13], info)
        self.assertEqual(info["path"], "bach")
        self.assertEqual(info["bases_executed"], 14)  # fails at the 14th prime, 43
        info = {}
        is_prime_128((1 << 64) + 13, info)            # 2^64 + 13 is prime
        self.assertEqual(info["path"], "psi12")
        self.assertTrue(is_prime_128((1 << 64) + 13))
        self.assertTrue(sympy.isprime((1 << 64) + 13))


class TestAdversarial(unittest.TestCase):
    def test_arnault_46(self):
        n = ARNAULT_46
        self.assertFalse(sympy.isprime(n))
        self.assertTrue(all(is_spsp(n, a) for a in sympy.primerange(2, 32)))
        self.assertFalse(is_spsp(n, 37))
        info = {}
        self.assertFalse(is_prime_128(n, info))
        self.assertEqual(info["path"], "bach")
        self.assertEqual(info["bases_executed"], 12)

    def test_arnault_397(self):
        n = ARNAULT_397
        self.assertEqual(len(str(n)), 397)
        self.assertFalse(sympy.isprime(n))
        liars = [a for a in range(2, 307) if not is_spsp(n, a)]
        self.assertEqual(liars, [], "not a strong pseudoprime to some base below 307")
        info = {}
        self.assertFalse(is_prime_128(n, info))
        self.assertEqual(info["path"], "bach")
        self.assertGreaterEqual(info["bases_executed"], 63)   # pi(306) = 62 primes are liars
        self.assertLess(info["bases_executed"], len(bach_bases(n)))

    def test_carmichael_small(self):
        for n in CARMICHAEL_SMALL:
            self.assertFalse(is_prime_128(n), n)
            self.assertFalse(miller_bach(n), n)
            self.assertTrue(all(pow(a, n - 1, n) == 1 for a in (2, 3, 5, 7) if math.gcd(a, n) == 1), n)

    def test_carmichael_chernick_64_128(self):
        for bits in (60, 100, 127):
            for n in chernick_carmichaels(bits, 8):
                self.assertFalse(is_prime_128(n), n)
                self.assertFalse(sympy.isprime(n))

    def test_seven_base_adversary_if_available(self):
        path = os.path.join(DATA, "seven_base_adversaries.txt")
        if not os.path.exists(path):
            self.skipTest("no adversary file (bench/find_7base_adversary.py not run)")
        with open(path) as fh:
            nums = [int(line.split(",")[0]) for line in fh if line.strip() and not line.startswith("#")]
        self.assertTrue(nums)
        for n in nums:
            self.assertGreater(n, 1 << 64)
            self.assertTrue(all(is_spsp(n, a) for a in BASES_7), n)    # fools the 7 bases
            self.assertFalse(is_prime_128(n), n)                       # caught by the kit
            self.assertFalse(sympy.isprime(n))


class TestRandomCrossCheck(unittest.TestCase):
    def test_random_64(self):
        for _ in range(3000):
            n = RNG.getrandbits(64) | 1
            self.assertEqual(is_prime_128(n), sympy.isprime(n), n)

    def test_random_128(self):
        for _ in range(3000):
            n = RNG.getrandbits(128) | 1 | (1 << 127)
            self.assertEqual(is_prime_128(n), sympy.isprime(n), n)

    def test_random_primes_128(self):
        for _ in range(100):
            p = sympy.randprime(1 << 127, 1 << 128)
            info = {}
            self.assertTrue(is_prime_128(p, info), p)
            self.assertEqual(info["path"], "bach")
            self.assertEqual(info["bases_executed"], len(bach_bases(p)))

    def test_semiprimes_128(self):
        """p*q with 64-bit primes: trial division cannot help; base 2 must."""
        hist = {}
        for _ in range(300):
            p = sympy.randprime(1 << 63, 1 << 64)
            q = sympy.randprime(1 << 63, 1 << 64)
            info = {}
            self.assertFalse(is_prime_128(p * q, info))
            hist[info["bases_executed"]] = hist.get(info["bases_executed"], 0) + 1
        self.assertEqual(hist.get(1, 0), 300, hist)


class TestResiduesAndRoots(unittest.TestCase):
    def test_jacobi(self):
        for _ in range(2000):
            n = RNG.getrandbits(40) | 1
            a = RNG.getrandbits(45)
            self.assertEqual(jacobi(a, n), int(sympy.jacobi_symbol(a, n)))

    def test_least_qnr_bounds_small(self):
        for p in sympy.primerange(3, 200000):
            a = least_qnr(p)
            self.assertEqual(sympy.legendre_symbol(a, p), -1)
            self.assertTrue(all(sympy.legendre_symbol(b, p) == 1 for b in range(2, a)))
            self.assertLess(a, 2 * math.log(p) ** 2)
            if p >= 5:
                self.assertLess(a, least_qnr_bound(p))

    def test_sqrt_mod(self):
        for p in list(sympy.primerange(3, 3000)) + [sympy.randprime(1 << 63, 1 << 64) for _ in range(20)] \
                + [sympy.randprime(1 << 127, 1 << 128) for _ in range(20)]:
            for _ in range(5):
                a = RNG.randrange(p)
                r = sqrt_mod(a, p)
                if jacobi(a, p) == -1:
                    self.assertIsNone(r)
                else:
                    self.assertIsNotNone(r)
                    self.assertEqual(r * r % p, a % p)
                    self.assertLessEqual(r, p - r)

    def test_primitive_roots_small(self):
        for p in sympy.primerange(3, 3000):
            self.assertEqual(least_primitive_root(p), sympy.primitive_root(p))
            g = primitive_root(p)
            self.assertEqual(sympy.n_order(g, p), p - 1)

    def test_primitive_roots_large(self):
        for p in [sympy.randprime(1 << 40, 1 << 41) for _ in range(20)]:
            f = factorize(p - 1)
            self.assertEqual(f, dict(sympy.factorint(p - 1)))
            info = {}
            g = primitive_root(p, f, info)
            self.assertTrue(all(pow(g, (p - 1) // q, p) != 1 for q in f))
            self.assertLessEqual(info["exponentiations"], info["bound_exponentiations"])
        # 128-bit NTT prime: p - 1 = c 2^k, factorization trivial
        p = ntt_prime(128, 100)
        f = factorize(p - 1)
        g = primitive_root(p, f)
        self.assertTrue(all(pow(g, (p - 1) // q, p) != 1 for q in f))


class TestSearchFunctions(unittest.TestCase):
    def test_ntt_prime(self):
        self.assertEqual(ntt_prime(30, 23), 998244353)
        for bits, k in ((30, 26), (31, 24), (62, 57), (63, 59), (64, 32), (96, 64), (128, 64), (128, 100)):
            info = {}
            p = ntt_prime(bits, k, info)
            if p is None:
                # window exhausted: certify by brute force that no such prime exists
                self.assertLessEqual(info["window"], 1 << 16)
                self.assertFalse(info["guaranteed"])
                self.assertTrue(all(not sympy.isprime((cc << k) + 1) for cc in range(1, info["window"] + 1)))
                print(f"\n   ntt_prime({bits},{k}): no prime c*2^{k}+1 < 2^{bits} (window {info['window']}), as reported")
                continue
            self.assertTrue(sympy.isprime(p))
            self.assertEqual((p - 1) % (1 << k), 0)
            self.assertLess(p, 1 << bits)
            # largest such prime below 2^bits: nothing above it in the window
            c = (p - 1) >> k
            for cc in range(c + 1, info["window"] + 1):
                self.assertFalse(sympy.isprime((cc << k) + 1))

    def test_next_prime(self):
        for x in [0, 1, 2, 3, 4, 10, 97, 10 ** 6, (1 << 64) - 59, 1 << 64, (1 << 127) - 1, 1 << 127]:
            self.assertEqual(next_prime(x), sympy.nextprime(x), x)
        for _ in range(200):
            x = RNG.getrandbits(RNG.choice([20, 40, 64, 100, 127]))
            self.assertEqual(next_prime(x), sympy.nextprime(x), x)
        self.assertAlmostEqual(next_prime_bound(1 << 64) / 1.677e11, 1.0, places=2)
        self.assertAlmostEqual(next_prime_bound(1 << 128) / 1.440e21, 1.0, places=2)

    def test_li_vs_mpmath(self):
        mpmath.mp.dps = 50
        for x in (10 ** 4, 10 ** 6, 10 ** 12, 10 ** 18, 1 << 64, 1 << 128):
            ours = li(x)
            ref = mpmath.li(x)
            self.assertLess(abs(float(ours) / float(ref) - 1), 1e-14, x)

    def test_prime_count_bounds(self):
        for x, pi in PI_KNOWN.items():
            lo, hi = prime_count_bounds(x)
            self.assertLessEqual(lo, pi, x)
            self.assertLessEqual(pi, hi, x)
            self.assertLess(hi - lo, 2 * math.sqrt(x) * math.log(x) / (8 * math.pi) + 2)
        self.assertEqual(prime_count_bounds(2656), (len(list(sympy.primerange(2, 2657))),) * 2)

    def test_linnik(self):
        for q in range(1, 120):
            for a in range(q):
                if math.gcd(a, q) != 1:
                    continue
                info = {}
                p = linnik_prime(a, q, info)
                self.assertTrue(sympy.isprime(p))
                self.assertEqual(p % q, a % q)
                # least such prime
                self.assertTrue(all(not sympy.isprime(m) for m in range(2, p) if m % q == a % q))
                if q > 3:
                    lls, bs = linnik_bound(q)
                    self.assertLessEqual(p, lls)
                    self.assertLessEqual(p, bs)
        self.assertEqual(linnik_prime(1, 1 << 23), 167772161)


if __name__ == "__main__":
    t0 = time.time()
    suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    print(f"\nran {result.testsRun} tests in {time.time() - t0:.1f}s: "
          f"failures={len(result.failures)} errors={len(result.errors)} skipped={len(result.skipped)}")
    sys.exit(0 if result.wasSuccessful() else 1)
