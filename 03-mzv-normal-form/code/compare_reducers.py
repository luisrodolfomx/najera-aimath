"""
compare_reducers.py -- exact comparison of the Hoffman coordinates produced by
reduce_confluence.py and reduce_eds.py (results/confluence_wNN.json vs
results/eds_wNN.json).  Agreement is expected: under hypothesis (C) the
coordinates are unique (Remark 3 of the note); disagreement would show a bug
in one reducer or a missing relation.
"""
from __future__ import annotations

import json
import os
import sys
from fractions import Fraction

RES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")


def load(name, N):
    p = os.path.join(RES, "%s_w%02d.json" % (name, N))
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def main():
    wmin = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    wmax = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    print("| weight | indices | Hoffman order equal | coordinates identical (exact) | max |difference| |")
    print("|---|---|---|---|---|")
    for N in range(wmin, wmax + 1):
        a, b = load("confluence", N), load("eds", N)
        if a is None or b is None or "coords" not in b:
            print("| %d | - | - | one of the files is missing | - |" % N)
            continue
        same_h = a["hoffman"] == b["hoffman"]
        worst = Fraction(0)
        n = 0
        for k, v in a["coords"].items():
            vb = b["coords"][k]
            for x, y in zip(v, vb):
                worst = max(worst, abs(Fraction(x) - Fraction(y)))
            n += 1
        print("| %d | %d | %s | %s | %s |" % (N, n, same_h, "yes" if worst == 0 else "NO", worst))


if __name__ == "__main__":
    main()
