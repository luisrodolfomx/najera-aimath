#!/usr/bin/env python3
"""
run_tests.py -- builds the test certificates, verifies them with
border_rank_verifier.py (exact and Schwartz-Zippel), writes the JSON files
to ../data/certificates/ and a results table to ../data/test_results.md.

Classical certificates:
  strassen_2x2            rank 7 of <2,2,2>, h = 0 (Strassen 1969)
  w_tensor                border rank 2 of W = x_inf y0 z0 + x0 y_inf z0 + x0 y0 z_inf, h = 1
  bclr_partial_2x2        border rank 5 of the 2x2 product with output z22 omitted, h = 1
                          (Bini, Capovani, Lotti, Romani 1979; products as printed in Blaeser 2013, Sec. 6)
  schoenhage_313_141      border rank 10 of <3,1,3> + <1,4,1>, h = 2 (Schoenhage 1981; Blaeser 2013, Sec. 7)
  cw_big_q3               border rank 5 of the big Coppersmith-Winograd tensor C_3, h = 2
                          (classical; the formula is Sun's Lemma 2.2 with q = 3)
  cw_big_q2               border rank 4 of C_2, h = 2 (Sun's Lemma 2.4, characteristic not 2 or 3)
Sun's explicit local pieces (arXiv:2610.13971v1):
  sun_lemma_7_1           A_can = degeneration of D_4 (four terms, h = 0)
  sun_lemma_9_1           the source-resolved active lift (four terms, h = 0)
  sun_lemma_6_2           the five-empty C_3 module (degeneration of 5 C_3 to the tensor (6.6), h = 0)
  sun_lemma_6_2_composed  the same composed with five copies of the C_3 certificate: 25 terms, one parameter
Negative controls:
  strassen_2x2_broken     one sign flipped: must FAIL at degree 0
  cw_big_q3_broken        wrong scalar in the last product: must FAIL at degree 1
"""
from __future__ import annotations

import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import border_rank_verifier as brv  # noqa: E402

DATA = os.path.join(HERE, "..", "data")
CERTS = os.path.join(DATA, "certificates")
os.makedirs(CERTS, exist_ok=True)


def T(e, c=1):
    """monomial c * t^e as a Laurent list"""
    return [[e, c]]


def P(*pairs):
    """Laurent polynomial from (exp, coef) pairs"""
    return [[e, c] for e, c in pairs]


# ---------------------------------------------------------------- indexing helpers for <n,m,p>
def mm_idx(n, m, p):
    xa = lambda i, j: (i - 1) * m + (j - 1)
    yb = lambda j, k: (j - 1) * p + (k - 1)
    zc = lambda i, k: (k - 1) * n + (i - 1)
    return xa, yb, zc


# ---------------------------------------------------------------- Strassen
def strassen():
    xa, yb, zc = mm_idx(2, 2, 2)
    L = brv.lin
    terms = [
        {"u": L((xa(1, 1), 1), (xa(2, 2), 1)), "v": L((yb(1, 1), 1), (yb(2, 2), 1)), "w": L((zc(1, 1), 1), (zc(2, 2), 1))},
        {"u": L((xa(2, 1), 1), (xa(2, 2), 1)), "v": L((yb(1, 1), 1)), "w": L((zc(2, 1), 1), (zc(2, 2), -1))},
        {"u": L((xa(1, 1), 1)), "v": L((yb(1, 2), 1), (yb(2, 2), -1)), "w": L((zc(1, 2), 1), (zc(2, 2), 1))},
        {"u": L((xa(2, 2), 1)), "v": L((yb(2, 1), 1), (yb(1, 1), -1)), "w": L((zc(1, 1), 1), (zc(2, 1), 1))},
        {"u": L((xa(1, 1), 1), (xa(1, 2), 1)), "v": L((yb(2, 2), 1)), "w": L((zc(1, 1), -1), (zc(1, 2), 1))},
        {"u": L((xa(2, 1), 1), (xa(1, 1), -1)), "v": L((yb(1, 1), 1), (yb(1, 2), 1)), "w": L((zc(2, 2), 1))},
        {"u": L((xa(1, 2), 1), (xa(2, 2), -1)), "v": L((yb(2, 1), 1), (yb(2, 2), 1)), "w": L((zc(1, 1), 1))},
    ]
    return brv.make_cert("strassen_2x2", "Q", (4, 4, 4), 0, {"type": "matmul", "shape": [2, 2, 2]}, terms,
                         "Strassen 1969: exact rank-7 algorithm, h = 0.")


