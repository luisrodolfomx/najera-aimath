% Can we predict primes now that the Riemann hypothesis is a theorem? A catalogue of claims and the arithmetic that settles them
% Luis Rodolfo Nájera Ramírez
% M.Sc. in Computer Science and Telecommunications; B.Eng. in Computer Systems (ESCOM, Instituto Politécnico Nacional). Doctoral candidate, Doctorado en Gestión e Innovación Tecnológica, Universidad Tecnológica Latinoamericana en Línea (UTEL), Mexico City; Chief Technology Officer, Sisvox Soft México, Mexico City. Corresponding author: www.luisrodolfo@gmail.com. ORCID: 0009-0008-7239-9969

Version 1.0, 14 December 2026. Preprint.

## Abstract

On 20 November 2026 a Lean archive proving the Riemann hypothesis, and the generalized Riemann hypothesis for Dirichlet $L$-functions, was released; one day later the Lean FRO and the Mathlib Initiative certified the Riemann hypothesis part. Within weeks, claims about primes began to circulate: that primes can now be predicted, that the search for Mersenne primes will accelerate, that RSA is at risk, that the number of Mersenne primes is settled, that primality testing is now instantaneous. This article separates three questions that the public discussion merges (proving that a number is prime, finding a prime near a given number, predicting the next prime), states which classical bounds became theorems and where each constant comes from, and settles each claim with a computation a reader can repeat. The five bounds that changed status say where primes are; none names one. Around a number of $10^8$ bits the certified interval holds about $10^{15{,}051{,}500}$ primes and the theorem promises one. The Lucas-Lehmer test has been unconditional since 1930 and is fourteen orders of magnitude cheaper than the general deterministic test the proofs make unconditional. Miller's test with 2,000 bases on an RSA-type modulus declared it composite 2,000 times and revealed a factor 0 times. The one real gain is a deterministic primality test whose correctness is a kernel-checked theorem: practical at 128 bits, costly at key sizes. The inference "a large advance happened, so it must affect X" is verification debt on the reader's side, the counterpart of the debt measured in the first article of this series.

**Keywords:** Riemann hypothesis; prime distribution; Mersenne primes; primality testing; science communication; machine-generated mathematics.

## 1. Three different questions

Three questions hide behind the phrase "finding primes", and the proofs of 2026 touched them unequally.

The first is *proving*: given $n$, decide whether it is prime. Since Miller (1976) a deterministic test has existed whose correctness rested on the generalized Riemann hypothesis for Dirichlet $L$-functions, and since Bach (1990) its witnesses are the primes below $2\ln^2 n$. On 20 November 2026 that hypothesis became a theorem checked by a proof kernel (Section 2), so the test is correct without hypothesis for every $n$. Its speed did not change: it still costs about $\log^4 n$ bit operations, and the fastest deterministic test proposed since, nearly cubic, is stated by its authors "under GRH" (Qin and Sun, 2026). What changed is the kind of guarantee a programmer can write in a comment.

The second is *finding*: given $x$, produce a prime near $x$. The only method anyone uses tests candidates one after another, so its cost is the distance to the next prime times the cost of a test. Under the Riemann hypothesis that distance is at most $(22/25)\sqrt{x}\log x$ (Carneiro, Milinovich and Soundararajan, 2019); the bound is now a theorem, the gaps did not move, and the typical gap near $x$, about $\log x$, is what a search pays. Polymath (2012) record that the best deterministic method for a prime in $[N, 2N]$ costs $N^{1/2+o(1)}$ with or without the hypothesis; a polynomial-time method would need Cramér's conjecture, gaps of order $\log^2 p$, which is open.

