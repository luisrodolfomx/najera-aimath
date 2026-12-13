# Results of the implementation (run on 13 December 2026)

Every number below comes from a run executed on this machine (Windows 11, Python 3.14.0,
mpmath 1.3.0, numpy 2.4.4, pure Python otherwise; one laptop core per job). Raw excerpts are
quoted from the log files kept next to the scripts (`results_*.log`,
`certificates/*.log`). Anything not backed by a run is marked **[unverified]**.

## 1. Core self-test (`python mzv_core.py`)

```
  zeta(2) = pi^2/6                                                       |diff| = 1.8111e-71
  zeta(3) = mpmath zeta(3)                                               |diff| = 1.0867e-70
  zeta(1,2) = zeta(3)   [Euler; zeta(2,1) in the other convention]       |diff| = 1.0867e-70
  zeta(1,3) = zeta(4)/4                                                  |diff| = 9.0557e-72
  zeta(2,2) = 3 zeta(4)/4                                                |diff| = 1.8111e-71
  zeta(1,1,2) = zeta(4)                                                  |diff| = 5.4334e-71
  zeta(2,3)+zeta(3,2) = zeta(2)zeta(3)-zeta(5)                           |diff| = 8.1501e-71
  zeta(2,2,2) = pi^6/5040                                                |diff| = 6.7918e-72
  duality zeta(1,1,1,2) = zeta(5)                                        |diff| = 0.0
  stuffle zeta(2)zeta(3) = zeta(2,3)+zeta(3,2)+zeta(5)                   |diff| = 7.2445e-71
  shuffle e_1e_0 sh e_1e_0e_0 = zeta(2)zeta(3)                           |diff| = 7.2445e-71
  max |diff| over checks: 1.0867e-70  (dps=60)
mzv_core selftest OK in 0.13s
```

Counting checks passed for weights 2 to 12: `2^{w-2}` admissible indices, `d_w` Hoffman indices
with `d_2..d_12 = 1,1,1,2,2,3,4,5,7,9,12`.

## 2. Confluence reducer (Hirose, Section 6): `python reduce_confluence.py --selftest`

```
  Hirose-Sato worked example (w = e_z e_1 e_0) reproduced: cf(w) = -e_1e_1e_0 - e_1e_0e_0
  V(8,5,8,10) matches the paper's example
  24 relations cf'(R(k)), weights 2..6: max |numerical value| = 5.6007e-60
```

The first line is the example after Definition 22 of Hirose and Sato (2019): `phi_sh(e_z e_1 e_0)`
and `lambda(w - phi_sh(w)) = -e_1^2 e_0 - e_1 e_0^2` agree with the paper symbol by symbol. The
third line evaluates every relation `cf'(R(k))` of weight at most 6 under Hirose's map
`[w(k)] -> (-1)^d zeta(k)` at 50 digits.

### 2.1 Reduction, weights 2 to 12 (`python reduce_confluence.py --wmin 2 --wmax 10`, then `--wmin 11 --wmax 11 --method modular`, `--wmin 12 --wmax 12 --method modular`)

