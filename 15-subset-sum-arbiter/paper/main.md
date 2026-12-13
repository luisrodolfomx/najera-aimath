% Implementing a claimed sub-2^{n/2} Subset Sum algorithm: a finite arbiter for OpenAI's O(2^{0.49n}) manuscript
% Luis Rodolfo Nájera Ramírez
% M.Sc. in Computer Science and Telecommunications; B.Eng. in Computer Systems (ESCOM, Instituto Politécnico Nacional). Doctoral candidate, Doctorado en Gestión e Innovación Tecnológica, Universidad Tecnológica Latinoamericana en Línea (UTEL), Mexico City; Chief Technology Officer, Sisvox Soft México, Mexico City. Corresponding author: www.luisrodolfo@gmail.com. ORCID: 0009-0008-7239-9969

Version 1.0, 13 December 2026. Preprint.

## Abstract

On 4 October 2026 OpenAI released a 33-page manuscript, "Subset Sum in Time $O(2^{0.49n})$", with a randomized worst-case algorithm whose exponent is below the $1/2$ of Horowitz and Sahni (1974). It has no Lean formalization and no human reviewer on record. We ask what a finite computation can decide about it. The only numerical inequality in the proof, Proposition 3.1, is recomputed independently: the two integrals are $1.4289684$ and $1.4288470$ against the bound $2^{0.5168} = 1.4307782$, a margin of 0.126 percent, and the manuscript's Table 1 is reproduced to every printed digit. The combinatorial skeleton (isolation, capped distinct-sum search, alias extraction with the exact-integer exclusion, decision rule) is implemented and checked against brute force for $n = 16$ to $22$ on 40 instances: every saved record is a genuine alias, and the decision is correct exactly when alias recall is 1. The lower bounds on the unstated threshold $N_c$ that follow from the text are computed: the Chebyshev coverage step needs blocks of at least $6 \times 10^{16}$ coordinates, the pattern grid has about $2^{83}$ triples per block, and the alias lists alone exceed $2^{n/2}$ for every $n < 1350$. The asymptotic theorem itself cannot be decided. The smallest $n$ at which its guarantee applies lies between $4 \times 10^{13}$ and $10^{33}$, depending on how the blocks are read. The result is galactic. The verification debt sits in the quantifier "for all sufficiently large $n$", used in fifteen places without a number; we propose to record that number next to the claim.

Keywords: Subset Sum; meet-in-the-middle; representation technique; galactic algorithms; verification debt; AI-generated mathematics.

## 1. The claim

The manuscript is `OAI:Subset-Sum-in-Time-2-power-0-49n-October-4-2026`, author "OpenAI", dated 4 October 2026, 33 pages, 18 references, a PDF in OpenAI's public mathematics repository (OpenAI 2026); the copy we studied has MD5 `d2503df645a7df077f5f54a089376c83`. There is no Lean development and no named reviewer. It cites no other machine-generated result.

The model is fixed in (1.1): "The machine is a word RAM with word length $w = 4(n + b + \lceil \log_2(n + 2) \rceil)$. Each input integer occupies one word in read-only random-access memory. Unit-cost operations are word reads and writes, indirect addressing, comparisons, addition, subtraction, multiplication, integer quotient and remainder with a nonzero divisor, bitwise Boolean operations, and shifts. Each operation has a constant number of $w$-bit inputs and outputs. Arithmetic exceeding these limits is implemented by multiple word operations and charged accordingly. A fresh independent uniform $w$-bit random word costs one operation." Here $b = \max\{1, \lceil \log_2(1 + \max\{t, a_1, \ldots, a_n\}) \rceil\}$.

The main theorem reads: "Theorem 1.1. There is a uniform randomized classical algorithm $A$ for Subset Sum with the following properties in the word-RAM model (1.1). For every input with $n \geq 2$, the algorithm halts on every execution and outputs the correct answer with probability at least $2/3$. For every fixed positive integer $c$, there are constants $C_c > 0$ and $N_c \geq 2$ such that every input with $n \geq N_c$ and $b \leq n^c$ is processed, on every outcome of the random choices, in at most $C_c 2^{0.49n}$ word operations. The program is not given $c$ and does not depend on $c$."

