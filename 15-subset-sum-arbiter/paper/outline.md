# Implementing a claimed sub-2^{n/2} Subset Sum algorithm: a finite arbiter

One-page outline. Same structure as the Sun arbiter plan (memo 04): the claim; what computation can and cannot decide; the implementation; results; what it says about verification debt. Draft of 13 December 2026.

## 1. The claim

OpenAI, 4 October 2026, `OAI:Subset-Sum-in-Time-2-power-0-49n-October-4-2026`, no Lean, no human reviewer on record. Theorem 1.1: "For every fixed positive integer c, there are constants C_c > 0 and N_c >= 2 such that every input with n >= N_c and b <= n^c is processed, on every outcome of the random choices, in at most C_c 2^{0.49n} word operations." Worst case, randomized, error 1/3. The prior worst-case exponent was 1/2 (Horowitz and Sahni 1974), with polynomial-factor savings (Chen, Jin, Randolph, Servedio 2023) and space savings (Schroeppel and Shamir; Nederlof and Wegrzycki 2021) since. The algorithm has three branches tuned to the same exponent: capped distinct-sum meet-in-the-middle (0.489985), representation-based alias extraction (0.48996), and a Fourier estimate of a modular bin by locality-sensitive filtering and importance sampling (0.48996 + 2e-7 + O(sqrt n)/n).

## 2. What computation can and cannot decide

Can decide:
- The only numerical inequality in the proof (Proposition 3.1): two circle integrals below 2^{0.5168}. Recomputed independently; margin 0.126 percent; the paper's Table 1 reproduced to every digit.
- The combinatorial skeleton at small n: isolation, the capped distinct-sum search, the alias extraction with its exclusion rule, the identity (6.2) and the decision rule, all against a brute-force oracle over 2^n subsets.
- Lower bounds on N_c that follow from the text: Chebyshev with tolerance 1e-8 (block size >= 6e16), the pattern grid (2^{83} triples per block), the preliminary Chebyshev (4.4e9 / n), the alias margin (m >= 1.1e5), the polynomial factors (n^13).

Cannot decide:
- Whether the asymptotic theorem is true. The modular checksum estimator has no instance size at which both its proof applies and a computer runs it. The smallest such n is between 4e13 and 1e33 depending on how the blocks are read.
- Whether a different filter pair could widen the margin. That would be new mathematics.

## 3. The implementation

`code/subset_sum_049.py` (Python, numpy): faithful isolation, preliminary search, alias extraction (block m = 2 for n <= 52, two layers k = 0, 1, small prime in {2, 3}, residue filter, exact-integer exclusion by vector comparison, flip undone, aliases deduplicated), decision rule; exact oracle in place of Theorem 4.1; the naive frequency sampler the paper rejects. `code/mitm.py`: reference meet-in-the-middle, single and many-target. `code/filter_moments.py`: Proposition 3.1 and Table 1. `code/bench.py`: five instance families (random b = n, random b = n/2, all ones, powers of two, two repeated values), YES and NO, n = 16 to 22.

## 4. Results

- Agreement with meet-in-the-middle on every instance where alias recall reached 1 (32 or more trials at n = 16, 18: recall 1.000000, identity (6.2) exact to 1e-13); false YES whenever a single alias is missing (8 trials: recall 0.98; 16 trials: recall 0.9995 and max |B_hat| exactly 1). Every saved record is a genuine alias on all 56 runs.
- Alias lists total 12 n^2 2^{0.482n} entries, above 2^{n/2} for all n < 1350; at n = 16, 811 thousand aliases against 256 baseline operations.
- Time ratio skeleton over meet-in-the-middle: 10^2 to 10^4 at n = 16 to 22, growing. No crossover is possible below n = 1350 by counting alone, and the proof's N_c is at least 4e13.
- Proposition 3.1 replicated: 1.4289684 and 1.4288470 against 1.4307782.

## 5. What it says about verification debt

- The debt here is not in a hidden numerical fact: the one certificate replicates. It is in the quantifier "for all sufficiently large n" used about fifteen times without a number, and in a margin of 0.00082 in the exponent that forces tolerances of 1e-8 and blocks of 1e16 coordinates.
- A result can be correct, unformalized, and unverifiable by any finite computation at once. The arbiter's role is then to compute the smallest n at which the theorem says anything, and to report that number next to the claim. For family 138 that number is at least 4e13.
- Contrast with memo 03: at the olympiad scale n <= 40, meet-in-the-middle stays the algorithm; the manuscript changes no task and no training advice.
- Proposed record for the ledger: "138: skeleton verified at n <= 22; numerical certificate replicated; asymptotic guarantee applies only for n >= 4e13; trust layer X".

Deliverables: short note (6 pages), code, and a one-line entry in the provenance ledger. Stopping rule: no attempt to implement Theorem 4.1 at scale; no attempt to improve the filter pair.