| weight | admissible | d_w | non-Hoffman (rows of M_N) | M_N lower triangular mod 2, unit diagonal | nnz(M_N) | max entry of M_N, M'_N | max denominator of N(k) | max numerator | relations (s) | solve (s) | solver |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 1 | 1 | 0 | yes (empty) | 0 | 0 | 1 | 1 | 0.0 | 0.0 | exact |
| 3 | 2 | 1 | 1 | yes | 1 | 1 | 1 | 1 | 0.0 | 0.0 | exact |
| 4 | 4 | 1 | 3 | yes | 7 | 19 | 3 | 4 | 0.0 | 0.0 | exact |
| 5 | 8 | 2 | 6 | yes | 17 | 57 | 5 | 6 | 0.0 | 0.0 | exact |
| 6 | 16 | 2 | 14 | yes | 104 | 159 | 9 | 59 | 0.0 | 0.0 | exact |
| 7 | 32 | 3 | 29 | yes | 460 | 1536 | 453 | 889 | 0.1 | 0.1 | exact |
| 8 | 64 | 4 | 60 | yes | 1956 | 15512 | 4125 | 74264 | 0.6 | 0.6 | exact |
| 9 | 128 | 5 | 123 | yes | 8668 | 150884 | 43785 | 598324 | 4.4 | 8.1 | exact |
| 10 | 256 | 7 | 249 | yes | 35998 | 3002268 | 591734421 | 125350208272 | 41.3 | 81.8 | exact Fraction Gauss-Jordan |
| 11 | 512 | 9 | 503 | yes | 151906 | 58759648 | 516463938375 | 82521928359779 | 336.1 | 15.5 | 4 primes + CRT + rational reconstruction, then exact check of M Y = M' |
| 12 | 1024 | 12 | 1012 | yes | 630638 | 903567144 | 173834855221458375 | 591555898214971813031 | 14172 s (236.2 min) | 91 s (1.5 min) | primes [2147483647, 2147483629, 2147483587, 2147483579, 2147483563] + CRT + rational reconstruction, then exact check of M Y = M' |

Raw lines (weights 10 and 11):

```
weight 10: adm= 256 hoff= 7 non= 249 | tri_mod2=True | M nnz=35998 maxabs=3002268 | maxden=591734421 maxnum=125350208272 | rel 41.3s solve 81.8s total 123.3s | exact Fraction Gauss-Jordan
weight 11: adm= 512 hoff= 9 non= 503 | tri_mod2=True | M nnz=151906 maxabs=58759648 | maxden=516463938375 maxnum=82521928359779 | rel 336.1s solve 15.5s total 352.1s | modular+CRT, primes=[2147483647, 2147483629, 2147483587, 2147483579], verified exactly
weight 12: adm=1024 hoff=12 non=1012 | tri_mod2=True | M nnz=630638 maxabs=903567144 | maxden=173834855221458375 maxnum=591555898214971813031 | rel 14171.9s solve 90.9s total 14263.9s | modular+CRT, primes=[2147483647, 2147483629, 2147483587, 2147483579, 2147483563], verified exactly
```

"Triangular mod 2" means: with the non-Hoffman indices ordered by nondecreasing `o(k)`,
`m_{k,b} = [k = b] (mod 2)` whenever `o(b) >= o(k)`, exactly the statement of Hirose's Section 1.3
derived from Proposition 6. It was checked entry by entry in every weight. All denominators of
all coordinates are odd in every weight computed (checked by script for weights 10, 11, 12), as
Theorem 4 (coefficients in `Z_(2)`) requires.

Small-weight coordinates (Hoffman basis order as listed), from `results/confluence_w0N.json`:

```
weight 4  hoffman [[2,2]]      zeta(4) = 4/3,   zeta(1,1,2) = 4/3,   zeta(1,3) = 1/3
weight 5  hoffman [[2,3],[3,2]] zeta(5) = (4/5, 6/5),  zeta(1,4) = (-1/5, 1/5),  zeta(1,1,3) = (-1/5, 1/5)
weight 6  hoffman [[2,2,2],[3,3]] zeta(6) = (16/3, 0),  zeta(2,4) = (-16/9, 2),  zeta(4,2) = (52/9, -2)
weight 10 zeta(1,...,1,2) [8 ones] = zeta(10) = 1280/3 zeta(2,2,2,2,2)
weight 12 zeta(12) = 707584/105 zeta(2,2,2,2,2,2)        (EDS table; confluence table gives the same value; all denominators odd: True)
```

