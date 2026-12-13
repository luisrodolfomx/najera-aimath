"""
test_certificates.py -- certificates are produced for every case of the
prototype suite, verified independently, and tampered certificates are rejected.

Run: python test_certificates.py          (also writes certs/<id>.json and certs/summary.json)
"""
from __future__ import annotations

import copy
import json
import os
import sys
import time
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import sympy as sp  # noqa: E402

import certificates as ce  # noqa: E402
from certificates import A, I, IPI, PI, Q, cert_decide, exp, log  # noqa: E402
import verify_certificate as vc  # noqa: E402
import cases  # noqa: E402  (from the prototype directory)

BUDGET = 400
SUMMARY = []


class CaseCertificates(unittest.TestCase):
    pass


def _make(cid, desc, expected, build):
    def test(self):
        t0 = time.perf_counter()
        cr = cert_decide(build(), max_dps=BUDGET)
        t1 = time.perf_counter()
        ok, msg, _ = vc.verify(cr.certificate)
        t2 = time.perf_counter()
        path = ce.save_certificate(cr.certificate, os.path.join(ce.CERT_DIR, f"{cid}.json"))
        SUMMARY.append({"id": cid, "desc": desc, "expected": expected, "got": cr.status, "verified": ok,
                        "verify_msg": msg, "decide_s": round(t1 - t0, 4), "verify_s": round(t2 - t1, 4),
                        "steps": len(cr.certificate["steps"]), "bytes": os.path.getsize(path)})
        self.assertEqual(cr.status, expected, msg=f"{cid}: {cr.status} != {expected}")
        self.assertTrue(ok, msg=f"{cid}: certificate rejected: {msg}")
    test.__name__ = f"test_{cid}"
    return test


for _cid, _desc, _expected, _zb, _sb in cases.all_cases():
    setattr(CaseCertificates, f"test_{_cid}", _make(_cid, _desc, _expected, _zb))


class ProbeCertificates(unittest.TestCase):
    """Cases outside the prototype suite, including the two prototype defects."""

    def check(self, e, expected, budget=BUDGET, **kw):
        cr = cert_decide(e, max_dps=budget, **kw)
        ok, msg, _ = vc.verify(cr.certificate)
        self.assertEqual(cr.status, expected, msg=f"got {cr.status}")
        self.assertTrue(ok, msg=msg)
        return cr

    def test_cut_soundness_probe(self):
        # exact value 0; the prototype answers NONZERO because conj(log(-3)) was taken as log(-3)
        a = -3 - (log(-3) - log(3)) * Q(1, 10 ** 50)
        self.check(log(a) - log(-a) + IPI, "ZERO")

    def test_log_minus_pi(self):
        self.check(log(-PI) - log(PI) - IPI, "ZERO")       # UNDECIDED in the prototype (conj(pi) = -pi)

    def test_constraint_over_extension(self):
        # exp((log 2 + 2e)/2) = sqrt(2) e^e: the constraint g^2 = 2 g_e^2 must be factored over Q(sqrt 2)
        self.check(exp((log(2) + 2 * exp(1)) / 2) - A(sp.sqrt(2)) * exp(exp(1)), "ZERO", budget=200)

    def test_constraint_over_q(self):
        self.check(exp((log(4) + 2 * exp(1)) / 2) - 2 * exp(exp(1)), "ZERO")

    def test_exhaustive_fallback_agrees(self):
        cr = self.check(exp(log(2) + log(3)) - 6, "ZERO", exhaustive=True)
        self.assertEqual(cr.certificate["steps"][0]["found_by"], "pslq")

    def test_exhaustive_finds_relation_without_pslq(self):
        """Force the fallback: PSLQ is disabled by monkeypatching pslq_candidates."""
        d = ce.CertDecider(log(2) + log(3) - log(6), 200, 30, exhaustive=True)
        d.pslq_candidates = lambda vec, dps: []
        r = d.run()
        self.assertEqual(r.status, "ZERO")
        self.assertTrue(any(s.get("found_by") == "exhaustive" for s in d.steps))
        ok, msg, _ = vc.verify(d.certificate(r))
        self.assertTrue(ok, msg)

    def test_other_branch(self):
        self.check(log(exp(4 * I)) - 4 * I, "NONZERO")
        self.check(log(exp(4 * I)) - 4 * I + 2 * IPI, "ZERO")

    def test_gelfond(self):
        self.check(exp(PI) - exp(-I * IPI), "ZERO")                # e^pi = (-1)^(-i)
        self.check(exp(I * log(I)) - exp(-PI / 2), "ZERO")         # i^i = e^(-pi/2)

    def test_undecided_has_no_certificate(self):
        cr = cert_decide(exp(Q(1, 10 ** 300)) - 1 - Q(1, 10 ** 300), max_dps=100)
        self.assertEqual(cr.status, "UNDECIDED")
        ok, msg, _ = vc.verify(cr.certificate)
        self.assertFalse(ok)


