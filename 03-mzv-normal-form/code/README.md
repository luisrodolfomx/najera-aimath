# Code for "Equality of multiple zeta values is decidable after the Hoffman basis theorem"

Implementation of the decision procedure of the note (`../main.md`, Sections 2, 3, 5):
reduction of every admissible multiple zeta value (MZV) of weight `w` to the Hoffman
indices of weight `w`, by two independent reducers, with numerical verification and an
exact certificate format.

Requirements: Python 3 with the standard library, `mpmath` (numerics), `numpy`
(only for the modular linear algebra used above weight 10). `sympy` is not needed.
Run every script with plain `python` from this directory.

## Files

| File | What it does |
|---|---|
| `mzv_core.py` | Indices and words (`word_of_index`, `index_of_word`, `admissible_indices`, `hoffman_indices`, `hoffman_dimension`), stuffle product of indices, shuffle product of words, duality (`dual_word`, `tau_infty`), numerical evaluator `mzv_numeric(k, dps)` (Hoelder convolution at 1/2: `I(0;w;1) = sum_{w=uv} Li_u(1/2) Li_{tau(v)}(1/2)`, geometric convergence). `python mzv_core.py` runs the self-test (`zeta(2)=pi^2/6`, `zeta(1,2)=zeta(3)`, `zeta(1,3)=zeta(4)/4`, `zeta(2,2)=3zeta(4)/4`, `zeta(1,1,2)=zeta(4)`, `zeta(2,3)+zeta(3,2)=zeta(2)zeta(3)-zeta(5)`, ...). |
| `reduce_confluence.py` | Hirose's construction (arXiv:2610.23719, Sections 2, 5, 6): algebraic differential operators `d_{a,b}`, `T^{01}`, doubling `Delta`, `D_r`, `pi`, `V(k)`, `R(k)`, `phi_tensor`, `phi_sh`, `lambda`, `tau_infty`, `cf'(w) = tau_infty(lambda(w)) - lambda(phi_sh(w))`; builds `cf'(R(k))` for every non-Hoffman `k`, assembles `M_N`, `M'_N`, checks that `M_N` is lower triangular mod 2 with unit diagonal, solves over `Q` and writes the Hoffman coordinates `N(k)` and the relations to `results/confluence_wNN.json`. |
| `reduce_eds.py` | Fallback and cross-check: regularized double shuffle relations (finite double shuffle, `reg_sh(w_1 sh w_0 - w_1 * w_0)` with `w_1` non-admissible) plus duality. Computes the rank of the relation space, compares it with `2^{w-2} - d_w`, solves exactly, and checks that every generated relation lies in the span. **Conditional** on the completeness of these relations in the weight considered (Ihara-Kaneko-Zagier conjecture); see the note, Section 4. Output `results/eds_wNN.json`. |
| `compare_reducers.py` | Exact comparison of the two coordinate tables, weight by weight. |
| `verify_numeric.py` | For every index (or a sample), checks `|zeta(k) - sum_b N(k)_b zeta(b)|` with mpmath at 60 digits (70 working digits). Prints a table (weight, indices, max discrepancy, time). |
| `certificates/make_certificate.py` | Builds an HHN certificate (JSON) for a polynomial expression in MZVs with rational coefficients: stuffle linearization, per-weight Hoffman coordinates, the confluence relations used as explicit word polynomials, the multipliers exhibiting each reduction as an exact word identity, and the result vectors. `python make_certificate.py examples` writes the worked examples. |
| `certificates/verify_certificate.py` | Re-checks a certificate with exact arithmetic on words only (no numerics). `--recompute` rebuilds every listed relation as `cf'(R(b))` from Hirose's construction and compares. |
| `RESULTS.md` | Tables, timings, raw output excerpts, caveats. |
| `section_v2.md` | Markdown fragment for the note (implementation section). |

## How to run

```bash
python mzv_core.py                                    # self-test of the core (about 0.2 s)
python reduce_confluence.py --selftest                # Hirose-Sato worked example, V(8,5,8,10), cf'(R(k)) = 0 numerically to weight 6
python reduce_confluence.py --wmin 2 --wmax 10        # confluence reduction, writes results/confluence_w02..10.json (about 2.5 min)
python reduce_confluence.py --wmin 11 --wmax 11 --method modular   # about 6 min
python reduce_confluence.py --wmin 12 --wmax 12 --method modular   # see RESULTS.md for the time
python reduce_eds.py --wmin 2 --wmax 10               # double shuffle + duality (about 30 s)
python reduce_eds.py --wmin 11 --wmax 12 --method modular
python compare_reducers.py 2 12                       # exact agreement of the two tables
python verify_numeric.py --reducer confluence --wmin 2 --wmax 12 --dps 60 --full 11 --sample 64
python verify_numeric.py --reducer eds --wmin 2 --wmax 12 --dps 60 --full 11 --sample 64
cd certificates && python make_certificate.py examples && python verify_certificate.py --recompute example_*.json
```

`--method exact` forces Fraction Gauss-Jordan; `--method modular` uses several 31-bit primes
with numpy, Chinese remaindering, rational reconstruction, and then an exact check that
`M_N Y = M'_N` holds with Fractions (so the result is exact, the primes only speed up the search).

## Conventions

Indices `k = (k_1, ..., k_d)` with `zeta(k) = sum_{0<n_1<...<n_d} n_1^{-k_1} ... n_d^{-k_d}`,
admissible when `k_d >= 2` (Hirose's convention; the classical `zeta(2,1) = zeta(3)` reads
`zeta(1,2) = zeta(3)` here). Words `w(k) = e_1 e_0^{k_1-1} ... e_1 e_0^{k_d-1}` with letters
`0`, `1`; the auxiliary letter `e_z` is `2`, and `e_{z_s}` is `10 + s`. Inside
`reduce_confluence.py` the word `w(k)` represents `(-1)^d zeta(k)` (Hirose's `zeta^cf`), and
`eval_hirose` applies exactly that map; the coordinates written to `results/` are for the plain
numbers: `zeta(k) = sum_b N(k)_b zeta(b)`.

## Result files

`results/confluence_wNN.json`: `hoffman` (ordered list), `coords` (index string `"k1,k2,..."` to
list of rational strings), `relations` (index `b` to the word polynomial `cf'(R(b))`, words as
strings over `0,1`), `diagnostics`. `results/eds_wNN.json`: same `coords`, plus the selected
independent relations with their names (`FDS`, `EDS`, `DUAL`).
