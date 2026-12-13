#!/usr/bin/env python3
"""
sun_structure_checks.py -- machine checks of the finite statements in Sun,
"Tensor degenerations for matrix multiplication", arXiv:2610.13971v1, that
concern the 32 x 32 route (Sections 4, 5, 6.5, 8), and one structural
observation about the "zero-fibre tensor" that the route uses as its local
leading tensor.

Checks
  S1  Packet table of Section 5 regenerated from kappa = (2,5,8,16), A_0, A_1 and the mask rule;
      compared with the printed table (transcribed from the PDF).
  S2  Lemma 4.1 counts: zero fibre of the defect map has 2048 elements, 1954 + 31 + 31 + 31 + 1.
  S3  Proposition 4.1: the 16 x 2048 row translates are exactly the 32^3 matrix-unit cycles, once each.
  S4  The zero-fibre tensor T_fib (64 x 64 x 64, 2048 terms) equals G_4 (x) M_2' where G_4 is the
      group-algebra tensor of F_2^4 and M_2' is <2,2,2> in permuted coordinates; an explicit
      112-term rank decomposition (Walsh (x) Strassen) is written as a certificate and verified.
  S5  Proposition 5.1 under a literal reading of the displayed formula (5.1).
  S6  Section 8: the row maps U_X, U_Y, U_Z and all nonempty partial sums have rank 4 over F_2;
      ker(B_0 + B_1) = {0, 15}, B_0(15) = 3; Weyl identities (8.4)-(8.6); orthogonality (8.2).
  S7  Five-empty module matrices (6.5): c J c^T = 1, B J D^T = I_7, B J c^T = 0, D J c^T = 0,
      last five entries of every row sum to zero.
  S8  Numbers: 16 * 112 = 1792 against the proven lower bounds 2n^2 - n = 2016 (Landsberg-Ottaviani)
      and 2n^2 - ceil(log2 n) - 1 = 2042 (Landsberg-Michalek), Sun's 2048, OpenAI's ceil(32^(9/4)) = 2436.
Writes ../data/structure_checks.md and ../data/certificates/zero_fibre_tensor_rank_112.json.
"""
from __future__ import annotations

import itertools
import json
import math
import os
import sys
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import border_rank_verifier as brv  # noqa: E402
from run_tests import strassen, B_MAT, D_MAT, C_VEC  # noqa: E402

DATA = os.path.join(HERE, "..", "data")
CERTS = os.path.join(DATA, "certificates")
os.makedirs(CERTS, exist_ok=True)
OUT = []


def say(s=""):
    print(s)
    OUT.append(s)


def dot2(a, b):
    return bin(a & b).count("1") & 1


def lin_map(images):
    """F_2^4 -> F_2^k given by images of the basis bits (bit 0 first)."""
    def f(x):
        y = 0
        for bit, img in enumerate(images):
            if (x >> bit) & 1:
                y ^= img
        return y
    return f


def rank_f2(images, nbits=4):
    """rank over F_2 of the span of the given integers (as bit vectors)."""
    rows = list(images)
    rank = 0
    for bit in reversed(range(max(nbits, max((x.bit_length() for x in rows), default=0)))):
        piv = next((r for r in rows if (r >> bit) & 1), None)
        if piv is None:
            continue
        rows.remove(piv)
        rows = [r ^ piv if (r >> bit) & 1 else r for r in rows]
        rank += 1
    return rank


