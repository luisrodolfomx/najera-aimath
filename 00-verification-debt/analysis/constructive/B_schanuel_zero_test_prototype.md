# B. A Schanuel-terminating zero test for exp-log constants: prototype and memo

Date: 2026-12-13. Code: `src/prototypes/zero_test/` (Python 3.14.0, mpmath 1.3.0, sympy 1.14.0). Premise checked locally: the openai/math snapshot in `data/raw/openai_math` (head `0a7d702`, 2026-12-12) lists family 382 with the preprint `Schanuels-conjecture-December-11-2026` and the Lean declaration `OAI.NumberTheory.Transcendence.schanuel`. Human review is pending; Schanuel's conjecture is treated below as a hypothesis.

## 1. Problem, and why Schanuel matters for termination

The constant problem asks whether a closed-form expression denotes zero. With rationals, field operations and radicals it is decidable. Once exp and log enter, every known procedure is conditional: correct unconditionally, terminating on every input unless the input encodes a counterexample to Schanuel's conjecture (Richardson 1997; Chow 1999, Sec. 4). The conjecture: if z_1, ..., z_m are complex numbers linearly independent over Q, then Q(z_1, ..., z_m, e^{z_1}, ..., e^{z_m}) has transcendence degree at least m; the Lean form in the catalogue is trdeg_Q Q(z, e^z) >= rk_Q z.

A zero test certifies "nonzero" by interval evaluation and "zero" by an exact identity; the risk is a zero with no visible identity, or a nonzero smaller than every precision tried. Schanuel excludes both: if the exp arguments are Q-linearly independent, the values are algebraically independent, so a zero value forces the symbolic model to vanish identically; if they are dependent, the dependency has an exact certificate (Karimov et al. 2025, Sec. 2.1).

## 2. Richardson's procedure, summarised

Read: Chow (1999), the 2025 survey of Karimov et al. (Sec. 2 summarises Richardson 1995, 1997, 2007), Yap (2006), MathWorld on the uniformity conjecture. Richardson's own papers are paywalled and were not accessible; the account below follows the survey and Chow and must be checked against the originals before publication.

Representation (1997). An exponential system is a set of polynomials over Q in x_1, ..., x_n plus equations w_i = exp(z_i) among the variables; an elementary point is a nonsingular root gamma of one; an elementary number is p(gamma) for a polynomial p over Q, represented by (system, p, rational approximation, radius) with a Newton-type test proving that the neighbourhood holds exactly one root. This is Ritt's class L; Chow's EL numbers form a subfield.

Procedure (2007 "simplified" version, the one re-implemented). Exp/log subexpressions are pairs (A_j, B_j) with B_j = exp(A_j), values alpha_j, beta_j, output gamma_j (beta_j for exp, alpha_j for log). Every alpha, beta and V(E) is an algebraic function f of the gammas and the constants.

1. If f is identically zero, V(E) = 0.
2. If the alphas are Q-linearly independent, Schanuel yields k algebraically independent numbers among alphas and betas, forcing the gammas to be algebraically independent; then f not identically zero implies V(E) != 0, certified by evaluation at growing precision.
3. Otherwise an integer relation sum c_j alpha_j = 0 holds; its last node is replaced by an expression in the earlier ones (an exp node by a c_j-th root of a product of the other B's, a log node by a rational combination of the other A's), so the order drops.
4. A relation is used only with a symbolic certificate: sum c_j eta(A_j) identically zero (eta the symbolic model), or prod eta(B_j)^{c_j} - 1 identically zero with the numerical sum too small to be a nonzero multiple of 2 pi i. LLL or PSLQ propose the integers. Second use of Schanuel: for the minimal relation one certificate exists, because the relevant algebraic function vanishes at algebraically independent arguments.

Two semi-algorithms alternate (precision increase; relation search with reduction). If Schanuel holds one stops; if it fails nothing unsound happens and the search may run forever; any counterexample involves only elementary numbers (Richardson, in Chow 1999).

The uniformity conjecture (Richardson 2000/2001) is a separate proposal: with exp arguments in expanded form of absolute value at most 1, a small multiple of the syntactic length should bound the digits needed to separate a nonzero value from zero. It would replace the alternating search by one evaluation, independently of Schanuel; it is open and plays no role in the 1997 argument.

## 3. The prototype

Class: exact rationals, exact algebraic numbers (sympy radicals, I, CRootOf), + - * /, exp, principal log. Rational powers of algebraic leaves stay exact; of transcendental arguments they become exp(q log x), as in Richardson. pi is log(-1)/i. Floats are rejected. Expressions form a hash-consed DAG.

(a) Well-definedness: divisors and log arguments are decided recursively; ZERO there gives UNDEFINED.

