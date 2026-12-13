"""
make_certificate.py -- build an HHN certificate (JSON) for a polynomial
expression in MZVs with rational coefficients.

Input model.  An expression is a list of terms; each term is a rational
coefficient and a list of admissible indices (its factors).  A term with one
factor is a plain zeta(k); a term with several factors is a product, which is
linearized by the stuffle product (recorded in the certificate so the checker
can recompute it).

Per weight w that occurs, the certificate stores:
  * the Hoffman indices of weight w (ordered as in mzv_core.hoffman_indices),
  * for every admissible index k that occurs, its Hoffman coordinates N(k),
  * the relations used: the confluence relations cf'(R(b)), b non-Hoffman of
    weight w (elements of I_CF, Hirose Sec. 6, in Hirose's sign convention
    [w] -> (-1)^depth zeta), as explicit word polynomials,
  * for every k, the multipliers mu_{k,b} with
        (-1)^{d(k)} w(k) - sum_b N(k)_b (-1)^{d(b)} w(b) = sum_b mu_{k,b} cf'(R(b))
    as an exact identity in Q<e_0,e_1>,
  * the result vector v_w = sum_k c_k N(k).
Verdict: "equal to zero" if every v_w vanishes (rests on hypothesis (A) only,
plus the stuffle identities), otherwise "nonzero" (rests on (A), (B), (C)).

Usage:
  python make_certificate.py examples      # writes the worked examples
  python make_certificate.py expr.json out.json
where expr.json = {"description": "...", "terms": [{"coeff": "1", "factors": [[1,2]]}, ...]}
"""
from __future__ import annotations

import json
import os
import sys
import time
from fractions import Fraction
from typing import Dict, List, Tuple

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

import mzv_core as core  # noqa: E402
import reduce_confluence as rc  # noqa: E402

FORMAT = "HHN-certificate/0.1 (Hoffman-Hirose normal form; reducer = confluence, Hirose arXiv:2610.23719 Sec. 6)"


def word_str(w) -> str:
    return "".join(str(a) for a in w)


def istr(k) -> str:
    return ",".join(str(x) for x in k)


def linearize(terms: List[dict]) -> Tuple[Dict[tuple, Fraction], List[dict]]:
    """Return the linear combination {index: coeff} and the recorded stuffle steps."""
    lin: Dict[tuple, Fraction] = {}
    steps = []
    for t in terms:
        c = Fraction(t["coeff"])
        factors = [tuple(f) for f in t["factors"]]
        for f in factors:
            if not core.is_admissible_index(f):
                raise ValueError("factor %r is not admissible" % (f,))
        if len(factors) == 1:
            lin[factors[0]] = lin.get(factors[0], 0) + c
            continue
        prod = {factors[0]: 1}
        for f in factors[1:]:
            new: Dict[tuple, int] = {}
            for m, cm in prod.items():
                for mm, cc in core.stuffle(m, f).items():
                    new[mm] = new.get(mm, 0) + cm * cc
            prod = new
        steps.append({"factors": [list(f) for f in factors], "coeff": str(c),
                      "stuffle_expansion": {istr(m): cm for m, cm in sorted(prod.items())}})
        for m, cm in prod.items():
            lin[m] = lin.get(m, 0) + c * cm
    lin = {k: v for k, v in lin.items() if v != 0}
    return lin, steps


def weight_block(N: int, needed: List[tuple]) -> dict:
    """Relations, coordinates and multipliers for weight N (exact)."""
    t0 = time.time()
    adm = core.admissible_indices(N)
    hoff = core.hoffman_indices(N)
    non = [k for k in adm if not core.is_hoffman(k)]
    non.sort(key=lambda k: (core.odd_count(k), k))
    hcol = {core.word_of_index(b): j for j, b in enumerate(hoff)}
    ncol = {core.word_of_index(k): i for i, k in enumerate(non)}
    rels = {k: rc.cf_prime(rc.R_poly(k)) for k in non}
    n = len(non)
    d = len(hoff)
    M = [[0] * n for _ in range(n)]
    Mp = [[0] * d for _ in range(n)]
    for i, k in enumerate(non):
        for w, c in rels[k].items():
            if w in ncol:
                M[i][ncol[w]] = int(c)
            else:
                Mp[i][hcol[w]] = int(c)
    # Solve M [X | Y] = [I | M']  ->  X = M^{-1}, Y = M^{-1} M'
    if n:
        rhs = [[1 if i == j else 0 for j in range(n)] + Mp[i] for i in range(n)]
        sol = rc.solve_exact(M, rhs)
        Minv = [row[:n] for row in sol]
        Y = [row[n:] for row in sol]
    else:
        Minv, Y = [], []
    coords = {}
    multipliers = {}
    for k in needed:
        if core.is_hoffman(k):
            v = [Fraction(0)] * d
            v[hcol[core.word_of_index(k)]] = Fraction(1)
            coords[k] = v
            multipliers[k] = {}
            continue
        i = ncol[core.word_of_index(k)]
        # w(k) = sum_b Minv[i][b] cf'(R(b)) - sum_h Y[i][h] w(h)
        # => (-1)^{d(k)} w(k) - sum_h N(k)_h (-1)^{d(h)} w(h) = (-1)^{d(k)} sum_b Minv[i][b] cf'(R(b))
        # with N(k)_h = -(-1)^{d(k)+d(h)} Y[i][h].
        sgn = -1 if core.depth(k) % 2 else 1
        coords[k] = [-(1 if (core.depth(k) + core.depth(h)) % 2 == 0 else -1) * Y[i][j] for j, h in enumerate(hoff)]
        multipliers[k] = {istr(b): str(sgn * Minv[i][jb]) for jb, b in enumerate(non) if Minv[i][jb] != 0}
    return {
        "hoffman": [list(b) for b in hoff],
        "coordinates": {istr(k): [str(c) for c in v] for k, v in coords.items()},
        "relations": {istr(b): {"construction": "cf'(R(b)), b=%s, Hirose Sec. 6 (element of I_CF)" % (b,),
                                "poly": {word_str(w): int(c) for w, c in rels[b].items()}}
                      for b in non if any(istr(b) in multipliers[k] for k in needed)},
        "multipliers": {istr(k): mu for k, mu in multipliers.items()},
        "_coords_frac": coords,
        "time_seconds": time.time() - t0,
    }


