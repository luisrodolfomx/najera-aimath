% A deterministic number-theory toolkit for competitive programming after the 2026 proofs: unconditional worst-case bounds up to 128 bits
% Luis Rodolfo Nájera Ramírez
% M.Sc. in Computer Science and Telecommunications; B.Eng. in Computer Systems (ESCOM, Instituto Politécnico Nacional). Doctoral candidate, Doctorado en Gestión e Innovación Tecnológica, Universidad Tecnológica Latinoamericana en Línea (UTEL), Mexico City; Chief Technology Officer, Sisvox Soft México, Mexico City. Corresponding author: www.luisrodolfo@gmail.com. ORCID: 0009-0008-7239-9969

Version 1.1, 13 December 2026. Preprint. Changed since 1.0: the range qualifier restored in item (5) of "What is new"; no change to any result.

## Abstract

On 20 November 2026 Levent Alpöge and the model Claude released a Lean archive proving the Riemann hypothesis and the generalized Riemann hypothesis for Dirichlet L-functions of every modulus and every character. The Lean FRO and the Mathlib Initiative certified the Riemann hypothesis on 21 November; the Dirichlet theorems were replayed independently by Sutherland and Rubinstein. Several classical algorithms whose worst-case bounds depended on exactly these hypotheses became unconditional: Miller's primality test with Bach's witness bound $a < 2 \ln^2 n$, the least quadratic non-residue below $\ln^2 p$, deterministic square roots modulo $p$, a primitive root built from $q$-th non-residues, the least prime in a progression below $(\varphi(q) \ln q)^2$, a prime in every interval $[x, x + (22/25)\sqrt{x} \ln x]$ for $x \ge 4$, and $|\pi(x) - \mathrm{li}(x)| < \sqrt{x} \ln x / (8\pi)$ for $x \ge 2657$. This article packages those results as a toolkit for the people who build judges, validators, checkers and training material for programming olympiads. Its centrepiece is a deterministic primality test for every integer below $2^{128}$, called Miller-Bach-Nájera-128 only as the name of a configuration: Miller's algorithm, Bach's bound, and this implementation's list of 1,836 prime bases below 15,744 with fast paths below $2^{64}$ and below $\psi_{13} \approx 2^{81.5}$. We audit, function by function, which hypothesis each bound needs and in which trust layer it now sits: A (certified: Dirichlet L-functions), O (claimed by OpenAI with Lean, no human review: Dedekind and Hecke), X (claimed without Lean). The kit uses layer A only. We report tests on all integers below $10^6$, on $\psi_1$ to $\psi_{13}$, on Arnault's 46-digit and 397-digit adversaries, on 128-bit Carmichael numbers and on thousands of random inputs cross-checked against SymPy, with benchmarks in Python and C++17. The gain is certainty, no speed: a 128-bit prime costs about 1,820 modular exponentiations where a probabilistic test runs two. We close with a table for coaches of what is a theorem today and what remains a conjecture, and with the observation, documented from the IOI Syllabus and the 54 IOI tasks of 2018 to 2026, that the audience of the kit is the judge, the validator and the coach, never the contestant during the exam.

**Keywords:** primality testing; Miller-Rabin; generalized Riemann hypothesis; Lean; competitive programming; olympiads in informatics; explicit bounds.

## 1. Introduction

Competitive programmers test 64-bit primality with the strong probable-prime test of Miller (1976) and Rabin (1980) on fixed bases: KACTL uses the seven bases 2, 325, 9375, 28178, 450775, 9780504 and 1795265022, "Guaranteed to work for numbers up to 7·10^18; for larger numbers, use Python and extend A randomly" (the project's reading notes); the AtCoder Library uses 2, 7 and 61 for 32-bit integers, citing Forišek and Jančina (2015). Above 64 bits, judges and computer-algebra systems use Baillie-PSW (Baillie and Wagstaff, 1980), with no known counterexample and no proof; the docstring of `sympy.isprime` in SymPy 1.14.0 says "we believe counterexamples exist, there are no known counterexamples". String comparison uses polynomial hashing with random parameters, which the one hashing article in twenty volumes of Olympiads in Informatics calls "a heuristic algorithm" (Pachocki and Radoszewski, 2013, via the project's reading notes).

Two facts about the 64-bit test get less attention than they deserve. First, the seven-base set is correct because Jim Sinclair checked it in 2011 against the list of Feitsma and Galway of all base-2 strong pseudoprimes below $2^{64}$, a computation that, as Greathouse (2024) recalled on pari-users, was never published nor replicated (the project's reading notes). Second, above $2^{64}$ there is a hole. The smallest strong pseudoprime to the first thirteen prime bases is $\psi_{13} = 3{,}317{,}044{,}064{,}679{,}887{,}385{,}961{,}981 \approx 2^{81.46}$ (Sorenson and Webster, 2017), so thirteen bases decide primality below it; between $2^{81.5}$ and $2^{128}$ no proven base set exists (the project's reading notes). Everything a judge does with 128-bit integers today rests on a probabilistic test.