(b) Certified evaluation. Complex balls over mpmath with explicit Lipschitz bounds: exp, |e^{c+d} - e^c| <= |e^c|(e^r - 1); principal log, disc away from the closed negative axis and |log(c+d) - log c| <= -log(1 - r/|c|); analogous bounds for roots and reciprocals; rounding by a 2^{1-prec} relative term. CRootOf leaves use sympy's certified `eval_rational`. One term is not proven: mpmath's own error at the centre of exp, log and roots is covered by a guard 2^{8-prec}|f|; Arb would remove it and was unavailable. A randomized test checks that 20-digit balls of random trees contain the 200-digit values.

(c) Symbolic model. Each exp/log node j gets a symbol g_j; eta(E) is a rational function in the g's with algebraic coefficients, tested exactly with `sympy.Poly(..., extension=True)` after pseudo-remainder reduction modulo recorded constraints; a degree guard (<= 4096) skips the test when the number field would be too large.

(d) Relation search. Live generators are i*pi (first) and the non-eliminated nodes in dependency order. For each prefix, mpmath.pslq runs on the real parts, or on Re + lambda Im for three fixed lambdas when the alphas are complex. Each candidate is verified: type 1, sum c_j eta(A_j) identically zero; type 2, prod eta(B_j)^{c_j} identically +1 or -1, so the sum lies in i*pi*Z and its ball (radius below pi/2) fixes the integer, absorbed into the coefficient of i*pi. Nothing is accepted on numerical evidence alone.

(e) Elimination of the prefix's last node: a log node by linear substitution; an exp node with coefficient +-1 by the product of the other B's; with |c_j| = n >= 2 an exact algebraic root when the product is constant (chosen among n candidates by disjoint balls), otherwise a constraint g_j^n = R factored over Q, the factor chosen by the ball. Exactification rules: exp(0) = 1, log(1) = 0, log(-1) = i*pi, log(-a) = log(a) + i*pi for exact negative a.

(f) Branch cuts. If a log argument's ball meets the negative axis, a recursive call on (a - conj a)/2i (syntactic conjugate) decides whether a is exactly real; if so log(a) = log(-a) + i*pi; otherwise more precision separates the ball from the cut.

(g) Schedule: 30 digits, doubling up to a budget (400 in the tests). ZERO and NONZERO are certified; UNDECIDED means the budget ran out. Under Schanuel the loop terminates on the whole class: eliminations are finitely many, PSLQ finds a relation with bounded coefficients once precision exceeds about k log10(maxcoeff) digits (Ferguson, Bailey, Arno 1999), and with no relation left the symbolic test is complete (Sec. 2, steps 1 and 2).

## 4. Results on the test suite

57 cases plus 5 API and arithmetic tests: 62 tests, all passing, 1.2 s total, slowest case 0.23 s. `python -I` fails on this machine (mpmath and sympy live in the user site directory, which -I disables); plain `python` was used.

| group | cases | result | digits | notes |
|---|---|---|---|---|
| Z01-Z28 zero identities | 28 | 28 ZERO | 30 | e^{i pi}+1, log(e^{3 pi i}) - i pi, exp(log(-3)) + 3, exp(3)^2 - exp(2)^3, Yap's nested radical |
| N01-N15 near-zero nonzeros | 15 | 15 NONZERO | 30 to 120 | e^{pi sqrt163} - 744 - 640320^3 (60), e^{pi sqrt58}, e^{pi sqrt67}, Graham's 18 square roots (60), sqrt2 minus a 62-digit rational (120) |
| U01-U02 undefined | 2 | 2 UNDEFINED | recursive | 1/(e - e), log(e^{i pi} + 1) |
| RZ01-RZ06 random zero | 6 | 6 ZERO | 30 | four exp/log identities applied to random trees |
| RN01-RN06 random nonzero | 6 | 6 NONZERO | 30 | random trees of depth 3 |

Limit probes (`stress.py`): a relation among 11 logarithms of primes is certified in 2.2 s; exp((log 4 + 2e)/2) - 2e^e (reducible constraint) is resolved by factoring; exp(10^{-300}) - 1 - 10^{-300} is UNDECIDED with a 400-digit budget and NONZERO at 960 digits with budget 1300; log(exp(4i)) - 4i is NONZERO (other branch) and ZERO after adding 2 i pi.

Sympy on the same cases (`compare_sympy.py`, one subprocess per call, 30 s limit):