The third is *predicting*: name the next prime after $x$ without testing, or give a formula or a polynomial-time algorithm for the $n$-th prime. Nothing released in 2026 touches it. The Riemann hypothesis fixes the constant in front of $\sqrt{x}\log x$ in $|\pi(x) - \mathrm{li}(x)|$ (Schoenfeld, 1976); the exponent $1/2$ was already the truth, since von Koch (1901) showed that an error of that order is equivalent to the hypothesis and Littlewood (1914) showed that the error exceeds a constant times $\sqrt{x}\log\log\log x/\log x$ in both directions infinitely often (statement and bibliographic record taken from the JFM review of the note, JFM 45.0305.01 in zbMATH; the note itself was not read). Computing $\pi(x)$ exactly costs $x^{1/2+o(1)}$ with the analytic method, used by Platt (2015) to obtain $\pi(10^{24})$ without the hypothesis; no method runs faster now, because none used the hypothesis as input.

Something changed for the first question, little for the second, nothing for the third. The rest of the article gives the numbers.

## 2. What did change

Three kinds of claim coexist in December 2026; we use the trust layers of the ledger of this series (Nájera Ramírez, 2026c). *Layer A, certified:* the Riemann hypothesis and the generalized Riemann hypothesis for Dirichlet $L$-functions of every modulus and character, proved in the Lean archive released by Levent Alpöge with the model Claude on 20 November 2026. The Lean FRO and the Mathlib Initiative certified "that both the statement and the proof of the Riemann Hypothesis are correct" (Lean community, 2026); the certificate names the Riemann hypothesis only, and the Dirichlet theorems rest on the independent kernel replays and comparator checks recorded by Sutherland (2026a). *Layer O, claimed with Lean:* the development added to `openai/math` on 11 and 12 December 2026 (the extended Riemann hypothesis for every Dedekind zeta function; existential statements for finite-order Hecke and Artin $L$-functions), which passed the same checks (Sutherland, 2026b) while the publisher's catalogue records its review as `status: unchecked` (OpenAI, 2026b) and calls the manuscripts "a form of raw research data" (OpenAI, 2026a); Sutherland adds that "whether they say what the papers claim is a separate question, not settled by these checks." *Layer X:* claims without Lean. All five bounds below sit in layer A, since they concern rational primes and Dirichlet characters only.

**(i) A prime in a short interval.** Carneiro, Milinovich and Soundararajan (2019), Theorem 5, read in the original: "Assume the Riemann hypothesis. Then, for $x \ge 4$, there is always a prime number in the interval $[x, x + \frac{22}{25}\sqrt{x}\log x]$." The proof is analytic for $x \ge 4 \cdot 10^{18}$ and uses the verified gap table of Oliveira e Silva, Herzog and Pardi below that; Corollary 4 gives $\limsup (p_{n+1} - p_n)/(\sqrt{p_n}\log p_n) < 21/25$.

**(ii) Counting primes.** Schoenfeld (1976), Corollary 1: under the Riemann hypothesis, $|\pi(x) - \mathrm{li}(x)| < \sqrt{x}\log x/(8\pi)$ for $x \ge 2657$. The record is confirmed through Crossref; the publisher's page returned HTTP 403, so we did not read Corollary 1 in the original, and the inequality is quoted as Johnston (2022, inequality (1.1), who attributes it to Schoenfeld's Corollary 1) and Büthe (2016, inequality (7.2)) state it, in agreement with Wikipedia contributors (2026b) and the kit article of this series.

**(iii) Witnesses for Miller's test.** Bach (1990), Theorem 2: for every nonprincipal character $\chi$ modulo $n$ some $a < 2(\ln n)^2$ has $\chi(a) \ne 1$. Since the strong liars of an odd composite lie in a proper subgroup of the units, every odd composite has a prime witness below $2\ln^2 n$, and Miller's test needs at most $\pi(2\ln^2 n)$ exponentiations.

