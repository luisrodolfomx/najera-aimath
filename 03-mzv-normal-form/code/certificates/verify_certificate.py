"""
verify_certificate.py -- re-check an HHN certificate with exact arithmetic on
words only (fractions.Fraction; no floating point, no mpmath).

Checks performed, per certificate:
  1. Stuffle steps: every recorded product expansion is recomputed with the
     quasi-shuffle product and must match.
  2. Linear combination: the per-weight linear combinations must be the
     linearization of the input terms.
  3. Word identities: for every index k of weight w in the certificate,
        (-1)^{d(k)} w(k) - sum_b N(k)_b (-1)^{d(b)} w(b)  ==  sum_j mu_{k,j} rel_j
     as polynomials in Q<e_0,e_1>, where rel_j are the listed relations.
  4. Result vectors: v_w = sum_k c_k N(k) must equal the stored vector, and the
     verdict must match whether all v_w vanish.
  5. (optional, --recompute) every listed relation is rebuilt as cf'(R(b))
     with reduce_confluence.py and must coincide with the stored polynomial;
     this ties the relation to its construction (hypothesis (A)) by exact word
     arithmetic.  Without the flag the relations are trusted as given.

Exit status 0 = certificate verified, 1 = a check failed.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from fractions import Fraction
from typing import Dict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

import mzv_core as core  # noqa: E402


def parse_index(s: str):
    return tuple(int(x) for x in s.split(",")) if s else ()


def parse_word(s: str):
    return tuple(int(ch) for ch in s)


def poly_from_json(d: Dict[str, object]):
    return {parse_word(w): Fraction(c) for w, c in d.items()}


def stuffle_expand(factors):
    prod = {factors[0]: 1}
    for f in factors[1:]:
        new = {}
        for m, cm in prod.items():
            for mm, cc in core.stuffle(m, f).items():
                new[mm] = new.get(mm, 0) + cm * cc
        prod = new
    return {m: c for m, c in prod.items() if c}


def verify(cert: dict, recompute: bool = False, verbose: bool = True) -> bool:
    ok = True

    def report(flag, msg):
        nonlocal ok
        ok = ok and flag
        if verbose:
            print("  [%s] %s" % ("ok" if flag else "FAIL", msg))

    # 1 + 2: linearization
    lin: Dict[tuple, Fraction] = {}
    steps = {tuple(tuple(f) for f in s["factors"]): s for s in cert.get("stuffle_steps", [])}
    for t in cert["input_terms"]:
        c = Fraction(t["coeff"])
        factors = tuple(tuple(f) for f in t["factors"])
        if len(factors) == 1:
            lin[factors[0]] = lin.get(factors[0], 0) + c
        else:
            exp = stuffle_expand(list(factors))
            s = steps.get(factors)
            stored = {parse_index(m): Fraction(v) for m, v in s["stuffle_expansion"].items()} if s else None
            report(stored == {m: Fraction(v) for m, v in exp.items()},
                   "stuffle expansion of %s recomputed and matches" % (list(factors),))
            for m, cm in exp.items():
                lin[m] = lin.get(m, 0) + c * cm
    lin = {k: v for k, v in lin.items() if v != 0}
    by_weight: Dict[int, Dict[tuple, Fraction]] = {}
    for k, v in lin.items():
        by_weight.setdefault(core.weight(k), {})[k] = v
    report(set(by_weight) == {int(N) for N in cert["weights"]},
           "weights present %s match the certificate" % sorted(by_weight))
    all_zero = True
    for N_str, blk in cert["weights"].items():
        N = int(N_str)
        stored_lin = {parse_index(k): Fraction(v) for k, v in blk["linear_combination"].items()}
        report(stored_lin == by_weight.get(N, {}), "weight %d: linear combination matches linearization" % N)
        hoff = [tuple(b) for b in blk["hoffman"]]
        report(hoff == core.hoffman_indices(N), "weight %d: Hoffman list is the canonical one (%d indices)" % (N, len(hoff)))
        rels = {b: poly_from_json(r["poly"]) for b, r in blk["relations"].items()}
        for b, p in rels.items():
            good = all(len(w) == N and core.is_admissible_word(w) for w in p)
            report(good, "weight %d: relation %s is a homogeneous admissible word polynomial (%d terms)" % (N, b, len(p)))
        if recompute:
            import reduce_confluence as rc
            for b, p in rels.items():
                kb = parse_index(b)
                rebuilt = {w: Fraction(c) for w, c in rc.cf_prime(rc.R_poly(kb)).items()}
                report(rebuilt == p, "weight %d: relation cf'(R(%s)) rebuilt from Hirose Sec. 6 and identical" % (N, b))
        # 3: word identities
        d = len(hoff)
        v = [Fraction(0)] * d
        for k_str, coords in blk["coordinates"].items():
            k = parse_index(k_str)
            coords = [Fraction(c) for c in coords]
            lhs = {}
            sk = -1 if core.depth(k) % 2 else 1
            core.poly_add(lhs, {core.word_of_index(k): Fraction(sk)})
            for j, b in enumerate(hoff):
                sb = -1 if core.depth(b) % 2 else 1
                core.poly_add(lhs, {core.word_of_index(b): Fraction(sb)}, -coords[j])
            rhs = {}
            for b, mu in blk["multipliers"].get(k_str, {}).items():
                core.poly_add(rhs, rels[b], Fraction(mu))
            report(lhs == rhs, "weight %d: word identity for zeta(%s) = %s . Hoffman holds exactly (%d relations used)"
                   % (N, k_str, [str(c) for c in coords], len(blk["multipliers"].get(k_str, {}))))
            if k in stored_lin:
                for j in range(d):
                    v[j] += stored_lin[k] * coords[j]
        report(all(k in blk["coordinates"] for k in blk["linear_combination"]),
               "weight %d: every index of the combination has coordinates" % N)
        stored_v = [Fraction(x) for x in blk["result_vector"]]
        report(v == stored_v, "weight %d: result vector %s recomputed and matches" % (N, [str(x) for x in v]))
        report(blk["is_zero"] == all(x == 0 for x in v), "weight %d: is_zero flag consistent" % N)
        all_zero = all_zero and all(x == 0 for x in v)
    verdict_zero = cert["verdict"].startswith("equal to zero")
    report(verdict_zero == all_zero, "verdict '%s' consistent with the result vectors" % cert["verdict"].split(":")[0])
    return ok


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--recompute", action="store_true", help="rebuild each relation cf'(R(b)) from Hirose Sec. 6")
    ap.add_argument("-q", action="store_true")
    args = ap.parse_args(argv)
    all_ok = True
    for path in args.files:
        with open(path, encoding="utf-8") as f:
            cert = json.load(f)
        print("%s" % os.path.basename(path))
        print("  %s" % cert["description"])
        ok = verify(cert, recompute=args.recompute, verbose=not args.q)
        print("  => %s; verdict: %s" % ("VERIFIED" if ok else "NOT VERIFIED", cert["verdict"].split(":")[0]))
        all_ok = all_ok and ok
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