| method | correct ZERO (of 34) | correct NONZERO (of 21) | wrong status | timeout >30 s | no decision | total time |
|---|---|---|---|---|---|---|
| prototype `decide` | 34 | 21 | 0 | 0 | 0 (2 UNDEFINED, correct) | 1.2 s |
| `sympy.simplify(e) == 0` | 33 | 19 | 0 (2 undefined reported as nonzero `zoo`) | 2 (N12, N15) | 1 (Z17 left as -1/2 - sqrt(3)i/2 + (-1)^(1/3)) | 150 s |
| `e.equals(0)` | 34 | 19 | 0 (same 2 undefined) | 2 (N12, N15) | 0 | 149 s |
| `sympy.nsimplify(e) == 0` | 33 | 0 | 6 nonzeros returned as 0 (N06, N07, N09, N11, N14, N15; values 1e-37 to 1e-63) | 0 | 15 (returned the expression) | 84 s |

The sympy heuristics handle the identities (automatic evaluation already turns exp(i pi) into -1), give no certificate, hang on two inputs with 30-digit rationals, and `nsimplify` is unsound at its default tolerance, which is the behaviour the prototype is meant to replace.

## 5. Gap to a full decision procedure and to Macintyre-Wilkie

1. Algebraic points. Richardson's class includes implicit numbers (the root of x = cos x, Lambert W values) as polynomial images of roots of exponential systems. The prototype covers explicit exp/log expressions over algebraic numbers only, with no Newton-type certification of root neighbourhoods.
2. Constraints g^n = R with R involving generators are factored over Q only; if an algebraic extension were needed, a true zero could stay undetected until the budget ends. The 1997 representation handles this uniformly.
3. Pure algebraic zeros above the degree guard are left to the ball; zero bounds (degree-measure, BFMSS; Yap 2006) would decide them unconditionally.
4. Principal branches only. Complex PSLQ on fixed real combinations is heuristic for finding relations, never for accepting them.
5. Trusted: mpmath accuracy at centres (guard term), sympy's algebraic arithmetic and `is_negative` on exact reals.
6. Macintyre-Wilkie (1996) decide the full first-order theory of (R, +, *, <, exp) by enumerating consequences of a recursive axiom set plus certificates for existential sentences; Schanuel (or their weaker computable-eta hypothesis) guarantees that every true existential sentence is eventually certified. This test is the quantifier-free single-point fragment; quantified sentences need Wilkie's model completeness and the enumeration. Decidability of T_exp is equivalent to the weak conjecture (survey, Sec. 3.1).

## 6. Publishability

As it stands this is a software note (Richardson's algorithm, the survey's certificates, a restricted class). Venues: ACM Communications in Computer Algebra (software note, 6 to 8 pages with the suite), ISSAC (software demonstration, or a short paper once the full elementary-number class and performance data exist), Journal of Symbolic Computation only with new content. A full paper needs: (i) Arb-based evaluation and a verified number-field layer; (ii) the exponential-system representation with certified root neighbourhoods; (iii) a termination theorem with Schanuel as explicit hypothesis and a complexity discussion (structure-theorem tests give no complexity bounds; the uniformity conjecture is the only known route); (iv) benchmarks against Calcium (Johansson 2020; not consulted in detail) and CAS heuristics; (v) if the openai/math proof survives review, a reformulation as an unconditional algorithm stating which form is used (full, real, or weak). Not checked: whether the Lean statement matches the classical conjecture in every detail (a separate `finrank_span_discrepancy` declaration suggests a refined statement).

## 7. Sources

- Karimov, Nieuwveld, Ouaknine, Vahanwala, Worrell (2025). Algorithmic applications of Schanuel's conjecture. people.mpi-sws.org/~jnieuwve/Papers/algorithmic-schanuel25.pdf. Read.
- Chow, T. Y. (1999). What is a closed-form number? Amer. Math. Monthly 106(5), 440-448; arXiv math/9805045. Read.
- Richardson, D. (1995). A simplified method of recognizing zero among elementary constants. ISSAC '95, 104-109. (1997). How to recognize zero. J. Symbolic Comput. 24(6), 627-645, doi 10.1006/jsco.1997.0157. (2007). Zero tests for constants in simple scientific computation. Math. Comput. Sci. 1, 21-37. (2001). The uniformity conjecture. LNCS 2064, 253-272. None accessible; cited through the survey, Chow, MathWorld and van der Hoeven's pages (texmacs.org/joris).
- Macintyre, Wilkie (1996). On the decidability of the real exponential field. Kreiseliana; Wilkie (1997). Schanuel's conjecture and the decidability of the real exponential field. Via the survey and Chow.
- Ferguson, Bailey, Arno (1999). Analysis of PSLQ. Math. Comp. 68(225), 351-369.
- Yap, C. K. (2006). Is it really zero? cs.nyu.edu/~exact/doc/isItZero.pdf. Read.
- openai/math snapshot, `data/raw/openai_math/` (head 0a7d702, 2026-12-12): family 382, preprint "Schanuel's conjecture" (December 11, 2026). A web search on 2026-12-13 found coverage of other openai/math results and none of this one.