**(iv) The least quadratic non-residue.** Ankeny (1952), under the generalized Riemann hypothesis: the least prime outside a proper subgroup of $(\mathbb{Z}/q\mathbb{Z})^*$ is $O(\log^2 q)$, with no explicit constant. The constant 2, $n_p < 2\ln^2 p$, is Bach's theorem for the Legendre symbol. The constant 1 is Corollary 1.1 of Lamzouri, Li and Soundararajan (2015), read in the original: for primes $p \ge 5$, $n_p < (\log p)^2$. Their 2017 corrigendum concerns a lemma behind the asymptotic theorems; the explicit corollaries stand.

**(v) The least prime in an arithmetic progression.** Bach and Sorenson (1996), "Under the assumption of the Generalized Riemann Hypothesis": $P(a,q) \le 2(q\log q)^2$ explicitly and $(1 + o(1))(\varphi(q)\log q)^2$ asymptotically. Corollary 1.2 of Lamzouri, Li and Soundararajan (2015), read in the original: $P(a,q) \le (\varphi(q)\log q)^2$ for $q > 3$ and $\gcd(a, q) = 1$. Layer A for rational primes; the general theorem of Bach and Sorenson, on Artin symbols in abelian extensions, needs Hecke $L$-functions and sits in layer O.

These are worst cases, and loose ones: at $x = 2^{64}$ the interval of (i) holds $1.68 \times 10^{11}$ integers where the expected gap is 44 (Nájera Ramírez, 2026b). Nothing became tighter on 20 November 2026; only the word before the bounds changed. And since the certificate names the Riemann hypothesis only, the honest sentence about (iii) to (v) is "unconditional given the Lean-verified generalized Riemann hypothesis for Dirichlet $L$-functions"; every "theorem" below carries that qualifier.

## 3. The claims, with the arithmetic

Table 1 lists five claims that circulated, or will circulate, after November and December 2026, with the computation that settles each. The computations are in `code/arithmetic.py` of this article; where a number comes from a published source the text says so.

**Table 1.** Claims and the arithmetic that settles them.

| Claim | Verdict | The arithmetic |
|---|---|---|
| "Now primes can be predicted" | False | The bounds say where primes are; around a $10^8$-bit number the certified interval holds about $10^{15{,}051{,}500}$ primes and the theorem promises one (3.1). |
| "The search for Mersenne primes accelerates" | False | Lucas-Lehmer, unconditional since 1930, costs $p - 2$ squarings; a general deterministic test on $M_{82589933}$ costs $1.85 \times 10^{14}$ times more (3.2). |
| "The Riemann hypothesis breaks RSA" | False | Compositeness and factors are different problems: 2,000 bases, 2,000 composite verdicts, 0 factors; 2048-bit factoring stays near $10^{35}$ operations (3.3). |
| "We now know how many Mersenne primes there are" | False | The count follows a heuristic untouched by any hypothesis on zeros; infinitude is open; the 2026 corpora never mention Mersenne numbers (3.4). |
| "Primality testing is now instantaneous at any size" | False | 1,836 prime bases at 128 bits, 285,150 at 2048, $5.2 \times 10^7$ at 32,768; each base is a modular exponentiation (3.5). |

### 3.1 "Now primes can be predicted"

Take $x = 2^{10^8}$, a number of $10^8$ bits and about 30.1 million decimal digits, the size of the largest known primes (the largest, $2^{136279841} - 1$, has $1.36 \times 10^8$ bits). Bound (i) guarantees a prime in $[x, x + (22/25)\sqrt{x}\ln x]$. Here $\ln x = 6.93 \times 10^7$, so the interval has about $10^{15{,}051{,}508}$ integers, a count with 15,051,508 decimal digits, and by the prime number theorem about length$/\ln x \approx 10^{15{,}051{,}500}$ primes. The theorem promises at least one. A guarantee that undershoots the truth by a factor of $10^{15{,}051{,}500}$ says nothing about which integer is prime.

