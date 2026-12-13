"""
test_implicit_algebraic.py -- tests for implicit algebraic numbers (note 8).

Run: python test_implicit_algebraic.py
"""
from __future__ import annotations

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import sympy as sp  # noqa: E402

from certificates import A, Q, cert_decide, exp, log, I, IPI  # noqa: E402
import implicit_algebraic as ia  # noqa: E402
import verify_certificate as vc  # noqa: E402

x = sp.Symbol("x")


def decide_and_verify(e, budget=400):
    cr = cert_decide(e, max_dps=budget)
    ok, msg, _log = vc.verify(cr.certificate)
    return cr.status, ok, msg


class IsolationTests(unittest.TestCase):
    def test_two_roots_rejected(self):
        with self.assertRaises(ValueError):
            ia.implicit_root(x ** 2 - 3 * x + 2, (0, 3))

    def test_no_root_rejected(self):
        with self.assertRaises(ValueError):
            ia.implicit_root(x ** 2 - 2, (3, 4))

    def test_degenerate_interval_rejected(self):
        with self.assertRaises(ValueError):
            ia.implicit_root(x ** 2 - 2, (1, 1))

    def test_endpoint_root_rejected(self):
        with self.assertRaises(ValueError):
            ia.implicit_root(x ** 2 - 3 * x + 2, (1, 3))

    def test_complex_rectangle_with_two_roots_rejected(self):
        with self.assertRaises(ValueError):
            ia.implicit_root(x ** 2 + 1, (-1, 1, -2, 2))

    def test_real_interval_excludes_complex_roots(self):
        r = ia.implicit_root(x ** 3 - 2, (1, 2))
        self.assertTrue(r.value.is_real)

    def test_coefficient_list_input(self):
        r = ia.implicit_root([1, 0, -2], (1, 2))
        self.assertEqual(sp.simplify(r.value - sp.sqrt(2)), 0)

    def test_registry_records_definition(self):
        r = ia.implicit_root(x ** 5 - x - 1, (1, 2))
        rec = ia.REGISTRY[r.id].describe()
        self.assertEqual(rec["polynomial"], [1, 0, 0, 0, -1, -1])
        self.assertEqual(rec["kind"], "real")


class DecisionTests(unittest.TestCase):
    def check(self, e, expected):
        status, ok, msg = decide_and_verify(e)
        self.assertEqual(status, expected, msg=f"status {status}, expected {expected}")
        self.assertTrue(ok, msg=f"certificate rejected: {msg}")

    def test_golden_ratio_identity(self):
        phi = ia.implicit_root(x ** 2 - x - 1, (1, 2))
        self.check(phi * phi - phi - 1, "ZERO")
        self.check(phi - A((1 + sp.sqrt(5)) / 2), "ZERO")
        self.check(log(phi) + log(phi - 1), "ZERO")           # phi (phi - 1) = 1, type-2 certificate

    def test_sqrt2_two_isolations(self):
        a = ia.implicit_root([1, 0, -2], (1, 2))
        b = ia.implicit_root([1, 0, -2], (-2, -1))
        self.check(a + b, "ZERO")
        self.check(exp(2 * log(a)) - 2, "ZERO")

    def test_quintic_real_root(self):
        q = ia.implicit_root(x ** 5 - x - 1, (1, 2))
        self.assertIsInstance(q.value, sp.CRootOf)
        self.check(q ** 5 - q - 1, "ZERO")
        self.check(exp(5 * log(q)) - q - 1, "ZERO")
        self.check(log(q ** 5 - q), "ZERO")                    # log(1)
        self.check(q - Q(1167304, 10 ** 6), "NONZERO")
        self.check(q * exp(1) - exp(1 + log(q)), "ZERO")

    def test_quintic_complex_roots(self):
        c = ia.implicit_root(x ** 5 - x - 1, (-1, 0, 0, 1))
        cc = ia.implicit_root(x ** 5 - x - 1, (-1, 0, -1, 0))
        self.check(c ** 5 - c - 1, "ZERO")
        self.check(c * cc - 1, "NONZERO")
        self.check(log(c) + log(cc) - log(c * cc), "ZERO")    # both arguments off the cut, product positive real
        self.check((c + cc) * (c + cc) - (c - cc) * (c - cc) - 4 * c * cc, "ZERO")  # (c+cc)^2 - (c-cc)^2 = 4 c cc

    def test_cube_root_of_unity(self):
        w = ia.implicit_root(x ** 2 + x + 1, (-1, 0, 0, 1))
        self.check(w * w * w - 1, "ZERO")
        self.check(exp(2 * IPI / 3) - w, "ZERO")
        self.check(log(w) - 2 * IPI / 3, "ZERO")

    def test_plastic_number(self):
        p = ia.implicit_root(x ** 3 - x - 1, (1, 2))
        self.check(p ** 5 - p ** 4 - 1, "ZERO")
        self.check(p - Q(1324718, 10 ** 6), "NONZERO")

    def test_two_different_implicit_roots_mixed(self):
        q = ia.implicit_root(x ** 5 - x - 1, (1, 2))
        p = ia.implicit_root(x ** 3 - x - 1, (1, 2))
        self.check((q + p) * (q - p) - q * q + p * p, "ZERO")
        self.check(q - p, "NONZERO")

    def test_sympy_poly_extension_quirk_is_bypassed(self):
        """sympy's Poly(..., extension=True) misreports CRootOf(x**2-2, 1)**2 - 2;
        the t-symbol reduction must get it right."""
        r = sp.CRootOf(x ** 2 - 2, 1)
        self.assertTrue(ia.is_zero_with_roots(r ** 2 - 2, [], []))
        self.assertFalse(ia.is_zero_with_roots(r ** 2 - 3, [], []))


if __name__ == "__main__":
    unittest.main(verbosity=1)
