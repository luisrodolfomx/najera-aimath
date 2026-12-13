# Family 138, manuscript of 4 October 2026: "Subset Sum in Time O(2^{0.49n})". Algorithm summary and feasibility verdict

Memo of 13 December 2026. Time-boxed study (about 3 hours). Marks: [V] read in the PDF; [I] my inference or computation. Style note: Greek letters are lost by `pdftotext`; the symbol names alpha, gamma, delta, rho, a, eps, lambda, beta below are inferred from the formulas they enter and were confirmed by reproducing Table 1 of the paper (see `code/filter_moments.py`).

## 0. Provenance

| Item | Value |
|---|---|
| Manuscript | `OAI:Subset-Sum-in-Time-2-power-0-49n-October-4-2026`, author "OpenAI", 33 pages, 18 references [V] |
| File | `sources/OAI_subset-sum_2026-10-04.pdf`, md5 `d2503df645a7df077f5f54a089376c83` [V] |
| Companion | `OAI:A-Low-Space-Algorithm-for-Worst-Case-Subset-Sum-September-26-2026` (time 2^{n/2} poly, space O(2^{n/5}) words); `sources/OAI_low-space-subset-sum_2026-09-26.pdf`, md5 `367a37c28e37cbfc48c82fe7b02e1d17` [V] |
| Cross citations | Neither manuscript cites the other. Neither cites any `OAI:` key. No use of the ETH refutation or of any other corpus result [V, grep over both texts] |
| Lean | none (corpus: doc 0, 0 of 2 formalized; memo 03, section 5) [V] |
| Trust layer | X in the convention of memo 10 (claim without Lean, machine-generated). Our replication of Proposition 3.1 (Section 5 below) moves that single numerical fact to "independently recomputed"; nothing else changes layer [I] |

## 1. Main theorem, verbatim [V]

Model (1.1): "The machine is a word RAM with word length w = 4(n + b + ceil(log2(n + 2))). Each input integer occupies one word in read-only random-access memory. Unit-cost operations are word reads and writes, indirect addressing, comparisons, addition, subtraction, multiplication, integer quotient and remainder with a nonzero divisor, bitwise Boolean operations, and shifts. Each operation has a constant number of w-bit inputs and outputs. Arithmetic exceeding these limits is implemented by multiple word operations and charged accordingly. A fresh independent uniform w-bit random word costs one operation." Here b = max{1, ceil(log2(1 + max{t, a_1, ..., a_n}))}.

"Theorem 1.1. There is a uniform randomized classical algorithm A for Subset Sum with the following properties in the word-RAM model (1.1). For every input with n >= 2, the algorithm halts on every execution and outputs the correct answer with probability at least 2/3. For every fixed positive integer c, there are constants C_c > 0 and N_c >= 2 such that every input with n >= N_c and b <= n^c is processed, on every outcome of the random choices, in at most C_c 2^{0.49n} word operations. The program is not given c and does not depend on c."

Also: "Our intermediate bound has the form 2^{0.489995n} poly(n + b + 2); the strict exponent slack absorbs the polynomial factor separately for every fixed c." [V]

## 2. Prior state of the art (checked against the paper's own Section 1 and my knowledge)

