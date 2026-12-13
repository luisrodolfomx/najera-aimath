# zero_test: prototype zero recognition for exp-log constants

Prototype accompanying the memo `analysis/constructive/B_schanuel_zero_test_prototype.md`.
It decides whether a constant built from rationals, exact algebraic numbers, `+ - * /`,
`exp` and the principal `log` is zero, with certificates for both answers:

- **NONZERO**: a certified complex ball (centre, radius) that excludes 0.
- **ZERO**: an exact symbolic identity over the algebraic numbers, after eliminating
  generators with integer relations found by PSLQ and *verified* symbolically.
- **UNDEFINED**: a division by zero or a log of zero inside the expression (decided recursively).
- **UNDECIDED**: the precision budget ran out (under Schanuel's conjecture this only
  means the budget was too small, or a documented gap of the prototype was hit).

Correctness of ZERO/NONZERO is unconditional. Termination is what depends on
Schanuel's conjecture, exactly as in Richardson's procedure. See the memo for the argument
and for the gaps between this prototype and Richardson's full procedure.

## Requirements

Python 3.10+, `mpmath` (tested 1.3.0), `sympy` (tested 1.14.0). No other dependency.
`python-flint`/Arb is not required; the ball arithmetic is implemented in `zero_test.py`
with explicit Lipschitz bounds (see the caveat in the module docstring).

## Usage

```python
from zero_test import *
import sympy as sp

decide(exp(log(2) + log(3)) - 6).status            # 'ZERO'
decide(exp(I*PI) + 1)                              # ZERO, with the relation used
decide(exp(PI*A(sp.sqrt(163))) - 744 - 640320**3)  # NONZERO at 60 digits
decide(log(A(1 + sp.sqrt(2))) + log(A(sp.sqrt(2) - 1)))   # ZERO (type-2 certificate)
```

Building blocks: `Q(p, q)` exact rational, `A(sympy_expr)` exact algebraic number
(radicals, `I`, `CRootOf`), `exp`, `log`, `sqrt`, `root(x, n)`, `x ** Fraction(p, q)`,
constants `I`, `PI` (= log(-1)/i), `E`, `IPI` (= i*pi). Python ints are accepted; floats
are rejected (they are not exact). Powers of transcendental arguments become
`exp(q*log(x))`, principal branch, as in Richardson.

Command line:

```
python zero_test.py "exp(log(2)+log(3)) - 6"
python zero_test.py "exp(PI*A(sp.sqrt(163))) - 744 - 640320**3" 200
```

`decide(e, max_dps=800, start_dps=30, verbose=False)` returns a `Result` with
`status`, `dps`, `center`, `radius`, `relations` (the eliminations applied, human
readable), `certificate`, `seconds`, `note`.

## Tests and comparison

```
python test_zero_test.py        # 57 cases + 4 API tests, prints a timing table, writes results.json
python compare_sympy.py 60      # sympy simplify / equals / nsimplify on the same cases (subprocess per call)
python cases.py                 # list the cases
```

`python -I` cannot be used here if mpmath/sympy are installed in the user site
directory (the `-I` flag disables user site packages); the suite was run with plain
`python` for that reason.

## Files

- `zero_test.py` : ball arithmetic, expression DAG, symbolic model, decision procedure, CLI.
- `cases.py`     : 45 handcrafted cases (28 zero identities, 15 near-zero nonzeros, 2 undefined)
                   plus 12 deterministic random cases (6 zero by construction, 6 nonzero).
- `test_zero_test.py`, `compare_sympy.py` : runners described above.
- `stress.py`    : limit probes S1..S14 quoted in the memo.
- `results.json`, `compare_sympy.json`, `compare_sympy_table.md`, `compare_sympy.log` : outputs of the last run (2026-12-13).
