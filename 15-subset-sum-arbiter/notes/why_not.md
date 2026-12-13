# Why the 2^{0.49n} algorithm cannot be implemented with gains: obstacles and the smallest useful n

Memo of 13 December 2026. [V] read in the PDF; [I] my computation. Numbers from `code/filter_moments.py` where noted.

## 1. Obstacles, one by one

### O1. Chebyshev coverage with tolerance 1e-8 (Lemma 4.2(i)) [V statement, I numbers]

The paper: "Chebyshev's inequality and a union bound therefore show that, for sufficiently large block size, all three block averages are within eps of their means with probability at least 1/2 under the new law." The three scores are bounded (log2 f_lambda in [-1.30, 1.59], log2 g_lambda in [-4.29, 0.67], log2 K_x(w) in [-5.58, 2.73]; computed). The averages over a block of d_j coordinates must land within eps = 1e-8 of their means. Chebyshev with three unions and total failure 1/2 needs d_j >= 6 sigma^2 / eps^2. With sigma^2 = 1 this is 6e16; with the worst bound sigma^2 = 31 it is 1.9e18. No concentration inequality does better here: the standard deviation of a mean of d_j bounded terms is sigma / sqrt(d_j), and that must be below 1e-8.

The paper takes q = Theta(sqrt n) blocks of size d_j = Theta(sqrt n). Then n is about d_j^2, so n >= 3.6e33.

Could one use fewer, larger blocks? The per-digit test cost is sum_j R_j with R_j = 2^{(D_j + 4eps) d_j}, and D(x) >= 0.0684 everywhere (computed). The total time 2^{gamma n} times 2^{0.0684 d_j} must stay inside 2^{0.489995n}, whose slack over gamma + 20eps is 0.0000348n. So d_j <= 0.0000348n / 0.0684 = 5.1e-4 n, and with d_j >= 6e16 this gives n >= 1.2e20.

Could one raise eps? The error exponent (4.25) is -(alpha - 0.5169 - 48 eps) = -0.00082 + 48 eps and must stay negative: eps < 1.7e-5. Then d_j >= 6 / eps^2 = 2e10 and, by the previous paragraph, n >= 4e13. This is the floor for any re-tuning that keeps the proof's structure.

### O2. Pattern enumeration [V statement, I numbers]