def strassen_broken():
    c = strassen()
    c["name"] = "strassen_2x2_broken"
    c["terms"][6]["w"] = brv.lin((0, -1))  # flip the sign of M7's contribution to c11
    c["notes"] = "negative control: sign of M7 in c11 flipped; must FAIL"
    return c


# ---------------------------------------------------------------- W tensor
def w_tensor():
    terms = [
        {"u": {"0": 1, "1": T(1)}, "v": {"0": 1, "1": T(1)}, "w": {"0": 1, "1": T(1)}},
        {"u": {"0": -1}, "v": {"0": 1}, "w": {"0": 1}},
    ]
    return brv.make_cert("w_tensor", "Q", (2, 2, 2), 1, {"type": "W"}, terms,
                         "(x0+t x_inf)(y0+t y_inf)(z0+t z_inf) - x0 y0 z0 = t W + O(t^2).")


# ---------------------------------------------------------------- BCLR
def bclr():
    xa, yb, zc = mm_idx(2, 2, 2)
    L = brv.lin
    full, dims = brv.tensor_from_spec({"type": "matmul", "shape": [2, 2, 2]}, brv.Field(None))
    entries = [[i, j, k, 1] for (i, j, k) in full if k != zc(2, 2)]
    target = {"type": "sparse", "dims": [4, 4, 4], "entries": entries}
    terms = [
        {"u": L((xa(1, 2), 1), (xa(2, 2), T(1))), "v": L((yb(2, 1), 1)), "w": L((zc(1, 1), T(1)), (zc(2, 1), 1))},
        {"u": L((xa(1, 1), 1)), "v": L((yb(1, 1), 1), (yb(1, 2), T(1))), "w": L((zc(1, 1), T(1)), (zc(1, 2), 1))},
        {"u": L((xa(1, 2), 1)), "v": L((yb(1, 1), 1), (yb(2, 1), 1), (yb(2, 2), T(1))), "w": L((zc(2, 1), -1))},
        {"u": L((xa(1, 1), 1), (xa(1, 2), 1), (xa(2, 1), T(1))), "v": L((yb(1, 1), 1)), "w": L((zc(1, 2), -1))},
        {"u": L((xa(1, 2), 1), (xa(2, 1), T(1))), "v": L((yb(1, 1), 1), (yb(2, 2), T(1))), "w": L((zc(1, 2), 1), (zc(2, 1), 1))},
    ]
    return brv.make_cert("bclr_partial_2x2", "Q", (4, 4, 4), 1, target, terms,
                         "Bini-Capovani-Lotti-Romani 1979 (as printed in Blaeser 2013, Section 6): five products "
                         "approximate z11, z12, z21 of a 2x2 product; z11 = p1+p2+O(t), t z12 = p2-p4+p5+O(t^2), "
                         "t z21 = p1-p3+p5+O(t^2). Target: <2,2,2> with the z22 terms removed; h = 1.")