The manuscript adds: "Our intermediate bound has the form $2^{0.489995n} \mathrm{poly}(n + b + 2)$; the strict exponent slack absorbs the polynomial factor separately for every fixed $c$." Three branches are tuned to the same exponent: a capped meet-in-the-middle on distinct sums ($2^{0.489985n}$), an alias extraction by the representation technique ($2^{0.48996n}$), and a Fourier estimate of a modular bin ($2^{(0.48996 + 2 \times 10^{-7})n + O(\sqrt{n})}$).

What was known. Horowitz and Sahni (1974) solve Subset Sum in time and space $2^{n/2}$ up to polynomial factors. Schroeppel and Shamir (1981) reduce the space to $2^{n/4}$; Nederlof and Węgrzycki (2021) reach space $2^{0.249999n}$ at time $2^{n/2}$ through the representation technique and Orthogonal Vectors. Chen, Jin, Randolph and Servedio (2023) save a polynomial factor, which the manuscript distinguishes from its own goal. Austrin, Kaski, Koivisto and Nederlof (2016) go below $2^{n/2}$ when the input has many or few distinct subset sums. On random instances Howgrave-Graham and Joux (2010) reach exponent $0.337$; the manuscript says "Their improvements concern random instances, not a guarantee for every input". The claim to the first worst-case exponent below $1/2$ is consistent with the literature we know.

## 2. What computation can and cannot decide

Theorem 1.1 holds for $n \geq N_c$, and $N_c$ is never given. A finite computation cannot confirm or refute it. It can decide three narrower things and compute a fourth.

It can decide the algebraic identities. The decision rule rests on the organizing identity (1.2), in the form (6.2): on each target the exact-bin phase sum equals the modular-bin phase sum minus the sum of phases over the aliases. At $n \leq 22$ both sides can be computed exactly and compared.

It can decide the numerical certificate. The proof uses one numerical inequality, Proposition 3.1, two integrals over the circle below $2^{0.5168}$, proved by a 64-point quadrature certificate (Section 5).

It can decide the skeleton's correctness at small $n$: isolation, capped distinct-sum search, alias extraction with its exclusion rule, identity (6.2) and the decision rule, against a brute-force oracle over all $2^n$ subsets (Section 6).

It can compute lower bounds on $N_c$ that follow from the text: Chebyshev coverage with tolerance $10^{-8}$, the pattern grid, the preliminary Chebyshev bound, the alias margin and the explicit polynomial factors (Section 4).

It cannot decide whether the asymptotic theorem is true. The modular checksum estimator of Theorem 4.1 has no instance size at which both its proof applies and a computer runs it; the smallest such $n$ is between $4 \times 10^{13}$ and $10^{33}$. It cannot decide whether a different filter pair would widen the analytic margin. That would be new mathematics, outside our stopping rule.

## 3. The technique in brief

Section numbers refer to the manuscript.

1. Isolation (Section 2.1). The lemma of Mulmuley, Vazirani and Vazirani (1987) with new weights $c_i = Ca_i + u_i$: random tie weights $u_i$ between 1 and $N_0$, $N_0$ a power of two with $12n \leq N_0 < 24n$, $C = 1 + nN_0$, and $O(n^2)$ targets $t_s = Ct + s$. On a YES instance, with probability at least $11/12$ some target has exactly one representing subset.

2. Dichotomy on deficiency (Section 2.2). The deficiency of $V$ is $d(V) = \lvert V \rvert - \log_2 \lvert \Sigma(V) \rvert$, with $\Sigma(V)$ its set of subset sums. If the expected deficiency of a random half exceeds $0.01004n$, a capped meet-in-the-middle on distinct sums, cap $2^{0.489985n}$, decides the instance (Proposition 2.4). Otherwise the algorithm continues. This follows the distinct-sums line of Austrin, Kaski, Koivisto and Nederlof (2016) and Nederlof and Węgrzycki (2021).

3. Organizing identity (1.2). For a random prime $P$ of about $0.51772n$ bits and random phases, the exact-bin phase sum equals the modular-bin phase sum minus the sum over aliases, an alias being a subset with the right sum modulo $P$ and the wrong integer sum. On an isolated bin the left side has modulus 1; on an empty bin it is 0. An absolute error below $1/4$ decides.