(`zeta(4) = 4/3 zeta(2,2)`, `zeta(6) = 16/3 zeta(2,2,2)`, `zeta(10) = 1280/3 zeta(2^5)` and
`zeta(12) = 707584/105 zeta(2^6)` agree with `zeta(2^n) = pi^{2n}/(2n+1)!` and the Bernoulli
values of `zeta(2n)`; `zeta(5) = 4/5 zeta(2,3) + 6/5 zeta(3,2)` agrees with the classical
`zeta(3,2) = 3 zeta(2)zeta(3) - 11/2 zeta(5)`, `zeta(2,3) = 9/2 zeta(5) - 2 zeta(2)zeta(3)` after
swapping the convention.)

## 3. Double shuffle + duality reducer (`python reduce_eds.py --wmin 2 --wmax 10`; `--wmin 11 --wmax 12 --method modular`)

Conditional reducer: see the label in `reduce_eds.py`. Relations generated: finite double shuffle
for pairs of admissible indices, `reg_sh(w_1 sh w_0 - w_1 * w_0)` for `w_1` non-admissible, and
duality. Rank modulo `p = 2^31 - 1` selects an independent subset; the subset is solved exactly;
then every generated relation is checked exactly to lie in the span (which makes the rank over Q
exact).

```
| weight | adm | d_w | relations generated | rank mod p | 2^(w-2)-d_w | all relations in span (exact) | max den | times gen/select/solve/check (s) |
| 2 | 1 | 1 | 0 | 0 | 0 | yes | 1 | 0.0 / 0.2 / 0.0 / 0.0 |
| 3 | 2 | 1 | 2 | 1 | 1 | yes | 1 | 0.0 / 0.0 / 0.0 / 0.0 |
| 4 | 4 | 1 | 5 | 3 | 3 | yes | 3 | 0.0 / 0.0 / 0.0 / 0.0 |
| 5 | 8 | 2 | 14 | 6 | 6 | yes | 5 | 0.0 / 0.0 / 0.0 / 0.0 |
| 6 | 16 | 2 | 33 | 14 | 14 | yes | 9 | 0.0 / 0.0 / 0.0 / 0.0 |
| 7 | 32 | 3 | 80 | 29 | 29 | yes | 453 | 0.0 / 0.0 / 0.0 / 0.0 |
| 8 | 64 | 4 | 182 | 60 | 60 | yes | 4125 | 0.0 / 0.0 / 0.3 / 0.0 |
| 9 | 128 | 5 | 416 | 123 | 123 | yes | 43785 | 0.1 / 0.1 / 2.4 / 0.1 |
| 10 | 256 | 7 | 924 | 249 | 249 | yes | 591734421 | 0.3 / 0.6 / 25.1 / 0.7 |
| 11 | 512 | 9 | 2048 | 503 | 503 | yes | 516463938375 | 1.4 / 5.3 / 8.5 / 3.9 |
| 12 | 1024 | 12 | 4472 | 1012 | 1012 | yes | 173834855221458375 | 5.3 / 27.1 / 82.6 / 19.9 |
```

So in every weight from 2 to 12 the rank of (regularized double shuffle + duality) equals
`2^{w-2} - d_w` exactly, and the quotient has dimension `d_w` with the Hoffman words as a basis.
This is the Ihara–Kaneko–Zagier conjecture in these weights (known before from the Data Mine) and
is used here only as a cross-check.

## 4. Agreement of the two reducers (`python compare_reducers.py 2 12`)

```
| weight | indices | Hoffman order equal | coordinates identical (exact) | max |difference| |
| 2 | 1 | True | yes | 0 |
| 3 | 2 | True | yes | 0 |
| 4 | 4 | True | yes | 0 |
| 5 | 8 | True | yes | 0 |
| 6 | 16 | True | yes | 0 |
| 7 | 32 | True | yes | 0 |
| 8 | 64 | True | yes | 0 |
| 9 | 128 | True | yes | 0 |
| 10 | 256 | True | yes | 0 |
| 11 | 512 | True | yes | 0 |
| 12 | 1024 | True | yes | 0 |
```

## 5. Numerical verification (`python verify_numeric.py --reducer confluence|eds --dps 60`)

