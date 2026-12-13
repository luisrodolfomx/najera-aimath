"""
bench_cross.py -- cross benchmark for note 8.

Cases: the 57 cases of the prototype (cases.py) plus CLASSICAL below (classical
identities and famous near-misses, and identities with implicit algebraic
roots). Engines:

  rn          the Richardson-Najera procedure of certificates.py, each answer
              verified by verify_certificate.py (status counted as correct only
              if the certificate verifies)
  simplify    sympy.simplify(e) == 0
  equals      e.equals(0)
  nsimplify   sympy.nsimplify(e) == 0
  numeric     mpmath through sympy.N(e, 30): |value| < 1e-25 is read as "zero"
              (the heuristic a CAS user applies by hand)
  tca         FLINT 3.7.0-dev `tca` module: not installed here; the column reads
              "[not run: FLINT unavailable]" and its own reported figure
              (871/871 on its benchmark) is quoted in the paper.

Every sympy/numeric call runs in a fresh subprocess with a time limit.
Output: bench_cross.json, bench_cross.md (tables), bench_cross.log.
Run:    python bench_cross.py [timeout_seconds]
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import sympy as sp  # noqa: E402

from prototype_path import add_prototype_to_path  # noqa: E402

add_prototype_to_path()

TCA_NOTE = "[not run: FLINT unavailable]"
x = sp.Symbol("x")


def _classical():
    """(id, description, expected, prototype builder, sympy builder)."""
    from certificates import A, I, IPI, PI, Q, exp, log, root
    import implicit_algebraic as ia

    def phi():
        return ia.implicit_root(x ** 2 - x - 1, (1, 2))

    def q5():
        return ia.implicit_root(x ** 5 - x - 1, (1, 2))

    def w():
        return ia.implicit_root(x ** 2 + x + 1, (-1, 0, 0, 1))

    sphi = (1 + sp.sqrt(5)) / 2
    sq5 = sp.CRootOf(x ** 5 - x - 1, 0)
    sw = sp.CRootOf(x ** 2 + x + 1, 1)
    return [
        ("C01", "sqrt(2+sqrt3) - (sqrt6+sqrt2)/2", "ZERO",
         lambda: A(sp.sqrt(2 + sp.sqrt(3))) - A((sp.sqrt(6) + sp.sqrt(2)) / 2),
         lambda: sp.sqrt(2 + sp.sqrt(3)) - (sp.sqrt(6) + sp.sqrt(2)) / 2),
        ("C02", "cbrt(2+sqrt5) - cbrt(sqrt5-2) - 1   (Bombelli)", "ZERO",
         lambda: A(sp.cbrt(2 + sp.sqrt(5))) - A(sp.cbrt(sp.sqrt(5) - 2)) - 1,
         lambda: sp.cbrt(2 + sp.sqrt(5)) - sp.cbrt(sp.sqrt(5) - 2) - 1),
        ("C03", "2^(log3/log2) - 3", "ZERO",
         lambda: exp(log(3) / log(2) * log(2)) - 3,
         lambda: sp.exp(sp.log(3) / sp.log(2) * sp.log(2)) - 3),
        ("C04", "(2^sqrt2)^sqrt2 - 4", "ZERO",
         lambda: exp(A(sp.sqrt(2)) * log(exp(A(sp.sqrt(2)) * log(2)))) - 4,
         lambda: sp.exp(sp.sqrt(2) * sp.log(sp.exp(sp.sqrt(2) * sp.log(2)))) - 4),
        ("C05", "log(e^2 e^3) - 5   (Calcium T_UNKNOWN example)", "ZERO",
         lambda: log(exp(2) * exp(3)) - 5,
         lambda: sp.log(sp.exp(2) * sp.exp(3)) - 5),
        ("C06", "exp(exp(log(log 2))) - 2", "ZERO",
         lambda: exp(exp(log(log(2)))) - 2,
         lambda: sp.exp(sp.exp(sp.log(sp.log(2)))) - 2),
        ("C07", "(e^{i pi/3} + e^{-i pi/3})/2 - 1/2   (cos pi/3)", "ZERO",
         lambda: (exp(IPI / 3) + exp(-IPI / 3)) / 2 - Q(1, 2),
         lambda: (sp.exp(sp.I * sp.pi / 3) + sp.exp(-sp.I * sp.pi / 3)) / 2 - sp.Rational(1, 2)),
        ("C08", "e^pi - (-1)^(-i)   (Gelfond)", "ZERO",
         lambda: exp(PI) - exp(-I * IPI),
         lambda: sp.exp(sp.pi) - (-1) ** (-sp.I)),
        ("C09", "i^i - e^(-pi/2)", "ZERO",
         lambda: exp(I * log(I)) - exp(-PI / 2),
         lambda: sp.I ** sp.I - sp.exp(-sp.pi / 2)),
        ("C10", "log(sqrt2) - log(2)/2", "ZERO",
         lambda: log(A(sp.sqrt(2))) - log(2) / 2,
         lambda: sp.log(sp.sqrt(2)) - sp.log(2) / 2),
        ("C11", "exp((log2 + 2e)/2) - sqrt2 e^e   (constraint over Q(sqrt2))", "ZERO",
         lambda: exp((log(2) + 2 * exp(1)) / 2) - A(sp.sqrt(2)) * exp(exp(1)),
         lambda: sp.exp((sp.log(2) + 2 * sp.E) / 2) - sp.sqrt(2) * sp.exp(sp.E)),
        ("C12", "log(-pi) - log(pi) - i pi", "ZERO",
         lambda: log(-PI) - log(PI) - IPI,
         lambda: sp.log(-sp.pi) - sp.log(sp.pi) - sp.I * sp.pi),
        ("C13", "phi^2 - phi - 1   (phi implicit root of x^2-x-1 in (1,2))", "ZERO",
         lambda: phi() * phi() - phi() - 1,
         lambda: sphi ** 2 - sphi - 1),
        ("C14", "log(phi) + log(phi - 1)   (implicit root)", "ZERO",
         lambda: log(phi()) + log(phi() - 1),
         lambda: sp.log(sphi) + sp.log(sphi - 1)),
        ("C15", "q^5 - q - 1, q implicit real root of x^5-x-1", "ZERO",
         lambda: q5() ** 5 - q5() - 1,
         lambda: sq5 ** 5 - sq5 - 1),
        ("C16", "exp(5 log q) - q - 1   (implicit root)", "ZERO",
         lambda: exp(5 * log(q5())) - q5() - 1,
         lambda: sp.exp(5 * sp.log(sq5)) - sq5 - 1),
        ("C17", "exp(2 i pi/3) - w, w implicit root of x^2+x+1 in upper half plane", "ZERO",
         lambda: exp(2 * IPI / 3) - w(),
         lambda: sp.exp(2 * sp.I * sp.pi / 3) - sw),
        ("C18", "log(a) - log(-a) + i pi, a = -3 - (log(-3) - log 3)/10^50   (cut probe)", "ZERO",
         lambda: (lambda a: log(a) - log(-a) + IPI)(-3 - (log(-3) - log(3)) * Q(1, 10 ** 50)),
         lambda: (lambda a: sp.log(a) - sp.log(-a) + sp.I * sp.pi)(-3 - (sp.log(-3) - sp.log(3)) / sp.Integer(10) ** 50)),
        # famous near misses (all nonzero)
        ("C19", "pi - (2143/22)^(1/4)   (Ramanujan, ~1e-9)", "NONZERO",
         lambda: PI - A(sp.Rational(2143, 22) ** sp.Rational(1, 4)),
         lambda: sp.pi - sp.Rational(2143, 22) ** sp.Rational(1, 4)),
        ("C20", "pi^4 + pi^5 - e^6   (~ -1.8e-5)", "NONZERO",
         lambda: PI ** 4 + PI ** 5 - exp(6),
         lambda: sp.pi ** 4 + sp.pi ** 5 - sp.exp(6)),
        ("C21", "log(640320^3 + 744)/sqrt163 - pi   (~ -2.2e-28)", "NONZERO",
         lambda: log(640320 ** 3 + 744) / A(sp.sqrt(163)) - PI,
         lambda: sp.log(640320 ** 3 + 744) / sp.sqrt(163) - sp.pi),
        ("C22", "e^{pi sqrt163} - 744 - 640320^3   (~ -7.5e-13)", "NONZERO",
         lambda: exp(PI * A(sp.sqrt(163))) - 744 - 640320 ** 3,
         lambda: sp.exp(sp.pi * sp.sqrt(163)) - 744 - 640320 ** 3),
        ("C23", "355/113 - pi   (~2.7e-7)", "NONZERO",
         lambda: Q(355, 113) - PI,
         lambda: sp.Rational(355, 113) - sp.pi),
        ("C24", "e - 2721/1001   (~1e-7)", "NONZERO",
         lambda: exp(1) - Q(2721, 1001),
         lambda: sp.E - sp.Rational(2721, 1001)),
        ("C25", "e^{pi sqrt 37} - 199148648   (~ -2e-5)", "NONZERO",
         lambda: exp(PI * A(sp.sqrt(37))) - 199148648,
         lambda: sp.exp(sp.pi * sp.sqrt(37)) - 199148648),
        ("C26", "exp(log2 + log3) - 6 + 10^-50", "NONZERO",
         lambda: exp(log(2) + log(3)) - 6 + Q(1, 10 ** 50),
         lambda: sp.exp(sp.log(2) + sp.log(3)) - 6 + sp.Integer(10) ** -50),
        ("C27", "q - 1167304/10^6   (implicit root, ~ -3e-7)", "NONZERO",
         lambda: q5() - Q(1167304, 10 ** 6),
         lambda: sq5 - sp.Rational(1167304, 10 ** 6)),
        ("C28", "sqrt2 + sqrt3 - pi   (~0.0047)", "NONZERO",
         lambda: A(sp.sqrt(2)) + A(sp.sqrt(3)) - PI,
         lambda: sp.sqrt(2) + sp.sqrt(3) - sp.pi),
        ("C29", "log(exp(4i)) - 4i   (other branch)", "NONZERO",
         lambda: log(exp(4 * I)) - 4 * I,
         lambda: sp.log(sp.exp(4 * sp.I)) - 4 * sp.I),
        ("C30", "exp(10^-300) - 1 - 10^-300   (~5e-601, budget 400 digits)", "NONZERO",
         lambda: exp(Q(1, 10 ** 300)) - 1 - Q(1, 10 ** 300),
         lambda: sp.exp(sp.Integer(10) ** -300) - 1 - sp.Integer(10) ** -300),
    ]


def all_cases():
    import cases
    return list(cases.all_cases()) + _classical()


def _worker(cid: str, method: str) -> None:
    for c, desc, expected, zb, sb in all_cases():
        if c != cid:
            continue
        expr = sb()
        try:
            if method == "simplify":
                v = sp.simplify(expr)
                out = "ZERO" if v == 0 else ("NONZERO" if v.is_zero is False else f"other: {sp.sstr(v)[:40]}")
            elif method == "equals":
                v = expr.equals(0)
                out = "ZERO" if v is True else ("NONZERO" if v is False else "None")
            elif method == "nsimplify":
                v = sp.nsimplify(expr)
                out = "ZERO" if v == 0 else f"other: {sp.sstr(v)[:40]}"
            elif method == "numeric":
                v = sp.N(expr, 30)
                if v.has(sp.zoo, sp.nan) or not v.is_number:
                    out = f"other: {sp.sstr(v)[:40]}"
                else:
                    out = "ZERO" if abs(complex(v)) < 1e-25 else "NONZERO"
            else:
                out = "unknown method"
        except Exception as exc:  # noqa: BLE001
            out = f"error: {type(exc).__name__}"
        print(json.dumps({"out": out}))
        return


def _run_rn(zb, budget=400):
    from certificates import cert_decide
    import verify_certificate as vc
    t0 = time.perf_counter()
    cr = cert_decide(zb(), max_dps=budget)
    t1 = time.perf_counter()
    ok, msg, _ = vc.verify(cr.certificate)
    t2 = time.perf_counter()
    return {"status": cr.status, "verified": ok, "verify_msg": msg if not ok else "", "dps": cr.result.dps,
            "steps": len(cr.certificate["steps"]), "decide_s": round(t1 - t0, 3), "verify_s": round(t2 - t1, 3)}


def _score(expected: str, got: str) -> str:
    if got.startswith("timeout"):
        return "timeout"
    if got in ("ZERO", "NONZERO"):
        return "correct" if got == expected else "wrong"
    return "undecided"


def main(timeout: float = 20.0) -> None:
    rows = []
    log = open(os.path.join(HERE, "bench_cross.log"), "w", encoding="utf-8")
    for cid, desc, expected, zb, _sb in all_cases():
        row = {"id": cid, "desc": desc, "expected": expected}
        rn = _run_rn(zb)
        row["rn"] = rn
        row["rn_score"] = ("correct" if (rn["status"] == expected and rn["verified"]) else
                           ("undecided" if rn["status"] == "UNDECIDED" else "wrong"))
        for method in ("simplify", "equals", "nsimplify", "numeric"):
            t0 = time.perf_counter()
            try:
                p = subprocess.run([sys.executable, os.path.abspath(__file__), "--worker", cid, method],
                                   capture_output=True, text=True, timeout=timeout, cwd=HERE)
                lines = [ln for ln in p.stdout.splitlines() if ln.startswith("{")]
                out = json.loads(lines[-1])["out"] if lines else f"crash: {p.stderr.strip()[-80:]}"
            except subprocess.TimeoutExpired:
                out = f"timeout>{int(timeout)}s"
            row[method] = out
            row[method + "_s"] = round(time.perf_counter() - t0, 2)
            row[method + "_score"] = _score(expected if expected != "UNDEFINED" else "UNDEFINED", out)
        row["tca"] = TCA_NOTE
        rows.append(row)
        line = (f"{cid}: rn={rn['status']}/{'ok' if rn['verified'] else 'NO'} ({rn['decide_s']}s+{rn['verify_s']}s) "
                f"simplify={row['simplify']} ({row['simplify_s']}s) equals={row['equals']} ({row['equals_s']}s) "
                f"nsimplify={row['nsimplify']} ({row['nsimplify_s']}s) numeric={row['numeric']} ({row['numeric_s']}s)")
        print(line, file=sys.stderr, flush=True)
        print(line, file=log, flush=True)
    log.close()
    with open(os.path.join(HERE, "bench_cross.json"), "w", encoding="utf-8") as f:
        json.dump({"python": sys.version, "sympy": sp.__version__, "timeout_s": timeout, "rows": rows}, f, indent=1)
    _write_md(rows, timeout)


def _write_md(rows, timeout) -> None:
    methods = ["rn", "simplify", "equals", "nsimplify", "numeric"]
    names = {"rn": "RN procedure (verified)", "simplify": "sympy simplify==0", "equals": "sympy equals(0)",
             "nsimplify": "sympy nsimplify==0", "numeric": "sympy.N 30 digits, abs(v)<1e-25"}
    decided = [r for r in rows if r["expected"] in ("ZERO", "NONZERO")]
    undef = [r for r in rows if r["expected"] == "UNDEFINED"]
    out = []
    out.append(f"# Cross benchmark ({len(rows)} cases: {len(decided)} decidable, {len(undef)} undefined; "
               f"subprocess limit {int(timeout)} s)\n")
    out.append("## Summary\n")
    out.append("| engine | correct ZERO | correct NONZERO | wrong | undecided | timeout | total time (s) |")
    out.append("|---|---|---|---|---|---|---|")
    nz = sum(1 for r in decided if r["expected"] == "ZERO")
    nn = sum(1 for r in decided if r["expected"] == "NONZERO")
    for m in methods:
        if m == "rn":
            cz = sum(1 for r in decided if r["expected"] == "ZERO" and r["rn_score"] == "correct")
            cn = sum(1 for r in decided if r["expected"] == "NONZERO" and r["rn_score"] == "correct")
            wrong = sum(1 for r in decided if r["rn_score"] == "wrong")
            und = sum(1 for r in decided if r["rn_score"] == "undecided")
            tmo = 0
            tt = sum(r["rn"]["decide_s"] + r["rn"]["verify_s"] for r in rows)
        else:
            cz = sum(1 for r in decided if r["expected"] == "ZERO" and r[m + "_score"] == "correct")
            cn = sum(1 for r in decided if r["expected"] == "NONZERO" and r[m + "_score"] == "correct")
            wrong = sum(1 for r in decided if r[m + "_score"] == "wrong")
            und = sum(1 for r in decided if r[m + "_score"] == "undecided")
            tmo = sum(1 for r in decided if r[m + "_score"] == "timeout")
            tt = sum(r[m + "_s"] for r in rows)
        out.append(f"| {names[m]} | {cz}/{nz} | {cn}/{nn} | {wrong} | {und} | {tmo} | {tt:.1f} |")
    out.append(f"| FLINT tca | {TCA_NOTE} | {TCA_NOTE} | | | | |")
    out.append("")
    undef_line = []
    for m in methods[1:]:
        vals = [r[m] for r in undef]
        undef_line.append(f"{names[m]}: {', '.join(vals)}")
    out.append(f"Undefined inputs (U01, U02): RN answers UNDEFINED with a ZERO sub-certificate; "
               + "; ".join(undef_line) + ".\n")
    out.append("## Per case\n")
    out.append("| id | expected | RN (verified, digits, s) | simplify | equals | nsimplify | numeric | tca |")
    out.append("|---|---|---|---|---|---|---|---|")
    for r in rows:
        rn = r["rn"]
        out.append(f"| {r['id']} | {r['expected']} | {rn['status']} ({'ok' if rn['verified'] else 'NO'}, {rn['dps']}, "
                   f"{rn['decide_s'] + rn['verify_s']:.2f}) | {r['simplify']} | {r['equals']} | {r['nsimplify']} | "
                   f"{r['numeric']} | {r['tca']} |")
    out.append("")
    out.append("## Case descriptions\n")
    for r in rows:
        out.append(f"- {r['id']}: {r['desc']}")
    with open(os.path.join(HERE, "bench_cross.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "--worker":
        _worker(sys.argv[2], sys.argv[3])
    else:
        main(float(sys.argv[1]) if len(sys.argv) > 1 else 20.0)