4. Modular-bin estimate (Theorem 4.1, Sections 3 and 4). Fourier inversion over the $P$ frequencies, a digit split, random block tables with log-density scores (a locality-sensitive filtering the manuscript relates to Christiani 2017), coverage of every frequency in its own "pattern", and importance sampling with inverse-multiplicity weights after Karp, Luby and Madras (1989). The second moment is controlled by Proposition 3.1. Time $2^{(0.48996 + 2 \times 10^{-7})n + O(\sqrt{n})}$.

5. Alias extraction (Theorem 5.1, Section 5). The representation technique of Howgrave-Graham and Joux (2010) on a block $M$ of $0.0567n$ coordinates split by two masks, random flips, a second small prime, and an exact-integer exclusion rule so that true solutions are never visited. Coverage of every alias follows from the low-deficiency case of step 2. Time $2^{0.48996n}$ up to polynomial factors.

Where the $0.01$ comes from. In the alias branch the list exponent (5.8) at $k = m/4$ is $n/2 - 0.178m = n/2 - 0.0101n$. In the checksum branch the modular bin has about $2^{0.48228n}$ subsets, so listing it would already beat $2^{n/2}$; the difficulty is to estimate its phase sum. Uniform frequency sampling has second moment $2^n$ and fails. Theorem 4.1 brings the second moment to $2^{(0.5169 + 48\epsilon)n}$, below $2^{0.51772n}$ by a margin of $0.00082$ in the exponent. All of Section 4 follows from that margin.

## 4. The constants

Chebyshev coverage, Lemma 4.2(i). The proof says: "Chebyshev's inequality and a union bound therefore show that, for sufficiently large block size, all three block averages are within $\epsilon$ of their means with probability at least $1/2$ under the new law." Here $\epsilon = 10^{-8}$. The three scores are bounded: by our computation $\log_2 f_\lambda$ lies between $-1.30$ and $1.59$, $\log_2 g_\lambda$ between $-4.29$ and $0.67$, and $\log_2 K_x(w)$ between $-5.58$ and $2.73$. Chebyshev with three unions and total failure $1/2$ needs block size $d_j \geq 6\sigma^2/\epsilon^2$: $6 \times 10^{16}$ with $\sigma^2 = 1$, $1.9 \times 10^{18}$ with the worst bound $\sigma^2 = 31$. No concentration inequality does better: the standard deviation of a mean of $d_j$ bounded terms is $\sigma/\sqrt{d_j}$, and it must be below $10^{-8}$. The manuscript takes $q = \Theta(\sqrt{n})$ blocks of size $\Theta(\sqrt{n})$, so $n \approx d_j^2 \geq 3.6 \times 10^{33}$. With fewer, larger blocks the per-digit cost $2^{(D_j + 4\epsilon)d_j}$, with $D(x) \geq 0.0684$ everywhere, must fit the slack $0.0000348n$ of $0.489995$ over $\gamma + 20\epsilon$; so $d_j \leq 5.1 \times 10^{-4}n$ and $n \geq 1.2 \times 10^{20}$. With a larger $\epsilon$ the error exponent (4.25), $-0.00082 + 48\epsilon$, must stay negative, so $\epsilon < 1.7 \times 10^{-5}$, $d_j \geq 2 \times 10^{10}$ and $n \geq 4 \times 10^{13}$, the floor for any re-tuning that keeps the proof's structure.

Pattern enumeration, Section 4. "Let $\mathcal{P}$ be the collection of all blockwise grid triples satisfying (4.5), including patterns that no frequency attains." And: "We enumerate this collection, not the $P$ frequency assignments." The grid step is at most $\epsilon/4 = 2.5 \times 10^{-9}$ and the three functions range over widths $0.52$, $0.93$ and $0.34$: about $1.06 \times 10^{25} = 2^{83.1}$ triples per block, $Q_n = 2^{83.1q}$ patterns in all. The running time fits the slack only for $q \leq 4.2 \times 10^{-7}n$; the error bound $Q_n^2 2^{-0.0007n}$ needs $q \leq 4.2 \times 10^{-6}n$, which with $q = \sqrt{n}$ is $n \geq 5.7 \times 10^{12}$.