Every admissible index of weights 2 to 12 was checked (no sampling was needed: the evaluator takes
about 40 ms per index at 70 working digits). Tolerance for a pass: `1e-55`.

Confluence table:

```
| weight | indices checked / total | max |zeta(k) - Hoffman combination| | worst index | time (s) |
| 2 | 1 / 1 | 0.0 | None | 0.0 |
| 3 | 2 / 2 | 0.0 | None | 0.0 |
| 4 | 4 / 4 | 3.6223e-71 | (1, 1, 2) | 0.0 |
| 5 | 8 / 8 | 9.0557e-71 | (5,) | 0.0 |
| 6 | 16 / 16 | 1.3584e-70 | (3, 1, 2) | 0.1 |
| 7 | 32 / 32 | 5.4334e-71 | (4, 1, 2) | 0.3 |
| 8 | 64 / 64 | 1.2678e-70 | (1, 1, 1, 1, 1, 1, 2) | 0.6 |
| 9 | 128 / 128 | 7.2445e-71 | (1, 1, 1, 1, 1, 1, 1, 2) | 1.6 |
| 10 | 256 / 256 | 1.1772e-70 | (2, 1, 1, 1, 1, 1, 1, 2) | 3.3 |
| 11 | 512 / 512 | 9.9612e-71 | (3, 1, 1, 1, 1, 1, 1, 2) | 12.8 |
| 12 | 1024 / 1024 | 1.2678e-70 | (3, 1, 1, 1, 1, 1, 1, 1, 2) | 38.5 |
overall max discrepancy: 1.2678e-70  -> PASS
```

EDS table: identical discrepancies for weights 2 to 11 (the coordinates are identical), and

```
| 12 | 1024 / 1024 | 1.2678e-70 | (3, 1, 1, 1, 1, 1, 1, 1, 2) | 40.0 |
overall max discrepancy: 1.2678e-70  -> PASS
```

The discrepancies are at the level of the 70 working digits, so the checks are limited by the
arithmetic, not by the reduction.

## 6. Certificates (`cd certificates; python make_certificate.py examples; python verify_certificate.py --recompute example_*.json`)

```
equality_zeta12_minus_zeta3            weight 3: result vector ['0'] (Hoffman [[3]])          verdict: equal to zero
equality_zeta13_minus_quarter_zeta4    weight 4: result vector ['0'] (Hoffman [[2, 2]])       verdict: equal to zero
inequality_zeta5_minus_zeta3zeta2      weight 5: result vector ['-1', '-1'] (Hoffman [[2, 3], [3, 2]])   verdict: nonzero
equality_mixed_weights_products        weight 4: result vector ['0'] (Hoffman [[2, 2]])       verdict: equal to zero
```

All four verified with `--recompute` (exit status 0); the checker rebuilt every listed relation
`cf'(R(b))` from Hirose's construction, confirmed each word identity
`(-1)^{d(k)} w(k) - sum_b N(k)_b (-1)^{d(b)} w(b) = sum_b mu_{k,b} cf'(R(b))` exactly, recomputed
the stuffle expansions (`zeta(3)zeta(2) = zeta(3,2) + zeta(2,3) + zeta(5)`, `zeta(2)^2 = 2 zeta(2,2) + zeta(4)`)
and the result vectors. Excerpt:

```
example_inequality_zeta5_minus_zeta3zeta2.json
  [ok] stuffle expansion of [(3,), (2,)] recomputed and matches
  [ok] weight 5: word identity for zeta(2,3) = ['1', '0'] . Hoffman holds exactly (0 relations used)
  [ok] weight 5: word identity for zeta(3,2) = ['0', '1'] . Hoffman holds exactly (0 relations used)
  [ok] weight 5: result vector ['-1', '-1'] recomputed and matches
  => VERIFIED; verdict: nonzero
```

In weight 5 the linearization of `zeta(5) - zeta(3)zeta(2)` is `-zeta(3,2) - zeta(2,3)`, both
Hoffman words, so no relation is needed and the vector `(-1, -1)` in the basis
`(zeta(2,3), zeta(3,2))` is immediate; the meaning "the real number is nonzero" rests on (B) and (C).

