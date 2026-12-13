"""
verify_certificate.py -- independent checker for RN-cert/0.1 certificates
produced by certificates.py (Richardson-Najera zero test, note 8).

Independence: this file imports neither zero_test.py nor certificates.py nor
implicit_algebraic.py. Its trust base is
  * sympy's exact arithmetic over algebraic number fields (Poly with
    extension=True, prem, cancel, factor_list over an explicit extension,
    CRootOf.eval_rational, conjugate), and
  * mpmath.iv interval arithmetic (add, mul, div, exp, log, pi) on complex
    rectangles, with the branch cut of log checked here before every call.

What is checked (see the paper, Section 4):
  wellformedness   every divisor and every log argument reachable from the root
                   carries a NONZERO sub-certificate that is itself verified
  exactify steps   exp(0)=1, log(1)=0, log(-1)=i*pi, log(-a)=log(a)+i*pi for an
                   exact algebraic a that is real and negative
  relation steps   type 1: sum c_j eta(alpha_j) is identically 0 over Qbar;
                   type 2: prod eta(beta_j)^c_j is identically +1 or -1, and an
                   interval pins the unique multiple of i*pi; then the
                   elimination value (log: linear; exp: product, algebraic root
                   chosen by disjoint intervals, or an algebraic constraint
                   that divides g^n - R with a nonvanishing cofactor)
  cut steps        Re(a) < 0 by interval, conj(a) is built by the correct rules
                   (conj(log z) = log(conj z) only when z is off the cut, and
                   log(z) - 2*i*pi for a certified on-cut log), the imaginary
                   part (a - conj a)/(2i) has a verified ZERO sub-certificate
  conclusion       ZERO: eta(E) with all verified substitutions reduces to 0
                   modulo the verified constraints, exactly;
                   NONZERO: the interval of E excludes 0 (precision raised up to
                   8x the certificate's if the first evaluation is too wide);
                   UNDEFINED: the culprit child has a verified ZERO sub-certificate

Exit codes: 0 verified, 1 rejected, 2 malformed input.
Usage: python verify_certificate.py cert.json [cert2.json ...] [-q]
"""
from __future__ import annotations

import json
import re
import sys
from typing import Dict, List, Optional, Set, Tuple

import mpmath
import sympy as sp
from mpmath import iv

FORMAT = "RN-cert/0.1"
GSYM = re.compile(r"^g(\d+)$")


class Reject(Exception):
    """The certificate does not establish its claim."""


class Retry(Exception):
    """An interval was too wide; raise precision and try again."""


class Node:
    __slots__ = ("id", "kind", "args", "value", "raw")

    def __init__(self, rec: dict):
        self.raw = rec
        self.id = int(rec["id"])
        self.kind = rec["kind"]
        if self.kind == "alg":
            self.args = []
            self.value = sp.sympify(rec["value"])
        elif self.kind in ("exp", "log", "add", "sub", "mul", "div"):
            self.args = [int(a) for a in rec["args"]]
            self.value = None
            if len(self.args) != (1 if self.kind in ("exp", "log") else 2):
                raise Reject(f"node {self.id}: wrong arity")
        else:
            raise Reject(f"node {self.id}: unknown kind {self.kind}")


def _iv_int(p: int):
    return iv.mpf(str(int(p)))


def _iv_rational(p: int, q: int):
    return _iv_int(p) / _iv_int(q)


def _iv_from_rationals(lo: sp.Rational, hi: sp.Rational):
    a = _iv_rational(lo.p, lo.q)
    b = _iv_rational(hi.p, hi.q)
    return iv.mpf([a.a, b.b])


def _excludes_zero(z) -> bool:
    return z.real.a > 0 or z.real.b < 0 or z.imag.a > 0 or z.imag.b < 0


def _disjoint(z, w) -> bool:
    return (z.real.b < w.real.a or w.real.b < z.real.a or z.imag.b < w.imag.a or w.imag.b < z.imag.a)


def _meets_closed_negative_axis(z) -> bool:
    return z.real.a <= 0 and z.imag.a <= 0 <= z.imag.b