def make_certificate(description: str, terms: List[dict]) -> dict:
    lin, steps = linearize(terms)
    by_weight: Dict[int, List[tuple]] = {}
    for k in lin:
        by_weight.setdefault(core.weight(k), []).append(k)
    weights = {}
    all_zero = True
    for N in sorted(by_weight):
        blk = weight_block(N, sorted(by_weight[N]))
        d = len(blk["hoffman"])
        v = [Fraction(0)] * d
        for k in by_weight[N]:
            for j in range(d):
                v[j] += lin[k] * blk["_coords_frac"][k][j]
        blk.pop("_coords_frac")
        blk["linear_combination"] = {istr(k): str(lin[k]) for k in sorted(by_weight[N])}
        blk["result_vector"] = [str(x) for x in v]
        blk["is_zero"] = all(x == 0 for x in v)
        all_zero = all_zero and blk["is_zero"]
        weights[str(N)] = blk
    return {
        "format": FORMAT,
        "description": description,
        "input_terms": terms,
        "stuffle_steps": steps,
        "sign_convention": "Hirose: the word w(k) = e_1 e_0^{k_1-1}...e_1 e_0^{k_d-1} represents (-1)^{depth(k)} zeta(k); "
                           "zeta(k_1..k_d) = sum_{0<n_1<...<n_d} prod n_i^{-k_i}",
        "weights": weights,
        "verdict": ("equal to zero: every weight component has zero Hoffman coordinates; rests on hypothesis (A) "
                    "(confluence relations hold) and the stuffle identities, both exact")
        if all_zero else
        ("nonzero: some weight component has nonzero Hoffman coordinates; the meaning 'the real number is nonzero' "
         "rests on hypotheses (B) and (C) of the note (Hirose Theorem 4; Hoffman basis theorem)"),
    }


EXAMPLES = [
    ("equality_zeta12_minus_zeta3",
     "zeta(1,2) - zeta(3) = 0  (Euler; zeta(2,1) = zeta(3) in the first-entry-largest convention)",
     [{"coeff": "1", "factors": [[1, 2]]}, {"coeff": "-1", "factors": [[3]]}]),
    ("equality_zeta13_minus_quarter_zeta4",
     "zeta(1,3) - zeta(4)/4 = 0  (zeta(3,1) = zeta(4)/4 in the other convention)",
     [{"coeff": "1", "factors": [[1, 3]]}, {"coeff": "-1/4", "factors": [[4]]}]),
    ("inequality_zeta5_minus_zeta3zeta2",
     "zeta(5) - zeta(3) zeta(2): the product is linearized by the stuffle zeta(3)zeta(2) = zeta(3,2)+zeta(2,3)+zeta(5); "
     "the weight-5 Hoffman coordinates do not vanish",
     [{"coeff": "1", "factors": [[5]]}, {"coeff": "-1", "factors": [[3], [2]]}]),
    ("equality_mixed_weights_products",
     "zeta(2)^2 - 5/2 zeta(4) + zeta(1,1,2) - zeta(4): two weight-4 identities at once (zeta(2)^2 = 5/2 zeta(4); "
     "zeta(1,1,2) = zeta(4) by duality)",
     [{"coeff": "1", "factors": [[2], [2]]}, {"coeff": "-5/2", "factors": [[4]]},
      {"coeff": "1", "factors": [[1, 1, 2]]}, {"coeff": "-1", "factors": [[4]]}]),
]


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] == "examples":
        for name, desc, terms in EXAMPLES:
            cert = make_certificate(desc, terms)
            path = os.path.join(HERE, "example_%s.json" % name)
            with open(path, "w", encoding="utf-8") as f:
                json.dump(cert, f, indent=1)
            print("%s -> %s" % (name, path))
            for N, blk in cert["weights"].items():
                print("   weight %s: result vector %s (Hoffman %s)" % (N, blk["result_vector"], blk["hoffman"]))
            print("   verdict: %s" % cert["verdict"].split(":")[0])
        return
    if len(argv) != 2:
        print(__doc__)
        return
    with open(argv[0], encoding="utf-8") as f:
        spec = json.load(f)
    cert = make_certificate(spec.get("description", ""), spec["terms"])
    with open(argv[1], "w", encoding="utf-8") as f:
        json.dump(cert, f, indent=1)
    print("verdict:", cert["verdict"])
    for N, blk in cert["weights"].items():
        print("weight %s: result vector %s" % (N, blk["result_vector"]))


if __name__ == "__main__":
    main()