Preliminary search, Proposition 2.4. "$\Pr\{d(U) < 0.010025n\} \leq n/(0.000015n)^2 = O(1/n)$". The right side is $4.4 \times 10^9/n$, below the $1/24$ share of the error budget only for $n > 1.1 \times 10^{11}$.

Alias margins, Section 5. Inequality (5.16) needs $2^{0.00015m} \geq m + 1$, so $m \geq 1.13 \times 10^5$ and $n = m/0.0567 \geq 2.0 \times 10^6$. The list bound (5.8) has coefficient $0.489909$ against $0.48996$, a slack of $0.00005n$ for a polynomial factor; with $n^3$ this needs $n \geq 1.5 \times 10^6$.

Polynomial factors. Targets $12n^2$ to $24n^2$, carries $q = 0, \ldots, n$, "$n^{10}$ independent trials" per pair: about $n^{13}$ runs of the alias construction. $2^{0.01n} > 12n^{13}$ first holds near $n = 1.9 \times 10^4$. The manuscript's own absorption of the polynomial into $2^{0.000005n}$ (Section 6.3) needs, for $n^{13}$ and $b = n$, $n \geq 7 \times 10^7$. This is a lower bound on $N_1$ from the text alone.

Alias storage, independent of every constant above. Each target has about $2^n/P = 2^{0.48228n}$ aliases, all of which must be listed. With $12n^2$ targets the total is $12n^2 2^{0.48228n}$, which exceeds $2^{n/2}$ whenever $2^{0.018n} < 12n^2$, that is for all $n < 1350$. A fair meet-in-the-middle handles all $12n^2$ targets with one sort and $12n^2$ binary searches. We observed it at $n = 16$: 811,318 aliases in total (each of the $2^{16}$ subsets is an alias of about 12 targets, since $P = 331$ is smaller than the 4097 targets) against $2^8 = 256$ for the baseline.

Unstated quantities. "Sufficiently large $n$" or "fixed sufficiently large integer $n^*$" appears in Proposition 2.4, Lemma 3.2, Theorem 4.1, Lemma 4.2, (4.25), Section 5.1, (5.8), (5.10), (5.11), Lemma 5.2, (5.15), (5.16), (5.17), Theorem 5.1 and Section 6.3: fifteen places, none made numeric. The constants $K$ and $L^*$ of Lemma 2.5 and the implied constant in $Q_n = 2^{O(\sqrt{n})}$ are not given. The manuscript says "This cutoff is effective and independent of $b$ and $c$" and does not compute it. Memory and randomness are not obstacles.

Table 1. Smallest $n$ at which the bound could beat $2^{n/2}$, by reading of the constants.

| Step | Constraint | Smallest $n$ |
|---|---|---|
| Chebyshev coverage, Lemma 4.2(i), $\Theta(\sqrt{n})$ blocks as written | $d_j \geq 6/\epsilon^2$, $\epsilon = 10^{-8}$, $n \approx d_j^2$ | about $10^{33}$ |
| Chebyshev coverage, fewest blocks compatible with the slack | $d_j \leq 5.1 \times 10^{-4}n$ | about $10^{20}$ |
| Any re-tuning of $\epsilon$ that keeps the analytic margin | $\epsilon < 1.7 \times 10^{-5}$, $d_j \geq 2 \times 10^{10}$ | about $4 \times 10^{13}$ |
| Pattern enumeration, $q = \sqrt{n}$ | $Q_n^2 2^{-0.0007n} < 1$ | about $5.7 \times 10^{12}$ |
| Preliminary Chebyshev, Proposition 2.4 | $4.4 \times 10^9/n < 1/24$ | about $1.1 \times 10^{11}$ |
| Absorption of $n^{13}$ into $2^{0.000005n}$, Section 6.3 | $0.000005n \geq 13 \log_2 n$ | about $7 \times 10^7$ |
| Alias coverage, (5.16) | $2^{0.00015m} \geq m + 1$, $m = 0.0567n$ | about $2 \times 10^6$ |
| Explicit polynomial factors only | $2^{0.01n} > 12n^{13}$ | about $1.9 \times 10^4$ |
| One trial, targets times aliases only | $2^{0.018n} > 12n^2$ | about 1350 |

At $n = 4 \times 10^{13}$ the ratio $2^{n/2}/2^{0.49n}$ is $2^{4 \times 10^{11}}$. Both running times are outside any physical computation.

