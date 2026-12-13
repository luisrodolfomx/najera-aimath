"""
compare_sympy.py -- how sympy's heuristics behave on the same cases.

For each case the equivalent sympy expression is built and three things are
tried, each in a fresh subprocess with a time limit (sympy can hang):

  simplify   : sympy.simplify(expr) == 0            (symbolic rewriting)
  equals     : expr.equals(0)                       (numeric test + some algebra)
  nsimplify  : sympy.nsimplify(expr) == 0           (numeric recognition, PSLQ-like)

Output: a markdown table on stdout and compare_sympy.json.
Run:    python compare_sympy.py [timeout_seconds]
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def _worker(cid: str, method: str) -> None:
    import sympy as sp
    import cases
    for c, desc, expected, zb, sb in cases.all_cases():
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
            else:
                v = sp.nsimplify(expr)
                out = "ZERO" if v == 0 else f"other: {sp.sstr(v)[:40]}"
        except Exception as exc:  # noqa: BLE001
            out = f"error: {type(exc).__name__}"
        print(json.dumps({"out": out}))
        return


def main(timeout: float = 60.0) -> None:
    import cases
    rows = []
    for cid, desc, expected, zb, sb in cases.all_cases():
        row = {"id": cid, "desc": desc, "expected": expected}
        for method in ("simplify", "equals", "nsimplify"):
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
        rows.append(row)
        print(f"{cid}: simplify={row['simplify']} ({row['simplify_s']}s) equals={row['equals']} "
              f"({row['equals_s']}s) nsimplify={row['nsimplify']} ({row['nsimplify_s']}s)", file=sys.stderr)
    with open(os.path.join(HERE, "compare_sympy.json"), "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=1)
    print("| id | expected | simplify==0 | equals(0) | nsimplify==0 |")
    print("|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['id']} | {r['expected']} | {r['simplify']} | {r['equals']} | {r['nsimplify']} |")


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "--worker":
        _worker(sys.argv[2], sys.argv[3])
    else:
        main(float(sys.argv[1]) if len(sys.argv) > 1 else 60.0)