- Horowitz and Sahni 1974: time and space 2^{n/2} poly [V]. Schroeppel and Shamir 1981: time 2^{n/2}, space 2^{n/4} [V].
- Chen, Jin, Randolph, Servedio 2023: time O(2^{n/2} n^{-gamma}) for gamma > 0.5023 in word RAM models with polynomial word length. A polynomial saving, which the paper explicitly distinguishes from its own goal [V].
- Nederlof and Wegrzycki, STOC 2021: time 2^{n/2} poly, space 2^{0.249999n}, via the representation technique and a reduction to Orthogonal Vectors [V for the citation; the OV part from memory, I]. Belova, Chukhin, Kulikov, Mihajlin: space 2^{0.246n} at time 2^{n/2} (cited in the companion paper) [V].
- Austrin, Kaski, Koivisto, Nederlof 2016 ("Dense Subset Sum may be the hardest"): below 2^{n/2} when the input has either many or few distinct subset sums; a middle density window stays at 2^{n/2} [V for the citation; the content from memory, I]. Randolph and Wegrzycki, STOC 2026: below meet-in-the-middle for Subset Balancing with several coefficient sets, "though not for ordinary Subset Sum" [V].
- Average case: Howgrave-Graham and Joux 2010 (2^{0.337n}), Becker, Coron, Joux 2011 (2^{0.291n}); the paper says "Their improvements concern random instances, not a guarantee for every input" [V]. Bonnetain, Bricout, Schrottenloher, Shen 2020 reach 2^{0.283n} on random instances [I, not cited by the paper].
- Pseudopolynomial: Bellman O(nt); Koiliaris and Xu; Bringmann 2017 O~(n + t); Chan 2026 deterministic [V]. Abboud, Bringmann, Hermelin, Shabtay are not cited [V].

Conclusion [I]: the claim "first worst-case bound with exponent below 1/2 in n" is consistent with the literature I know. Nothing in the paper's related-work section is wrong as far as I can tell.

## 3. The technique in five lines [V unless marked]

1. Isolation (Mulmuley, Vazirani, Vazirani): new weights c_i = C a_i + u_i with random tie weights u_i, and O(n^2) targets t_s = Ct + s. If the instance is YES, with probability >= 11/12 some target has exactly one representing subset.
2. Dichotomy on the deficiency d(V) = |V| - log2 |Sigma(V)| of a random half V. If the expected deficiency exceeds 0.01004n, a capped meet-in-the-middle on distinct sums (cap 2^{0.489985n}) decides the instance. Otherwise continue.
3. Organizing identity (1.2): for a random prime P of about 0.51772n bits and random phases, the exact-bin phase sum equals (modular-bin phase sum) minus (sum over aliases: subsets with the right sum mod P and the wrong integer sum). On an isolated bin the left side has modulus 1; on an empty bin it is 0. An absolute error below 1/4 decides.
4. Modular-bin estimate (Theorem 4.1) in time 2^{(0.48996 + 2e-7)n + O(sqrt n)}: Fourier inversion over the P frequencies, digit split k = hB + l, random block tables with log-density scores (asymmetric locality-sensitive filtering), coverage of every frequency in its own "pattern", and importance sampling with inverse-multiplicity weights. The second moment is controlled by two explicit integral inequalities (Proposition 3.1), proved by a 64-point quadrature certificate.
5. Alias extraction (Theorem 5.1) in time 2^{0.48996n} poly: representation technique with a block M of 0.0567n coordinates split by two masks, random flips, a second small prime, and an exact-integer exclusion rule so that true solutions are never visited. Coverage of every alias follows from the low-deficiency case of step 2.

## 4. The pipeline with its constants [V]