## 5. Replication of the numerical certificate

"Proposition 3.1 (Filtering moments). The functions in (3.2) satisfy $\int_T M(x)^2 2^{8.5(\delta - u(x))}\,dx < 2^{0.5168}$, $\int_T M(x)^2 2^{8.3(a v(x) - u(x))}\,dx < 2^{0.5168}$." The functions come from two filter densities $f = 2^r/Z_f$ and $g = 2^s/Z_g$ on the circle, with degree-6 cosine polynomials $r = (0.851, 0.466, 0.325, 0.253, 0.224, -0.314)$ and $s = (1.281, -0.938, 0.731, -0.559, 0.391, 0.110)$, raised to the power $\lambda = 1.0315$ and renormalized; $\alpha = 0.51772$, $\gamma = 0.48996$, $\delta = \alpha - \gamma = 0.02776$, $\rho = 2\gamma - \alpha = 0.46220$, $a = \delta/\rho$, $\epsilon = 10^{-8}$. The manuscript also needs the finite circle version below $2^{0.5169}$ for $P \geq P_0$, with $P_0$ not given.

Our recomputation, `code/filter_moments.py`, is numpy in double-precision floating point, circular cross-correlation by FFT, on grids of 64 to $2^{20}$ points. It is not interval arithmetic: it is an independent floating-point evaluation of the same quantities from the printed coefficients. Greek letters are lost by text extraction from the PDF; the symbol names were inferred from the formulas they enter and confirmed by reproducing Table 1.

The two integrals are $1.4289684$ and $1.4288470$ against $2^{0.5168} = 1.4307782$. The margin is $0.00181$, or 0.126 percent. The 64-point trapezoid value is already converged, as the manuscript's analytic-strip argument predicts. The inequalities $D \geq 0$, $D - A \geq 0$, $D - E \geq 0$ of (3.3) hold with minima $0.068$, $0.115$, $0.110$. All printed entries of Table 1 of the manuscript and all six normalizers of the first table of Appendix A.2 are reproduced to every printed digit (Tables 2 and 3).

Table 2. Table 1 of the manuscript on the 64-point grid, reproduced to every printed digit.

| $j$ | $\hat P_j$ | $\hat Y_j$ | $\hat X_j$ | $\hat X'_j$ |
|---|---|---|---|---|
| 0 | 1.7255739 | 2.3814527 | 1.71479 | 1.72487 |
| 8 | 1.7051334 | 2.2751159 | 1.63351 | 1.63323 |
| 16 | 1.6235129 | 1.9586974 | 1.48675 | 1.48020 |
| 24 | 1.4368999 | 1.3596108 | 1.29024 | 1.29629 |
| 30 | 1.1147571 | 0.3140122 | 0.82842 | 0.81341 |
| 31 | 1.0800632 | 0.2102374 | 0.27604 | 0.26987 |
| 32 | 1.0678994 | 0.1742636 | 0 | 0 |

Table 3. Normalizers of the first table of Appendix A.2, reproduced to every printed digit.

| Quantity | Value |
|---|---|
| $Z_f$ | 1.1963625 |
| $Z_g$ | 1.2877407 |
| $Z_{f,\lambda}$ | 1.2110790 |
| $Z_{g,\lambda}$ | 1.3038111 |
| $T_{64}(2^{2r_\sigma})$, $\sigma = 0.19$ | 2.4901514 |
| $T_{64}(2^{2s_\sigma})$, $\sigma = 0.19$ | 2.2607200 |

This moves one numerical fact from "stated" to "independently recomputed". It does not touch the asymptotic quantifiers. In the exponent the margin is $0.51772 - 0.5169 = 0.00082$, the number that forces $\epsilon = 10^{-8}$ and the block sizes of Section 4.

## 6. The skeleton implementation and benchmark