def _is_exact_negative_real(z) -> bool:
    return z.imag.a == 0 and z.imag.b == 0 and z.real.b < 0


def _mul_scalar(z, k: int):
    return z * _iv_int(k)


class Checker:
    def __init__(self, cert: dict, depth: int = 0, log: Optional[List[str]] = None):
        if not isinstance(cert, dict) or cert.get("format") != FORMAT:
            raise Reject(f"unsupported certificate format: {cert.get('format') if isinstance(cert, dict) else cert!r}")
        self.cert = cert
        self.depth = depth
        self.log = log if log is not None else []
        self.nodes: Dict[int, Node] = {}
        for rec in cert["dag"]:
            n = Node(rec)
            if n.id in self.nodes:
                raise Reject(f"duplicate node id {n.id}")
            self.nodes[n.id] = n
        for n in self.nodes.values():
            for a in n.args:
                if a not in self.nodes:
                    raise Reject(f"node {n.id} refers to missing node {a}")
                if a >= n.id:
                    raise Reject(f"node {n.id}: argument {a} is not earlier (DAG order violated)")
        self.root = int(cert["expression"]["root"])
        if self.root not in self.nodes:
            raise Reject("root node missing from dag")
        self.subst: Dict[int, sp.Basic] = {}
        self.cons: List[Tuple[sp.Symbol, sp.Basic]] = []
        self.constrained: Set[int] = set()
        self.on_cut: Set[int] = set()
        self.nonzero: Set[int] = set()
        self.zero_children: Set[Tuple[int, int]] = set()
        self.ipi = self._find_ipi()
        if self.ipi is not None:
            self.on_cut.add(self.ipi)
        self.iv_memo: Dict[Tuple[int, bool], object] = {}
        self.eta_memo: Dict[int, sp.Basic] = {}

    # -- helpers ----------------------------------------------------------------
    def say(self, msg: str) -> None:
        self.log.append("  " * self.depth + msg)

    def _find_ipi(self) -> Optional[int]:
        hits = [n.id for n in self.nodes.values()
                if n.kind == "log" and self.nodes[n.args[0]].kind == "alg" and self.nodes[n.args[0]].value == -1]
        if len(hits) > 1:
            raise Reject("several log(-1) nodes")
        return hits[0] if hits else None

    def reachable(self, nid: int) -> List[int]:
        seen: Set[int] = set()
        stack = [nid]
        while stack:
            k = stack.pop()
            if k in seen:
                continue
            seen.add(k)
            stack.extend(self.nodes[k].args)
        return sorted(seen)

    @staticmethod
    def gsym(nid: int) -> sp.Symbol:
        return sp.Symbol(f"g{nid}")

    @staticmethod
    def _has_gsym(e: sp.Basic) -> bool:
        return any(GSYM.match(s.name) for s in e.free_symbols)

    # -- symbolic model --------------------------------------------------------------
    def eta(self, nid: int) -> sp.Basic:
        if nid in self.eta_memo:
            return self.eta_memo[nid]
        n = self.nodes[nid]
        if n.kind == "alg":
            v = n.value
        elif n.kind in ("exp", "log"):
            v = self.gsym(nid)
        else:
            a, b = self.eta(n.args[0]), self.eta(n.args[1])
            v = {"add": a + b, "sub": a - b, "mul": a * b, "div": a / b}[n.kind]
        self.eta_memo[nid] = v
        return v

    def resolve(self, e: sp.Basic) -> sp.Basic:
        for _ in range(500):
            reps = {}
            for s in e.free_symbols:
                m = GSYM.match(s.name)
                if m and int(m.group(1)) in self.subst:
                    reps[s] = self.subst[int(m.group(1))]
            if not reps:
                return e
            e = e.xreplace(reps)
        raise Reject("substitution cycle")

    def alpha(self, nid: int) -> sp.Basic:
        n = self.nodes[nid]
        if n.kind == "exp":
            return self.resolve(self.eta(n.args[0]))
        if n.kind == "log":
            return self.resolve(self.eta(nid))
        raise Reject(f"node {nid} is not a generator")

    def beta(self, nid: int) -> sp.Basic:
        n = self.nodes[nid]
        if n.kind == "exp":
            return self.resolve(self.eta(nid))
        if n.kind == "log":
            return self.resolve(self.eta(n.args[0]))
        raise Reject(f"node {nid} is not a generator")

    # -- exact zero test over the algebraic numbers -------------------------------------
    def exact_zero(self, e: sp.Basic) -> bool:
        e = self.resolve(e)
        roots = set(e.atoms(sp.CRootOf))
        for _g, m in self.cons:
            roots |= set(self.resolve(m).atoms(sp.CRootOf))
        subs: Dict[sp.Basic, sp.Symbol] = {}
        tcons: List[Tuple[sp.Symbol, sp.Basic]] = []
        for i, r in enumerate(sorted(roots, key=lambda r: (r.poly.degree(), str(r.expr), int(r.index)))):
            t = sp.Symbol(f"t{i}")
            f = r.poly.as_expr().subs(r.poly.gens[0], t)
            if subs:
                try:
                    _, facs = sp.factor_list(f, t, extension=list(subs.keys()))
                    if len(facs) > 1:
                        hits = []
                        for fac, _m in facs:
                            z = self.iv_sympy(fac.subs(t, r))
                            if not _excludes_zero(z):
                                hits.append(fac)
                        if len(hits) == 1:
                            f = hits[0]
                except Exception:  # noqa: BLE001  (sympy cannot always factor there; the Q-polynomial is still sound)
                    pass
            f = f.xreplace(subs)
            subs[r] = t
            tcons.append((t, sp.expand(f)))
        e = e.xreplace(subs)
        cons = tcons + [(g, self.resolve(m).xreplace(subs)) for g, m in self.cons]
        num, _den = sp.fraction(sp.together(e))
        num = sp.expand(num)
        for g, m in reversed(cons):
            if num.has(g):
                mnum, _ = sp.fraction(sp.together(m))
                num = sp.expand(sp.prem(num, sp.expand(mnum), g))
        if num == 0:
            return True
        gens = sorted(num.free_symbols, key=str) or [sp.Symbol("_v_dummy")]
        try:
            return bool(sp.Poly(num, *gens, extension=True).is_zero)
        except Exception as exc:  # noqa: BLE001
            raise Reject(f"exact zero test could not be carried out: {type(exc).__name__}: {exc}")

    # -- interval arithmetic ----------------------------------------------------------------
    def _clog(self, z):
        if _is_exact_negative_real(z):
            w = iv.log(iv.mpc(-z.real, iv.mpf(0)))
            return w + iv.mpc(iv.mpf(0), iv.pi)
        if _meets_closed_negative_axis(z):
            raise Retry("log argument meets the branch cut")
        return iv.log(z)

    def _ipow(self, z, n: int):
        if n == 0:
            return iv.mpc(iv.mpf(1), iv.mpf(0))
        if n < 0:
            w = self._ipow(z, -n)
            if not _excludes_zero(w):
                raise Retry("inverse of an interval containing 0")
            return iv.mpc(iv.mpf(1), iv.mpf(0)) / w
        result = None
        base = z
        while n:
            if n & 1:
                result = base if result is None else result * base
            n >>= 1
            if n:
                base = base * base
        return result

    def iv_sympy(self, e: sp.Basic):
        if e.is_Integer:
            return iv.mpc(_iv_int(int(e)), iv.mpf(0))
        if e.is_Rational:
            return iv.mpc(_iv_rational(int(e.p), int(e.q)), iv.mpf(0))
        if e is sp.I:
            return iv.mpc(iv.mpf(0), iv.mpf(1))
        if e.is_Symbol:
            m = GSYM.match(e.name)
            if m:
                return self.iv_node(int(m.group(1)))
            raise Reject(f"unknown symbol in interval evaluation: {e}")
        if isinstance(e, sp.Add):
            acc = None
            for t in e.args:
                v = self.iv_sympy(t)
                acc = v if acc is None else acc + v
            return acc
        if isinstance(e, sp.Mul):
            acc = None
            for t in e.args:
                v = self.iv_sympy(t)
                acc = v if acc is None else acc * v
            return acc
        if isinstance(e, sp.Pow):
            base, ex = e.args
            if ex.is_Integer:
                return self._ipow(self.iv_sympy(base), int(ex))
            if ex.is_Rational:
                z = self.iv_sympy(base)
                q = _iv_rational(int(ex.p), int(ex.q))
                return iv.exp(self._clog(z) * q)
            raise Reject(f"unsupported exponent {ex}")
        if isinstance(e, sp.conjugate):
            z = self.iv_sympy(e.args[0])
            return iv.mpc(z.real, -z.imag)
        if isinstance(e, sp.CRootOf):
            tol = sp.Rational(1, 2) ** int(iv.prec)
            approx = e.eval_rational(tol)
            re, im = approx.as_real_imag()
            return iv.mpc(_iv_from_rationals(re - tol, re + tol), _iv_from_rationals(im - tol, im + tol))
        raise Reject(f"unsupported sympy node in interval evaluation: {type(e).__name__} {e}")

    def iv_node(self, nid: int, direct: bool = False):
        key = (nid, direct)
        if key in self.iv_memo:
            return self.iv_memo[key]
        n = self.nodes[nid]
        if not direct and nid in self.subst:
            v = self.iv_sympy(self.resolve(self.subst[nid]))
        elif n.kind == "alg":
            v = self.iv_sympy(n.value)
        elif n.kind == "exp":
            v = iv.exp(self.iv_node(n.args[0]))
        elif n.kind == "log":
            v = self._clog(self.iv_node(n.args[0]))
        else:
            a, b = self.iv_node(n.args[0]), self.iv_node(n.args[1])
            if n.kind == "add":
                v = a + b
            elif n.kind == "sub":
                v = a - b
            elif n.kind == "mul":
                v = a * b
            else:
                if not _excludes_zero(b):
                    raise Retry("divisor interval contains 0")
                v = a / b
        self.iv_memo[key] = v
        return v

    def iv_alpha(self, nid: int):
        n = self.nodes[nid]
        return self.iv_node(n.args[0]) if n.kind == "exp" else self.iv_node(nid)

    def try_prec(self, fn, digits: Optional[int] = None) -> None:
        base = max(20, int(digits or self.cert.get("precision_digits") or 30)) + 10
        saved = iv.dps
        try:
            for dps in (base, 2 * base, 4 * base, 8 * base):
                iv.dps = dps
                self.iv_memo.clear()
                try:
                    fn()
                    return
                except Retry:
                    continue
            raise Reject(f"interval check failed up to {8 * base} digits")
        finally:
            iv.dps = saved
            self.iv_memo.clear()

    # -- structural checks --------------------------------------------------------------------
    def _check_shared_nodes(self, sub: dict) -> None:
        for rec in sub.get("dag", []):
            i = int(rec["id"])
            if i in self.nodes:
                mine = self.nodes[i].raw
                if mine["kind"] != rec["kind"] or mine.get("args") != rec.get("args") or mine.get("value") != rec.get("value"):
                    raise Reject(f"sub-certificate disagrees with parent on node {i}")

    def _alg_equals(self, nid: int, value) -> bool:
        n = self.nodes[nid]
        return n.kind == "alg" and n.value == sp.sympify(value)

    def _verify_sub(self, sub: dict, expected_root: int, expected_status: str) -> None:
        if not isinstance(sub, dict):
            raise Reject("missing sub-certificate")
        if int(sub["expression"]["root"]) != expected_root:
            raise Reject("sub-certificate is about a different node")
        if sub.get("status") != expected_status:
            raise Reject(f"sub-certificate status {sub.get('status')}, expected {expected_status}")
        self._check_shared_nodes(sub)
        st = Checker(sub, self.depth + 1, self.log).verify()
        if st != expected_status:
            raise Reject("sub-certificate verification returned an unexpected status")

    # -- steps -----------------------------------------------------------------------------------
    def _fresh(self, nid: int) -> None:
        if nid in self.subst or nid in self.constrained:
            raise Reject(f"generator {nid} was already eliminated")
        if self.nodes[nid].kind not in ("exp", "log"):
            raise Reject(f"node {nid} is not an exp/log generator")

    def _verify_exactify(self, s: dict) -> None:
        nid = int(s["node"])
        n = self.nodes[nid]
        rule = s["rule"]
        self._fresh(nid)
        arg = self.resolve(self.eta(n.args[0]))
        if self._has_gsym(arg):
            raise Reject("exactify: argument is not generator-free")
        if rule == "exp0":
            if n.kind != "exp" or not self.exact_zero(arg):
                raise Reject("exactify exp0: argument is not 0")
            self.subst[nid] = sp.Integer(1)
        elif rule == "log1":
            if n.kind != "log" or not self.exact_zero(arg - 1):
                raise Reject("exactify log1: argument is not 1")
            self.subst[nid] = sp.Integer(0)
        elif rule == "logm1":
            if n.kind != "log" or not self.exact_zero(arg + 1):
                raise Reject("exactify logm1: argument is not -1")
            if self.ipi is None:
                raise Reject("log(-1) node missing")
            self.subst[nid] = self.gsym(self.ipi)
            self.on_cut.add(nid)
        elif rule == "logneg":
            if n.kind != "log":
                raise Reject("exactify logneg on a non-log node")
            new = int(s["new_node"])
            nw = self.nodes[new]
            if nw.kind != "log":
                raise Reject("logneg: new node is not a log")
            inner = self.nodes[nw.args[0]]
            if inner.kind != "alg" or not self.exact_zero(inner.value + arg):
                raise Reject("logneg: new node is not log(-a)")
            if not self.exact_zero(arg - sp.conjugate(arg)):
                raise Reject("logneg: argument is not real")

            def neg():
                z = self.iv_sympy(arg)
                if z.real.b < 0:
                    return
                if z.real.a > 0:
                    raise Reject("logneg: argument is positive")
                raise Retry("sign undecided")
            self.try_prec(neg)
            if self.ipi is None:
                raise Reject("log(-1) node missing")
            self.subst[nid] = self.gsym(new) + self.gsym(self.ipi)
            self.on_cut.add(nid)
            self.nonzero.add(nw.args[0])
        else:
            raise Reject(f"unknown exactify rule {rule}")
        self.say(f"exactify {rule} at node {nid}: ok")

    def _verify_relation(self, s: dict) -> None:
        prefix = [int(x) for x in s["prefix"]]
        c = [int(x) for x in s["coeffs"]]
        if len(c) != len(prefix) or not any(c) or len(set(prefix)) != len(prefix):
            raise Reject("relation: malformed coefficient vector")
        if self.ipi is None or prefix[0] != self.ipi:
            raise Reject("relation: prefix must start with log(-1) = i*pi")
        for nid in prefix:
            self._fresh(nid)
        alphas = [self.alpha(nid) for nid in prefix]
        typ = s.get("type")
        if typ == 1:
            S = sum((ci * ai for ci, ai in zip(c, alphas) if ci), sp.Integer(0))
            if not self.exact_zero(S):
                raise Reject("relation type 1: linear certificate is not identically zero")
        elif typ == 2:
            cr = [int(x) for x in s["coeffs_raw"]]
            sign = int(s["product_sign"])
            m = int(s["m"])
            if len(cr) != len(prefix) or sign not in (1, -1) or ((m % 2 == 0) != (sign == 1)):
                raise Reject("relation type 2: malformed data")
            P = sp.Integer(1)
            for nid, ci in zip(prefix, cr):
                if ci:
                    P = P * self.beta(nid) ** ci
            if not self.exact_zero(P - sign):
                raise Reject("relation type 2: product certificate is not identically +-1")

            def pin():
                S = None
                for nid, ci in zip(prefix, cr):
                    if ci:
                        t = _mul_scalar(self.iv_alpha(nid), ci)
                        S = t if S is None else S + t
                pi = iv.pi
                target = pi * _iv_int(m)
                lo, hi = pi * _iv_int(m - 2), pi * _iv_int(m + 2)
                if not (S.real.a <= 0 <= S.real.b):
                    raise Reject("relation type 2: the sum is not purely imaginary")
                if not (S.imag.a <= target.b and S.imag.b >= target.a):
                    raise Reject("relation type 2: the sum is not near m*i*pi")
                if not (S.imag.a > lo.b and S.imag.b < hi.a):
                    raise Retry("sum interval too wide to pin the multiple of i*pi")
            self.try_prec(pin, s.get("digits"))
            expected = list(cr)
            expected[0] -= m
            if expected != c:
                raise Reject("relation type 2: final coefficients inconsistent with raw coefficients and m")
        else:
            raise Reject(f"relation: unknown certificate type {typ}")
        j = max(i for i, ci in enumerate(c) if ci)
        if j == 0:
            raise Reject("relation: cannot eliminate i*pi")
        nid, cj = prefix[j], c[j]
        if nid != int(s["eliminated"]):
            raise Reject("relation: eliminated node is not the last node of the relation")
        n = self.nodes[nid]
        el = s["elimination"]
        mode = el["mode"]
        if n.kind == "log":
            if mode != "log_linear":
                raise Reject("relation: a log node must be eliminated linearly")
            V = self.resolve(-sum((c[i] * alphas[i] for i in range(len(c)) if i != j and c[i]), sp.Integer(0)) / cj)
            if not self.exact_zero(V - sp.sympify(el["value"])):
                raise Reject("relation: claimed value differs from the derived one")
            self.subst[nid] = V
            self.say(f"relation type {typ} eliminates log node {nid}: ok")
            return
        R = sp.Integer(1)
        for i in range(len(c)):
            if i != j and c[i]:
                R = R * self.beta(prefix[i]) ** (-c[i])
        if abs(cj) == 1:
            if mode != "exp_product":
                raise Reject("relation: exp node with unit coefficient must be a product")
            V = self.resolve(R if cj == 1 else 1 / R)
            if not self.exact_zero(V - sp.sympify(el["value"])):
                raise Reject("relation: claimed value differs from the derived product")
            self.subst[nid] = V
            self.say(f"relation type {typ} eliminates exp node {nid} (product): ok")
            return
        n_root = abs(cj)
        if int(el.get("root_index", n_root)) != n_root:
            raise Reject("relation: root index mismatch")
        Rp = self.resolve(R if cj > 0 else 1 / R)
        if mode == "exp_root_algebraic":
            if self._has_gsym(Rp):
                raise Reject("exp_root_algebraic: radicand is not generator-free")
            v = sp.sympify(el["value"])
            if not self.exact_zero(v ** n_root - Rp):
                raise Reject("exp_root_algebraic: value is not an n-th root of the radicand")

            def select():
                w = self.iv_node(nid, direct=True)
                vi = self.iv_sympy(v)
                if _disjoint(w, vi):
                    raise Reject("exp_root_algebraic: the node's interval misses the claimed root")
                for k in range(1, n_root):
                    zeta = iv.exp(iv.mpc(iv.mpf(0), 2 * iv.pi * _iv_int(k) / _iv_int(n_root)))
                    if not _disjoint(w, zeta * vi):
                        raise Retry("another root candidate not excluded yet")
            self.try_prec(select, s.get("digits"))
            self.subst[nid] = v
            self.say(f"relation type {typ} eliminates exp node {nid} (algebraic {n_root}-th root): ok")
            return
        if mode == "exp_root_constraint":
            g = self.gsym(nid)
            f = sp.expand(sp.sympify(el["constraint"]))
            if not f.has(g):
                raise Reject("exp_root_constraint: constraint does not involve the generator")
            mnum, _ = sp.fraction(sp.together(g ** n_root - Rp))
            mnum = sp.expand(mnum)
            try:
                quo, rem = sp.div(sp.Poly(mnum, g, domain="EX"), sp.Poly(f, g, domain="EX"))
            except Exception as exc:  # noqa: BLE001
                raise Reject(f"exp_root_constraint: polynomial division failed: {exc}")
            for coeff in rem.all_coeffs():
                if not self.exact_zero(sp.sympify(coeff)):
                    raise Reject("exp_root_constraint: constraint does not divide g^n - R")
            q = sp.expand(quo.as_expr())
            if not q.free_symbols and self.exact_zero(q):
                raise Reject("exp_root_constraint: zero cofactor")
            lc = sp.Poly(f, g, domain="EX").LC()

            def nonvanishing():
                if not _excludes_zero(self.iv_sympy(sp.sympify(lc))):
                    raise Retry("leading coefficient interval contains 0")
                if q.free_symbols and not _excludes_zero(self.iv_sympy(q)):
                    raise Retry("cofactor interval contains 0")
            self.try_prec(nonvanishing, s.get("digits"))
            self.cons.append((g, f))
            self.constrained.add(nid)
            self.say(f"relation type {typ} constrains exp node {nid} by {f} = 0: ok")
            return
        raise Reject(f"relation: unknown elimination mode {mode}")

    def _check_conj(self, x: int, y: int) -> None:
        nx, ny = self.nodes[x], self.nodes[y]
        if nx.kind == "alg":
            if ny.kind != "alg" or not self.exact_zero(ny.value - sp.conjugate(nx.value)):
                raise Reject(f"conjugate: leaf {y} is not the conjugate of leaf {x}")
            return
        if nx.kind == "log" and x in self.on_cut:
            if ny.kind != "sub" or ny.args[0] != x:
                raise Reject(f"conjugate: on-cut log {x} must be conjugated as log - 2*i*pi")
            m = self.nodes[ny.args[1]]
            if m.kind != "mul" or not self._alg_equals(m.args[0], 2) or m.args[1] != self.ipi:
                raise Reject(f"conjugate: on-cut log {x} must be conjugated as log - 2*i*pi")
            return
        if nx.kind in ("exp", "log"):
            if ny.kind != nx.kind:
                raise Reject("conjugate: kind mismatch")
            if nx.kind == "log":
                arg = nx.args[0]

                def off_cut():
                    if _meets_closed_negative_axis(self.iv_node(arg)):
                        raise Retry("log argument not yet separated from the cut")
                try:
                    self.try_prec(off_cut)
                except Reject:
                    raise Reject(f"conjugate: log node {x} may lie on the cut and is not certified as such")
            self._check_conj(nx.args[0], ny.args[0])
            return
        if ny.kind != nx.kind:
            raise Reject("conjugate: kind mismatch")
        for ax, ay in zip(nx.args, ny.args):
            self._check_conj(ax, ay)

    def _verify_cut(self, s: dict) -> None:
        nid, a, ca, im, new = (int(s[k]) for k in ("node", "arg", "conj_arg", "im_expr", "new_node"))
        n = self.nodes[nid]
        if n.kind != "log" or n.args[0] != a:
            raise Reject("cut: node is not log(arg)")
        self._fresh(nid)
        if self.ipi is None:
            raise Reject("log(-1) node missing")

        def negative():
            z = self.iv_node(a)
            if z.real.b < 0:
                return
            if z.real.a > 0:
                raise Reject("cut: argument has positive real part")
            raise Retry("sign of the real part undecided")
        self.try_prec(negative, s.get("digits"))
        self._check_conj(a, ca)
        d = self.nodes[im]
        if d.kind != "div":
            raise Reject("cut: imaginary-part expression is not a quotient")
        num, den = self.nodes[d.args[0]], self.nodes[d.args[1]]
        if num.kind != "sub" or num.args != [a, ca]:
            raise Reject("cut: numerator is not a - conj(a)")
        if den.kind != "mul" or not self._alg_equals(den.args[0], 2) or not self._alg_equals(den.args[1], sp.I):
            raise Reject("cut: denominator is not 2*i")
        self._verify_sub(s["subcertificate"], im, "ZERO")
        nw = self.nodes[new]
        if nw.kind != "log":
            raise Reject("cut: new node is not a log")
        inner = self.nodes[nw.args[0]]
        if inner.kind != "mul" or not self._alg_equals(inner.args[0], -1) or inner.args[1] != a:
            raise Reject("cut: new node is not log(-a)")
        self.subst[nid] = self.gsym(new) + self.gsym(self.ipi)
        self.on_cut.add(nid)
        self.nonzero.add(nw.args[0])
        self.say(f"cut at log node {nid}: argument proven real negative, rewritten: ok")

    # -- top level -----------------------------------------------------------------------------------
    def verify(self) -> str:
        status = self.cert.get("status")
        if status not in ("ZERO", "NONZERO", "UNDEFINED"):
            raise Reject(f"status {status} carries no certificate")
        conclusion = self.cert.get("conclusion") or {}
        culprit = None
        if status == "UNDEFINED":
            if conclusion.get("type") != "undefined":
                raise Reject("UNDEFINED without an undefined conclusion")
            culprit = (int(conclusion["node"]), int(conclusion["child"]))
        # well-formedness
        for w in self.cert.get("wellformedness", []):
            nid, child, role = int(w["node"]), int(w["child"]), w["role"]
            n = self.nodes[nid]
            if role == "divisor":
                if n.kind != "div" or n.args[1] != child:
                    raise Reject("wellformedness: divisor entry does not match the dag")
            elif role == "log_argument":
                if n.kind != "log" or n.args[0] != child:
                    raise Reject("wellformedness: log entry does not match the dag")
            else:
                raise Reject(f"wellformedness: unknown role {role}")
            sub = w["certificate"]
            if culprit == (nid, child):
                self._verify_sub(sub, child, "ZERO")
                self.zero_children.add((nid, child))
            else:
                self._verify_sub(sub, child, "NONZERO")
                self.nonzero.add(child)
        if status == "UNDEFINED":
            if culprit not in self.zero_children:
                raise Reject("UNDEFINED: the culprit has no verified ZERO sub-certificate")
            self.say(f"UNDEFINED verified: node {culprit[0]} has a zero {conclusion.get('role')} {culprit[1]}")
            return "UNDEFINED"
        for nid in self.reachable(self.root):
            n = self.nodes[nid]
            if n.kind == "div" and n.args[1] not in self.nonzero:
                raise Reject(f"divisor {n.args[1]} of node {nid} has no NONZERO certificate")
            if n.kind == "log" and n.args[0] not in self.nonzero:
                raise Reject(f"argument {n.args[0]} of log node {nid} has no NONZERO certificate")
        # steps
        for s in self.cert.get("steps", []):
            kind = s.get("kind")
            if kind == "exactify":
                self._verify_exactify(s)
            elif kind == "relation":
                self._verify_relation(s)
            elif kind == "cut":
                self._verify_cut(s)
            else:
                raise Reject(f"unknown step kind {kind}")
        # conclusion
        if status == "ZERO":
            if conclusion.get("type") != "identity":
                raise Reject("ZERO without an identity conclusion")
            eta = self.resolve(self.eta(self.root))
            if not self.exact_zero(eta):
                raise Reject("ZERO: the symbolic model does not reduce to 0 modulo the verified facts")
            self.say(f"ZERO verified: eta reduces to 0 over Qbar ({len(self.subst)} substitutions, {len(self.cons)} constraints)")
            return "ZERO"
        if conclusion.get("type") != "ball":
            raise Reject("NONZERO without an interval conclusion")

        def excl():
            if not _excludes_zero(self.iv_node(self.root)):
                raise Retry("interval still contains 0")
        self.try_prec(excl, conclusion.get("digits"))
        self.say("NONZERO verified: interval excludes 0")
        return "NONZERO"


def verify(cert: dict) -> Tuple[bool, str, List[str]]:
    """Return (ok, status_or_reason, log)."""
    log: List[str] = []
    try:
        st = Checker(cert, 0, log).verify()
        return True, st, log
    except Reject as exc:
        return False, str(exc), log
    except (KeyError, TypeError, ValueError) as exc:
        return False, f"malformed certificate: {type(exc).__name__}: {exc}", log


def verify_file(path: str) -> Tuple[bool, str, List[str]]:
    with open(path, encoding="utf-8") as f:
        return verify(json.load(f))


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "-q"]
    quiet = "-q" in sys.argv
    if not args:
        print(__doc__)
        sys.exit(2)
    worst = 0
    for p in args:
        ok, msg, log = verify_file(p)
        if ok:
            print(f"VERIFIED {msg}: {p}")
        else:
            print(f"REJECTED: {p}: {msg}")
            worst = 1
        if not quiet:
            for line in log:
                print("   ", line)
    sys.exit(worst)