| Step | Object | Constant |
|---|---|---|
| 2.1 | tie weights u_i in {1..N0}, N0 power of two, 12n <= N0 < 24n; C = 1 + nN0; t_s = Ct + s, 0 <= s <= nN0 | O(n^2) targets; isolation probability >= 11/12 |
| 2.2 | capped distinct-sum MITM | cap B_n = 2^{0.489985n}; fires when E d(V) > 0.01004n; Chebyshev bound n/(0.000015n)^2 |
| 2.3 | random prime collisions | Pr[p divides D] <= K B L 2^{-L} for p uniform in [2^L, 2^{L+1}), constants K, L* not given |
| 3 | filter densities f = 2^r/Z_f, g = 2^s/Z_g with degree-6 cosine polynomials r, s; powers lambda = 1.0315 | r = (0.851, 0.466, 0.325, 0.253, 0.224, -0.314); s = (1.281, -0.938, 0.731, -0.559, 0.391, 0.110) |
| 3 | exponent budgets | alpha = 0.51772, gamma = 0.48996, delta = alpha - gamma = 0.02776, rho = 2gamma - alpha = 0.46220, a = delta/rho, eps = 1e-8 |
| 3 | Proposition 3.1 | int M^2 2^{8.5(delta - u)} < 2^{0.5168}, int M^2 2^{8.3(a v - u)} < 2^{0.5168}; finite circle version < 2^{0.5169} for P >= P_0 (P_0 not given) |
| 4 | prime P with abs(log P - alpha n) <= 2; q = Theta(sqrt n) blocks of size Theta(sqrt n); pattern grid step eps/4; R_j = 2^{(D_j + 4eps) d_j} tables per block; thresholds A_j - 3eps, E_j - 3eps; entry cap 2^{(gamma + 20eps)n}; N = 2^{gamma n} samples per sampled pattern | error exponent -0.00081952 per pattern, rounded to 2^{-0.0007n}; final estimate error <= 1/8 |
| 5 | block m = 2 ceil(0.0567n/2); beta = 0.48925; small prime in [2^{beta m}, 2^{1 + beta m}); n^10 trials per (s, q), q = 0..n carries; caps 2^{gamma n} | list exponent 0.489909; visited pairs 0.489849; guard b <= 2.00001n |
| 6 | decision: YES iff abs(B_hat_s) >= 1/2 for some s; failure of any cap gives NO | total 2^{0.489995n} poly(n + b + 2) |

Slack accounting [V]: gamma + 20 eps = 0.4899602 < 0.489995, and 0.489985 < 0.489995; 0.49 - 0.489995 = 0.000005 absorbs the polynomial factor. The analytic margin is 0.51772 - 0.5169 = 0.00082 in the exponent.

## 5. The lemma that beats 2^{n/2} [V, with [I] comments]

Where the 0.01 comes from, in each branch [I]:
- Preliminary branch: a random half with deficiency >= 0.010025n has at most 2^{0.489975n + 1} distinct sums; so the lists fit under 2^{0.489985n}.
- Alias branch: list exponent (5.8) is (n - m)/2 + (m/2)(h(k/m) + h(1/2 - k/m)) - beta m. At k = m/4 this is n/2 - (0.5 - 0.81128 + 0.48925) m = n/2 - 0.178 m = n/2 - 0.0101n. The representation step on a block of 0.0567n coordinates is what saves the 0.01.
- Checksum branch: the modular bin has about 2^{(1 - alpha)n} = 2^{0.48228n} subsets, so listing the bin itself would already cost less than 2^{n/2}; the difficulty is to estimate its phase sum without the exact-sum structure. Uniform frequency sampling has E|J(k)|^2 = 2^n and fails. Theorem 4.1 brings the second moment down to 2^{(0.5169 + 48 eps) n} per (prime size times sample count), which is below 2^{alpha n} by the margin 0.00082.

Verbatim statements [V]:

"Theorem 4.1 (Modular checksum estimator). Fix a constant d > 0. There is a uniform randomized procedure with the following guarantee for all sufficiently large n. Its inputs are an integer P with |log P - alpha n| <= 2, arbitrary residues b_1, ..., b_n modulo P, and a list T of at most n^d target residues. It draws and retains independent uniform phases theta_1, ..., theta_n and either reports failure or returns estimates V_hat_tau for all tau in T. With probability 1 - o(1) it does not fail and |V_hat_tau - V_tau| <= 1/8 for every tau in T. The o(1) is uniform in P, the input residues, and the target list. On every random execution the procedure takes at most 2^{(gamma + 20 eps) n + O(sqrt n)} poly(n + |T|) word operations. No primality assumption on P is needed."

"Proposition 3.1 (Filtering moments). The functions in (3.2) satisfy int_T M(x)^2 2^{8.5(delta - u(x))} dx < 2^{0.5168}, int_T M(x)^2 2^{8.3(a v(x) - u(x))} dx < 2^{0.5168}."