What is faithful. `code/subset_sum_049.py` (Python, numpy) implements, with the manuscript's section numbers: 2.1, the isolation transform; 2.2, the capped preliminary search with cap $2^{0.489985n}$ and outcomes YES, NO or CONTINUE; 2.3, a random prime $P$ with $2^{\alpha n} \leq P < 2^{1 + \alpha n}$ by trial division; 5, the alias extraction with block $M$ of size $m = 2\,\mathrm{round}(0.0567n/2)$, at least 2, flip set, two masks on $M$, the balanced split (5.6), a small prime $P'$ with $2^{\beta m} \leq P' < 2^{1 + \beta m}$, $\beta = 0.48925$, a residue filter, the exact-integer exclusion (pairs whose unreduced sum equals $t_s$ are never visited), the disjointness test, the flip undone, every alias verified and deduplicated; 6.1, the decision rule $B_s = V_{t_s \bmod P} - \sum_I e_P(\theta(I))$, YES if and only if $\lvert B_s \rvert \geq 1/2$ for some $s$.

What is an oracle. The modular checksum estimator of Theorem 4.1 is not implemented: its block tables, its $2^{O(\sqrt{n})}$ patterns with grid step $2.5 \times 10^{-9}$ and its Chebyshev coverage need block sizes above $10^{16}$. It is replaced by an exact enumeration of all $2^n$ subsets that returns the modular-bin phase sums, the exact-bin phase sums of (6.2) and the bin counts. This makes the skeleton a $2^n$ procedure: a correctness arbiter for the combinatorial parts, never a timing comparison for the full algorithm. Two smaller changes: the $n^{10}$ trials per pair $(s, q)$ become a `trials` parameter shared by all targets, same law per target; and the filtered lists are built by direct enumeration where the manuscript uses a two-stage meet-in-the-middle (5.7), same lists, different setup cost. With $m = 2$ (all $n \leq 52$ under our rounding) the masks cannot overlap, so the overlap branch of the exclusion rule is never exercised. `code/mitm.py` is the reference meet-in-the-middle; `code/bench.py` runs five instance families (random $b = n$, random $b = n/2$, all ones, powers of two, two repeated values), YES and NO, at $n = 16, 18, 20, 22$: 40 instances with 6 to 8 alias trials each.

Table 4. Skeleton against meet-in-the-middle (`bench_output.txt`), ranges over the five families.

| $n$ | $2^{n/2}$ | Visited pairs | Aliases stored | $t_{\mathrm{mitm}}$ (s) | $t_{\mathrm{skel}}$ (s) | Alias recall | YES instances | NO instances |
|---|---|---|---|---|---|---|---|---|
| 16 | 256 | 1,927,647 to 2,879,046 | about $8 \times 10^5$ | 0.0001 to 0.0002 | 1.11 to 1.91 | 0.9664 to 0.9849 | 5 of 5 correct | 5 of 5 false YES |
| 18 | 512 | 4,155,363 to 7,516,016 | about $3 \times 10^6$ | 0.0001 to 0.0004 | 1.89 to 3.95 | 0.9564 to 1.0000 | 5 of 5 correct | 3 false YES; 1 correct NO at recall 1.0000; 1 correct NO by the preliminary search |
| 20 | 1024 | 9,294,320 to 15,094,211 | about $10^7$ | 0.0006 to 0.0012 | 7.35 to 11.81 | 0.9649 to 0.9869 | 5 of 5 correct | 5 of 5 false YES |
| 22 | 2048 | 25,196,937 to 48,593,194 | about $4 \times 10^7$ | 0.0006 to 0.0212 | 14.19 to 45.75 | 0.8887 to 0.9805 | 5 of 5 correct | 5 of 5 false YES |

Every saved record was a genuine alias ($c(I) \equiv t_s \pmod P$ and $c(I) \neq t_s$) on all 40 runs. All 20 YES instances were decided YES. Of the 20 NO instances, one was decided NO by the preliminary search and 19 reached the checksum; 18 returned a false YES, and the one with alias recall $1.0000$ returned the correct NO with $\max_s \lvert \hat B_s \rvert = 0.000$. Each missing alias adds a unit phase to $\hat B_s$ on a target whose exact bin is empty; the observed $\max_s \lvert \hat B_s \rvert$ ran from $3.7$ to $43.7$. The rule tolerates no missing alias; the manuscript's $n^{10}$ trials buy recall $1 - e^{-n^6}$, and 6 to 8 trials do not. The preliminary search returned CONTINUE on 39 of 40 instances: the tie weights spread the sums, and even the all-ones family has deficiency $0.023$ to $0.430$ on a random half against a threshold of $0.161$ to $0.221$. Isolation held on 120 of 120 random YES instances at $n = 12, 14, 16$. The naive uniform-frequency estimator, with $N = 2^{n/2}$ samples, had errors of the predicted order $\sqrt{2^n/N}$: $22.870$ at $n = 16$ against a predicted RMS of $16$.