Could one find the prime by testing? Sieving by 2, 3, 5 and 7 leaves $10^{15{,}051{,}507}$ candidates. Testing one with the deterministic test needs the primes below $2\ln^2 x = 9.6 \times 10^{15}$, about $2.7 \times 10^{14}$ bases, each a modular exponentiation with $10^8$ squarings of a $10^8$-bit number: the size of one complete Mersenne test, which the Great Internet Mersenne Prime Search runs in days on a graphics processor (GIMPS, 2026). At one day per base, one candidate costs $7 \times 10^{11}$ years; there are $10^{15{,}051{,}507}$ candidates, and the age of the universe is $4.4 \times 10^{26}$ nanoseconds. The theorem locates a haystack; it does not point at the needle, and the haystack cannot be searched.

### 3.2 "The search for Mersenne primes accelerates"

$M_p = 2^p - 1$, with $p$ an odd prime, is prime if and only if $s_{p-2} \equiv 0 \pmod{M_p}$, where $s_0 = 4$ and $s_k = s_{k-1}^2 - 2$ (Lehmer, 1930). The test costs $p - 2$ squarings modulo $M_p$, its proof is algebra in $\mathbb{Z}[\sqrt 3]$, and no zero of any $L$-function appears in it; it has been deterministic and unconditional for ninety-six years. GIMPS today runs probable-prime tests with verifiable proofs on graphics processors and found the 52nd known Mersenne prime that way in October 2024 (GIMPS, 2026); those tests are unconditional too.

Compare a general deterministic test on the 51st, $M_{82589933}$ (24,862,048 digits, December 2018). Lucas-Lehmer: $82{,}589{,}931$ squarings. Miller's test with Bach's bound: $\ln M_p = 5.72 \times 10^7$, so the bases are the primes below $2\ln^2 M_p = 6.55 \times 10^{15}$, about $1.85 \times 10^{14}$ of them, each an exponentiation with at least $p - 1$ squarings: at least $1.5 \times 10^{22}$ squarings in all, fourteen orders of magnitude more. If a Lucas-Lehmer test of that size takes two weeks, the general test takes $7 \times 10^{12}$ years, about five hundred times the age of the universe. The Riemann hypothesis enters no step of the Lucas-Lehmer loop, so it cannot shorten it; the test it does make unconditional is the one nobody would use.

### 3.3 "The Riemann hypothesis breaks RSA"

The claim conflates two problems. Miller's test decides whether $n$ is composite; RSA rests on finding the factors of $n = pq$ whose compositeness is public. The test reveals a factor only when the sequence $a^d, a^{2d}, \ldots$ modulo $n$ reaches 1 through a nontrivial square root of 1, since then $\gcd(x - 1, n)$ is a factor. We built $n = pq$ from two random 64-bit primes and ran the strong test with 2,000 random bases: 2,000 verdicts of "composite", every one because $a^{n-1} \not\equiv 1$, zero nontrivial square roots, zero factors. The count is forced: the bases whose sequence reaches 1 satisfy $a^{n-1} \equiv 1 \pmod n$, and there are exactly $\gcd(p - 1, q - 1)^2$ of them, 16 in our instance, among more than $10^{38}$ residues.

The same machinery does factor when handed a secret. With a multiple of $\lambda(n)$, in RSA the number $ed - 1$, the squarings from $a^{(ed-1)/2^s}$ reach 1 for every base and a nontrivial square root appears with probability at least one half per base; our script found a factor at the first base. The observation is commonly credited to Miller (1976), whose paper we did not read in this project; Coron and May (2007) made the RSA case deterministic with no hypothesis. The machinery converts a private key into factors; it does not create one.