Negative test (the checker is not vacuous): three tampered copies of the `zeta(1,3) - zeta(4)/4`
certificate were fed to `verify_certificate.py --recompute`: a changed coordinate (`1/3 -> 1/2`),
a changed coefficient inside one relation polynomial, and a flipped verdict. All three were
rejected (exit status 1):

```
tampered_1 exit=1 :: => NOT VERIFIED; verdict: equal to zero
tampered_2 exit=1 :: => NOT VERIFIED; verdict: equal to zero
tampered_3 exit=1 :: => NOT VERIFIED; verdict: nonzero
```

## 7. Caveats

1. **Hypothesis (C) is not tested** by anything here. Numerical agreement to 70 digits and the
   agreement of two reducers are consistent with any correct reduction and say nothing about the
   independence of the Hoffman numbers.
2. **What is tested of (B):** in weights 2 to 12, the relations `cf'(R(k))` built as in Hirose's
   Section 6 hold numerically (weights 2 to 6 directly; all weights through the coordinates), `M_N`
   has the predicted mod-2 triangular shape, `det M_N` is odd, and all coordinates have odd
   denominators. Nothing is tested beyond weight 12.
3. **Fidelity of the construction.** Every step of Sections 2, 5 and 6 of Hirose was implemented
   as written. The one choice made outside the text of Hirose is the map `lambda`, implemented as
   `(e_z -> e_1) o reg_{e_z}` on `A_z^{-1}` (words whose last letter other than `e_z` is `e_0`), which
   is Hirose and Sato's Definition 19 restricted to `A_z^{-1}` (their Remark after Definition 22
   states that `lambda = reg o (z -> 1)` there). The proof of Hirose's Proposition 6(i) shows that
   `R(k)` lies in `A_z^{-1}`; the code raises an error on any other input and never did.
4. **No comparison with the Data Mine or HyperInt tables** was made (not available offline in this
   session). The 70-digit check of every index of weight at most 12 and the exact agreement with the
   double shuffle reduction stand in for it. **[unverified]:** that the Data Mine's basis choice for
   each weight is the Hoffman basis (it is not; a change of basis would be needed for a direct
   comparison).
5. **Linear algebra.** Up to weight 10, exact Fractions. For weights 11 and 12 (and the EDS
   reducer at 11 and 12) the solution was found modulo several 31-bit primes and reconstructed, then
   `M Y = M'` (respectively `A Y = -B`) was re-checked exactly with Fractions, so the tables are
   exact; the primes only speed up the search.
6. **Scale.** Pure Python: 2 min for weights 2 to 10, 6 min for weight 11, 14264 s (237.7 min) for
   weight 12. Building the relations (not the solve) dominates from weight 11 on, because the
   number of terms of `T^{01} V(k)` and of `D_r Delta T^{01} V(k)` grows quickly with `o(k)`:
   at weight 12 the first 756 relations took 608 s, relations 757 to 1008 (the indices with the
   largest `o(k)`, built last) took 13532 s, and the last four took 32 s in total; the log lines
   `756/1012 relations built (608.3s)` and `1008/1012 relations built (14139.9s)` record the jump.
   The relations are built one index at a time with memoized `T^{01}` and `phi_tensor`; no profiling
   was done, so where exactly the time goes inside that stretch is **[unverified]**.
   Weight 12 is the practical limit of this code; the Data Mine's weight 22 is far out of reach.
7. **Conventions.** Hirose's: `zeta(k_1,...,k_d) = sum_{0<n_1<...<n_d}`, admissible when
   `k_d >= 2`. The classical `zeta(2,1) = zeta(3)` and `zeta(3,1) = zeta(4)/4` read
   `zeta(1,2) = zeta(3)` and `zeta(1,3) = zeta(4)/4` here (the certificate files say so).