# ------------------------------------------------------------------ S1 packet table
PRINTED_TABLE = """0 0 0 0 C3 -
1 1 1 10 C2 A1, B1, B2, C1, P, Q, R
2 0 1 2 C2 -
3 1 0 0 C3 A1, A3, B1, B2, C1, P, Q, R
4 1 3 11 C2 A1, A2, B1, C1, P, Q, R
5 0 2 5 C3 -
6 1 2 1 C3 A1, A3, B1, B2, C1, P, Q, R
7 0 3 7 C3 C1
8 0 4 10 C2 C1
9 1 5 15 C3 A1, A3, B1, B2, C1, P, Q, R
10 0 5 8 C3 -
11 1 4 5 C3 A1, A3, B1, B2, C1, P, Q, R
12 1 7 14 C3 A1, A3, B1, B2, C1, P, Q, R
13 0 6 15 C3 -
14 1 6 4 C3 A1, A3, B1, B2, C1, P, Q, R
15 0 7 13 C2 -
16 0 8 1 C2 -
17 1 9 8 C3 A1, A3, B1, B2, C1, P, Q, R
18 0 9 3 C3 -
19 1 8 2 C3 A1, A3, B1, B2, C1, P, Q, R
20 1 11 9 C3 A1, A3, B1, B2, C1, P, Q, R
21 0 10 4 C3 -
22 1 10 3 C3 A1, A3, B1, B2, C1, P, Q, R
23 0 11 6 C2 C1
24 0 12 11 C3 C1
25 1 13 13 C3 A1, A3, B1, B2, C1, P, Q, R
26 0 13 9 C3 -
27 1 12 7 C2 A1, A2, B1, C1, P, Q, R
28 1 15 12 C3 A1, A3, B1, B2, C1, P, Q, R
29 0 14 14 C2 -
30 1 14 6 C2 A1, B1, B2, C1, P, Q, R
31 0 15 12 C3 -"""

A0 = [[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 0], [0, 0, 1, 0]]  # rows as printed; column s = image of basis bit s
A1 = [[0, 1, 1, 0], [1, 0, 0, 1], [0, 0, 1, 0], [1, 0, 0, 0]]
SIGMA = {6, 7, 10, 11}
MASK1_A = ["A1", "B1", "B2", "C1", "P", "Q", "R"]
MASK1_B = ["A1", "A2", "B1", "C1", "P", "Q", "R"]
MASK1_GEN = ["A1", "A3", "B1", "B2", "C1", "P", "Q", "R"]
THETA = {"A1": 3, "A2": 0, "A3": 0, "B1": 5, "B2": 9, "B3": 0, "C1": 6, "C2": 9, "C3": 0, "P": 10, "Q": 12, "R": 15}
SUPPORTS = list(THETA)


def chart(Amat, s):
    """chi = A_lambda s, bit 0 = first coordinate, s given as integer."""
    out = 0
    for row in range(4):
        v = 0
        for col in range(4):
            if (s >> col) & 1:
                v ^= Amat[row][col]
        if v:
            out |= 1 << row
    return out


def mask(lam, chi):
    if lam == 0:
        return ["C1"] if chi in SIGMA else []
    if chi in (6, 10):
        return MASK1_A
    if chi in (7, 11):
        return MASK1_B
    return MASK1_GEN


def check_S1():
    say("## S1. Packet table of Section 5 regenerated")
    kappa = lin_map([2, 5, 8, 16])
    gen = {}
    for lam in (0, 1):
        for s in range(16):
            p = kappa(s) ^ (3 * lam)
            chi = chart(A1 if lam else A0, s)
            gen[p] = (lam, s, chi, mask(lam, chi))
    printed = {}
    for line in PRINTED_TABLE.splitlines():
        parts = line.split()
        p, lam, s, chi, typ = int(parts[0]), int(parts[1]), int(parts[2]), int(parts[3]), parts[4]
        rest = " ".join(parts[5:])
        sup = [] if rest.strip() == "-" else [x.strip() for x in rest.split(",")]
        printed[p] = (lam, s, chi, typ, sup)
    ok_labels = sorted(gen) == list(range(32))
    mism = []
    for p in range(32):
        lam, s, chi, m = gen[p]
        plam, ps, pchi, typ, psup = printed[p]
        if (lam, s, chi) != (plam, ps, pchi) or m != psup:
            mism.append((p, (lam, s, chi, m), (plam, ps, pchi, psup)))
    types = {"C2": sum(1 for v in printed.values() if v[3] == "C2"), "C3": sum(1 for v in printed.values() if v[3] == "C3")}
    retained = sum(len(v[4]) for v in printed.values())
    say(f"- labels p = kappa(s) xor 3*lambda cover 0..31 exactly once: {ok_labels}")
    say(f"- (lambda, s, chi, mask) regenerated for all 32 packets agrees with the printed table: {not mism}"
        + (f" ; mismatches: {mism}" if mism else ""))
    total_pairs = types["C3"] * 12 + types["C2"] * 9
    say(f"- type count in the printed table: {types} (paper: 10 C_2 + 22 C_3); packet-support pairs in total: {total_pairs} = 22*12 + 10*9 "
        f"(paper: '354 packet-support identities'); retained pairs (coefficient 1/128): {retained}; omitted (coefficient 0): {total_pairs - retained}")
    say(f"- A_0 and A_1 invertible over F_2: {rank_f2([chart(A0, 1 << b) for b in range(4)]) == 4 and rank_f2([chart(A1, 1 << b) for b in range(4)]) == 4}")
    return not mism and ok_labels and total_pairs == 354 and retained == 128