On 20 November 2026 Alpöge and Claude released a Lean 4 archive of 175,187 modules whose main file proves, against Mathlib, the Riemann hypothesis and, "for every modulus and every Dirichlet character", the non-vanishing of $L(s,\chi)$ for $\mathrm{Re}\, s > 1/2$ (Sutherland, 2026a; memo implications/01). The Lean FRO and the Mathlib Initiative certified on 21 November "that both the statement and the proof of the Riemann Hypothesis are correct" (Lean community, 2026); their communiqué names RH only, and the Dirichlet theorems rest on the kernel replays and comparator checks of Sutherland and Rubinstein. Miller (1976) proved his test correct "assuming the Extended Riemann Hypothesis (ERH)", defined in his appendix as the zeros of $L(s,\chi)$ in the critical strip lying on $\mathrm{Re}\, s = 1/2$ for the Legendre and Jacobi symbols and one further character (the project's reading notes). Bach (1990) made the witness bound explicit with constant 2. Those are Dirichlet L-functions. The hypothesis is now a theorem.

What did not change must be said with equal clarity. No algorithm became faster: Qin and Sun (2026), who gave an almost cubic deterministic test on 10 December, still write "under GRH". The bounds that became theorems are as loose as before: the certified search length of `next_prime` at $2^{64}$ is $1.7 \times 10^{11}$ candidates against the roughly 44 the heuristic $\ln x$ predicts. What changed is the kind of guarantee a judge can write in a validator's comment: a theorem checked by a proof kernel in place of a computation nobody replicated.

Who needs this? Not the contestant. The IOI Syllabus in force (text of 2025, unchanged for 2026 and 2027) marks "Modular division and inverse elements", "Rabin-Karp hashing", "hash tables", "Fast Fourier transform", "Matrix multiplication" and "Linear programming" as Explicitly excluded and "Randomized algorithms" as Outside of focus; "Prime numbers" is Included but "not for task description", and the only primality test named is "primality test by O(√n) trial division". Miller-Rabin is not mentioned (the project's reading notes). Of the 54 IOI tasks of 2018 to 2026, none uses large primes with inverses, hashing, primality, FFT or NTT, linear programming or matrix multiplication; modular arithmetic appears in seven tasks, trivially or with a composite modulus (Digital Circuit 2022 uses 1,000,002,022); the only official randomness in nine years is a fixed-seed search in the construction of Triple Peaks 2025, and Message 2024 uses hashing only in partial solutions (the project's reading notes). The audience is therefore the other side of the judge: problem setters who guarantee "P is prime" in a statement, authors of validators and checkers on testlib or CMS, maintainers of contest libraries, and coaches. For contestants the content is pedagogical: what is a theorem now, and what is still a conjecture.

Section 2 defines the trust layers. Section 3 presents the toolkit with a theorem-style statement and the exact source of each constant. Section 4 treats the 128-bit test, Section 5 implementation and benchmarks, Section 6 the coaches' table, Section 7 prior art, Section 8 limitations.

## 2. Trust layers

"GRH" names different hypotheses in different papers (the project's reading notes). We separate three layers by the evidence behind each.

**Table 1.** Trust layers. Only layer A is used for the correctness of any function.

| Layer | Content | Evidence (13 December 2026) | Used |
|---|---|---|---|
| A, certified | RH; GRH for $L(s,\chi)$, every modulus and character (Lean `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`) | Alpöge and Claude, 20 Nov; RH certified by the Lean FRO and Mathlib, 21 Nov; Dirichlet GRH replayed by Sutherland (comparator, lean4lean, nanoda, kernel) and Rubinstein; three standard axioms | Yes, every bound below |
| O, claimed with Lean | ERH for Dedekind zeta functions (predicate `IsDedekindZeta`); existence statements for finite-order Hecke and Artin L-functions with finitely many Euler factors omitted; "Our argument does not exclude poles on the critical line" | OpenAI, 11 to 12 Dec, family 384; 2,008 modules replayed (Sutherland, 2026b; Rubinstein); no human review; fidelity "is a separate question, not settled by these checks" | No; needed only for factoring over extension fields via Kummer theory (Section 8) |
| X, claimed without Lean | Family 142, deterministic factoring over $\mathbb{F}_p$ in $O(((n+1)\log_2 p)^{10^{12}})$, resting on family 029, a uniform zero-free strip for Hecke L-functions of cyclotomic fields with $\zeta_{12}$ | OpenAI, 4 Oct; no Lean; two human preprints cite them as unreviewed (memo antecedentes/10) | No; a route not used (Section 8) |

Assigning a classical result to a layer requires reading its proof: Bach's class-group bound, usually filed under "GRH", concerns Hecke L-functions of ideal-class characters and is layer O even for abelian fields (the project's reading notes). Every component of this kit needs only Dirichlet characters of one modulus or the Riemann zeta function.

## 3. The toolkit, component by component

The reference implementation is `code/ntgrh.py` (Python 3, standard library). Each docstring repeats the theorem, the constant and the hypothesis. Logarithms are natural, as in Bach (1990). Quotations come from the project's memos, which read the primary source where publishers allowed it; where a statement or a constant was taken through a secondary source, the text says so and names that source, and Table 2 records the same information row by row.

**3.1 Miller's test with Bach's bound (`is_prime_128`, `miller_bach`).** Under layer A: every odd composite $n$ has a prime witness $a < 2\ln^2 n$, so the strong test over all primes below $2\ln^2 n$ decides primality in at most $\pi(2\ln^2 n)$ exponentiations, $\tilde{O}(\log^4 n)$ bit operations. Sources: Miller (1976), "assuming the Extended Riemann Hypothesis (ERH)", read in the original; Bach (1990), Theorem 2, constant 2, quoted through Jeřábek (2016, Theorem 2.5) for quadratic characters: "If $\chi$ is a nonprincipal quadratic character with modulus $n$, there exists $0 < a < 2(\ln n)^2$ such that $\chi(a) \ne 1$", and for general nonprincipal characters through the project's reading notes; Bach's paper was not consulted. Prime bases suffice: the strong liars of an odd composite lie in a proper subgroup of the units, a nontrivial character of the quotient is 1 on every liar, and the least $a$ with $\chi(a) \ne 1$ is prime by multiplicativity. The reduction is formalised in Mathlib's cslib-frontier (PR 7077) and Bach's theorem in amrehan's `grh-miller` (Section 7); our program is hand-written and checked by tests. Fast paths, unconditional and computational: below $2^{64}$ the seven bases of Sinclair (2011), cited through the project's reading notes; below $\psi_{12} = 318{,}665{,}857{,}834{,}031{,}151{,}167{,}461$ the first twelve primes; below $\psi_{13}$ the first thirteen. The definition "Let $\psi_m$ be the smallest strong pseudoprime to the first $m$ prime bases" is in the abstract of Sorenson and Webster (2017), which we read; the values of $\psi_{12}$ and $\psi_{13}$ are taken from arXiv 1509.00864 as read through its ar5iv rendering and were verified here to be composite strong pseudoprimes to the stated bases; minimality was not re-verified. The same tests confirm that every $\psi_m$, $m = 1, \dots, 13$, is composite and a strong pseudoprime to exactly the first $m$ primes.

**3.2 Least quadratic non-residue (`least_qnr`).** Under layer A: $n_p < 2\ln^2 p$ for odd primes $p$, and $n_p < \ln^2 p$ for $p \ge 5$; the scan with Jacobi symbols costs $O(\log^4 p)$ in the worst case and two or three candidates in practice. Sources: Ankeny (1952), quoted through Lamzouri, Li and Soundararajan (2015): "Assuming GRH, Ankeny established that the least prime lying outside a proper subgroup $H$ of $(\mathbb{Z}/q\mathbb{Z})^*$ is $O((\log q)^2)$" (their citation number omitted); Ankeny's paper was not consulted. Bach (1990), Theorem 2, quoted through Jeřábek (2016) as in 3.1. Lamzouri, Li and Soundararajan (2015), Corollary 1.1, read in the original, under "we assume the truth of the Generalized Riemann Hypothesis" for the primitive $L(s,\chi)$ mod $q$. The tests check both inequalities for every prime below 200,000.

**3.3 Square roots modulo $p$ (`sqrt_mod`).** Tonelli-Shanks (Shanks, 1973) needs one non-residue and no hypothesis; only the scan of 3.2 is conditional, so under layer A the function is deterministic with $O(\log^2 p)$ multiplications plus the scan. The assuming-rh catalogue calls this a "folklore corollary, no single paper".

**3.4 Primitive roots (`primitive_root`, `least_primitive_root`).** Under layer A, given the factorisation of $p-1$: for each $q^e \| p-1$ the least $a_q \ge 2$ with $a_q^{(p-1)/q} \not\equiv 1$ satisfies $a_q < 2\ln^2 p$, and $g = \prod_q a_q^{(p-1)/q^e}$ is a primitive root; at most $2\omega(p-1)\ln^2 p$ exponentiations (about 59,000 at 64 bits, 236,000 at 128 bits in the worst case; tens in practice). Sources: Bach (1990), Theorem 2, for a character of order $q$, quoted through Jeřábek (2016); the least $q$-th non-residue is prime and at most $2(\log p)^2$ (Bach, 1997), a statement quoted from the project's reading notes; neither paper of Bach was consulted in the original. Factoring $p-1$ is the only uncertified step; we use Pollard's rho with Brent's cycle detection and `is_prime_128` for the factors, and the caller may pass the factorisation. The least primitive root is $O(r^4(\log r + 1)^4 \log^2 p)$, $r = \omega(p-1)$, by Shoup (1992), Theorem 1.3, "proved in Section 6 from Proposition 4.1, a character sum estimate for Dirichlet characters"; the statement and the quotation are taken from the assuming-rh catalogue, since Shoup's PDFs have no extractable text and the paper was not consulted; the constant is not explicit, so `least_primitive_root` reports no numeric bound. McGown, Treviño and Trudgian (2016) give $g(p) < \sqrt{p} - 2$ for $p > 409$ under GRH; the statement is quoted through the project's reading notes and the paper was not consulted.

**3.5 Least prime in a progression and NTT primes (`linnik_prime`, `ntt_prime`).** Under layer A: for $q > 3$ and $\gcd(a,q) = 1$, $P(a,q) \le (\varphi(q)\ln q)^2$ (Lamzouri, Li and Soundararajan, 2015, Corollary 1.2, read in the original; the assuming-rh catalogue records that the 2017 corrigendum leaves Corollary 1.2 intact, and the corrigendum itself was not consulted), and $P(a,q) \le 2(q\ln q)^2$ (Bach and Sorenson, 1996, "Under the assumption of the Generalized Riemann Hypothesis"; the constant and the quotation are taken from Lamzouri, Li and Soundararajan, and the paper of Bach and Sorenson was not consulted). The scan tests at most $(\varphi(q)\ln q)^2/q$ candidates: for $q = 2^k$, $5.0 \times 10^7$ at $k = 20$, $5.3 \times 10^8$ at $k = 23$, $1.2 \times 10^{10}$ at $k = 27$, against a heuristic $\ln(q)/2$ between 7 and 10. `ntt_prime(bits, k)` returns the largest prime $c \cdot 2^k + 1 < 2^{\text{bits}}$ by a descending scan over $c$, finite in every case and guaranteed to succeed when the window contains the LLS value ($2^{\text{bits}-k} \ge 2^{k-2}(k\ln 2)^2$); it reports that flag, and reports emptiness when it occurs (no prime $c \cdot 2^{59} + 1$ lies below $2^{63}$). It returns $998{,}244{,}353 = 119 \cdot 2^{23} + 1$ for (30, 23). Bach and Sorenson's statements for ray classes use Hecke L-functions (layer O); only the rational case enters.

**3.6 Next prime (`next_prime`).** Under layer A (RH): for $x \ge 4$ the interval $[x, x + (22/25)\sqrt{x}\ln x]$ contains a prime, so a linear scan stops after at most $1.68 \times 10^{11}$ candidates at $2^{64}$ and $1.44 \times 10^{21}$ at $2^{128}$. Source: Carneiro, Milinovich and Soundararajan (2019), Theorem 5: "Assume the Riemann hypothesis. Then, for $x \ge 4$, there is always a prime number in the interval $[x, x + (22/25)\sqrt{x}\log x]$" (read in ar5iv, the project's reading notes); Corollary 4 gives $\limsup (p_{n+1} - p_n)/(\sqrt{p_n}\log p_n) < 21/25$; Dudek (2015) gives $(x - (4/\pi)\sqrt{x}\log x, x]$ for $x \ge 2$. The certified length is a finite worst case; the heuristic is $\ln x$, 44 at $2^{64}$ and 89 at $2^{128}$, and the scan from $2^{127}$ found $2^{127} + 29$ after fifteen odd candidates.

**3.7 Prime counting (`prime_count_bounds`).** Under layer A (RH): $|\pi(x) - \mathrm{li}(x)| < \sqrt{x}\ln x/(8\pi)$ for $x \ge 2657$. The function evaluates $\mathrm{li}(x)$ by Ramanujan's series in 60-digit decimal arithmetic and returns the integers bracketing $\pi(x)$; width $2.2 \times 10^6$ at $10^{12}$, $1.5 \times 10^{10}$ at $2^{64}$. Source: Schoenfeld (1976), Corollary 1, inequality (6.18); the constants are quoted from five secondary sources that agree (the project's reading notes), since the AMS page returned HTTP 403 and the original paper was not consulted. Tests check the interval against $\pi(10^4), \dots, \pi(10^{18})$ and $\pi(2^{64}) = 425{,}656{,}284{,}035{,}217{,}743$, and the series against `mpmath.li` to $10^{-14}$. The interval is an error bound of the correct order (Littlewood, 1914), no way to compute $\pi(x)$.

**Table 2.** Worst-case bounds of the kit (natural logarithms; the hypothesis of each source is quoted in the text above). The last column records whether the project read each source in the original or took the statement through a secondary source.

| Function | Bound | Layer | Source | How the source was read |
|---|---|---|---|---|
| `is_prime_128`, $n \ge \psi_{13}$ | prime witness $a < 2\ln^2 n$ | A | Miller 1976; Bach 1990 Thm 2 | Miller in the original; Bach through Jeřábek 2016 |
| `is_prime_128`, $n < 2^{64}$ | 7 bases suffice | computational | Sinclair 2011 | through the project's reading notes |
| `is_prime_128`, $n < \psi_{12}, \psi_{13}$ | 12, 13 prime bases | computational | Sorenson and Webster 2017 | abstract in the original; values from arXiv 1509.00864 through ar5iv |
| `least_qnr` | $n_p < 2\ln^2 p$; $< \ln^2 p$, $p \ge 5$ | A | Ankeny 1952; Bach 1990; LLS 2015 Cor. 1.1 | Ankeny through LLS 2015; Bach through Jeřábek 2016; LLS in the original |
| `sqrt_mod` | deterministic given `least_qnr` | A | Shanks 1973; LLS 2015 | no constant quoted; LLS in the original |
| `primitive_root` | $a_q < 2\ln^2 p$; $\le 2\omega(p-1)\ln^2 p$ exponentiations | A given factors | Bach 1990, 1997 | through Jeřábek 2016 and the project's reading notes |
| `least_primitive_root` | $O(r^4(\log r+1)^4\log^2 p)$ | A | Shoup 1992 Thm 1.3 | through the assuming-rh catalogue |
| `linnik_prime`, `ntt_prime` | $P(a,q) \le (\varphi(q)\ln q)^2$, $q > 3$; $\le 2(q\ln q)^2$ | A | LLS 2015 Cor. 1.2; Bach and Sorenson 1996 | LLS in the original; Bach and Sorenson through LLS 2015 |
| `next_prime` | prime in $[x, x + (22/25)\sqrt{x}\ln x]$, $x \ge 4$ | A (RH) | CMS 2019 Thm 5 | in the original, through ar5iv |
| `prime_count_bounds` | $\lvert\pi(x) - \mathrm{li}(x)\rvert < \sqrt{x}\ln x/(8\pi)$, $x \ge 2657$ | A (RH) | Schoenfeld 1976 Cor. 1 | through five secondary sources |
| `factorize` | none proven | no hypothesis | Pollard 1975; Brent 1980 | no bound quoted |

## 4. The 128-bit deterministic test

**Base count.** The bound $2(128\ln 2)^2 = 15{,}743.48$ covers every $n < 2^{128}$. The primes below it number 1,836, the largest 15,739; the count is asserted at import time and agrees with the project's reading notes. The list is adaptive: for a given $n$ only the primes below $2\ln^2 n$ are used, so an 82-bit input uses 838 bases, a 96-bit input 1,103, and only inputs near $2^{128}$ use all 1,836 (Table 3). At 256 bits the same computation gives 6,316 bases, the number det-prime reports for the prime of secp256k1.

**Table 3.** Prime bases under Bach's bound, $n = 2^{\text{bits}} - 1$.

| bits | $2\ln^2 n$ | prime bases | comparison |
|---|---|---|---|
| 32 | 984.0 | 166 | 3 fixed bases suffice (2, 7, 61) |
| 64 | 3,935.9 | 546 | 7 fixed bases suffice (Feitsma list) |
| 81 | 6,304.5 | 820 | 13 primes suffice below $\psi_{13} \approx 2^{81.46}$ |
| 96 | 8,855.7 | 1,103 | no proven fixed set |
| 128 | 15,743.5 | 1,836 | no proven fixed set; the only deterministic option with a proof |
| 256 | 62,973.9 | 6,316 | matches det-prime |

**The gap.** Between $\psi_{13}$ and $2^{128}$ the proven deterministic procedures before November 2026 were AKS (Agrawal, Kayal and Saxena, 2004) and its Lenstra and Pomerance (2019) variant in $\tilde{O}(\log^6 n)$, APRCL, and ECPP, randomised with a certificate. Computing $\psi_{14}$ would cost $B^{2/3+o(1)}$ with $B \approx 10^{25}$ under a heuristic (the project's reading notes). Miller's test with Bach's bound is $\tilde{O}(\log^4 n)$ and, since 20 November 2026, a theorem for every $n$.

**Against BPSW and ECPP.** BPSW has no proven correctness beyond the checked ranges; FLINT's `fmpz_is_probabprime` is "exact up to about 81 bits", which is $\psi_{13}$ again, and PARI's `isprime` proves primality with APRCL or ECPP (the project's reading notes). ECPP's certificate suits a few large inputs and needs a randomised search. The kit adds a third option below 128 bits: a deterministic test whose correctness is a kernel-checked theorem, with running time bounded in advance.

**Composites are cheap.** A composite is rejected at its first witness. Of 1,000 random odd 128-bit integers, 826 were rejected by trial division with the primes below 1,000 and the remaining 151 composites by base 2; none needed a second base (Table 5). All 300 semiprimes $pq$ with 64-bit factors in the test suite fell to base 2. Adversaries exist: Arnault's 397-digit Carmichael number is a strong pseudoprime to every base below 307 and falls at its 63rd prime base. Nothing below $2^{128}$ survives all 1,836 bases, by the theorem.

**On the name.** "Miller-Bach-Nájera-128" names a configuration: Miller's algorithm, Bach's constant 2, the fast paths of Sinclair and of Sorenson and Webster, and this implementation's base list, tests and benchmarks. It claims no new theorem.

## 5. Implementation and benchmarks

**5.1 Code.** `code/ntgrh.py` (about 780 lines) implements every function of Section 3 with an optional `info` dictionary reporting the path taken (`trial`, `7-base`, `psi12`, `psi13`, `bach`) and the bases executed. `code/cpp/ntgrh.hpp` is a C++17 header generated from the Python module by `cpp/gen_header.py`, so the base list and the constants $\psi_{12}, \psi_{13}$ cannot drift. It provides `is_prime_u64`, `is_prime_u128` and `is_prime_u128_verbose`; the 64 × 64 → 128 product uses `unsigned __int128` when available (GCC and Clang on 64-bit targets, every major judge), `_umul128` on MSVC x64, and a portable 32-bit split otherwise; 128-bit modular multiplication is Montgomery with $R = 2^{128}$, a schoolbook 128 × 128 → 256 product and one REDC with a conditional subtraction. The only compiler on the author's machine was the 32-bit MinGW g++ 6.3.0, without `__int128`; the header was compiled and tested on its portable path. The `__int128` path is written for 64-bit compilers; since the header was compiled here only on the portable 32-bit path, that path was not executed and its timing is not reported.

**5.2 Tests.** `tests/test_ntgrh.py` runs 24 tests in about 30 seconds; 23 pass and one is skipped when the optional adversary file of 5.4 is absent. Oracles are `sympy.isprime` (deterministic below $2^{64}$, strong BPSW above, by its own docstring) and `mpmath.li`; agreement is evidence, no proof. Coverage: every integer below $10^6$ against a sieve, through `is_prime_128` and through the pure Bach path `miller_bach`; $\psi_1, \dots, \psi_{13}$, each composite and a strong pseudoprime to exactly the first $m$ primes ($\psi_{12}$ falls at its 13th base, 41; $\psi_{13}$ at its 14th, 43); Arnault's 46-digit composite 1195068768795265792518361315725116351898245581 (Arnault, 1995a), confirmed a strong pseudoprime to every prime base up to 31 and rejected at the 12th base, 37; Arnault's 397-digit Carmichael number (Arnault, 1995b; digits from FactorDB), confirmed a strong pseudoprime to every base 2 to 306 and rejected at its 63rd prime base; 57 Carmichael numbers up to 127 bits; 6,000 random odd 64-bit and 128-bit integers against SymPy; 100 random 128-bit primes, all executing every available base; 300 semiprimes with two 64-bit prime factors, all rejected by base 2; the Jacobi symbol, `least_qnr` against both inequalities for all primes below 200,000, `sqrt_mod` at 12 to 128 bits, `primitive_root` against SymPy and by order checks, `ntt_prime` with brute-force confirmation of maximality, `next_prime` against `sympy.nextprime` on 212 inputs, `prime_count_bounds` on seven known values, and `linnik_prime` for every residue class of every modulus below 120 with both bounds checked. The C++ header agrees with Python on 1,019 exported vectors (`data/test_vectors_u128.csv`), the decimal I/O round-trips, the $\psi_{12}, \psi_{13}$ witness positions match, and $2^{127} - 1$ and $2^{128} - 159$ are reported prime, the latter after 1,836 bases.

**5.3 Benchmarks.** Author's Windows 11 laptop; Python 3.14.0, SymPy 1.14.0; MinGW g++ 6.3.0, 32-bit, `-O2`, portable arithmetic path. Inputs: 1,000 random odd 128-bit integers with the top bit set, 1,000 random 128-bit primes from `sympy.randprime`, and the same at 64 bits; the four files are shared by both languages. Python ran each method once per input; C++ ran each set five times and kept the best mean. The adversary search of 5.4 ran on another core during part of the Python run.

**Table 4.** Milliseconds per call, Python 3.14. "7-base naive" is the strong test to the seven bases run above $2^{64}$ without any guarantee.

| Method | odd128 mean | odd128 median | primes128 mean | primes128 median | odd64 mean | primes64 mean |
|---|---|---|---|---|---|---|
| `ntgrh.is_prime_128` | 1.986 | 0.0024 | 72.50 | 70.19 | 0.0091 | 0.1406 |
| `sympy.isprime` (BPSW) | 0.0164 | 0.0008 | 0.202 | 0.181 | 0.0095 | 0.1394 |
| 7-base naive | 0.0486 | 0.0353 | 0.291 | 0.244 | 0.0187 | 0.1268 |

**Table 5.** C++17 header, microseconds per call (best of five), and the breakdown of `is_prime_128` on the 1,000 random odd 128-bit inputs (identical verdicts in both languages; the base counts of two of the 23 primes differ by one because the C++ bound carries a rounding margin of $+0.5$, which only over-includes).

| Set | C++ µs per call | Path | Bases executed | Verdict | Count |
|---|---|---|---|---|---|
| odd128 | 779 | trial division | 0 | composite | 826 |
| primes128 | 32,637 | bach | 1 | composite | 151 |
| odd64 | 2.5 | bach | 1,811 to 1,836 | prime | 23 |
| primes64 | 47.1 | | | | |

Agreement among the three Python methods was 1,000 of 1,000 on each set (23 primes among the random odd 128-bit integers, 48 among the 64-bit ones). Below $2^{64}$ the kit is the seven-base test and costs the same as BPSW. At 128 bits a composite costs 2.4 microseconds in the Python median, since trial division or base 2 settles it; the mean of 1.99 ms is the 23 primes at about 72 ms each. A 128-bit prime costs 72.5 ms in pure Python, 360 times BPSW, because about 1,820 exponentiations run where BPSW runs two tests, at about 40 microseconds per `pow`. The C++ figure of 32.6 ms per prime (17.9 microseconds per exponentiation) is the cost of emulating 64-bit limbs with 32-bit multiplies; the project's reading notes estimated 2 to 4 ms per prime with `__int128` Montgomery arithmetic on a 64-bit compiler, by scaling det-prime's figure. That estimate is an extrapolation; the `__int128` path of this header was not timed. The kit buys a theorem for about 1,800 exponentiations per prime. For a validator certifying a few dozen 128-bit primes that cost is irrelevant; in a checker's hot loop it is not, and the sensible design is BPSW for speed with the kit run once, offline, on every prime the statement guarantees.

**5.4 A composite above $2^{64}$ that fools the seven bases.** None of the sources we rely on publishes a composite above $2^{64}$ that passes the strong test to the seven bases, so we searched for one. `bench/find_7base_adversary.py` searches composites $n = p(2p-1)$ with $p$ and $q = 2p-1$ prime and $p > 2^{33}$. Writing $p - 1 = 2^t m$ with $m$ odd, $n - 1 = 2^t \cdot m(2p+1)$ and $a^{m(2p+1)} \equiv a^{3m}$ both modulo $p$ and modulo $q$, so $a$ is a strong liar exactly when the 2-power orders of $a^m$ modulo $p$ and modulo $q$ coincide and do not exceed $2^t$. A first run with $p \equiv 3 \pmod 4$ tried 1,120,435 prime pairs in 1,500 seconds and found nothing, for a reason worth recording: then $q \equiv 5 \pmod 8$, so $(2 \mid q) = -1$ and base 2 is never a liar. With $p \equiv 5 \pmod 8$ one has $t = 2$, $q \equiv 1 \pmod 8$, about $3/16$ of the bases lie, and about one prime pair in $(16/3)^7 \approx 1.2 \times 10^5$ should fool all seven. A ten-minute run over 538,590 prime pairs found two: $167{,}105{,}712{,}197{,}478{,}214{,}621 = 9{,}140{,}725{,}141 \times 18{,}281{,}450{,}281$ and $168{,}363{,}822{,}707{,}353{,}230{,}301 = 9{,}175{,}070{,}101 \times 18{,}350{,}140{,}201$, both of 68 bits. Each passes the strong test to all seven bases, so KACTL's routine "extended naively" above $2^{64}$ declares both prime; the kit (path `psi12`, twelve prime bases) and SymPy reject both. They are stored in `data/seven_base_adversaries.txt`, included in the test vectors of both languages, and re-verified by `tests/test_ntgrh.py`.

## 6. For olympiad coaches: what is a theorem now and what is still a conjecture

Coaches will be asked whether "the Riemann hypothesis being proved" changes what students should learn. Three answers.

**Nothing changes in the exam.** The Syllabus excludes every topic the 2026 proofs touch, and the task record confirms it: in 54 tasks over nine years, no large prime, modular inverse, primality test, hash or FFT was required (the project's reading notes). Miller-Rabin with the seven bases remains the right 64-bit tool outside the IOI; trial division remains the only primality test the Syllabus names. A student who learns Bach's bound learns mathematics and gains no points.

**Truth by theorem and truth by computation.** The useful lesson is epistemic. The seven-base test is true because somebody enumerated all base-2 strong pseudoprimes below $2^{64}$ and checked six more bases on each, and nobody replicated it. The thirteen-base test below $\psi_{13}$ is true because Sorenson and Webster computed $\psi_{13}$ with an algorithm whose running time is proved only under a heuristic. Bach's bound is true because of a theorem whose single hypothesis is now a Lean-checked statement replayed by independent kernels. These are three ways of knowing, and a judge's comment should say which one it uses. It is the posture the mathematical community adopted for the machine proofs themselves: the Lean FRO certified "the statement and the proof", and every verification page adds that whether a formal statement says what the paper claims "is a separate question".

**Table 6.** Statements about primes after 20 November 2026 (the project's reading notes, sections 1 and 3; the project's reading notes). "Theorem (A)" means the statement follows from layer A.

| Statement | Status | Notes |
|---|---|---|
| RH; GRH for Dirichlet L-functions | theorem (A) | archive of 20 Nov; RH certified; Dirichlet via replays |
| Prime witness $< 2\ln^2 n$ for every odd composite (Bach 1990) | theorem (A) | Lean: amrehan/grh-miller; cslib-frontier PR 7077 given the witness bound |
| Least quadratic non-residue $< \ln^2 p$, $p \ge 5$ (LLS 2015) | theorem (A) | no Lean known to us |
| Least prime $\equiv a \pmod q$ below $(\varphi(q)\ln q)^2$, $q > 3$ (LLS 2015) | theorem (A) | no Lean known to us |
| A prime in $[x, x + (22/25)\sqrt{x}\ln x]$, $x \ge 4$ (CMS 2019) | theorem (A, RH) | Lean: senamakel/cramer-rh, `Unconditional/` imports the archive, three axioms, written by AI agents, unreviewed |
| $\lvert\pi(x) - \mathrm{li}(x)\rvert < \sqrt{x}\ln x/(8\pi)$, $x \ge 2657$ (Schoenfeld 1976) | theorem (A, RH) | Lean: senamakel/schoenfeld-rh, 24 `native_decide` in the main theorems |
| $p_{n+1} - p_n = O(\sqrt{p_n}\log p_n)$ (Cramér 1920) | theorem (A, RH) | explicit 22/25 above |
| $\lvert p_n - \mathrm{li}^{-1}(n)\rvert < (1/\pi)\sqrt{n}(\log n)^{5/2}$, $n \ge 11$ (Arias de Reyna and Toulisse 2013) | theorem (A, RH) | formula quoted from the assuming-rh catalogue; the paper was not consulted beyond its abstract, which does not state it |
| Cramér's conjecture, gaps $O(\log^2 p)$ | conjecture | RH gives $\sqrt{p}\log p$ |
| Legendre's conjecture (prime between $n^2$ and $(n+1)^2$) | conjecture | the gap between squares is about $2\sqrt{x}$; RH gives $\sqrt{x}\log x$ |
| Oppermann, Andrica, Firoozbakht; twin primes; Goldbach | conjectures | untouched by any 2026 release |
| Artin's primitive root conjecture (Hooley 1967) | conditional, layer O | needs RH for Dedekind zeta functions of $\mathbb{Q}(\zeta_k, g^{1/k})$ |
| Polynomial-time $n$-th prime or $\pi(x)$ | open | $\pi(x)$ costs $x^{1/2+o(1)}$ or $x^{2/3}$; RH does not lower the exponent |
| Deterministic prime in $[N, 2N]$ below $N^{1/2+o(1)}$ | open | Polymath 2012: same exponent with or without RH |
| A faster primality test | no change | Qin and Sun 2026 still "under GRH" |

Two training uses. First, an exercise in reading hypotheses: give students Miller's appendix, Bach's Theorem 2 and the Lean statement `LFunction_eq_zero_re`, and ask which L-functions each is about and whether they match; this is the formal-statement literacy that the 2026 declarations on AI in mathematics ask for (memo implications/17). Second, a corrective to the headline: the proof of RH did not make prime gaps small, did not make factoring easy, and made no contest problem solvable that was unsolvable before.

## 7. Prior art and what is new

**Formalisation.** amrehan's `grh-miller` (21 to 22 November 2026) formalises Bach's Theorem 2 with constant 2 and an executable `millerPrime` proved equivalent to primality inside Alpöge's archive, with all 4,050 bases below $2\ln^2 n$ at 64 bits, and verified $2^{64} - 59$ by kernel in under a minute; its README calls it "a formalization of known results, not new mathematics". cslib-frontier merged Miller given a character-witness bound (PR 7077) and left the discharge from GRH open (issue 6780). senamakel's `cramer-rh` and `schoenfeld-rh` formalise the CMS interval and Schoenfeld's bounds; the catalogue listing them notes they were "written by AI agents" and that the build "was run by an AI system, not reviewed by a person" (the project's reading notes).

**Libraries.** libmiller (C, Python, JavaScript) implements Miller with Bach's bound and states "no speed advantage"; det-prime (Rust) uses Bach bases above $2^{64}$, 36.3 ms for the 256-bit prime of secp256k1 with 6,316 bases, GRH "claimed ... still under review"; grh-prime-prover targets 100 to 1,500 digits on GPUs (the project's reading notes). None targets 128 bits, combines prime bases with the fast paths at $2^{64}$ and $\psi_{13}$, or benchmarks against BPSW on shared inputs.

**Catalogues and theory.** Two catalogues named assuming-rh (leecrossley; RiskAverseTech, 715 entries) mark Miller, the least non-residue, square roots, Linnik and Cramér as "unlocked"; every entry is `ai-classified`, none `human-checked` (the project's reading notes). Qin and Sun (2026) give a deterministic test in $O(L^3 e^{O(\sqrt{\ln L \ln\ln L})})$ under Dirichlet GRH, cite Alpöge in a footnote, keep the hypothesis and write that "peer-reviewed mathematical exposition is still pending"; nobody has implemented it.

**The olympiad literature.** Forišek and Jančina (2015) published the deterministic word-size test with hashed base tables (FJ32_256, FJ64_262k); Forišek maintains the IOI Syllabus. Pachocki and Radoszewski (2013) is the only hashing article in twenty volumes of Olympiads in Informatics, and volume 20 (2026) carries four articles on AI and none on number theory or on what changed in 2026 (the project's reading notes). KACTL, the AtCoder Library and cp-algorithms cover 32 and 64 bits; cp-algorithms states Bach's bound and, as read for the project's notes, does not name GRH; its page was not re-read for this article.

**What is new.** (1) A deterministic test for every integer below $2^{128}$ in Python and in a C++17 header generated from the same tables, with the 1,836-prime base list published as data, fast paths at $2^{64}$, $\psi_{12}$ and $\psi_{13}$, and benchmarks against BPSW and the naive seven bases on shared inputs. (2) A human audit, per function, of the exact hypothesis each bound needs, with the quotation and the trust layer; the catalogues are machine-classified. (3) The remaining components with certified worst cases stated numerically. (4) An exposition for coaches grounded in the Syllabus and the task record. (5) Two explicit 68-bit composites, above the range the set's own documentation guarantees, that fool the seven-base set, with the reproducible search that found them. Nothing is new mathematics; the novelty is engineering, audit and pedagogy, as the project's reading notes anticipated.

**Venues.** The pedagogical version belongs in Olympiads in Informatics, volume 21 (IOI 2027 conference), where the hole is documented above. The technical version, with the full benchmark and the header, fits ACM Communications in Computer Algebra as a software article or SIGACT News as a column on what changed for algorithms.

## 8. Limitations and risks

**The certification covers RH by name; Dirichlet GRH rests on replays.** Every component except `next_prime` and `prime_count_bounds` needs the Dirichlet theorems, whose verification is the record of Sutherland and Rubinstein: full kernel replay, comparator against Mathlib statements, independent checkers, three axioms. A dispute about vacuous auxiliary predicates in the archive was examined without a certification either way (memo implications/01). We write "unconditional given the Lean-verified GRH" and recommend judges do the same.

**Layers O and X are never used.** Factoring over $\mathbb{F}_{p^m}$, irreducible polynomials of prescribed degree, class groups and Artin's conjecture need Hecke or non-abelian Dedekind L-functions and sit in layer O, whose statements are existential and unreviewed; a future `kth_root_mod` or binomial tower $\mathbb{F}_{p^{2^j}}$ would need its own audit (the project's reading notes). Family 142 (layer X) would, if true, give deterministic factoring over $\mathbb{F}_p$ with exponent $10^{12}$, of no practical value and no evidential value until a checkable proof exists (memo antecedentes/10). These are routes not used.

**The 64-bit fast path inherits the Feitsma risk.** A caller who wants the theorem at 64 bits can call `miller_bach(n)`, 546 prime bases at about eighty times the cost; the header exposes the same choice through the Bach path.

**Several constants are quoted through secondary sources.** Table 2 records, row by row, which sources were read in the original and which were taken through a secondary one. Bach (1990) Theorem 2 is quoted through Jeřábek (2016); Bach and Sorenson (1996) through Lamzouri, Li and Soundararajan (2015); Schoenfeld (1976) through five secondary sources that agree on the constants; Shoup (1992) Theorem 1.3 through the assuming-rh catalogue; Bach (1997) through the project's antecedent notes. The AMS pages returned HTTP 403 and Shoup's PDFs have no extractable text, so none of those originals was consulted. The attribution of the seven bases to Sinclair follows the project's antecedent notes. The values of $\psi_{12}$ and $\psi_{13}$ are taken from arXiv 1509.00864 as read through its ar5iv rendering and were verified here to be composite strong pseudoprimes to the stated bases; minimality was not re-verified. The 2017 corrigendum to Lamzouri, Li and Soundararajan was not consulted. Arnault's 46-digit number was recalled from memory and its properties verified by computation; its bibliographic data are given as recorded. The 397-digit number was copied from FactorDB and its properties verified by computation. The bibliographic details of Arnault (1995a), Arias de Reyna and Toulisse (2013) and Jiang and Deng (2014) are given as recorded in the project's notes and were not checked against the publishers' pages.

**The bounds are loose; factoring is uncertified; Python is slow; C++ was tested on its portable path only.** $1.7 \times 10^{11}$ candidates for `next_prime` at $2^{64}$ and $5.3 \times 10^8$ for an NTT prime at $k = 23$ are proofs of termination, no cost estimates. `primitive_root` and `linnik_bound` factor with Pollard's rho unless given the factorisation. Pure Python needs 72 ms per 128-bit prime and the 32-bit C++ build 33 ms; the `__int128` path every judge would use is written for 64-bit compilers, was not executed here because the header was compiled only on its portable 32-bit path, and its timing is not reported.

**Novelty is relative.** amrehan, det-prime and libmiller occupy part of the space, and the assuming-rh catalogue may add human review before this article appears; we cite the versions we read.

## Data and code availability

The code and data of this article are in the public repository https://github.com/luisrodolfomx/najera-aimath, folder `01-ntgrh-kit`: the Python kit `code/ntgrh.py`; the C++17 header `code/cpp/ntgrh.hpp` with its generator `code/cpp/gen_header.py`, its test program `code/cpp/test_ntgrh.cpp` and its benchmark program `code/cpp/bench_ntgrh.cpp`; the Python tests `code/tests/test_ntgrh.py`; the scripts `code/bench/bench.py`, `code/bench/export_data.py` and `code/bench/find_7base_adversary.py`; the base lists `data/bach_bases_128.csv` (the 1,836 bases), `data/bases_by_bits.csv` and `data/psi_values.csv`; the tables `data/bounds_table.csv` and `data/worst_case_numbers.csv`; the test vectors `data/test_vectors_u128.csv`; the two 68-bit seven-base pseudoprimes of Section 5.4 in `data/seven_base_adversaries.txt`; the four benchmark input files and the results `data/bench_python.csv`, `data/bench_breakdown.csv` and `data/bench_cpp.csv`. Random inputs use fixed seeds except the primes drawn with `sympy.randprime`, which are stored. Dependencies: Python 3; SymPy and mpmath for tests and oracles only; a C++17 compiler. The article is also listed on the author's academic page, https://luisrodolfo.com/investigacion.html.

## AI declaration

The author used Claude (Anthropic) to search the literature, to draft the text and to write and run the code and tests of this article, under the author's direction and review. The author is responsible for every statement, quotation and number. The mathematical results implemented are due to the authors cited; the Lean archive that removes the hypotheses is due to Alpöge and Claude, and its verification to the Lean FRO, the Mathlib Initiative, Sutherland and Rubinstein.

## References

Agrawal, M., Kayal, N., & Saxena, N. (2004). PRIMES is in P. Annals of Mathematics, 160(2), 781-793.

Alpöge, L., & Claude (2026). Lean 4 archive proving the Riemann hypothesis and the generalized Riemann hypothesis for Dirichlet L-functions, 20 November 2026; compact rewrite by Sernau with Claude, 25 November 2026. As recorded by Sutherland (2026a) and Rubinstein (2026).

amrehan (2026). grh-miller: Bach's theorem and Miller's test in Lean 4 on the Alpöge archive. https://github.com/amrehan/grh-miller (accessed 13 December 2026).

Ankeny, N. C. (1952). The least quadratic non residue. Annals of Mathematics, 55(1), 65-72.

Arias de Reyna, J., & Toulisse, J. (2013). The n-th prime asymptotically. Journal de Théorie des Nombres de Bordeaux, 25(3), 521-555.

Arnault, F. (1995a). Rabin-Miller primality test: composite numbers which pass it. Mathematics of Computation, 64(209), 355-361.

Arnault, F. (1995b). Constructing Carmichael numbers which are strong pseudoprimes to several bases. Journal of Symbolic Computation, 20(2), 151-161.

Bach, E. (1990). Explicit bounds for primality testing and related problems. Mathematics of Computation, 55(191), 355-380.

Bach, E. (1997). Comments on search procedures for primitive roots. Mathematics of Computation, 66(220), 1719-1727.

Bach, E., & Sorenson, J. (1996). Explicit bounds for primes in residue classes. Mathematics of Computation, 65(216), 1717-1735.

Baillie, R., & Wagstaff, S. S. (1980). Lucas pseudoprimes. Mathematics of Computation, 35(152), 1391-1417.

Brent, R. P. (1980). An improved Monte Carlo factorization algorithm. BIT, 20, 176-184.

Carneiro, E., Milinovich, M. B., & Soundararajan, K. (2019). Fourier optimization and prime gaps. Commentarii Mathematici Helvetici, 94(3), 533-568. arXiv:1708.04122.

Cramér, H. (1920). Some theorems concerning prime numbers. Arkiv för Matematik, Astronomi och Fysik, 15(5), 1-32.

Dudek, A. W. (2015). On the Riemann hypothesis and the difference between primes. International Journal of Number Theory, 11(3), 771-778. arXiv:1402.6417.

Forišek, M., & Jančina, J. (2015). Fast primality testing for integers that fit into a machine word. SOFSEM 2015 Student Research Forum, CEUR Workshop Proceedings 1326.

Greathouse, C. R. (2024). Message to the pari-users list, July 2024, on the Feitsma list. https://pari.math.u-bordeaux.fr/archives/pari-users-2407/msg00012.html (via the project's reading notes).

International Olympiad in Informatics (2025). IOI Syllabus 2025, in force for 2026 and 2027. https://ioinformatics.org/ (read in the project's reading notes).

Jaeschke, G. (1993). On strong pseudoprimes to several bases. Mathematics of Computation, 61(204), 915-926.

Jeřábek, E. (2016). Integer factoring and modular square roots. Journal of Computer and System Sciences, 82(2), 380-394. arXiv:1207.5220.

Jiang, Y., & Deng, Y. (2014). Strong pseudoprimes to the first eight prime bases. Mathematics of Computation, 83(290), 2915-2924.

Lamzouri, Y., Li, X., & Soundararajan, K. (2015). Conditional bounds for the least quadratic non-residue and related problems. Mathematics of Computation, 84(295), 2391-2412; corrigendum 86 (2017), 2551-2554. arXiv:1309.3595.

Lean community (2026). Certification of the Riemann hypothesis proof by the Lean FRO and the Mathlib Initiative, 21 November 2026. https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ (accessed 13 December 2026).

Lenstra, H. W., Jr., & Pomerance, C. (2019). Primality testing with Gaussian periods. Journal of the European Mathematical Society, 21(4), 1229-1269.

McGown, K., Treviño, E., & Trudgian, T. (2016). Resolving Grosswald's conjecture on GRH. Functiones et Approximatio Commentarii Mathematici, 55(2), 215-225. arXiv:1508.05182.

Miller, G. L. (1976). Riemann's hypothesis and tests for primality. Journal of Computer and System Sciences, 13(3), 300-317.

miller-primality (2026). libmiller. https://github.com/miller-primality/libmiller (accessed 13 December 2026).

Pachocki, J., & Radoszewski, J. (2013). Where to use and how not to use polynomial string hashing. Olympiads in Informatics, 7, 90-100.

Pollard, J. M. (1975). A Monte Carlo method for factorization. BIT, 15, 331-334.

Polymath, D. H. J. (2012). Deterministic methods to find primes. Mathematics of Computation, 81(278), 1233-1246. arXiv:1009.3956.

Pomerance, C., Selfridge, J. L., & Wagstaff, S. S., Jr. (1980). The pseudoprimes to 25·10^9. Mathematics of Computation, 35(151), 1003-1026.

Qin, C., & Sun, X. (2026). Deterministic primality testing in nearly cubic time under GRH. arXiv:2612.17054, 10 December 2026.

Rabin, M. O. (1980). Probabilistic algorithm for testing primality. Journal of Number Theory, 12(1), 128-138.

RiskAverseTech (2026). assuming-rh: a ledger of results conditional on RH and GRH. https://github.com/RiskAverseTech/assuming-rh (accessed 13 December 2026).

Rubinstein, M. (2026). Independent verification of the Alpöge and Claude Lean archive. https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ (accessed 13 December 2026).

san-digital (2026). det-prime: deterministic primality in Rust. https://github.com/san-digital/det-prime (accessed 13 December 2026).

Schoenfeld, L. (1976). Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II. Mathematics of Computation, 30(134), 337-360.

Shanks, D. (1973). Five number-theoretic algorithms. Proceedings of the Second Manitoba Conference on Numerical Mathematics, 51-70.

Shoup, V. (1992). Searching for primitive roots in finite fields. Mathematics of Computation, 58(197), 369-380.

Sinclair, J. (2011). Deterministic variants of the Miller-Rabin primality test: seven bases for n < 2^64. https://miller-rabin.appspot.com/ (via the project's reading notes).

Sorenson, J. P., & Webster, J. (2017). Strong pseudoprimes to twelve prime bases. Mathematics of Computation, 86(304), 985-1003. arXiv:1509.00864.

Sutherland, A. V. (2026a). Verification of the Alpöge and Claude archive: kernel replays and comparator checks. https://math.mit.edu/~drew/grh/ (accessed 13 December 2026).

Sutherland, A. V. (2026b). Verification of the OpenAI extended Riemann hypothesis development. https://math.mit.edu/~drew/erh/ (accessed 13 December 2026).

SymPy Development Team (2025). SymPy 1.14.0, docstring of `sympy.ntheory.isprime` (installed package, read 13 December 2026).

Wikipedia contributors (2026). Strong pseudoprime; Miller-Rabin primality test; Cramér's conjecture. Wikipedia (accessed 13 December 2026).
