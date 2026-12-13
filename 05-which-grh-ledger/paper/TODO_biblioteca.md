# Primary sources still to read before submission

Date: 13 December 2026. Every item below is cited in `paper/main.md` or in `data/ledger.csv` through a secondary source, or was read only in part. Each entry says where the text is, why it could not be read online, and exactly what must be checked. Checking order follows the weight of the item in the paper.

## Must read (the paper's claims depend on them)

| # | Source | Why not read | What to check |
|---|---|---|---|
| 1 | Bach, E. Explicit bounds for primality testing and related problems. Math. Comp. 55 (1990), 355-380 | AMS returned 403 | (a) Section 3: the exact wording of the ERH assumption (all Hecke L-functions?). (b) Theorem 2: statement and proof; confirm that only Dirichlet L-functions enter its explicit formula (rows L01, L03, L24). (c) Theorem 3 (cited by Wesolowski for K = Q): statement and hypothesis (row L26). (d) Theorem 4: exact statement, the constant 12, the quadratic constant 6, and whether the proof runs character by character so that restricting it to genus characters gives Lemma 1 with the constant 12 under Dirichlet GRH alone (Section 5 of the paper, Remark after Proposition 2). (e) Whether the proof of Theorem 4 also uses the residue or the zeros of zeta_K (relevant to S02). |
| 2 | Bach, E., Sorenson, J. Explicit bounds for primes in residue classes. Math. Comp. 65 (1996), 1717-1735 | AMS returned 403 | (a) Theorem 5.1: exact explicit bound for the least prime ideal with given Artin symbol; the paper currently quotes (4 log d_L + 2.5 n_L + 5)^2 from memory. (b) Whether the hypothesis is stated for the Dedekind zeta function of L or for the Hecke L-functions of L/K, and whether for L abelian over Q only Dirichlet L-functions enter. (c) Corollary 3.4 and Theorem 5.3 (least prime in a progression, rows L06). (d) The corollary on prime ideals in every class of a quadratic field (uses the Hilbert class field, not covered). Proposition 2 of the paper depends on (a) and (b). |
| 3 | Hafner, J. L., McCurley, K. S. A rigorous subexponential algorithm for computation of class groups. J. Amer. Math. Soc. 2 (1989), 837-850 | AMS returned 403 | Theorem 2 as quoted from Schoof: exact statement and the constant; where else ERH is used in the running-time analysis; the paper's own definition of ERH. Then read Schoof's source for the generator bound. |
| 4 | Adleman, L. M., Lenstra, H. W. Finding irreducible polynomials over finite fields. STOC 1986, 350-355 | Statement read (Leiden preprint); the proof of Proposition 3 was not analysed | Which field and which effective theorem (Lagarias and Odlyzko 1977, or Lagarias, Montgomery and Odlyzko 1979) the proof of Proposition 3 applies; whether the Kummer field of Lemma 2 or another field is used; what "extended Riemann hypothesis" means in the paper. Also open Bach and Shallit 1985 if it is the cited source of the bound. |
| 5 | Schoenfeld, L. Sharper bounds for the Chebyshev functions theta(x) and psi(x). II. Math. Comp. 30 (1976), 337-360 | AMS returned 403 | Corollary 1, inequality (6.18): constants 1/(8 pi) and thresholds 2657, 73.2, 599, and that RH is the only hypothesis. Compare with the Lean statement `Schoenfeld.schoenfeld_of_RH` (senamakel/schoenfeld-rh) for fidelity. |
| 6 | Shoup, V. New algorithms for finding irreducible polynomials over finite fields. Math. Comp. 54 (1990), 435-447 | PDF with Type 3 fonts, no extractable text | Which algorithm is conditional and which is unconditional with the p^(1/2) factor; whether the conditional one inherits Adleman and Lenstra's Proposition 3 or uses another input. |
| 7 | Shoup, V. Searching for primitive roots in finite fields. Math. Comp. 58 (1992), 369-380 | PDF unreadable | Theorem 1.3 and Proposition 4.1 (Dirichlet characters only?); Theorem 1.2 for F_(p^2) and the characters of the imaginary quadratic field it uses; the paper's definition of ERH. |
| 8 | Evdokimov, S. A. Factorization of polynomials over finite fields in subexponential time under GRH. ANTS I, LNCS 877 (1994), 209-219 | Springer blocked | Which field k and which non-residue step uses GRH; whether for k = F_p only Dirichlet characters are needed; the exact wording of the hypothesis. |
| 9 | Ronyai, L. Galois groups and factoring polynomials over finite fields. SIAM J. Discrete Math. 5 (1992), 345-365; and Factoring polynomials over finite fields, J. Algorithms 9 (1988); Combinatorica 9 (1989) | SIAM returned 403 | Exact hypothesis sentences; which fields' L-functions are used (Kummer extensions? Dedekind zeta of the splitting field?). |
| 10 | Hamdy, S., Moller, B. Security of cryptosystems based on class groups of imaginary quadratic orders. ASIACRYPT 2000, LNCS 1976, 234-247 | Springer blocked | Whether GRH is mentioned at all, and whether the parameter derivation cites Hafner-McCurley's running time or only heuristics. The row is coded by inference. |
| 11 | Huang, M.-D. Generalized Riemann hypothesis and factoring polynomials over finite fields. J. Algorithms 12 (1991), 464-481; and STOC 1985 | Not reachable | Exact hypothesis; whether the abelian case needs only Dirichlet L-functions (the catalogue's open question); the role of Kummer extensions. |

## Should read (rows coded from secondary sources)

| # | Source | What to check |
|---|---|---|
| 12 | Buchmann, J., Shoup, V. Constructing nonresidues in finite fields and the Extended Riemann Hypothesis. Math. Comp. 65 (1996), 1311-1326 | Only the title was read. Family of L-functions; exact statement. |
| 13 | Buchmann, J. A subexponential algorithm for the determination of class groups and regulators of algebraic number fields. Sem. Theor. Nombres Paris 1988-89 (1990), 27-41 | The two uses of GRH (generators, residue) in the original; the wording. |
| 14 | Ankeny, N. C. The least quadratic non residue. Ann. of Math. 55 (1952), 65-72 | Exact hypothesis; whether the theorem covers subgroups or only quadratic characters. |
| 15 | Lagarias, J. C., Odlyzko, A. M. Effective versions of the Chebotarev density theorem. Durham 1975, Academic Press (1977), 409-464 | Exact statement of GRH used (zeta_L only, or Artin L-functions of L/K); the error term. |
| 16 | Koiran, P., Perifel, S. Interpolation in Valiant's theory. Comput. Complexity 20 (2011), 1-20 | Which GRH is used in characteristic zero and through which prime-density estimate. |
| 17 | Burgisser, P. Cook's versus Valiant's hypothesis. Theoret. Comput. Sci. 235 (2000), 71-88 | Confirm that the GRH is the Dedekind one and enters only through the prime-density estimate (the DMTCS 1999 companion was read). |
| 18 | Hooley, C. On Artin's conjecture. J. Reine Angew. Math. 225 (1967), 209-220 | Read the original English statement (the catalogue read a Russian translation; we read Moree's quotation). |
| 19 | Cramer, H. Some theorems concerning prime numbers. Ark. Mat. Astr. Fys. 15, no. 5 (1920) | Confirm the conditional gap bound and the year (Wikipedia gives 1936 for a different paper). |
| 20 | Dudek, A. W., Grenie, L., Molteni, G. Primes in explicit short intervals on RH. Int. J. Number Theory 12 (2016), 1391-1407 | Theorem 1.1 exact form, c(x) = 1 + 4 / log x. |
| 21 | Arias de Reyna, J., Toulisse, J. The n-th prime asymptotically. J. Theor. Nombres Bordeaux 25 (2013) | Theorem 6.2: the explicit constant (1/pi) and the threshold n >= 11, which the abstract does not give. |
| 22 | de Boer, K., Pellet-Mary, A., Wesolowski, B. Rigorous methods for computational number theory. arXiv 2512.01588v2 | Section 2.2: whether the Hecke characters needed have finite order (fidelity gap with `exists_heckeLFunction`). |
| 23 | Belabas, K., Diaz y Diaz, F., Friedman, E. Small generators of the ideal class group. Math. Comp. 77 (2008), 1185-1197; Grenie, L., Molteni, G. Explicit bounds for generators of the class group. Math. Comp. 87 (2018), 2483-2511 | The criterion PARI implements; the constant c2 = 4; whether the Dedekind zeta function of K enters in addition to the class group characters (affects S01). |
| 24 | OpenAI, family 029, "Primitive roots for every admissible integer base" (openai/math, 4 Oct 2026) | Read the PDF itself: Theorem 1.2 wording and what it assumes; we quoted it through family 142. |