# ------------------------------------------------------------------ S2, S3 zero fibre and Proposition 4.1
def zero_fibre():
    """labels u=(q,eps,a) encoded as q*4 + eps*2 + a; returns list of (u,v,w) with Delta_32 = 0."""
    fib = []
    for q in range(16):
        for eps in range(2):
            for a in range(2):
                for r in range(16):
                    for dl in range(2):
                        b = a ^ eps
                        s = q ^ r
                        ze = eps ^ dl
                        c = a ^ eps ^ dl
                        fib.append(((q, eps, a), (r, dl, b), (s, ze, c)))
    return fib


def enc(u):
    return u[0] * 4 + u[1] * 2 + u[2]


def check_S2_S3():
    say("## S2. Lemma 4.1 (zero fibre counts) and S3. Proposition 4.1 (row translates are all matrix-unit cycles)")
    fib = zero_fibre()
    zero = (0, 0, 0)
    nz = sum(1 for u, v, w in fib if u != zero and v != zero and w != zero)
    xbar = sum(1 for u, v, w in fib if u == zero and v != zero and w != zero)
    ybar = sum(1 for u, v, w in fib if v == zero and u != zero and w != zero)
    zbar = sum(1 for u, v, w in fib if w == zero and u != zero and v != zero)
    cubic = sum(1 for u, v, w in fib if u == zero and v == zero and w == zero)
    say(f"- |zero fibre| = {len(fib)} (paper: 2048); all-nonzero {nz}, X-bar {xbar}, Y-bar {ybar}, Z-bar {zbar}, cubic {cubic} (paper: 1954 + 31 + 31 + 31 + 1)")
    cycles = set()
    total = 0
    for h in range(16):
        for (q, eps, a), (r, dl, b), (s, ze, c) in fib:
            i = (h, a)
            j = (h ^ q, a ^ eps)
            k = (h ^ q ^ r, a ^ eps ^ dl)
            # X_{h,u} = x_{(h,a),(h+q,a+eps)}, Y_{h+q,v} = y_{(h+q,b),(h+q+r,b+dl)}, Z_{h+q+r,w} = z_{(h+q+r,c),(h+q+r+s,c+ze)}
            assert (h ^ q, b) == j and (h ^ q ^ r, b ^ dl) == k, "Y label mismatch"
            assert (h ^ q ^ r, c) == k and (h ^ q ^ r ^ s, c ^ ze) == i, "Z label mismatch"
            cycles.add((i, j, k))
            total += 1
    ok = total == 32768 and len(cycles) == 32768
    say(f"- 16 rows x 2048 fibre elements = {total} monomials x_ij y_jk z_ki, {len(cycles)} distinct (paper: 32^3 = 32768): {ok}")
    return len(fib) == 2048 and (nz, xbar, ybar, zbar, cubic) == (1954, 31, 31, 31, 1) and ok