Table 5. Alias recall against trials (`bench_recall_output.txt`): random $b = n$, preliminary search off.

| $n$ | Label | Trials | Alias recall | Missing aliases | $\max_s \lvert \hat B_s \rvert$ | Decision |
|---|---|---|---|---|---|---|
| 16 | NO | 8 | 0.979719 | 9,941 | 4.735 | false YES |
| 16 | NO | 16 | 0.999512 | 269 | 1.000 | false YES |
| 16 | NO | 32 | 1.000000 | 0 | 0.000 | NO, correct |
| 16 | NO | 64 | 1.000000 | 0 | 0.000 | NO, correct |
| 16 | YES | 8 | 0.984874 | 6,691 | 3.233 | YES |
| 16 | YES | 16 | 0.998657 | 899 | 1.849 | YES |
| 16 | YES | 32 | 1.000000 | 0 | 1.000 | YES, correct |
| 16 | YES | 64 | 1.000000 | 0 | 1.000 | YES, correct |
| 18 | NO | 8 | 0.978994 | 25,452 | 6.640 | false YES |
| 18 | NO | 16 | 0.999757 | 283 | 1.000 | false YES |
| 18 | NO | 32 | 1.000000 | 0 | 0.000 | NO, correct |
| 18 | NO | 64 | 1.000000 | 0 | 0.000 | NO, correct |
| 18 | YES | 8 | 0.984389 | 15,890 | 7.562 | YES |
| 18 | YES | 16 | 0.999771 | 418 | 1.000 | YES |
| 18 | YES | 32 | 1.000000 | 0 | 1.000 | YES, correct |
| 18 | YES | 64 | 1.000000 | 0 | 1.000 | YES, correct |

With 16 trials recall is $0.9987$ to $0.9998$, 269 to 899 aliases are missing, and on the NO instances $\max_s \lvert \hat B_s \rvert$ is exactly $1.000$: one missing alias on some empty bin, still a false YES. With 32 and 64 trials recall is $1.000000$, the identity error $\max_s \lvert \hat B_s - B_s \rvert$ against the exact oracle is at most $5.024 \times 10^{-14}$, and every decision is correct. The decision is correct exactly when recall is 1. The per-trial recovery probability of an alias is about $0.3$ here, so recall 1 over about $10^6$ alias slots needs about 40 trials; the manuscript's $n^{10}$ is the asymptotic version of the same count.

Work. Visited pairs were 1.9 to 48.6 million against $2^{n/2} = 256$ to $2048$; wall time 1.1 to 45.8 s against 0.0001 to 0.0212 s for meet-in-the-middle. The ratio is of order $10^3$ to $10^4$ and grows with $n$, as $12n^2 2^{-0.018n}$ times the trial count predicts. No crossover is possible below $n = 1350$ by counting alone.

## 7. Outcome, and what it says about verification debt

The algorithm cannot be implemented with observable gains over meet-in-the-middle at any computable $n$, for three independent reasons, each sufficient: the Chebyshev coverage of Lemma 4.2(i) needs $n \geq 10^{33}$ as written and $n \geq 4 \times 10^{13}$ under any re-tuning; the pattern collection of about $2^{83}$ grid triples per block fits the exponent slack only for $q \leq 4 \times 10^{-7}n$; and below $n = 1350$ the alias lists alone exceed the $2^{n/2}$ budget. At $n = 4 \times 10^{13}$ the ratio $2^{n/2}/2^{0.49n}$ is $2^{4 \times 10^{11}}$. The improvement is galactic, in Lipton's term, as are the ETH refutation ($n > 10^{32}$) and the matrix multiplication exponent of the same corpus.

We found no error. The one numerical certificate replicates with margin 0.126 percent. The skeleton is correct at $n \leq 22$. The claim may well be true; nothing here refutes it. In the convention of our provenance ledger the manuscript sits at trust layer X: a machine-generated claim with no formal proof and no human reviewer on record. The replication of Proposition 3.1 moves that single fact to "independently recomputed"; nothing else changes layer. The proposed ledger line is: "138: skeleton verified at $n \leq 22$; numerical certificate replicated; asymptotic guarantee applies only for $n \geq 4 \times 10^{13}$; trust layer X".