# ---------------------------------------------------------------- Schoenhage <3,1,3> + <1,4,1>
def schoenhage():
    # X: a1..a3 -> 0..2, u1..u4 -> 3..6 ; Y: b1..b3 -> 0..2, v1..v4 -> 3..6 ; Z: z_ik -> k*3+i (0-based), w -> 9
    a = lambda i: i - 1
    u = lambda l: 2 + l
    b = lambda j: j - 1
    v = lambda l: 2 + l
    z = lambda i, k: (k - 1) * 3 + (i - 1)
    W0 = 9
    L = brv.lin
    # U_{ik}, V_{ik} as sparse (index -> coef) following Blaeser's products p1..p8
    U = {(1, 1): {u(1): 1}, (1, 2): {u(2): 1}, (2, 1): {u(3): 1}, (2, 2): {u(4): 1},
         (3, 1): {u(1): -1, u(3): -1}, (3, 2): {u(2): -1, u(4): -1}, (1, 3): {}, (2, 3): {}, (3, 3): {}}
    V = {(1, 1): {v(1): 1}, (1, 2): {v(2): 1}, (2, 1): {v(3): 1}, (2, 2): {v(4): 1},
         (1, 3): {v(1): -1, v(2): -1}, (2, 3): {v(3): -1, v(4): -1}, (3, 1): {}, (3, 2): {}, (3, 3): {}}
    terms = []
    for i in (1, 2, 3):
        for k in (1, 2, 3):
            uu = {str(a(i)): 1}
            for idx, c in U[(i, k)].items():
                uu[str(idx)] = T(1, c)
            vv = {str(b(k)): 1}
            for idx, c in V[(i, k)].items():
                vv[str(idx)] = T(1, c)
            ww = {str(W0): 1, str(z(i, k)): T(2)}
            terms.append({"u": uu, "v": vv, "w": ww})
    terms.append({"u": L((a(1), -1), (a(2), -1), (a(3), -1)), "v": L((b(1), 1), (b(2), 1), (b(3), 1)), "w": L((W0, 1))})
    target = {"type": "dsum", "summands": [{"type": "matmul", "shape": [3, 1, 3]}, {"type": "matmul", "shape": [1, 4, 1]}]}
    return brv.make_cert("schoenhage_313_141", "Q", (7, 7, 10), 2, target, terms,
                         "Schoenhage 1981: ten products approximate <3,1,3> + <1,4,1> (rank 13); products as in "
                         "Blaeser 2013, Section 7, written as (a_i + t U_ik)(b_k + t V_ik)(w + t^2 z_ik) minus (sum a)(sum b) w; h = 2.")


# ---------------------------------------------------------------- big Coppersmith-Winograd C_q (Sun Lemma 2.2)
def cw_big(q: int, broken: bool = False):
    inf = q + 1
    sat = list(range(1, q + 1))
    one_over_qm2 = f"1/{q-2}"
    terms = []
    for i in sat:
        terms.append({"u": {"0": 1, str(i): T(1)}, "v": {"0": 1, str(i): T(1)}, "w": {"0": 1, str(i): T(1)}})
    mid_u = {"0": one_over_qm2, str(inf): T(2, f"{q-2}/{q-2}")}
    for i in sat:
        mid_u[str(i)] = T(1, one_over_qm2)
    side = {"0": 1, str(inf): T(2, q - 2)}
    for i in sat:
        side[str(i)] = T(1)
    terms.append({"u": mid_u, "v": dict(side), "w": dict(side)})
    scal = f"-{(q-1)**2}/{q-2}" if not broken else f"-{(q-1)**2 - 1}/{q-2}"
    last_u = {"0": scal}
    for i in sat:
        last_u[str(i)] = T(1, f"-{(q-1)**2}/{(q-2)*(q-1)}" if not broken else f"-{(q-1)**2-1}/{(q-2)*(q-1)}")
    last_side = {"0": 1}
    for i in sat:
        last_side[str(i)] = T(1, f"1/{q-1}")
    terms.append({"u": last_u, "v": dict(last_side), "w": dict(last_side)})
    name = f"cw_big_q{q}" + ("_broken" if broken else "")
    return brv.make_cert(name, "Q", (q + 2, q + 2, q + 2), 2, {"type": "CW", "q": q}, terms,
                         f"Big Coppersmith-Winograd tensor C_{q}: q+2 = {q+2} products, [s^2] = C_q (Sun, Lemma 2.2, formula (2.4)); "
                         "needs q-1 and q-2 invertible." + (" NEGATIVE CONTROL: wrong scalar, must FAIL." if broken else ""))


def cw_big_q2():
    # Sun Lemma 2.4, generic characteristic (not 2, not 3)
    inf = 3
    terms = []
    for i in (1, 2):
        terms.append({"u": {"0": 1, str(i): T(1)}, "v": {"0": 1, str(i): T(1)}, "w": {"0": 1, str(i): T(1)}})
    mid = {"0": 1, "1": T(1, 2), "2": T(1, 2), str(inf): T(2, 4)}
    mid_u = {"0": "1/4", "1": T(1, "1/2"), "2": T(1, "1/2"), str(inf): T(2, 1)}
    terms.append({"u": mid_u, "v": dict(mid), "w": dict(mid)})
    last = {"0": 1, "1": T(1, "2/3"), "2": T(1, "2/3")}
    last_u = {"0": "-9/4", "1": T(1, "-3/2"), "2": T(1, "-3/2")}
    terms.append({"u": last_u, "v": dict(last), "w": dict(last)})
    return brv.make_cert("cw_big_q2", "Q", (4, 4, 4), 2, {"type": "CW", "q": 2}, terms,
                         "C_2 with four products (Sun, Lemma 2.4, first display); valid when 2 and 3 are invertible.")