class TamperingTests(unittest.TestCase):
    def setUp(self):
        self.zero = cert_decide(exp(log(2) + log(3)) - 6, max_dps=BUDGET).certificate
        self.nonzero = cert_decide(exp(PI * A(sp.sqrt(163))) - 744 - 640320 ** 3, max_dps=BUDGET).certificate
        self.type2 = cert_decide(log(A(1 + sp.sqrt(2))) + log(A(sp.sqrt(2) - 1)), max_dps=BUDGET).certificate

    def rejects(self, cert, needle=None):
        ok, msg, _ = vc.verify(cert)
        self.assertFalse(ok, msg="tampered certificate was accepted")
        if needle:
            self.assertIn(needle, msg)

    def test_originals_verify(self):
        for c in (self.zero, self.nonzero, self.type2):
            ok, msg, _ = vc.verify(c)
            self.assertTrue(ok, msg)

    def test_status_flip(self):
        c = copy.deepcopy(self.nonzero)
        c["status"] = "ZERO"
        self.rejects(c)

    def test_wrong_coefficient(self):
        c = copy.deepcopy(self.zero)
        step = next(s for s in c["steps"] if s["kind"] == "relation")
        step["coeffs"][-1] += 1
        self.rejects(c)

    def test_wrong_elimination_value(self):
        c = copy.deepcopy(self.zero)
        step = next(s for s in c["steps"] if s["kind"] == "relation")
        step["elimination"]["value"] = "Integer(7)"
        self.rejects(c, "claimed value")

    def test_dropped_step(self):
        c = copy.deepcopy(self.zero)
        c["steps"] = []
        self.rejects(c, "does not reduce to 0")

    def test_dropped_wellformedness(self):
        c = copy.deepcopy(self.zero)
        c["wellformedness"] = []
        self.rejects(c, "has no NONZERO certificate")

    def test_type2_wrong_multiple(self):
        c = copy.deepcopy(self.type2)
        step = next(s for s in c["steps"] if s["kind"] == "relation" and s["type"] == 2)
        step["m"] += 2
        step["coeffs"][0] -= 2
        self.rejects(c)

    def test_expression_swapped_to_a_zero(self):
        """A NONZERO certificate whose root is replaced by a node with value 0 must fail."""
        c = copy.deepcopy(self.nonzero)
        zero_id = max(n["id"] for n in c["dag"]) + 1
        one_id = zero_id + 1
        c["dag"].append({"id": zero_id, "kind": "alg", "value": "Integer(1)", "text": "1"})
        c["dag"].append({"id": one_id, "kind": "sub", "args": [zero_id, zero_id]})
        c["expression"]["root"] = one_id
        self.rejects(c, "interval check failed")

    def test_malformed(self):
        ok, msg, _ = vc.verify({"format": "RN-cert/0.1"})
        self.assertFalse(ok)
        ok, msg, _ = vc.verify({"format": "other"})
        self.assertFalse(ok)


def _report():
    SUMMARY.sort(key=lambda r: r["id"])
    print()
    print(f"{'id':5} {'expected':9} {'got':9} {'ver':4} {'dec s':>7} {'ver s':>7} {'steps':>5} {'bytes':>7}  description")
    for r in SUMMARY:
        flag = "" if (r["expected"] == r["got"] and r["verified"]) else "  <-- PROBLEM"
        print(f"{r['id']:5} {r['expected']:9} {r['got']:9} {'ok' if r['verified'] else 'NO':4} {r['decide_s']:7.3f} "
              f"{r['verify_s']:7.3f} {r['steps']:5d} {r['bytes']:7d}  {r['desc']}{flag}")
    ok = sum(1 for r in SUMMARY if r["expected"] == r["got"] and r["verified"])
    print(f"\n{ok}/{len(SUMMARY)} cases decided correctly and verified; "
          f"decide {sum(r['decide_s'] for r in SUMMARY):.2f}s, verify {sum(r['verify_s'] for r in SUMMARY):.2f}s; "
          f"certificates {sum(r['bytes'] for r in SUMMARY) / 1024:.0f} KiB in {ce.CERT_DIR}")
    with open(os.path.join(ce.CERT_DIR, "summary.json"), "w", encoding="utf-8") as f:
        json.dump({"python": sys.version, "sympy": sp.__version__, "budget_dps": BUDGET, "results": SUMMARY}, f, indent=1)


if __name__ == "__main__":
    suite = unittest.TestSuite()
    for cls in (CaseCertificates, ProbeCertificates, TamperingTests):
        suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(cls))
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    _report()
    sys.exit(0 if result.wasSuccessful() else 1)