## Software sources to read in full

| # | Source | What to check |
|---|---|---|
| 25 | PARI/GP source, `src/basemath/buch2.c` (bnfinit) and `buch1.c` (quadclassunit) | Where the residue of zeta_K is computed and how many Euler factors are used; where the Bach / Grenie-Molteni bound is applied; whether anything in the unit or regulator computation assumes GRH beyond these two steps (James K's third question). |
| 26 | Magma Handbook, current version (the server refused the connection) | Current wording of `Proof := "GRH"`, `BachBound`, and the version 2.29 fixes reported by the catalogue. |
| 27 | SageMath source, `sage/rings/number_field/number_field.py` (`class_group`, `unit_group`) | How `proof=False` is passed to PARI and whether `bnfcertify` is what `proof=True` calls. |
| 28 | senamakel/schoenfeld-rh, `Unconditional/` and axiom listings | Count the `native_decide` calls (README says 24, the catalogue says 23) and which theorems carry them. |
| 29 | openai/math, `OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean` | Confirm that `exists_heckeLFunction` and `exists_artinLFunction` are proved without `sorry` in the development, not only stated in the comparator file; record the module count and the comparator result. |

## Not needed for the ledger but cited

Lamzouri, Li and Soundararajan 2017 corrigendum (Math. Comp. 86); Jao, Miller and Venkatesan 2009 (for the CSI-FiSh and Childs-Jao-Soukharev rows); Schoof's paper quoted by Hafner and McCurley; Grenie and Molteni 2025 ("Breaking the 4 barrier").