# ---------------------------------------------------------------- Sun Lemma 7.1
def sun_lemma_7_1():
    # X: x1..x4 -> 0..3 ; Y: y1..y4 -> 0..3 ; Z: z0,z1,z2 -> 0,1,2
    target = {"type": "sparse", "dims": [4, 4, 3],
              "entries": [[0, 0, 0, 1], [1, 1, 0, 1], [2, 2, 0, 1], [3, 3, 0, 1], [1, 0, 1, 1], [3, 3, 2, 1]]}
    terms = [
        {"u": {"0": T(1, -1), "1": 1}, "v": {"0": T(-1, -1)}, "w": {"0": 1}},
        {"u": {"1": 1}, "v": {"0": T(-1), "1": 1}, "w": {"0": 1, "1": T(1)}},
        {"u": {"2": 1}, "v": {"2": 1}, "w": {"0": 1}},
        {"u": {"3": 1}, "v": {"3": 1}, "w": {"0": 1, "2": 1}},
    ]
    return brv.make_cert("sun_lemma_7_1", "Q", (4, 4, 3), 0, target, terms,
                         "Sun, Lemma 7.1, formula (7.3): R_t = A_can + t x2 y2 z1 with four rank-one Laurent terms; "
                         "A_can = z0(x1y1+x2y2+x3y3+x4y4) + z1 x2 y1 + z2 x4 y4. Border rank of A_can <= 4.")


# ---------------------------------------------------------------- Sun Lemma 9.1
def sun_lemma_9_1():
    # X: a,b,c,eX -> 0..3 ; Y: u,v,w,eY -> 0..3 ; Z: z,s,r,eZ -> 0..3
    target = {"type": "sparse", "dims": [4, 4, 4],
              "entries": [[0, 0, 0, 1], [1, 1, 0, 1], [1, 0, 1, 1], [2, 2, 2, 1], [3, 3, 3, 1]]}
    terms = [
        {"u": {"1": T(-1), "0": 1}, "v": {"0": 1, "1": T(1)}, "w": {"0": 1, "1": T(1)}},
        {"u": {"1": T(-1, -1)}, "v": {"0": 1}, "w": {"0": 1}},
        {"u": {"2": 1}, "v": {"2": 1}, "w": {"2": 1}},
        {"u": {"3": 1}, "v": {"3": 1}, "w": {"3": 1}},
    ]
    return brv.make_cert("sun_lemma_9_1", "Q", (4, 4, 4), 0, target, terms,
                         "Sun, Lemma 9.1, formula (9.4): t^-1(b+ta)(u+tv)(z+ts) - t^-1 buz + cwr + eX eY eZ "
                         "= (auz+bvz+bus+cwr+eXeYeZ) + O(t).")