We use verification debt as in Nájera Ramírez (2026). The debt here is of a different kind from a hidden numerical error: the one numerical fact replicates. It lies in the quantifier "for all sufficiently large $n$", used in fifteen places without a number, and in a margin of $0.00082$ in the exponent that forces tolerances of $10^{-8}$ and blocks of $10^{16}$ coordinates. A result can be correct, unformalized, and unverifiable by any finite computation, all at once. When that happens the arbiter's role changes: compute the smallest $n$ at which the theorem says anything, and report that number next to the claim. Here it is at least $4 \times 10^{13}$ under the most favorable reading and about $10^{33}$ under the proof as written. A formal proof would settle whether Theorem 1.1 is true; it would not lower this number. In competitive programming, with $n \leq 40$, meet-in-the-middle stays the algorithm. The manuscript changes no task and no training advice.

## 8. Reproducibility, data and code availability

All code, outputs and reading notes are in the public repository https://github.com/luisrodolfomx/najera-aimath, folder `15-subset-sum-arbiter`. The academic page is https://luisrodolfo.com/investigacion.html.

- `code/filter_moments.py`: Proposition 3.1, Table 1 and the Appendix A.2 normalizers; it also prints the ranges of $D$, $A$, $E$ and of the per-coordinate scores that fix the constants of Section 4. Python 3 with numpy.
- `code/subset_sum_049.py`: the skeleton, the exact oracle and the naive frequency sampler. `code/mitm.py`: reference meet-in-the-middle.
- `code/bench.py`: `python code/bench.py 16 18 20 22` produces `code/bench_output.txt` (Table 4 and the deficiency, isolation and naive-sampler checks); `python code/bench.py recall` produces `code/bench_recall_output.txt` (Table 5).
- `notes/algorithm_summary.md` and `notes/why_not.md`: the reading notes, each statement marked as read in the PDF or as our own computation.
- The manuscript studied is the PDF at the path given under OpenAI (2026), MD5 `d2503df645a7df077f5f54a089376c83`.

Stopping rule: no attempt to implement Theorem 4.1 at scale, and no attempt to improve the filter pair.

## AI declaration

The author used Claude (Anthropic) to read the manuscript, write the code and draft the text; the author is responsible for every statement.

## References

Austrin, P., Kaski, P., Koivisto, M., Nederlof, J. (2016). Dense Subset Sum may be the hardest. STACS 2016.

Chen, X., Jin, Y., Randolph, T., Servedio, R. A. (2023). Subset Sum in time $2^{n/2}/\mathrm{poly}(n)$. APPROX/RANDOM 2023.

Christiani, T. (2017). A framework for similarity search with space-time tradeoffs using locality-sensitive filtering. SODA 2017.

Horowitz, E., Sahni, S. (1974). Computing partitions with applications to the knapsack problem. Journal of the ACM 21(2).

Howgrave-Graham, N., Joux, A. (2010). New generic algorithms for hard knapsacks. EUROCRYPT 2010.

Karp, R. M., Luby, M., Madras, N. (1989). Monte-Carlo approximation algorithms for enumeration problems. Journal of Algorithms 10(3).

Mulmuley, K., Vazirani, U. V., Vazirani, V. V. (1987). Matching is as easy as matrix inversion. Combinatorica 7(1).

Nájera Ramírez, L. R. (2026). Verification debt in machine-generated mathematics. Preprint.

Nederlof, J., Węgrzycki, K. (2021). Improving Schroeppel and Shamir's algorithm for Subset Sum via Orthogonal Vectors. STOC 2021.

OpenAI (2026). Subset Sum in Time $O(2^{0.49n})$. OpenAI Math Release preprint OAI:Subset-Sum-in-Time-2-power-0-49n-October-4-2026, 4 October 2026. https://github.com/openai/math/blob/main/preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026/subset-sum.pdf

Schroeppel, R., Shamir, A. (1981). A $T = O(2^{n/2})$, $S = O(2^{n/4})$ algorithm for certain NP-complete problems. SIAM Journal on Computing 10(3).