Nor did the proofs touch the factoring algorithms. Pollard's $p - 1$ method (Pollard, 1974) factored $pq$ in 14 milliseconds when $p - 1$ was built from primes below $10^4$, and found nothing on the random modulus above with bound $10^6$; for the 1024-bit primes of a real key the largest factor of $p - 1$ has hundreds of bits. The general number field sieve has heuristic cost $L_n[1/3, (64/9)^{1/3}]$ (Buhler, Lenstra and Pomerance, 1993): with the $o(1)$ dropped, $1.8 \times 10^{19}$ at 512 bits, $6.6 \times 10^{23}$ at 829, $1.3 \times 10^{26}$ at 1024, $1.5 \times 10^{35}$ at 2048, $1.3 \times 10^{47}$ at 4096. The public record is 829 bits, RSA-250, factored in February 2020 at a reported cost of about 2,700 core-years (Wikipedia contributors, 2026a; the methods are in Boudot et al., 2020). Scaling that record by the ratio of the two $L$ values, $2.3 \times 10^{11}$, puts a 2048-bit modulus near $6 \times 10^{14}$ core-years, while proving a 2048-bit number prime deterministically costs 285,150 exponentiations, about $9 \times 10^{11}$ word operations, under an hour on one core: twenty-three orders of magnitude apart. The sieve's heuristic analysis never used the Riemann hypothesis, and nothing in the 2026 archives changes a line of it.

### 3.4 "We now know how many Mersenne primes there are"

Whether there are infinitely many Mersenne primes is open. The expected count is governed by a heuristic formulated by Wagstaff (1983) after suggestions of Lenstra and Pomerance: about $(e^\gamma/\log 2)\log\log x$ Mersenne primes with $M_p \le x$, presented by the Prime Pages as an argument meant "to make it seem plausible (and eventually hope for a proof someday)" (Caldwell, 2026). It rests on the density of primes and on the form $2kp + 1$ of the divisors of $M_p$; no hypothesis about zeros of $L$-functions enters it or would settle it. The 2026 corpora are silent on the subject: the manuscript map of `openai/math` at the 12 December snapshot, 9,452 lines and 379 result families, contains no occurrence of "Mersenne" or "Lucas", and the Alpöge archive proves statements about $\zeta$ and Dirichlet $L$-functions only.

### 3.5 "Primality testing is now instantaneous at any size"