"Let P be the collection of all blockwise grid triples satisfying (4.5), including patterns that no frequency attains. [...] We enumerate this collection, not the P frequency assignments." The grid has step at most eps/4 = 2.5e-9 and the three functions range over widths 0.52 (D), 0.93 (A), 0.34 (E) (computed). That is about 1.06e25 = 2^{83.1} triples per block, and Q_n = 2^{83.1 q} patterns. The running time carries the factor Q_n; it fits the slack 0.0000348n only for q <= 4.2e-7 n. The error bound is Q_n^2 2^{-0.0007n}, which needs q <= 4.2e-6 n. With q = sqrt n (the paper's choice) this is n >= 5.7e12.

### O3. Chebyshev in the preliminary search (Proposition 2.4) [V]

"Pr{d(U) < 0.010025n} <= n / (0.000015n)^2 = O(1/n)". The right side is 4.4e9 / n. It is below 1 only for n > 4.4e9 and below the 1/24 share of the error budget only for n > 1.1e11.

### O4. Alias coverage margins (Section 5) [V statement, I numbers]

(5.16) needs 2^{0.4894 m} / (m + 1) >= 2^{beta m} with beta = 0.48925, that is 2^{0.00015 m} >= m + 1: m >= 1.13e5, so n = m / 0.0567 >= 2.0e6. The list bound (5.8) has coefficient 0.489909 against gamma = 0.48996, a slack of 0.00005n that must absorb poly(n)(b + log n); with a factor n^3 this needs n >= 1.5e6.

### O5. Explicit polynomial factors [V]

Targets: nN0 + 1 with 12n <= N0 < 24n, so 12n^2 to 24n^2. Carries: q = 0..n. Trials: "n^10 independent trials" per (s, q). So about n^13 runs of the 2^{0.48996n} alias construction. Samples: N = 2^{gamma n} per sampled pattern, times Q_n patterns. Phases to 2n^2 bits. Ignoring everything else, 2^{0.01n} > 12 n^13 first holds near n = 1.9e4. The paper's own absorption of poly(n + b) into 2^{0.000005n} (Section 6.3) needs, for a factor n^13 and b = n, 0.000005n >= 13 log2 n, so n >= 7e7. This is a lower bound on N_1 in Theorem 1.1 from the text alone.

### O6. Alias storage below n = 1350 [I]

Each target has about 2^n / P = 2^{(1 - alpha) n} = 2^{0.48228n} aliases, all of which must be listed. With 12n^2 targets the total is 12 n^2 2^{0.48228n}, which exceeds 2^{n/2} whenever 2^{0.018n} < 12n^2, that is for all n < 1350. A fair meet-in-the-middle handles all 12n^2 targets with one sort and 12n^2 binary searches. So for every n below 1350 the alias phase alone does more work than the baseline, independently of every constant above. Observed at n = 16: 811,318 aliases in total (each of the 2^16 subsets is an alias of about 12 targets because P = 331 is smaller than the 4097 targets), against 2^8 = 256 for the baseline.

### O7. Unstated quantities [V]

"sufficiently large n" or "fixed sufficiently large integer n*" appears in Proposition 2.4, Lemma 3.2 (P_0), Theorem 4.1, Lemma 4.2, (4.25), Section 5.1 ("m > 0 and 17m/2 <= n/2"), (5.8), (5.10), (5.11), Lemma 5.2, (5.15), (5.16), (5.17), Theorem 5.1, Section 6.3. None is made numeric. The constants K and L* of Lemma 2.5 are not given (Rosser and Schoenfeld would supply them). The implied constant in Q_n = 2^{O(sqrt n)} is not given. The paper says "This cutoff is effective and independent of b and c" and does not compute it.

### O8. Not an obstacle

Memory: 2^{0.49n} records, the same scale as meet-in-the-middle. Randomness: one random word per draw, polynomially many primes by trial division. Both are fine.

## 2. Smallest n at which the bound could beat 2^{n/2}

Three answers, for three readings of "assuming the paper's constants":

| Reading | Smallest n | Source |
|---|---|---|
| The guarantee of Theorem 1.1 holds (proof as written, Theta(sqrt n) blocks) | about 1e33 | O1 |
| Proof as written, fewest blocks compatible with the slack | about 1e20 | O1 |
| Any re-tuning of eps that keeps the analytic margin | about 4e13 | O1, O2 |
| Count only the explicit polynomial factors (targets, carries, n^10 trials) | about 1.9e4 | O5 |
| One trial, count only targets times aliases | about 1350 | O6 |

At n = 4e13 the ratio 2^{n/2} / 2^{0.49n} = 2^{4e11}. Both running times are far outside any physical computation. The improvement is galactic in Lipton's sense, like the ETH refutation (n > 1e32) and the matrix multiplication exponent in this corpus (memo 03, section 5).

## 3. What the small-n experiment adds [I]

`code/subset_sum_049.py` implements the isolation transform, the capped distinct-sum search, the alias extraction with the exact-integer exclusion, and the decision rule, with the modular checksum computed exactly by enumerating all 2^n subsets. `code/bench.py` runs it against meet-in-the-middle for n = 16, 18, 20, 22 on five instance families, YES and NO (40 instances, `code/bench_output.txt`), and `python code/bench.py recall` measures alias recall against the number of trials (`code/bench_recall_output.txt`). Findings:

- Every saved record was a genuine alias (c(I) = t_s mod P and c(I) != t_s) on all 40 runs. The exclusion rule works as stated.
- With 6 to 8 trials, alias recall was 0.889 to 0.985 (one run reached 1.000). Each missing alias adds a unit phase to B_hat_s on a target whose exact bin is empty, so max |B_hat_s| was 3.7 to 43.7, and the rule "YES iff |B_hat_s| >= 1/2" returned YES on 18 of the 19 NO instances that reached the checksum stage. The one NO instance with recall 1.000 gave max |B_hat_s| = 0.000 and the correct answer. The rule tolerates no missing alias; the paper's n^10 trials per (s, q) are what buys recall 1 - e^{-n^6}. Recall against trials (`code/bench_recall_output.txt`, random b = n, preliminary search switched off): at n = 16 and 18, 8 trials give recall 0.979 to 0.985 (6,691 to 25,452 aliases missing) and max |B_hat_s| 3.2 to 7.6; 16 trials give recall 0.9995 to 0.9998 (269 to 899 missing) and max |B_hat_s| exactly 1.000, that is a single missing alias on some empty bin, still a false YES; 32 and 64 trials give recall 1.000000, max |B_hat - B_exact| below 1e-13, |B_hat_s| = 0.000 on the NO instances and 1.000 on the isolated bin of the YES instances, and every decision correct. The per-trial recovery probability of an alias is about 0.3 here (m = 2: |J cap M| = 1 with probability 1/2, then a residue hit with probability 1/P' in each of two layers), so recall 1 over about 10^6 alias slots needs about 40 trials; the paper's n^10 is the asymptotic version of the same count.
- With m = 2 (n <= 35 under the paper's ceiling in (5.3), n <= 52 under the rounding in our code) the masks X, Y cannot overlap, so the overlap branch of the exclusion rule is never exercised at these n.
- The capped preliminary search returned CONTINUE on 39 of 40 instances. The isolation tie weights u_i (about log2(24n) random bits each) spread the subset sums, so even the all-ones family has deficiency 0.02 to 0.43 on a random half against a threshold 0.01004n = 0.16 to 0.22; the dichotomy of Proposition 2.4 is a large-n statement.
- Isolation: 120 of 120 random YES instances at n = 12, 14, 16 had a transformed bin with exactly one subset (paper: probability >= 11/12).
- Uniform frequency sampling of the Fourier sum had errors 3.6, 22.9, 8.0 with N = 2^{n/2} samples at n = 12, 16, 20, against predicted RMS 8, 16, 32; with N = 2^n samples the errors were 0.95, 0.23, 0.62 against RMS 1. This is the quantity Section 4 of the paper is built to avoid.
- Work: visited pairs 1.9 to 48.6 million against 2^{n/2} = 256 to 2048; wall time 1.1 to 45.8 s against 0.0001 to 0.02 s for meet-in-the-middle (ratio 10^3 to 10^4, growing with n as 12 n^2 2^{-0.018n} times the trial count predicts).

## 4. What would make it implementable [I]

A modular-bin estimator with constant block size and explicit concentration (Hoeffding at tolerance about 1e-2), together with an analytic margin far wider than 0.00082, and a trial count per alias near its 1/n^4 success probability. None of this follows from the manuscript, and the margin is fixed by the explicit filter pair r, s. A different filter pair with a larger margin would be a new result.
