#!/usr/bin/env python3
"""
border_rank_verifier.py
=======================

Generic verifier for border-rank certificates of a 3-tensor T in F^{a x b x c}.

A certificate is a list of r triples of vectors (u_i(t), v_i(t), w_i(t)) with
entries in F[t, t^-1] (Laurent polynomials; ordinary polynomials are a special
case) and an integer h such that

    sum_i  u_i(t) (x) v_i(t) (x) w_i(t)  =  t^h * T  +  O(t^(h+1)).

If it holds, the border rank of T is at most r (over the field in question).
The verifier checks the identity in two ways:

  * exact: coefficient-wise polynomial arithmetic over F_p (or over Q with
    exact fractions when field = "Q"); every coefficient of degree < h must
    vanish and the coefficient of degree h must equal T entry by entry;
  * sz (Schwartz-Zippel): contract the identity with random vectors
    x, y, z over F_p; the result is a Laurent polynomial in one variable whose
    coefficients below h must vanish and whose coefficient at h must equal
    T(x, y, z). If the certificate is wrong, one trial accepts with
    probability at most 3/p (the difference is a trilinear form, degree 3);
    m trials accept with probability at most (3/p)^m.

The module also understands "degeneration" certificates, which is how
upper bounds are usually written in the literature and in Sun's preprint:
a source tensor S (for example D_16 (x) (14 C_3 + 6 C_2 + 7 W + 5 D_4)) and
three Laurent matrices A(t), B(t), C(t) with

    (A(t) (x) B(t) (x) C(t)) S  =  t^h * T  +  O(t^(h+1)).

Every monomial of S becomes one Laurent rank-one term, so the same engine
applies. The function `compose` substitutes a border-rank certificate of
the source into a degeneration certificate (s = t^N, as in Sun's Section
13.1 and Lemma 10.2) and returns a single-parameter certificate whose
number of terms is the border-rank budget of the source.

Certificate JSON format (version 1)
-----------------------------------

{
  "format": "border-rank-certificate-v1",
  "name": "human readable name",
  "field": 311,                  # a prime p, or the string "Q"
  "dims": [a, b, c],
  "h": 2,                        # target order (integer, may be 0)
  "target": <tensor spec>,
  "type": "terms",               # or "degeneration"
  "terms": [ {"u": <vec>, "v": <vec>, "w": <vec>}, ... ],      # type terms
  "source": <tensor spec>,                                       # type degeneration
  "maps": {"A": <matrix>, "B": <matrix>, "C": <matrix>},        # type degeneration
  "claimed_source_border_rank": 128,                             # optional
  "notes": "free text"
}

<vec>     : {"<index>": <laurent>, ...}   sparse vector, indices are integers
            written as strings (JSON keys), 0-based.
<laurent> : a number c (meaning the constant c), or a list of [exp, coef]
            pairs, e.g. [[-1, 1], [2, "3/4"]] = t^-1 + (3/4) t^2.
            Coefficients are integers or strings "p/q" (rationals).
<matrix>  : {"<col>": <vec>, ...}  columns indexed by source coordinate;
            each column is a sparse Laurent vector in target coordinates.
<tensor spec> :
   {"type": "sparse", "dims": [a,b,c], "entries": [[i,j,k,coef], ...]}
   {"type": "matmul", "shape": [n, m, p]}   # <n,m,p> = sum e_ij (x) e_jk (x) e_ki
                                            # X index i*m+j, Y index j*p+k, Z index k*n+i
   {"type": "diagonal", "r": 16}            # sum_s e_s (x) e_s (x) e_s
   {"type": "W"}                            # x_inf y0 z0 + x0 y_inf z0 + x0 y0 z_inf, index 0 = "0", 1 = "inf"
   {"type": "CW", "q": 3}                   # big Coppersmith-Winograd tensor, index 0 = x0, 1..q satellites, q+1 = inf
   {"type": "kron", "factors": [spec, ...]} # Kronecker product; index = i1*d2*...+ i2*...
   {"type": "dsum", "summands": [spec, ...]}# direct sum on disjoint coordinates

Command line
------------
  python border_rank_verifier.py verify cert.json [--mode exact|sz|both] [--trials 8] [--seed 1]
  python border_rank_verifier.py compose top.json source.json out.json [--N auto]

Exit status 0 on PASS, 1 on FAIL, 2 on error. Pure Python; numpy optional.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
import time
from fractions import Fraction
from typing import Dict, List, Tuple, Any, Optional

LARGE_PRIME = (1 << 61) - 1  # Mersenne prime used for SZ checks of rational certificates


# ---------------------------------------------------------------------------
# Field arithmetic
# ---------------------------------------------------------------------------
class Field:
    """F_p for prime p, or Q (exact fractions) when p is None."""

    def __init__(self, p: Optional[int]):
        self.p = p

    def __repr__(self):
        return "Q" if self.p is None else f"F_{self.p}"

    def conv(self, c) -> Any:
        """Convert an integer, a Fraction, or a string 'a/b' into a field element."""
        if isinstance(c, str):
            c = Fraction(c)
        if isinstance(c, float):
            c = Fraction(c).limit_denominator(10**9)
        if self.p is None:
            return Fraction(c)
        if isinstance(c, Fraction):
            num = c.numerator % self.p
            den = c.denominator % self.p
            if den == 0:
                raise ZeroDivisionError(f"denominator {c.denominator} vanishes mod {self.p}")
            return (num * pow(den, -1, self.p)) % self.p
        return int(c) % self.p

    def add(self, a, b):
        return (a + b) % self.p if self.p is not None else a + b

    def sub(self, a, b):
        return (a - b) % self.p if self.p is not None else a - b

    def mul(self, a, b):
        return (a * b) % self.p if self.p is not None else a * b

    def neg(self, a):
        return (-a) % self.p if self.p is not None else -a

    def is_zero(self, a) -> bool:
        return a == 0

    def rand(self, rng: random.Random):
        if self.p is None:
            raise ValueError("random evaluation needs a finite field")
        return rng.randrange(self.p)

    def one(self):
        return 1 if self.p is not None else Fraction(1)

    def zero(self):
        return 0 if self.p is not None else Fraction(0)


# ---------------------------------------------------------------------------
# Laurent polynomials: dict exponent -> coefficient (nonzero)
# ---------------------------------------------------------------------------
Laurent = Dict[int, Any]


def lp_parse(obj, F: Field) -> Laurent:
    """Parse the JSON form of a Laurent polynomial."""
    if isinstance(obj, (int, float, str)):
        c = F.conv(obj)
        return {} if F.is_zero(c) else {0: c}
    if isinstance(obj, dict):  # {"exp": coef}
        out: Laurent = {}
        for e, c in obj.items():
            c = F.conv(c)
            if not F.is_zero(c):
                out[int(e)] = F.add(out.get(int(e), F.zero()), c)
        return {e: c for e, c in out.items() if not F.is_zero(c)}
    if isinstance(obj, list):
        out = {}
        for pair in obj:
            e, c = int(pair[0]), F.conv(pair[1])
            out[e] = F.add(out.get(e, F.zero()), c)
        return {e: c for e, c in out.items() if not F.is_zero(c)}
    raise ValueError(f"cannot parse Laurent polynomial {obj!r}")


def lp_add_into(acc: Laurent, other: Laurent, F: Field, hmax: Optional[int]) -> None:
    for e, c in other.items():
        if hmax is not None and e > hmax:
            continue
        s = F.add(acc.get(e, F.zero()), c)
        if F.is_zero(s):
            acc.pop(e, None)
        else:
            acc[e] = s


def lp_mul(a: Laurent, b: Laurent, F: Field, hmax: Optional[int]) -> Laurent:
    out: Laurent = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = ea + eb
            if hmax is not None and e > hmax:
                continue
            s = F.add(out.get(e, F.zero()), F.mul(ca, cb))
            if F.is_zero(s):
                out.pop(e, None)
            else:
                out[e] = s
    return out


def lp_scale(a: Laurent, c, F: Field) -> Laurent:
    if F.is_zero(c):
        return {}
    return {e: F.mul(v, c) for e, v in a.items()}


def lp_subst_power(a: Laurent, N: int) -> Laurent:
    """s -> t^N."""
    return {e * N: c for e, c in a.items()}


def lp_min_exp(a: Laurent) -> Optional[int]:
    return min(a) if a else None


def lp_max_exp(a: Laurent) -> Optional[int]:
    return max(a) if a else None


# ---------------------------------------------------------------------------
# Tensors: sparse dict (i,j,k) -> coefficient
# ---------------------------------------------------------------------------
Tensor = Dict[Tuple[int, int, int], Any]


def tensor_from_spec(spec: dict, F: Field) -> Tuple[Tensor, Tuple[int, int, int]]:
    """Build a sparse tensor and its dimensions from a tensor spec."""
    t = spec["type"]
    if t == "sparse":
        dims = tuple(spec["dims"])
        T: Tensor = {}
        for i, j, k, c in spec["entries"]:
            c = F.conv(c)
            key = (int(i), int(j), int(k))
            s = F.add(T.get(key, F.zero()), c)
            if F.is_zero(s):
                T.pop(key, None)
            else:
                T[key] = s
        return T, dims
    if t == "matmul":
        n, m, p = spec["shape"]
        T = {}
        for i in range(n):
            for j in range(m):
                for k in range(p):
                    T[(i * m + j, j * p + k, k * n + i)] = F.one()
        return T, (n * m, m * p, p * n)
    if t == "diagonal":
        r = int(spec["r"])
        return {(s, s, s): F.one() for s in range(r)}, (r, r, r)
    if t == "W":
        one = F.one()
        return {(1, 0, 0): one, (0, 1, 0): one, (0, 0, 1): one}, (2, 2, 2)
    if t == "CW":
        q = int(spec["q"])
        inf = q + 1
        one = F.one()
        T = {(0, 0, inf): one, (0, inf, 0): one, (inf, 0, 0): one}
        for i in range(1, q + 1):
            T[(0, i, i)] = one
            T[(i, 0, i)] = one
            T[(i, i, 0)] = one
        return T, (q + 2, q + 2, q + 2)
    if t == "kron":
        parts = [tensor_from_spec(s, F) for s in spec["factors"]]
        T, dims = parts[0]
        for T2, d2 in parts[1:]:
            new: Tensor = {}
            for (i, j, k), c in T.items():
                for (i2, j2, k2), c2 in T2.items():
                    new[(i * d2[0] + i2, j * d2[1] + j2, k * d2[2] + k2)] = F.mul(c, c2)
            T, dims = new, (dims[0] * d2[0], dims[1] * d2[1], dims[2] * d2[2])
        return T, dims
    if t == "dsum":
        parts = [tensor_from_spec(s, F) for s in spec["summands"]]
        T = {}
        oa = ob = oc = 0
        for T2, d2 in parts:
            for (i, j, k), c in T2.items():
                T[(i + oa, j + ob, k + oc)] = c
            oa, ob, oc = oa + d2[0], ob + d2[1], oc + d2[2]
        return T, (oa, ob, oc)
    raise ValueError(f"unknown tensor spec type {t!r}")


# ---------------------------------------------------------------------------
# Certificates
# ---------------------------------------------------------------------------
Vec = Dict[int, Laurent]


def vec_parse(obj: dict, F: Field) -> Vec:
    out: Vec = {}
    for idx, lp in obj.items():
        p = lp_parse(lp, F)
        if p:
            out[int(idx)] = p
    return out


def vec_to_json(v: Vec, F: Field) -> dict:
    def cj(c):
        if F.p is None:
            fr = Fraction(c)
            return str(fr) if fr.denominator != 1 else int(fr)
        return int(c)

    return {str(i): [[e, cj(c)] for e, c in sorted(lp.items())] for i, lp in sorted(v.items())}


class Certificate:
    def __init__(self, cert: dict):
        self.raw = cert
        self.name = cert.get("name", "unnamed")
        fld = cert.get("field", "Q")
        self.F = Field(None if fld == "Q" else int(fld))
        self.h = int(cert["h"])
        self.dims = tuple(cert["dims"])
        self.target, tdims = tensor_from_spec(cert["target"], self.F)
        if tuple(tdims) != self.dims:
            raise ValueError(f"target dims {tdims} differ from certificate dims {self.dims}")
        self.type = cert.get("type", "terms")
        self.terms: List[Tuple[Vec, Vec, Vec]] = []
        self.source_monomials = None
        if self.type == "terms":
            for t in cert["terms"]:
                self.terms.append((vec_parse(t["u"], self.F), vec_parse(t["v"], self.F), vec_parse(t["w"], self.F)))
        elif self.type == "degeneration":
            S, sdims = tensor_from_spec(cert["source"], self.F)
            A = {int(c): vec_parse(v, self.F) for c, v in cert["maps"]["A"].items()}
            B = {int(c): vec_parse(v, self.F) for c, v in cert["maps"]["B"].items()}
            C = {int(c): vec_parse(v, self.F) for c, v in cert["maps"]["C"].items()}
            self.source_monomials = len(S)
            for (i, j, k), c in S.items():
                u = A.get(i, {})
                v = B.get(j, {})
                w = C.get(k, {})
                if not u or not v or not w:
                    continue
                u = {idx: lp_scale(lp, c, self.F) for idx, lp in u.items()}
                self.terms.append((u, v, w))
        else:
            raise ValueError(f"unknown certificate type {self.type!r}")

    # -- exact check ------------------------------------------------------
    def verify_exact(self, max_ops: Optional[int] = None) -> dict:
        F, h = self.F, self.h
        ops = 0
        for u, v, w in self.terms:
            ops += len(u) * len(v) * len(w)
        if max_ops is not None and ops > max_ops:
            return {"mode": "exact", "status": "SKIPPED", "reason": f"{ops} rank-one monomial products exceed max_ops={max_ops}"}
        t0 = time.perf_counter()
        acc: Dict[Tuple[int, int, int], Laurent] = {}
        for u, v, w in self.terms:
            # truncation of the partial product u*v must leave room for negative exponents in w
            wmin = min((lp_min_exp(lw) for lw in w.values() if lw), default=0)
            for i, lu in u.items():
                for j, lv in v.items():
                    luv = lp_mul(lu, lv, F, h - wmin)
                    if not luv:
                        continue
                    for k, lw in w.items():
                        prod = lp_mul(luv, lw, F, h)
                        if not prod:
                            continue
                        key = (i, j, k)
                        cur = acc.get(key)
                        if cur is None:
                            cur = {}
                            acc[key] = cur
                        lp_add_into(cur, prod, F, h)
                        if not cur:
                            del acc[key]
        # compare
        failures = []
        # (a) low-order coefficients must vanish; (b) order h must equal target
        for key, lp in acc.items():
            for e, c in lp.items():
                if e < h:
                    failures.append((e, key, "expected 0", c))
                elif e == h:
                    tgt = self.target.get(key, F.zero())
                    if c != tgt:
                        failures.append((e, key, f"expected {tgt}", c))
        for key, tgt in self.target.items():
            lp = acc.get(key, {})
            if h not in lp:
                failures.append((h, key, f"expected {tgt}", F.zero()))
        failures.sort(key=lambda f: (f[0], f[1]))
        dt = time.perf_counter() - t0
        res = {"mode": "exact", "status": "PASS" if not failures else "FAIL", "seconds": round(dt, 4),
               "rank_one_terms": len(self.terms), "monomial_products": ops, "h": h,
               "coefficients_checked": sum(len(lp) for lp in acc.values()) + len(self.target)}
        if failures:
            e, key, exp, got = failures[0]
            res["first_failure"] = {"degree": e, "index": list(key), "expected": str(exp), "got": str(got)}
            res["failures_total"] = len(failures)
        return res

    # -- Schwartz-Zippel check -------------------------------------------
    def verify_sz(self, trials: int = 8, seed: int = 1, prime: Optional[int] = None) -> dict:
        F = self.F if self.F.p is not None else Field(prime or LARGE_PRIME)
        h = self.h
        rng = random.Random(seed)
        t0 = time.perf_counter()
        # re-convert terms and target into the evaluation field if needed
        if F is self.F:
            terms, target = self.terms, self.target
        else:
            conv = lambda lp: {e: F.conv(c) for e, c in lp.items()}
            terms = [({i: conv(lp) for i, lp in u.items()}, {i: conv(lp) for i, lp in v.items()},
                      {i: conv(lp) for i, lp in w.items()}) for u, v, w in self.terms]
            target = {k: F.conv(c) for k, c in self.target.items()}
        a, b, c = self.dims
        first_fail = None
        for tr in range(trials):
            x = [F.rand(rng) for _ in range(a)]
            y = [F.rand(rng) for _ in range(b)]
            z = [F.rand(rng) for _ in range(c)]
            P: Laurent = {}
            for u, v, w in terms:
                pu: Laurent = {}
                for i, lp in u.items():
                    lp_add_into(pu, lp_scale(lp, x[i], F), F, None)
                pv: Laurent = {}
                for j, lp in v.items():
                    lp_add_into(pv, lp_scale(lp, y[j], F), F, None)
                pw: Laurent = {}
                for k, lp in w.items():
                    lp_add_into(pw, lp_scale(lp, z[k], F), F, None)
                wmin = lp_min_exp(pw) if pw else 0
                lp_add_into(P, lp_mul(lp_mul(pu, pv, F, h - wmin), pw, F, h), F, h)
            tval = F.zero()
            for (i, j, k), cf in target.items():
                tval = F.add(tval, F.mul(F.mul(cf, x[i]), F.mul(y[j], z[k])))
            bad = [e for e, cf in P.items() if e < h and not F.is_zero(cf)]
            if bad or P.get(h, F.zero()) != tval:
                first_fail = {"trial": tr, "low_degrees_nonzero": sorted(bad),
                              "coefficient_h": str(P.get(h, F.zero())), "target_value": str(tval)}
                break
        dt = time.perf_counter() - t0
        p = F.p
        return {"mode": "sz", "status": "PASS" if first_fail is None else "FAIL", "seconds": round(dt, 4),
                "trials": trials if first_fail is None else first_fail["trial"] + 1, "prime": p,
                "error_bound_if_wrong": f"(3/{p})^{trials} = {(3 / p) ** trials:.3e}",
                "first_failure": first_fail}

    def summary(self) -> dict:
        min_e = min((lp_min_exp(lp) for u, v, w in self.terms for vec in (u, v, w) for lp in vec.values()), default=None)
        max_e = max((lp_max_exp(lp) for u, v, w in self.terms for vec in (u, v, w) for lp in vec.values()), default=None)
        d = {"name": self.name, "field": repr(self.F), "dims": list(self.dims), "h": self.h, "type": self.type,
             "rank_one_terms": len(self.terms), "target_monomials": len(self.target),
             "entry_exponent_window": [min_e, max_e]}
        if self.source_monomials is not None:
            d["source_monomials"] = self.source_monomials
            d["claimed_source_border_rank"] = self.raw.get("claimed_source_border_rank")
        return d


# ---------------------------------------------------------------------------
# Composition: degeneration (A(t),B(t),C(t)) of S  o  border-rank certificate of S
# ---------------------------------------------------------------------------
def compose(top: dict, source_cert: dict, N: Optional[int] = None, name: Optional[str] = None) -> dict:
    """Return a single-parameter 'terms' certificate for the target of `top`.

    top: a degeneration certificate (type "degeneration") for target T with source S and order h_t.
    source_cert: a terms certificate for S with order h_s, parameter s.
    Substituting s = t^N with N > h_t - 3*m, where m is the smallest exponent appearing in A, B, C,
    makes every error term of order strictly larger than N*h_s + h_t.
    """
    F = Field(None if top.get("field", "Q") == "Q" else int(top["field"]))
    if source_cert.get("field", "Q") != top.get("field", "Q"):
        raise ValueError("top and source certificates must be over the same field")
    S_top, sdims = tensor_from_spec(top["source"], F)
    S_src, sdims2 = tensor_from_spec(source_cert["target"], F)
    if tuple(sdims) != tuple(sdims2) or S_top != S_src:
        raise ValueError("the source of the degeneration and the target of the source certificate differ")
    A = {int(c): vec_parse(v, F) for c, v in top["maps"]["A"].items()}
    B = {int(c): vec_parse(v, F) for c, v in top["maps"]["B"].items()}
    C = {int(c): vec_parse(v, F) for c, v in top["maps"]["C"].items()}
    h_t, h_s = int(top["h"]), int(source_cert["h"])
    exps = [e for M in (A, B, C) for col in M.values() for lp in col.values() for e in lp]
    m = min(exps) if exps else 0
    if N is None:
        N = max(1, h_t - 3 * m + 1)
        # also exceed the full top window so every bidegree maps to a distinct exponent (Sun's convention)
        N = max(N, (max(exps) if exps else 0) - 3 * m + 1)

    def apply(M: Dict[int, Vec], vec: Vec) -> Vec:
        out: Vec = {}
        for src_idx, lp_s in vec.items():
            lp_t = lp_subst_power(lp_s, N)
            col = M.get(src_idx)
            if not col:
                continue
            for tgt_idx, lp_col in col.items():
                prod = lp_mul(lp_col, lp_t, F, None)
                cur = out.setdefault(tgt_idx, {})
                lp_add_into(cur, prod, F, None)
                if not cur:
                    del out[tgt_idx]
        return out

    terms = []
    for t in source_cert["terms"]:
        u, v, w = vec_parse(t["u"], F), vec_parse(t["v"], F), vec_parse(t["w"], F)
        terms.append({"u": vec_to_json(apply(A, u), F), "v": vec_to_json(apply(B, v), F), "w": vec_to_json(apply(C, w), F)})
    return {
        "format": "border-rank-certificate-v1",
        "name": name or f"{top.get('name','top')} o {source_cert.get('name','source')} (s=t^{N})",
        "field": top.get("field", "Q"),
        "dims": top["dims"],
        "h": N * h_s + h_t,
        "target": top["target"],
        "type": "terms",
        "terms": terms,
        "notes": f"composed: top order h_t={h_t}, source order h_s={h_s}, substitution s=t^{N}; "
                 f"terms = border-rank budget of the source = {len(terms)}",
    }


# ---------------------------------------------------------------------------
# Convenience builders (used by the test suite and by other scripts)
# ---------------------------------------------------------------------------
def make_cert(name: str, field, dims, h: int, target: dict, terms: list, notes: str = "") -> dict:
    return {"format": "border-rank-certificate-v1", "name": name, "field": field, "dims": list(dims), "h": h,
            "target": target, "type": "terms", "terms": terms, "notes": notes}


def lin(*pairs) -> dict:
    """lin((idx, laurent), ...) -> sparse vector JSON. laurent: number or list of [exp, coef]."""
    out = {}
    for idx, lp in pairs:
        out[str(idx)] = lp
    return out


def mono(exp: int, coef=1) -> list:
    return [[exp, coef]]


def verify_certificate(cert: dict, mode: str = "both", trials: int = 8, seed: int = 1,
                       max_exact_ops: Optional[int] = None) -> dict:
    c = Certificate(cert)
    out = {"summary": c.summary()}
    if mode in ("exact", "both"):
        out["exact"] = c.verify_exact(max_ops=max_exact_ops)
    if mode in ("sz", "both"):
        out["sz"] = c.verify_sz(trials=trials, seed=seed)
    statuses = [out[k]["status"] for k in ("exact", "sz") if k in out]
    out["status"] = "FAIL" if "FAIL" in statuses else ("PASS" if "PASS" in statuses else "SKIPPED")
    return out


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def _main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("verify", help="verify a certificate JSON file")
    v.add_argument("cert")
    v.add_argument("--mode", choices=["exact", "sz", "both"], default="both")
    v.add_argument("--trials", type=int, default=8)
    v.add_argument("--seed", type=int, default=1)
    v.add_argument("--max-exact-ops", type=int, default=None)
    v.add_argument("--json-out", default=None)
    c = sub.add_parser("compose", help="compose a degeneration with a border-rank certificate of its source")
    c.add_argument("top")
    c.add_argument("source")
    c.add_argument("out")
    c.add_argument("--N", type=int, default=None)
    args = ap.parse_args(argv)
    if args.cmd == "verify":
        with open(args.cert, encoding="utf-8") as fh:
            cert = json.load(fh)
        res = verify_certificate(cert, mode=args.mode, trials=args.trials, seed=args.seed, max_exact_ops=args.max_exact_ops)
        print(json.dumps(res, indent=2, default=str))
        if args.json_out:
            with open(args.json_out, "w", encoding="utf-8") as fh:
                json.dump(res, fh, indent=2, default=str)
        return 0 if res["status"] == "PASS" else 1
    if args.cmd == "compose":
        with open(args.top, encoding="utf-8") as fh:
            top = json.load(fh)
        with open(args.source, encoding="utf-8") as fh:
            src = json.load(fh)
        out = compose(top, src, N=args.N)
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump(out, fh, indent=1)
        print(f"wrote {args.out}: {len(out['terms'])} terms, h = {out['h']}")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(_main())