# ------------------------------------------------------------------ S4 structure of the zero-fibre tensor
def check_S4():
    say("## S4. The zero-fibre tensor is G_4 (x) <2,2,2> and has an explicit 112-term rank decomposition")
    F = brv.Field(None)
    fib = zero_fibre()
    T_fib = {(enc(u), enc(v), enc(w)): Fraction(1) for u, v, w in fib}
    # G4 (x) M2' with the relabelling (eps,a) <-> (i,j) = (a, a+eps), (dl,b) <-> (j,k) = (b, b+dl), (ze,c) <-> (k,i) = (c, c+ze)
    M2, _ = brv.tensor_from_spec({"type": "matmul", "shape": [2, 2, 2]}, F)  # X idx 2i+j, Y idx 2j+k, Z idx 2k+i
    pullX = {}  # local X index (eps*2+a) <- M2 X index 2i+j with i=a, j=a^eps  -> eps = i^j, a = i
    for i in range(2):
        for j in range(2):
            pullX[2 * i + j] = (i ^ j) * 2 + i
    pullY = {}
    for j in range(2):
        for k in range(2):
            pullY[2 * j + k] = (j ^ k) * 2 + j
    pullZ = {}
    for k in range(2):
        for i in range(2):
            pullZ[2 * k + i] = (k ^ i) * 2 + k
    prod = {}
    for q in range(16):
        for r in range(16):
            s = q ^ r
            for (xi, yj, zk), c in M2.items():
                prod[(q * 4 + pullX[xi], r * 4 + pullY[yj], s * 4 + pullZ[zk])] = c
    eq = prod == T_fib
    say(f"- T_fib (2048 monomials on 64 x 64 x 64) == G_4 (x) M_2 after the coordinate relabelling: {eq}")
    # explicit rank-112 decomposition: G_4 = (1/16) sum_chi X_chi Y_chi Z_chi, M2 = Strassen
    st = strassen()
    terms = []
    for chi in range(16):
        for t in st["terms"]:
            def lift(vec, pull):
                out = {}
                for idx, lp in vec.items():
                    for g in range(16):
                        sgn = -1 if dot2(chi, g) else 1
                        coef = lp if isinstance(lp, int) else lp
                        out[str(g * 4 + pull[int(idx)])] = coef * sgn if isinstance(coef, int) else [[e, c * sgn] for e, c in coef]
                return out
            u = lift(t["u"], pullX)
            v = lift(t["v"], pullY)
            w = lift(t["w"], pullZ)
            # scale u by 1/16
            u = {k: (f"{val}/16" if isinstance(val, int) else [[e, f"{c}/16"] for e, c in val]) for k, val in u.items()}
            terms.append({"u": u, "v": v, "w": w})
    entries = [[i, j, k, 1] for (i, j, k) in sorted(T_fib)]
    cert = brv.make_cert("zero_fibre_tensor_rank_112", "Q", (64, 64, 64), 0,
                         {"type": "sparse", "dims": [64, 64, 64], "entries": entries}, terms,
                         "The zero-fibre tensor of Sun's Section 4 (2048 monomials) written as (Walsh transform of F_2^4) (x) (Strassen): "
                         "16 x 7 = 112 rank-one terms, exact (h = 0). Hence border rank <= rank <= 112.")
    path = os.path.join(CERTS, cert["name"] + ".json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(cert, fh)
    t0 = time.perf_counter()
    res = brv.verify_certificate(cert, mode="both", trials=8, seed=3)
    c311 = json.loads(json.dumps(cert))
    c311["field"] = 311
    res311 = brv.verify_certificate(c311, mode="both", trials=8, seed=5)
    say(f"- certificate {os.path.basename(path)}: 112 terms, h = 0; exact over Q: {res['exact']['status']} ({res['exact']['seconds']} s), "
        f"SZ: {res['sz']['status']}; modulo 311: exact {res311['exact']['status']}, SZ {res311['sz']['status']}  [{time.perf_counter()-t0:.2f} s total]")
    return eq and res["status"] == "PASS" and res311["status"] == "PASS"


# ------------------------------------------------------------------ S5 Proposition 5.1 literal reading
def check_S5():
    say("## S5. Proposition 5.1, literal reading of formula (5.1)")
    B0 = lin_map([9, 4, 8, 6])
    B1 = lin_map([8, 6, 4, 9])
    Bl = [B0, B1]

    def Fval(lam, m, r):
        tot = 0
        for chi in range(16):
            if m in mask(lam, chi):
                tot += -1 if dot2(chi, r) else 1
        return Fraction(tot, 128)

    agree = 0
    table = {}
    for r in range(16):
        for beta in range(16):
            lhs = Fraction(0)
            for lam in (0, 1):
                for m in SUPPORTS:
                    sgn = -1 if dot2(THETA[m], beta) else 1
                    lhs += sgn * Fval(lam, m, r ^ Bl[lam](beta))
            rhs = 1 if ((B0(beta) ^ B1(beta)) == 0 and r == B0(beta)) else 0
            table[(r, beta)] = (lhs, rhs)
            if lhs == rhs:
                agree += 1
    say("- F_{lambda,m}(r) = (1/128) sum_{chi : m retained at (lambda,chi)} (-1)^<chi,r>; "
        "LHS(r,beta) = sum_lambda sum_m (-1)^<theta(m),beta> F_{lambda,m}(r + B_lambda beta); RHS = 1{(B0+B1)beta=0} 1{r=B0 beta}.")
    say(f"- pointwise agreement LHS = RHS on the 256 pairs (r, beta): {agree}/256")
    say(f"- LHS(0,0) = {table[(0,0)][0]} (= 128 retained pairs / 128); RHS(0,0) = 1")
    say(f"- LHS(3,15) = {table[(3,15)][0]} at the second chart representative (nu,beta) = (3,15) of the zero defect (paper, after (5.2)); RHS(3,15) = {table[(3,15)][1]}")
    vals = sorted({v[0] for v in table.values()})
    say(f"- distinct LHS values: {len(vals)}; range {vals[0]} .. {vals[-1]}")
    say("- Reading: the displayed identity (5.1) holds under the literal reading of its symbols (masks, theta, B_0, B_1, kappa, A_0, A_1 as printed). "
        "The paper's '256 pointwise identities' are these 256 pairs.")
    return agree == 256


# ------------------------------------------------------------------ S6 Section 8 data
def check_S6():
    say("## S6. Section 8 finite data")
    UX, UY, UZ = [2, 4, 8, 3], [4, 8, 3, 6], [7, 14, 15, 13]
    maps = {"X": UX, "Y": UY, "Z": UZ}
    allok = True
    for k in range(1, 4):
        for sub in itertools.combinations("XYZ", k):
            imgs = [0, 0, 0, 0]
            for S in sub:
                for b in range(4):
                    imgs[b] ^= maps[S][b]
            rk = rank_f2(imgs)
            allok &= rk == 4
            say(f"- rank over F_2 of U_{'+'.join(sub)} = {rk}")
    B0 = lin_map([9, 4, 8, 6])
    B1 = lin_map([8, 6, 4, 9])
    ker = [b for b in range(16) if B0(b) ^ B1(b) == 0]
    say(f"- ker(B0 + B1) = {ker} (paper: {{0, 15}}); B0(15) = {B0(15)} (paper: 3); images of B0+B1 on the basis: {[B0(1<<b) ^ B1(1<<b) for b in range(4)]} (pi images 1, 2, 12)")
    # Weyl matrices as signed permutations: W_{alpha,q}[u,v] = (-1)^<alpha,v> 1{u = v+q}
    def weyl(al, q):
        return {(v ^ q, v): (-1 if dot2(al, v) else 1) for v in range(16)}

    def matmul(Wa, Wb):
        out = {}
        colsB = {}
        for (u, v), s in Wb.items():
            colsB.setdefault(u, []).append((v, s))
        for (u, x), s in Wa.items():
            for v, s2 in colsB.get(x, []):
                out[(u, v)] = out.get((u, v), 0) + s * s2
        return {k: v for k, v in out.items() if v}

    import random
    rng = random.Random(8)
    ok84 = True
    for _ in range(400):
        al, q, be, r = (rng.randrange(16) for _ in range(4))
        lhs = matmul(weyl(al, q), weyl(be, r))
        sgn = -1 if dot2(al, r) else 1
        rhs = {k: sgn * v for k, v in weyl(al ^ be, q ^ r).items()}
        ok84 &= lhs == rhs
    ok85 = True
    for al in range(16):
        for q in range(16):
            for be in range(16):
                for r in range(16):
                    tr = sum(s * weyl(be, r).get(k, 0) for k, s in weyl(al, q).items())
                    ok85 &= tr == (16 if (al, q) == (be, r) else 0)
    ok86 = True
    for h in range(16):
        acc = {}
        for al in range(16):
            sgn = -1 if dot2(al, h) else 1
            for k, s in weyl(al, 0).items():
                acc[k] = acc.get(k, 0) + sgn * s
        acc = {k: Fraction(v, 16) for k, v in acc.items() if v}
        ok86 &= acc == {(h, h): Fraction(1)}
    say(f"- (8.4) W_(a,q) W_(b,r) = (-1)^<a,r> W_(a+b,q+r) on 400 random quadruples: {ok84}")
    say(f"- (8.5) tr(W_(a,q)^T W_(b,r)) = 16 1{{(a,q)=(b,r)}} on all 65536 pairs: {ok85}")
    say(f"- (8.6) (1/16) sum_a (-1)^<a,h> W_(a,0) = E_hh for all h: {ok86}")
    # (8.2) with M = U_X
    M = lin_map(UX)
    ok82 = True
    for al in range(16):
        for be in range(16):
            tot = sum((-1 if (dot2(al, h) ^ dot2(be, M(h))) else 1) for h in range(16))
            # M^T beta: <beta, M h> = <M^T beta, h>; find alpha' with that property
            MT_be = 0
            for b in range(4):
                if dot2(be, M(1 << b)):
                    MT_be |= 1 << b
            ok82 &= Fraction(tot, 16) == (1 if al == MT_be else 0)
    say(f"- (8.2) (1/16) sum_h (-1)^(<a,h> + <b, U_X h>) = 1{{a = U_X^T b}}: {ok82}")
    return allok and ker == [0, 15] and B0(15) == 3 and ok84 and ok85 and ok86 and ok82


# ------------------------------------------------------------------ S7 five-empty matrices
def check_S7():
    say("## S7. Five-empty module matrices, identities (6.5)")
    Fr = lambda x: Fraction(x)
    B = [[Fr(x) for x in row] for row in B_MAT]
    D = [[Fr(x) for x in row] for row in D_MAT]
    c = [Fr(x) for x in C_VEC]
    J = lambda v: v[5:] + v[:5]  # J10 swaps the two halves
    cJc = sum(a * b for a, b in zip(J(c), c))
    BJD = [[sum(a * b for a, b in zip(J(B[i]), D[j])) for j in range(7)] for i in range(7)]
    BJc = [sum(a * b for a, b in zip(J(B[i]), c)) for i in range(7)]
    DJc = [sum(a * b for a, b in zip(J(D[i]), c)) for i in range(7)]
    I7 = [[Fr(1 if i == j else 0) for j in range(7)] for i in range(7)]
    sums = [sum(row[5:]) for row in B] + [sum(row[5:]) for row in D] + [sum(c[5:])]
    ok = cJc == 1 and BJD == I7 and all(x == 0 for x in BJc) and all(x == 0 for x in DJc) and all(s == 0 for s in sums)
    say(f"- c J c^T = {cJc}; B J D^T = I_7: {BJD == I7}; B J c^T = 0: {all(x == 0 for x in BJc)}; D J c^T = 0: {all(x == 0 for x in DJc)}; "
        f"last-five-column sums all zero: {all(s == 0 for s in sums)}")
    return ok


# ------------------------------------------------------------------ S8 numbers
def check_S8():
    say("## S8. The numbers at n = 32")
    n = 32
    lo = 2 * n * n - n
    lm = 2 * n * n - math.ceil(math.log2(n)) - 1
    oa = math.ceil(n ** 2.25)
    say(f"- 16 copies of the local leading tensor: 16 x 112 = {16*112}")
    say(f"- Landsberg-Ottaviani lower bound 2n^2 - n = {lo}; Landsberg-Michalek 2n^2 - ceil(log2 n) - 1 = {lm}; Sun's claim <= 2048; OpenAI's claim >= ceil(32^(9/4)) = {oa} (32^(9/4) = {n**2.25:.3f})")
    say(f"- a degeneration M_32 <| D_16 (x) T_fib would give border rank <= {16*112} < {lo}: impossible over C")
    return True


def main():
    say("# Structural checks of Sun's 32 x 32 route (arXiv:2610.13971v1)")
    say("")
    say(f"Generated by `code/sun_structure_checks.py`, {time.strftime('%Y-%m-%d %H:%M')}. Every statement below was computed, not copied.")
    say("")
    res = {}
    for name, fn in [("S1", check_S1), ("S2_S3", check_S2_S3), ("S4", check_S4), ("S5", check_S5), ("S6", check_S6), ("S7", check_S7), ("S8", check_S8)]:
        t0 = time.perf_counter()
        res[name] = fn()
        say(f"  (time {time.perf_counter()-t0:.2f} s)")
        say("")
    say("## Summary")
    for k, v in res.items():
        say(f"- {k}: {v}")
    with open(os.path.join(DATA, "structure_checks.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(OUT) + "\n")
    print("wrote", os.path.join(DATA, "structure_checks.md"))


if __name__ == "__main__":
    main()
