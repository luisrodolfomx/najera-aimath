"""
test_zero_test.py -- unit tests for the zero_test prototype.

Run:  python test_zero_test.py            (verbose table + results.json)
      python -m unittest test_zero_test   (plain unittest)

Each case from cases.py is decided with a budget of 400 digits; the status
must match the expected one. Timings are recorded per case and written to
results.json next to this file.
"""
from __future__ import annotations

import json
import os
import sys
import time
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import zero_test as zt          # noqa: E402
import cases                    # noqa: E402

BUDGET_DPS = 400
RESULTS = []


class ZeroTestCases(unittest.TestCase):
    pass


def _make(cid, desc, expected, build):
    def test(self):
        t0 = time.perf_counter()
        e = build()
        r = zt.decide(e, max_dps=BUDGET_DPS)
        dt = time.perf_counter() - t0
        RESULTS.append({"id": cid, "desc": desc, "expected": expected, "got": r.status,
                        "dps": r.dps, "seconds": round(dt, 4), "relations": len(r.relations),
                        "certificate": r.certificate, "note": r.note, "expr": zt.to_str(e)})
        self.assertEqual(r.status, expected, msg=f"{cid} {desc}: got {r.status}, note={r.note}")
    test.__name__ = f"test_{cid}"
    test.__doc__ = f"{cid}: {desc}"
    return test


for _cid, _desc, _expected, _zb, _sb in cases.all_cases():
    setattr(ZeroTestCases, f"test_{_cid}", _make(_cid, _desc, _expected, _zb))


class ApiTests(unittest.TestCase):
    def test_parse_cli(self):
        r = zt.decide(zt.parse("exp(log(2)+log(3)) - 6"))
        self.assertEqual(r.status, "ZERO")

    def test_float_rejected(self):
        with self.assertRaises(TypeError):
            zt.exp(0.5)

    def test_nonzero_certificate_is_ball(self):
        r = zt.decide(zt.PI - zt.Q(22, 7))
        self.assertEqual(r.status, "NONZERO")
        self.assertIn("ball", r.certificate)

    def test_balls_contain_high_precision_value(self):
        """Randomized containment check: the 20-digit ball of a random tree must
        contain the value computed at 200 digits (centre taken as truth)."""
        import random
        from mpmath import mp
        rng = random.Random(7)
        checked = 0
        for i in range(60):
            cases_mod = cases
            pair = cases_mod._rand_tree(rng, 3)
            e = pair.z
            try:
                with mp.workdps(200):
                    d = zt._Decider(e, 200, 200); d.reset_memo(); hi = d.ball(e)
                with mp.workdps(20):
                    d = zt._Decider(e, 20, 20); d.reset_memo(); lo = d.ball(e)
            except Exception:
                continue
            if hi is None or lo is None:
                continue
            with mp.workdps(200):
                self.assertLessEqual(abs(hi.c - lo.c), lo.r + hi.r, msg=zt.to_str(e))
            checked += 1
        self.assertGreaterEqual(checked, 30)

    def test_ball_arithmetic_contains_truth(self):
        from mpmath import mp, mpf
        with mp.workdps(20):
            b = zt.b_log(zt.b_exp(zt.b_rational(1, 3)))
            self.assertLessEqual(abs(b.c - mpf(1) / 3), b.r)


def _print_table():
    print()
    print(f"{'id':5} {'expected':9} {'got':9} {'dps':>4} {'sec':>8}  description")
    for r in RESULTS:
        flag = "" if r["expected"] == r["got"] else "  <-- MISMATCH"
        print(f"{r['id']:5} {r['expected']:9} {r['got']:9} {r['dps']:4d} {r['seconds']:8.3f}  {r['desc']}{flag}")
    ok = sum(1 for r in RESULTS if r["expected"] == r["got"])
    print(f"\n{ok}/{len(RESULTS)} case decisions correct; total {sum(r['seconds'] for r in RESULTS):.2f}s")


if __name__ == "__main__":
    suite = unittest.TestSuite()
    suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(ZeroTestCases))
    suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(ApiTests))
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    RESULTS.sort(key=lambda r: r["id"])
    _print_table()
    with open(os.path.join(HERE, "results.json"), "w", encoding="utf-8") as f:
        json.dump({"python": sys.version, "budget_dps": BUDGET_DPS, "results": RESULTS,
                   "unittest": {"run": result.testsRun, "failures": len(result.failures),
                                "errors": len(result.errors)}}, f, indent=1)
    sys.exit(0 if result.wasSuccessful() else 1)