# ---------------------------------------------------------------- Sun Lemma 6.2 (five-empty module)
# Matrices B (7x10), D (7x10), c (10) and J10 as printed in Section 6.5 / Appendix A.7
B_MAT = [
    [0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    [2, 0, 0, 0, 0, -1, 1, 0, 0, 0],
    [2, 0, 0, 0, 0, -1, 0, 1, 0, 0],
    [2, 0, 0, 0, 0, -1, 0, 0, 1, 0],
    [2, 0, 0, 0, 0, -1, 0, 0, 0, 1],
]
D_MAT = [
    [0, 0, 0, 0, 0, 0, 1, 0, 0, -1],
    [0, 0, 0, 0, 0, 0, 0, 1, 0, -1],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, -1],
    [0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    ["-1/2", -1, -1, -1, 0, "1/4", 0, 0, 0, "-1/4"],
]
C_VEC = [1, 0, 0, 0, 0, "1/2", 0, 0, 0, "-1/2"]


def sun_lemma_6_2_degeneration():
    # source: five copies of C_3, coordinates 5(j-1) + {0: x0, 1..3: satellites, 4: inf}
    src = {"type": "dsum", "summands": [{"type": "CW", "q": 3}] * 5}
    # target coordinates
    XBAR, Pa, XS = 0, (lambda a: a), (lambda i: 7 + i)            # X: Xbar=0, P_1..P_7 = 1..7, X^sh_1..15 = 8..22
    YBAR, UU, Qa, YS = 0, 1, (lambda a: 1 + a), (lambda i: 8 + i)  # Y: Ybar=0, U=1, Q_1..Q_7 = 2..8, Y^sh = 9..23
    ZBAR, VV, ZS = 0, 1, (lambda i: 1 + i)                         # Z: Zbar=0, V=1, Z^sh_1..15 = 2..16
    dims = (23, 24, 17)
    A, Bm, Cm = {}, {}, {}
    for j in range(1, 6):
        base = 5 * (j - 1)
        # x0^(j) -> t^-2 Xbar + t sum_a B[a][j-1] P_a ; x_inf^(j) -> t sum_a B[a][5+j-1] P_a
        col = {str(XBAR): T(-2)}
        for a in range(7):
            if B_MAT[a][j - 1] != 0:
                col[str(Pa(a + 1))] = T(1, B_MAT[a][j - 1])
        A[str(base + 0)] = col
        col = {}
        for a in range(7):
            if B_MAT[a][5 + j - 1] != 0:
                col[str(Pa(a + 1))] = T(1, B_MAT[a][5 + j - 1])
        A[str(base + 4)] = col
        # y0^(j) -> t^-2 Ybar + t (c_j U + sum_a D[a][j-1] Q_a) ; y_inf^(j) -> t (c_{5+j} U + sum_a D[a][5+j-1] Q_a)
        col = {str(YBAR): T(-2)}
        if C_VEC[j - 1] != 0:
            col[str(UU)] = T(1, C_VEC[j - 1])
        for a in range(7):
            if D_MAT[a][j - 1] != 0:
                col[str(Qa(a + 1))] = T(1, D_MAT[a][j - 1])
        Bm[str(base + 0)] = col
        col = {}
        if C_VEC[5 + j - 1] != 0:
            col[str(UU)] = T(1, C_VEC[5 + j - 1])
        for a in range(7):
            if D_MAT[a][5 + j - 1] != 0:
                col[str(Qa(a + 1))] = T(1, D_MAT[a][5 + j - 1])
        Bm[str(base + 4)] = col
        # z0^(j) -> t^-2 Zbar + t c_j V ; z_inf^(j) -> t c_{5+j} V + delta_{j1} t^4 Zbar
        col = {str(ZBAR): T(-2)}
        if C_VEC[j - 1] != 0:
            col[str(VV)] = T(1, C_VEC[j - 1])
        Cm[str(base + 0)] = col
        col = {}
        if C_VEC[5 + j - 1] != 0:
            col[str(VV)] = T(1, C_VEC[5 + j - 1])
        if j == 1:
            col[str(ZBAR)] = T(4)
        Cm[str(base + 4)] = col
        for i in (1, 2, 3):
            sh = 3 * (j - 1) + i
            A[str(base + i)] = {str(XS(sh)): T(1)}
            Bm[str(base + i)] = {str(YS(sh)): T(1)}
            Cm[str(base + i)] = {str(ZS(sh)): T(1)}
    entries = []
    for i in range(1, 16):
        entries.append([XBAR, YS(i), ZS(i), 1])
        entries.append([XS(i), YBAR, ZS(i), 1])
        entries.append([XS(i), YS(i), ZBAR, 1])
    entries.append([XBAR, UU, VV, 1])
    for a in range(1, 8):
        entries.append([Pa(a), Qa(a), ZBAR, 1])
    entries.append([XBAR, YBAR, ZBAR, 1])
    target = {"type": "sparse", "dims": list(dims), "entries": entries}
    return {"format": "border-rank-certificate-v1", "name": "sun_lemma_6_2", "field": "Q", "dims": list(dims), "h": 0,
            "target": target, "type": "degeneration", "source": src, "maps": {"A": A, "B": Bm, "C": Cm},
            "claimed_source_border_rank": 25,
            "notes": "Sun, Section 6.5 / Lemma 6.2 and Appendix A.7: literal maps of the five-empty C_3 module. "
                     "Target is the tensor (6.6): Xbar sum Y_i Z_i + Ybar sum X_i Z_i + Zbar sum X_i Y_i + Xbar U V + Zbar sum P_a Q_a + Xbar Ybar Zbar, "
                     "with no negative Laurent coefficient (h = 0)."}


def direct_sum_certificates(certs, name):
    """terms certificate for the direct sum of the targets, offsetting coordinates."""
    oa = ob = oc = 0
    terms = []
    summands = []
    for c in certs:
        for t in c["terms"]:
            terms.append({"u": {str(int(i) + oa): lp for i, lp in t["u"].items()},
                          "v": {str(int(i) + ob): lp for i, lp in t["v"].items()},
                          "w": {str(int(i) + oc): lp for i, lp in t["w"].items()}})
        summands.append(c["target"])
        oa, ob, oc = oa + c["dims"][0], ob + c["dims"][1], oc + c["dims"][2]
    hs = {c["h"] for c in certs}
    assert len(hs) == 1, "all summands must share the same order h"
    return brv.make_cert(name, certs[0]["field"], (oa, ob, oc), hs.pop(), {"type": "dsum", "summands": summands}, terms)


def main():
    certs = [strassen(), w_tensor(), bclr(), schoenhage(), cw_big(3), cw_big_q2(), sun_lemma_7_1(), sun_lemma_9_1(),
             sun_lemma_6_2_degeneration()]
    # composed five-empty module: degeneration o (five C_3 certificates), parameter s = t^N
    five_c3 = direct_sum_certificates([cw_big(3)] * 5, "five_copies_of_cw_big_q3")
    composed = brv.compose(sun_lemma_6_2_degeneration(), five_c3, name="sun_lemma_6_2_composed")
    certs += [five_c3, composed, strassen_broken(), cw_big(3, broken=True)]

    rows = []
    results = {}
    for cert in certs:
        path = os.path.join(CERTS, cert["name"] + ".json")
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(cert, fh, indent=1)
        res = brv.verify_certificate(cert, mode="both", trials=8, seed=20261213)
        # also check the rational certificates modulo 311 (Sun's reference field)
        c311 = json.loads(json.dumps(cert))
        c311["field"] = 311
        try:
            res311 = brv.verify_certificate(c311, mode="both", trials=8, seed=7)
            s311 = res311["status"]
        except Exception as exc:  # e.g. a denominator vanishing
            s311 = f"n/a ({exc})"
        results[cert["name"]] = {"Q": res, "F311": s311}
        ex, sz = res.get("exact", {}), res.get("sz", {})
        ff = ex.get("first_failure")
        rows.append((cert["name"], res["summary"]["dims"], res["summary"]["rank_one_terms"], res["summary"]["h"],
                     ex.get("status"), ex.get("seconds"), sz.get("status"), sz.get("seconds"), s311,
                     f"deg {ff['degree']} at {tuple(ff['index'])}: {ff['expected']}, got {ff['got']}" if ff else ""))
        print(f"{cert['name']:<28} exact={ex.get('status'):<5} sz={sz.get('status'):<5} F311={s311:<5} "
              f"terms={res['summary']['rank_one_terms']} h={res['summary']['h']} t_exact={ex.get('seconds')}s "
              + (f"FIRST FAILURE: {rows[-1][-1]}" if ff else ""))

    with open(os.path.join(DATA, "test_results.json"), "w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=1, default=str)
    lines = ["# Verifier test results", "",
             f"Generated by `code/run_tests.py` on {time.strftime('%Y-%m-%d %H:%M')} with Python {sys.version.split()[0]}, pure Python (no numpy).",
             "", "Exact = coefficient-wise check over Q (Fractions). SZ = Schwartz-Zippel, 8 random contractions modulo the prime 2^61-1 "
             "(error bound (3/p)^8 if the certificate were wrong). F_311 = both checks repeated with all coefficients reduced modulo 311, Sun's reference field.",
             "", "| certificate | dims | terms | h | exact | s | SZ | s | F_311 | first failure |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append("| " + " | ".join(str(x) for x in r) + " |")
    with open(os.path.join(DATA, "test_results.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("wrote", os.path.join(DATA, "test_results.md"))


if __name__ == "__main__":
    main()