"Theorem 5.1 (Alias extraction). There is one randomized procedure with the following properties for all sufficiently large n. [...] If E_{|V| = n/2} d(V) <= .01004n, then, with probability 1 - o(1) over P and the remaining random choices, it does not fail and its lists equal A_s(P) simultaneously for every s. [...] For every outcome of its random choices, the procedure stores and visits at most 2^{gamma n} poly(n) records, where gamma = .48996, and takes 2^{gamma n} poly(n + b + 2) elementary bit operations".

Independent check of Proposition 3.1 [I, `code/filter_moments.py`]: with numpy on grids of 64 to 2^20 points, the two integrals are 1.4289684 and 1.4288470; the bound is 2^{0.5168} = 1.4307782. Margin 0.00181 (0.126 percent). All printed entries of Table 1 of the paper (P_hat_j, Y_hat_j, X_hat_j, X_hat'_j for j = 0, 8, 16, 24, 30, 31, 32) and all six normalizers of the first table of A.2 are reproduced to every printed digit. The 64-point trapezoid value is already converged, as the paper's analytic-strip argument predicts. The inequalities D >= 0, D - A >= 0, D - E >= 0 of (3.3) hold with minima 0.068, 0.115, 0.110.

## 6. Classical techniques: used or not [V]

| Technique | Used | How |
|---|---|---|
| Representation technique (Howgrave-Graham and Joux; Becker, Coron, Joux) | yes | Section 5, two masks on a shared block, modular filtering by a second prime |
| Schroeppel and Shamir | no, cited for context | the filtered lists are generated by a two-stage meet-in-the-middle (5.7), same spirit [I] |
| Orthogonal vectors (Nederlof and Wegrzycki) | no | the word "orthogonal" appears only in the NW title and for martingale differences |
| Hashing | yes | random primes; Lemma 2.5 (Rosser and Schoenfeld for the prime count) |
| Additive combinatorics (Freiman, Ruzsa) | no | only the sumset bound abs(Sigma(U + V)) <= abs(Sigma(U)) abs(Sigma(V)) (superadditivity of deficiency) and a martingale Chebyshev bound (Lemma 2.3) |
| Distinct-sums dichotomy (Austrin, Kaski, Koivisto, Nederlof; Nederlof and Wegrzycki) | yes | Section 2.2 and the coverage proof of 5.3 |
| Bringmann; Koiliaris and Xu; Chan | no, context | pseudopolynomial related work |
| Abboud, Bringmann, Hermelin, Shabtay | not cited | |
| Isolation lemma (Mulmuley, Vazirani, Vazirani) | yes | Section 2.1 |
| Locality-sensitive filtering (Christiani 2017) | yes, "related" | Section 4.1 block tables |
| Union-size estimation (Karp, Luby, Madras) | yes | inverse-multiplicity weighting (4.18), (4.19) |
| Trapezoid rule for analytic periodic functions (Trefethen and Weideman) | yes | Appendix A certificate |
| ETH refutation or any corpus result | no | |

New ingredients as far as I can tell [I]: the Fourier checksum with isolation in place of anti-concentration; the explicit degree-6 filter pair with a quadrature certificate; the exact-integer exclusion in the alias enumeration.

## 7. Is the word size doing real work? [V facts, I verdict]

Facts: w = 4(n + b + ceil(log2(n + 2))). Input integers occupy one word each. Masks have n bits, residues and tuple keys O(n) bits, phases are evaluated "to absolute error at most 2^{-2n^2}" by "rational arithmetic of polynomial bit complexity"; "each bit operation is simulated by a constant number of allowed word operations"; "Arithmetic exceeding these limits is implemented by multiple word operations and charged accordingly". The addressability argument needs 0.489995n + K log(n + b + 2) < w.

Verdict [I]: no bit-parallel trick is used. The word size pays only polynomial factors (one word per mask, per sum, per address). The exponent gain 2^{0.01n} is combinatorial and analytic. The word size matters in one place only: it lets the paper state an ordinary O(2^{0.49n}) by absorbing poly(n + b) into 2^{0.000005n}. That absorption alone forces N_c above 7e7 even for b = n (see `why_not.md`, O5).

## 8. Feasibility verdict

Not implementable with observable gains over meet-in-the-middle at any computable n. Three independent reasons, each sufficient (numbers in `why_not.md`):
1. The coverage step of Lemma 4.2(i) uses Chebyshev with tolerance eps = 1e-8 on bounded scores; block size >= 6e16 and, with the paper's Theta(sqrt n) blocking, n >= 1e33. The analytic margin 0.00082 caps any re-tuning of eps at about 1.7e-5, which still gives n >= 1e13.
2. The pattern collection has about 2^{83} grid triples per block, so 2^{83q} patterns are enumerated; this fits the exponent slack 0.0000348n only for q <= 4e-7 n.
3. Below n = 1350 the alias lists alone (12n^2 targets, 2^{0.482n} aliases each) exceed the 2^{n/2} budget of meet-in-the-middle, before any constant.

What can be implemented and checked at n <= 24: the isolation transform, the capped distinct-sum search, the alias extraction with the exact-integer exclusion, the identity (6.2) and the decision rule, with the modular checksum replaced by an exact oracle. This is done in `code/subset_sum_049.py` and exercised by `code/bench.py`; results in `code/bench_output.txt` and in Section 9.

## 9. What the small-n arbiter shows [I]

From `code/bench_output.txt` (40 instances, n = 16 to 22, five families, YES and NO; `python code/bench.py 16 18 20 22`) and `code/bench_recall_output.txt` (`python code/bench.py recall`):

| n | 2^{n/2} | visited pairs (6 to 8 trials) | aliases stored | t_mitm (s) | t_skeleton (s) | alias recall | decision on NO instances |
|---|---|---|---|---|---|---|---|
| 16 | 256 | 1.9M to 2.9M | about 8e5 | 0.0001 | 1.1 to 1.9 | 0.966 to 0.985 | false YES (5 of 5) |
| 18 | 512 | 4.2M to 7.5M | about 3e6 | 0.0002 | 1.9 to 4.0 | 0.956 to 1.000 | false YES 3 of 4 reaching checksum; 1 correct NO at recall 1.000; 1 decided NO by the preliminary search |
| 20 | 1024 | 9.3M to 15.1M | about 1e7 | 0.0006 to 0.001 | 7.4 to 11.8 | 0.965 to 0.987 | false YES (5 of 5) |
| 22 | 2048 | 25M to 49M | about 4e7 | 0.0006 to 0.02 | 14 to 46 | 0.889 to 0.981 | false YES (5 of 5) |

Recall against trials (`code/bench_recall_output.txt`, n = 16 and 18, random b = n, NO and YES):

| trials | alias recall | missing aliases | max abs B_hat on NO | decision on NO | max abs B_hat on YES | decision on YES |
|---|---|---|---|---|---|---|
| 8 | 0.979 to 0.985 | 6,691 to 25,452 | 4.7 to 6.6 | false YES | 3.2 to 7.6 | YES |
| 16 | 0.9995 to 0.9998 | 269 to 899 | 1.000 | false YES | 1.000 to 1.849 | YES |
| 32 | 1.000000 | 0 | 0.000 (identity error < 2e-14) | NO, correct | 1.000 | YES, correct |
| 64 | 1.000000 | 0 | 0.000 (identity error < 6e-14) | NO, correct | 1.000 | YES, correct |

Reading: every saved record was a genuine alias; the decision rule is correct exactly when recall is 1, and one missing alias anywhere among the O(n^2) targets already gives |B_hat_s| = 1 >= 1/2 on an empty bin; the work is 10^3 to 10^4 times meet-in-the-middle at these n, as 12 n^2 2^{0.482n} against 2^{n/2} predicts; isolation held on 120 of 120 YES instances; the naive frequency sampler has the 2^n / N variance the paper states. Details and the recall-against-trials table in `why_not.md`, Section 3.