The deterministic test is slower than the probabilistic one at every size, and the gap grows: $\pi(2\ln^2 n)$ modular exponentiations against two or three. Counting the primes exactly: 1,836 bases at 128 bits, 6,316 at 256, 79,060 at 1024, 285,150 at 2048, 1,038,400 at 4096 and 52,379,371 at 32,768 bits (the $x/\ln x$ approximation in the companion article's preliminary table undercounts these by about six percent). At 128 bits the kit of this series measured 72 milliseconds per prime in pure Python, 360 times the probabilistic test (Nájera Ramírez, 2026b). At 2048 bits the estimate is tens of minutes per prime, at 4096 bits hours, at 32,768 bits of the order of a year; the measurements are the subject of a companion article in preparation (Nájera Ramírez, 2026d). "Instantaneous" describes the probabilistic test, which was already correct with overwhelming probability and gained nothing on 20 November.

## 4. The one thing that did get better, and by how much

Between $\psi_{13} \approx 2^{81.5}$ and $2^{128}$ no proven fixed set of bases for Miller's test existed before 20 November 2026. The kit of this series (Nájera Ramírez, 2026b) fills that range with Miller's test on the 1,836 primes below $2(128\ln 2)^2 = 15{,}743.5$, published as data with tests on every integer below $10^6$, on Arnault's adversaries and on thousands of random inputs. Its correctness is a theorem whose single hypothesis is now a kernel-checked statement. The gain is certainty, no speed: about 1,820 exponentiations per 128-bit prime where a probabilistic test runs two, irrelevant offline, prohibitive in a hot loop.

At key sizes the test is viable and slow (Section 3.5), and it has a second limitation that the companion article names the certificate gap: it produces no certificate, so a third party must redo the $\pi(2\ln^2 n)$ exponentiations to check a verdict, while ECPP produces a certificate checkable in polynomial time and is randomized; nobody has both properties in a practical form. Qin and Sun (2026) give a nearly cubic deterministic test with Frobenius tests in cyclic CM fields and write "under GRH"; which $L$-functions their argument needs is the question the ledger asks of every such sentence, and we did not read their proof. The honest summary is narrow: a programmer who needs a deterministic verdict with a proof behind it, up to a few thousand bits, has one. Nobody computes primes faster, nobody factors faster, and nobody knows where the next prime is.

## 5. Why this matters beyond pedantry

The first article of this series measured verification debt on the producers' side: in `openai/math`, 26.4 percent of manuscripts carry a kernel-checked main result, 227 unverified manuscripts rest on other unverified ones, and the claimed proof of the Riemann hypothesis there cites 29 earlier machine outputs (Nájera Ramírez, 2026a). Table 1 shows the debt on the consumers' side. Each row is an inference of the form "a large advance happened, so it must affect X", made by people who know what RSA is, what a Mersenne prime is and what a primality test does. The inference is wrong in every row, and the arithmetic that shows it runs in seconds. The rows are not hypothetical: versions of each reached the author between 20 November and 13 December 2026 from people with technical training, and one was the author's own first question after the announcement.

The pattern has a cause. The certified statement is narrow while the announcement is broad; the real consequences, bounds (i) to (v), are worst cases nobody uses, so the public attaches the change to the objects it knows (keys, records, formulas); and the distance between "there is a prime in this interval" and "here is the prime" is never stated by anyone announcing the bound. The debt is incurred when a reader fills that distance with a guess.

Three remedies follow, none new. State the layer with the bound: "theorem, given the Lean-verified generalized Riemann hypothesis for Dirichlet $L$-functions" is one line, and the ledger proposes the same discipline for the GRH flags of PARI/GP, SageMath and Magma, where twenty-five of fifty-one audited rows depend on the unreviewed layer O (Nájera Ramírez, 2026c). State the arithmetic with the claim: every row of Table 1 is settled by a published script. And keep the three questions of Section 1 apart: the proofs of 2026 changed the status of a theorem about the first, left the second where it was, and did not touch the third.

The same debt runs in the opposite direction: the word GRH names the Dirichlet, Dedekind and Hecke hypotheses alike, so a reader who hears "GRH is proved" will apply it to class group algorithms that need the Hecke case, which sits in layer O; the ledger documents seven such cases. The proof of 20 November changed what we know. It did not change what we can compute. A reader who keeps the three questions apart, and asks for the layer and the arithmetic, will not be misled by the next headline either.

## Code availability

The script `code/arithmetic.py` reproduces every number of Sections 3 and 4 not attributed to a published source (exact counts of prime bases, the Mersenne comparison, the number field sieve values, the interval at $10^8$ bits, the Miller and $p - 1$ experiments; seed 20261213) and writes `code/arithmetic_results.json`; it needs Python 3, SymPy and mpmath. The code is released with the series at https://github.com/luisrodolfomx/najera-aimath.

## Declaration on the use of artificial intelligence

The author used Claude (Anthropic) as a research assistant for literature search, drafting under the author's direction, and writing and running the script of this article; every statement, quotation, number and reference is the author's responsibility. No AI system is an author of this article.

## References

Alpöge, L., & Claude (2026). Lean 4 archive proving the Riemann hypothesis and the generalized Riemann hypothesis for Dirichlet L-functions, 20 November 2026. As recorded by Sutherland (2026a) and Lean community (2026).

Ankeny, N. C. (1952). The least quadratic non residue. Annals of Mathematics, 55(1), 65-72. doi:10.2307/1969420. Statement quoted through Lamzouri, Li and Soundararajan (2015).

Bach, E. (1990). Explicit bounds for primality testing and related problems. Mathematics of Computation, 55(191), 355-380. doi:10.1090/S0025-5718-1990-1023756-8. Theorem 2 quoted through Jeřábek (2016, Theorem 2.5: "Assume GRH_q. If χ is a nonprincipal quadratic character with modulus n, there exists 0 < a < 2(ln n)² such that χ(a) ≠ 1") and, for the constant 2 in general, through Wikipedia contributors (2026c); the original was not consulted (publisher page returned HTTP 403).

Bach, E., & Sorenson, J. (1996). Explicit bounds for primes in residue classes. Mathematics of Computation, 65(216), 1717-1735. doi:10.1090/S0025-5718-96-00763-6. Statements quoted through Lamzouri, Li and Soundararajan (2015); the original was not consulted.

Boudot, F., Gaudry, P., Guillevic, A., Heninger, N., Thomé, E., & Zimmermann, P. (2020). Comparing the difficulty of factorization and discrete logarithm: a 240-digit experiment. In Advances in Cryptology, CRYPTO 2020, Lecture Notes in Computer Science, 62-91. Springer. doi:10.1007/978-3-030-56880-1_3.

Buhler, J. P., Lenstra, H. W., Jr., & Pomerance, C. (1993). Factoring integers with the number field sieve. In A. K. Lenstra and H. W. Lenstra, Jr. (Eds.), The development of the number field sieve, Lecture Notes in Mathematics 1554, 50-94. Springer. doi:10.1007/BFb0091539. Record, including the page range, confirmed through Crossref.

Büthe, J. (2016). Estimating $\pi(x)$ and related functions under partial RH assumptions. Mathematics of Computation, 85(301), 2483-2498. doi:10.1090/mcom/3060. arXiv:1410.7015, version 4 (version read).

Caldwell, C. K. (2026). Heuristics: deriving the Wagstaff Mersenne conjecture. The Prime Pages, https://t5k.org/mersenne/heuristic.html (accessed 13 December 2026).

Carneiro, E., Milinovich, M. B., & Soundararajan, K. (2019). Fourier optimization and prime gaps. Commentarii Mathematici Helvetici, 94(3), 533-568. doi:10.4171/CMH/467. arXiv:1708.04122.

Coron, J.-S., & May, A. (2007). Deterministic polynomial-time equivalence of computing the RSA secret key and factoring. Journal of Cryptology, 20(1), 39-50. doi:10.1007/s00145-006-0433-6.

GIMPS (2026). Great Internet Mersenne Prime Search: list of known Mersenne primes. https://www.mersenne.org/primes/ (accessed 13 December 2026).

Jeřábek, E. (2016). Integer factoring and modular square roots. Journal of Computer and System Sciences, 82(2), 380-394. doi:10.1016/j.jcss.2015.08.001. arXiv:1207.5220 (version read).

Johnston, D. R. (2022). Improving bounds on prime counting functions by partial verification of the Riemann hypothesis. arXiv:2109.02249, version 2, 14 June 2022 (version read).

Lamzouri, Y., Li, X., & Soundararajan, K. (2015). Conditional bounds for the least quadratic non-residue and related problems. Mathematics of Computation, 84(295), 2391-2412. doi:10.1090/S0025-5718-2015-02925-1. Corrigendum: Mathematics of Computation, 86(307), 2551-2554 (2017), doi:10.1090/mcom/3261. arXiv:1309.3595 (version read).

Lean community (2026). Lean verification of the Riemann Hypothesis: statement of the Lean FRO and the Mathlib Initiative, 21 November 2026. https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ (accessed 13 December 2026).

Lehmer, D. H. (1930). An extended theory of Lucas' functions. Annals of Mathematics, 31(3), 419-448. doi:10.2307/1968235. Page range confirmed through zbMATH (JFM 56.0874.04); Crossref lists the first page only.

Littlewood, J. E. (1914). Sur la distribution des nombres premiers. Comptes Rendus de l'Académie des Sciences de Paris, 158, 1869-1872. JFM 45.0305.01; record and review consulted in zbMATH, the note itself not read.

Miller, G. L. (1976). Riemann's hypothesis and tests for primality. Journal of Computer and System Sciences, 13(3), 300-317. doi:10.1016/S0022-0000(76)80043-8.

Nájera Ramírez, L. R. (2026a). Verification debt in machine-generated mathematics: provenance, release regimes and trust in the OpenAI and Anthropic corpora (October to December 2026). Preprint, version 1.0, 13 December 2026. doi:10.5281/zenodo.25165427.

Nájera Ramírez, L. R. (2026b). A deterministic number-theory toolkit for competitive programming after the 2026 proofs: unconditional worst-case bounds up to 128 bits. Preprint, version 1.1, 13 December 2026. doi:10.5281/zenodo.25165875 (concept DOI, resolves to the latest version; version 1.1 is doi:10.5281/zenodo.25168957).

Nájera Ramírez, L. R. (2026c). Which GRH? A human-audited dependency ledger of conditional algorithms in computational number theory and complexity after the 2026 proofs. Preprint, version 1.0, 13 December 2026. doi:10.5281/zenodo.25165899.

Nájera Ramírez, L. R. (2026d). Deterministic primality after 2026: the cost curve, the certificate gap, and what the proofs do not buy. In preparation.

OpenAI (2026a). Readme of the mathematics manuscript collection `openai/math`. https://github.com/openai/math (accessed 13 December 2026).

OpenAI (2026b). formalization.yaml: catalog of papers with a formalized main result, version v0.4. `openai/math`, lean/formalization.yaml (accessed 13 December 2026).

Platt, D. J. (2015). Computing $\pi(x)$ analytically. Mathematics of Computation, 84(293), 1521-1535. doi:10.1090/S0025-5718-2014-02884-6. arXiv:1203.5712 (abstract read).

Pollard, J. M. (1974). Theorems on factorization and primality testing. Mathematical Proceedings of the Cambridge Philosophical Society, 76(3), 521-528. doi:10.1017/S0305004100049252.

Polymath, D. H. J. (2012). Deterministic methods to find primes. Mathematics of Computation, 81, 1233-1246. arXiv:1009.3956.

Qin, C., & Sun, X. (2026). Deterministic primality testing in nearly cubic time under GRH. arXiv:2612.17054, 10 December 2026.

Schoenfeld, L. (1976). Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II. Mathematics of Computation, 30(134), 337-360. doi:10.1090/S0025-5718-1976-0457374-X. Record confirmed through Crossref; the original was not consulted (publisher page returned HTTP 403). Corollary 1 quoted through Johnston (2022) and Büthe (2016).

Sutherland, A. V. (2026a). Verification of the Alpöge and Claude archive: comparator checks, kernel replays and independent checkers. https://math.mit.edu/~drew/grh/ (accessed 13 December 2026).

Sutherland, A. V. (2026b). Verification of the OpenAI Lean development for the extended Riemann hypothesis for Dedekind zeta functions. https://math.mit.edu/~drew/erh/ (accessed 13 December 2026).

von Koch, H. (1901). Sur la distribution des nombres premiers. Acta Mathematica, 24, 159-182. doi:10.1007/BF02403071.

Wagstaff, S. S., Jr. (1983). Divisors of Mersenne numbers. Mathematics of Computation, 40(161), 385-397. doi:10.1090/S0025-5718-1983-0679454-X.

Wikipedia contributors (2026a). RSA numbers. Wikipedia, revision of December 2026 (accessed 13 December 2026). Source for the RSA-250 record and its reported cost, which cites the announcement on the cado-nfs-discuss list of 28 February 2020.

Wikipedia contributors (2026b). Riemann hypothesis. Wikipedia, revision of December 2026 (accessed 13 December 2026).

Wikipedia contributors (2026c). Miller-Rabin primality test. Wikipedia, revision of December 2026 (accessed 13 December 2026).
