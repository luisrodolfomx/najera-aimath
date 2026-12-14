% What stayed true and what changed: the 2026 proofs seen from the IOI Syllabus
% Luis Rodolfo Nájera Ramírez
% M.Sc. in Computer Science and Telecommunications; B.Eng. in Computer Systems (ESCOM, Instituto Politécnico Nacional). Doctoral candidate, Doctorado en Gestión e Innovación Tecnológica, Universidad Tecnológica Latinoamericana en Línea (UTEL), Mexico City; Chief Technology Officer, Sisvox Soft México, Mexico City. Team Leader, Mexican delegation to the IOI, 2022 and 2023. Corresponding author: www.luisrodolfo@gmail.com. ORCID: 0009-0008-7239-9969

Version 1.0, 14 December 2026. Preprint.
## Abstract

On 20 November 2026 Levent Alpöge and the model Claude released a Lean archive proving the Riemann hypothesis and its extension to Dirichlet L-functions of every modulus and character; the Lean FRO and the Mathlib Initiative certified the Riemann hypothesis on the following day. Coaches and delegation leaders are being asked whether this changes what contestants should learn. For the exam the answer is no, and this article documents why. The IOI Syllabus in force (the 2025 text, unchanged for 2026 and 2027) names one primality test, "primality test by O(√n) trial division", marks "Modular division and inverse elements", "Rabin-Karp hashing", "hash tables" and the "Fast Fourier transform" as Explicitly excluded, and leaves "Randomized algorithms" Outside of focus; the 54 tasks of IOI 2018 to 2026 required no large prime, modular inverse, primality test, hash or FFT. What did change is the evidence behind three tools that students run in the same way, a loop over a list of bases. The seven-base Miller-Rabin test below $2^{64}$ rests on a 2011 check against a pseudoprime list that was never published in a journal and has not been replicated; the thirteen-prime-base test below $\psi_{13}$ rests on a refereed 2017 computation whose running time is proved under a heuristic; Bach's witness bound $a < 2\ln^2 n$ rests on a theorem whose only hypothesis is now a Lean statement replayed by independent proof checkers. We offer this distinction as a one-slide lesson, two 68-bit composites that pass all seven KACTL bases above the range KACTL documents (with a ten-line script any student can run), and model wording for validators, editorials and committees that depend on a conditional result.

**Keywords:** olympiads in informatics; IOI Syllabus; primality testing; mathematical epistemology; competitive programming; teaching.

## 1. The question coaches will be asked

Every coach who teaches number theory to olympiad students has heard the question by now, in one form or another: the Riemann hypothesis is a theorem, so is Miller-Rabin deterministic now, and should we teach it differently? The question is a fair one. Miller (1976) proved his primality test correct under a form of the extended Riemann hypothesis, Bach (1990) made the bound on the smallest witness explicit, and for fifty years we taught the probabilistic version because the hypothesis was open.

On 20 November 2026 Alpöge and Claude released a Lean 4 archive whose main file proves, against Mathlib, the Riemann hypothesis and the statement that every zero of every Dirichlet L-function inside the critical strip has real part 1/2 (Sutherland, 2026). On 21 November the Lean FRO and the Mathlib Initiative wrote: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct" (Lean community, 2026). Sutherland's verification page records that all 175,187 modules replay in the Lean kernel, that "two independently written kernels, nanoda and con-leche, accept the full exported proof", that the five main theorems "depend only on the three standard axioms", and what was left outside: "Dedekind zeta functions, Hecke L-functions and automorphic L-functions in general are not among the statements that were checked" (Sutherland, 2026). The page adds the caveat every formal verification carries: the result "relies on those kernels and on Mathlib's definitions being what they are intended to be".

The companion articles of this series sort such results into trust layers (Nájera Ramírez, 2026b). Layer A is certified: the Riemann hypothesis and the generalized Riemann hypothesis for Dirichlet L-functions, with the certification and the replays just described. Layer O is claimed with Lean and unreviewed: the development that the repository `openai/math` added on 12 December 2026 for Dedekind zeta functions and finite-order Hecke and Artin L-functions, which its own catalogue lists with review status "unchecked". Layer X is claimed without Lean. Everything a coach needs for primality sits in layer A; nothing in this article uses layers O or X.

The question has two answers, in two different rooms. In the exam room nothing changes, for reasons that have to do with the Syllabus and the task record (Section 2). In the training room something does change, and it fits on one slide: three tools that students run the same way now rest on three different kinds of evidence (Section 3). Two 68-bit composites make the slide concrete (Section 4), and a committee that writes "P is prime" in a statement can say in one sentence what that guarantee rests on (Section 5). The technical companion is Nájera Ramírez (2026a); here we take from it only what a coach can use.

## 2. Nothing changes in the exam

**What the Syllabus says.** The Syllabus is produced for each IOI by the International Scientific Committee under Statute 3.13 of the IOI Regulations; since 2007 it has been maintained by Michal Forišek, Jakub Łącki and Richard Peng (IOI, 2025). The version linked from ioinformatics.org on 13 December 2026 is the 2025 text, which "became the official Syllabus" at the end of IOI 2024. The maintainer's page states "There have been no changes to the IOI Syllabus since the 2025 version", and the TeX source of the current document calls itself the "official Syllabus version used for IOI 2027" and adds "There were no changes between the 2026 and the 2027 versions of the Syllabus" (Forišek, 2026). We read the PDF and the TeX source; the category glyphs do not survive text extraction, so the categories below come from the TeX macros.

The Syllabus sorts topics into six categories and gives closure rules for everything it does not name: "Anything that is a prerequisite of an Included topic is also Included. Anything that is an extension of an Excluded topic or similar to an Excluded topic is also Excluded. Anything else that is not mentioned in the Syllabus is considered Outside of focus." Three categories matter here. Included, not for task description: topics that "should not appear in tasks descriptions. However, developing solutions and understanding model solutions may require the knowledge of these topics"; the document calls it "the main category that should be of interest when preparing contestants for the IOI". Outside of focus: "Contestants are not expected to have knowledge of these topics. Most competition tasks will not be related to any topics from this category", with the proviso that the ISC may include such a task when "the task can reasonably be solved without prior knowledge of the particular topic". Explicitly excluded: "It is guaranteed that there will not be a competition task that requires the contestants to know these areas", and "the tasks will be set with the goal that knowledge of Excluded topics should not help in obtaining simpler solutions / solutions worth more points". The same page adds that "the Syllabus must not be interpreted to restrict in any way the techniques that contestants are allowed to apply in solving the competition tasks". Table 1 lists every item that the 2026 proofs touch.

**Table 1.** Items of the IOI Syllabus 2025 (in force for 2026 and 2027) relevant to the 2026 proofs, quoted from the TeX source with their category macro.

| Syllabus wording | Section | Category |
|---|---|---|
| "Basic modular arithmetic: addition, subtraction, multiplication" | 5.1 | Included, unlimited |
| "Prime numbers" | 5.1 | Included, not for task description |
| "Modular division and inverse elements" | 5.1 | Explicitly excluded |
| "Simple algorithms on integers: radix conversion, Euclid's algorithm, primality test by $\mathcal{O}(\sqrt{n})$ trial division, Sieve of Eratosthenes, factorization (by trial division or a sieve), efficient exponentiation" | AL3a | Included, not for task description |
| "Randomized algorithms" | AL2 | Outside of focus |
| "Analysis of randomized algorithms" | AL8 | Outside of focus |
| "String algorithms and data structures (KMP, Rabin-Karp hashing, suffix arrays/trees, suffix automata, Aho-Corasick)" | AL3b | Explicitly excluded |
| "Using and implementing hash tables (incl. strategies to resolve collisions)" | AL3b | Explicitly excluded |
| "Linear algebra, including (but not limited to): Matrix multiplication, exponentiation, inversion, and Gaussian elimination; polynomial interpolation; Fast Fourier transform" | 5.3 | Explicitly excluded |
| "Linear programming in 3 or more dimensions and its geometric interpretations" | AL10 | Explicitly excluded |
| AL9 "Cryptographic algorithms": "This entire section is" Outside of focus | AL9 | Outside of focus |

The words Miller, Rabin, Fermat, totient and Chinese remainder do not occur in the document. Trial division is the only primality test the Syllabus names. By the closure rules, as we read them, a probabilistic primality test is an instance of "Randomized algorithms" and sits Outside of focus, and the modular inverse that a count modulo a prime or a number-theoretic transform needs is Explicitly excluded; the Syllabus does not spell this out, and we record it as our inference. A line "Additional topics from number theory", formerly in the open-to-discussion category, survives in the TeX source only as a comment with the note that the ISC "discussed at the 2022 ISC winter meeting and no specific topics will be added in the foreseeable future".

**What the tasks say.** IOI 2018 to 2026 set six tasks a year, 54 in all; we verified the count and the names against the IOI statistics site (IOI, 2026). The companion article read the 54 statements, the official editorials of 2024 and 2026 and the official solution code of 2024 to 2026, and found no task whose full solution requires a large prime with inverses, a primality test, hashing, FFT or NTT, matrix multiplication or linear programming (Nájera Ramírez, 2026a, Section 1 and its reading notes). Modular arithmetic appears in seven tasks, trivially or with a composite modulus: Digital Circuit (2022) counts "modulo 1,000,002,022", an even number, so no inverse exists and none is needed; Message (2024) uses hashing only in partial solutions shipped in the official package; the one piece of randomness in an official full solution in nine years is a fixed-seed search inside the construction of Triple Peaks (2025). The classification is the companion article's; the count is ours.

**What stays.** Outside the IOI, in national olympiads, online judges and ICPC, students will keep testing 64-bit primality with the strong probable-prime test to fixed bases, and they should. KACTL's seven bases, 2, 325, 9375, 28178, 450775, 9780504 and 1795265022, decide every $n < 2^{64}$ at the cost of seven modular exponentiations (KACTL, 2019); cp-algorithms recommends the same seven, with the first twelve primes as an alternative "at the cost of five extra rounds" (cp-algorithms, 2026); the AtCoder Library tests `int` inputs with 2, 7 and 61 and cites Forišek and Jančina (2015) in the comment above the function (AtCoder, 2026). None of this changed in November 2026: no algorithm became faster, no prime gap smaller, no factoring easier, and no contest problem became solvable that was unsolvable before. Bach's bound is mathematics worth knowing; in five hours of exam it is worth zero points.

## 3. Three ways of knowing, in one slide

A student who runs `isPrime(n)` from KACTL, `is_prime` from the AtCoder Library or a loop over the primes below $2\ln^2 n$ executes the same procedure three times: pick a base, compute $a^d \bmod n$, square until $-1$ appears or the exponent runs out. The three tools differ in why we believe the verdict. That difference is the lesson, and it fits in one slide (Table 2).

**(a) The seven bases: truth by a computation that nobody published and nobody repeated.** The record page "Deterministic variants of the Miller-Rabin primality test", created and maintained by Wojciech Izykowski, lists the seven-base set under the name of Jim Sinclair, with the entry dated 20 April 2011 and a news item of 28 June 2011, "Added result for 7 bases by Jim Sinclair" (Izykowski, 2011). Its links section says what the result rests on: "PSPS list computed by Jan Feitsma, arranged and edited by William Galway. Some results above depend on it." Forišek and Jančina (2015) state their Theorem 3 as "(Jaeschke, Sinclair)" and describe the set as "found by Sinclair in 2011 (unpublished, verified by Izykowski)". KACTL's header names as its source "Wikipedia, https://miller-rabin.appspot.com/" (KACTL, 2019). The chain is therefore: Feitsma enumerated the base-2 strong pseudoprimes below $2^{64}$, Galway arranged the list, Sinclair found seven bases that kill every number on it, Izykowski re-checked Sinclair. No link of this chain appeared in a refereed venue, and the enumeration has not been rerun. On the pari-users list in July 2024 Charles Greathouse recalled: "Jan Feitsma, as I recall, has left academia. I think he originally intended to publish the result but never got around to it once he was in the professional world", and "Feitsma's search was nontrivial and replicating it would be a good bit of work" (Greathouse, 2024); the message he answered observed that "verification of the results does not seem to have been achieved". On 13 December 2026 the address of the list at Simon Fraser University, as linked from Izykowski's page, returned HTTP 404; the page also links an archived copy of Feitsma's own notes. The seven bases deserve their reputation: fifteen years of use by every major library, no counterexample below $2^{64}$. The lesson is the kind of evidence: one person's computation, checked by a second, never run again.

**(b) The thirteen prime bases: truth by a refereed computation with a heuristic clock.** Sorenson and Webster (2017) define $\psi_m$ as "the smallest strong pseudoprime to the first $m$ prime bases", compute $\psi_{12}$ and $\psi_{13}$, and "present an algorithm to find all integers $n \le B$ that are strong pseudoprimes to the first $m$ prime bases; with a reasonable heuristic assumption we can show that it takes at most $B^{2/3+o(1)}$ time" (abstract). The value $\psi_{13} = 3{,}317{,}044{,}064{,}679{,}887{,}385{,}961{,}981 = 1{,}287{,}836{,}182{,}261 \times 2{,}575{,}672{,}364{,}521$ has 82 bits ($2^{81.46}$); we verified with SymPy that it is composite, that it passes the strong test to every prime base up to 41 and that 43 is a witness. What nobody verifies in thirty seconds is minimality, the statement that no smaller composite passes all thirteen; that is the content of the computation, and the heuristic in the abstract concerns how long the search takes, while the correctness of its output rests on the program and the hardware having done what the paper says. The status differs from (a): refereed, published, reproducible in principle by anyone with the paper and a cluster. Below $\psi_{13}$ the first thirteen primes decide primality; between $\psi_{13}$ and $2^{128}$ no fixed base set is known to suffice (Nájera Ramírez, 2026a).

**(c) Bach's bound: truth by theorem, with the hypothesis now certified.** Miller (1976) proved that, under his extended Riemann hypothesis, every odd composite has a witness below $c\ln^2 n$; Bach (1990, Theorem 2) made the constant explicit, $a < 2\ln^2 n$, and prime witnesses suffice (Bach's statement is quoted in the companion article through Jeřábek, 2016; we did not read Bach's paper in the original). The cp-algorithms page on primality tests, whose footer gives 18 September 2026 as its last update, puts it this way: "Miller showed that checking every base $\le O((\ln n)^2)$ makes the test deterministic, and Bach gave the concrete bound $a \le 2\ln(n)^2$"; the page names no hypothesis (cp-algorithms, 2026). Ask students what is missing from that sentence, then what happened to the missing part on 20 November 2026. The hypothesis Bach's proof needs is the Riemann hypothesis for Dirichlet L-functions of a given modulus, which is exactly the family covered by the archive's theorem `LFunction_eq_zero_re` ("Dirichlet L-functions: all moduli and all characters", in Sutherland's description) and sits in layer A (Nájera Ramírez, 2026b). The cost is the same as before: at 64 bits the bound $2\ln^2 n \approx 3{,}936$ admits 546 prime bases against KACTL's seven, and at 128 bits 1,836 (Nájera Ramírez, 2026a, Table 3). The theorem buys certainty, not speed, and the companion article's benchmarks show a 128-bit prime costing about 1,820 exponentiations where a probabilistic test runs two.

**Table 2.** The slide. Three primality tools a student runs identically, and the evidence behind each on 13 December 2026.

| Tool | Range | Why we believe it | Kind of evidence | What a student can check at the keyboard |
|---|---|---|---|---|
| Strong test to 2, 325, 9375, 28178, 450775, 9780504, 1795265022 | $n < 2^{64}$ (KACTL documents $7 \cdot 10^{18}$) | Feitsma's list of base-2 strong pseudoprimes, Sinclair's check (2011), Izykowski's re-check | computation, unpublished in a journal, not replicated; list offline in Dec. 2026 | that a given composite is caught; nothing about completeness |
| Strong test to the first 13 primes | $n < \psi_{13} \approx 2^{81.46}$ | Sorenson and Webster (2017) | refereed computation; running time proved under a heuristic | that $\psi_{13}$ is composite and passes 13 bases; nothing about minimality |
| Strong test to every prime $a < 2\ln^2 n$ | every $n$ | Miller (1976), Bach (1990), Lean archive of 20 Nov. 2026 | theorem; hypothesis certified in Lean, three axioms, independent kernels | that the Lean statement is about Dirichlet L-functions; the proof only through a kernel |

The posture in the third row is the one the mathematical community itself adopted for the machine proof: a certificate for "the statement and the proof", and a separate sentence about whether the formal statement says what the informal one means. A judge's comment, an editorial and a training slide can say which row they stand on. Students who learn to ask "which row?" have learned something no exam tests and every engineer needs.

## 4. The two 68-bit composites as a teaching device

The companion article searched for a composite above $2^{64}$ that passes the strong test to all seven KACTL bases and found two (Nájera Ramírez, 2026a, Section 5.4):

$$167{,}105{,}712{,}197{,}478{,}214{,}621 = 9{,}140{,}725{,}141 \times 18{,}281{,}450{,}281,$$
$$168{,}363{,}822{,}707{,}353{,}230{,}301 = 9{,}175{,}070{,}101 \times 18{,}350{,}140{,}201.$$

We re-verified both with the script in the Annex: each has 68 bits, each is $p(2p-1)$ with $p$ and $2p-1$ prime, each passes the strong test to all seven bases, SymPy rejects both, and the first prime witness is 7 for the first and 11 for the second, so the first twelve primes catch both. Both exceed $7 \cdot 10^{18} \approx 2^{62.6}$ and both exceed $2^{64}$.

Say this first: this is no failure of KACTL. The header of `MillerRabin.h` reads, today as in 2019: "Guaranteed to work for numbers up to $7 \cdot 10^{18}$; for larger numbers, use Python and extend A randomly" (KACTL, 2019). The composites live above that range, where the file itself says the guarantee ends and tells the reader what to do. They show what happens when the seven bases are ported to Python with arbitrary-precision integers and run past the line, a habit the note warns against in the same sentence. The number $7 \cdot 10^{18}$ is itself a reading exercise: it comes from KACTL's multiplication routine, `ModMulLL.h`, documented "for $0 \le a, b \le c \le 7.2 \cdot 10^{18}$", while the base set is good up to $2^{64} \approx 1.8 \cdot 10^{19}$ by Izykowski's record. Two different limits, two different reasons, one line of documentation each.

Why the shape $p(2p-1)$ works takes ten minutes to explain. With $q = 2p - 1$ and $p - 1 = 2^t m$, $m$ odd, one has $n - 1 = 2^t \cdot m(2p+1)$, and $a^{m(2p+1)} \equiv a^{3m}$ both modulo $p$ and modulo $q$, so $a$ is a strong liar exactly when the 2-power orders of $a^m$ modulo $p$ and modulo $q$ agree and do not exceed $2^t$. For $p \equiv 3 \pmod 4$ one gets $q \equiv 5 \pmod 8$, so 2 is a quadratic non-residue modulo $q$ and base 2 never lies; the companion article's first run, over 1.1 million prime pairs in that class, found nothing for exactly this reason. For $p \equiv 5 \pmod 8$ about $3/16$ of the bases lie and about one pair in $(16/3)^7 \approx 1.2 \times 10^5$ fools all seven; a ten-minute run over 538,590 pairs found the two above. Students can rerun the search with a different residue class and watch base 2 become a witness every time.

Four exercises. First, run the Annex script and read every field of its output. Second, check that the first twelve primes catch both and relate that to the twelve-prime alternative on cp-algorithms. Third, read the guarantee that ships with your own template: KACTL says $7 \cdot 10^{18}$; the AtCoder Library takes an `int`; cp-algorithms' header falls back "to the classic 2, 7 and 61 below $2^{32}$"; your team's notebook says what? Fourth, write the one sentence that your notebook should carry, naming the range and the source of the guarantee. That is the habit this article is about: read the guarantee before the code.

**Annex. Ten lines a student can run** (`code/verify_68bit_composites.py`; Python 3 with SymPy; under a second).

```python
from sympy import isprime, factorint
BASES = [2, 325, 9375, 28178, 450775, 9780504, 1795265022]        # KACTL, content/number-theory/MillerRabin.h
def sprp(n, a):                                                    # strong probable prime test, one base; n - 1 = d * 2**s
    s = ((n - 1) & (1 - n)).bit_length() - 1; d = (n - 1) >> s; x = pow(a % n, d, n)
    return x in (1, n - 1) or any((x := x * x % n) == n - 1 for _ in range(s - 1))
for n in (167105712197478214621, 168363822707353230301):
    p, q = sorted(factorint(n))
    print(n, "=", p, "*", q, "| bits", n.bit_length(), "| above 7e18", n > 7 * 10**18, "| q == 2p-1", q == 2 * p - 1, "| p, q prime", isprime(p) and isprime(q),
          "| passes 7 bases", all(sprp(n, a) for a in BASES), "| isprime", isprime(n), "| first prime witness", next(a for a in range(2, 50) if isprime(a) and not sprp(n, a)))
```

Expected output, one line per number: the factorisation, `bits 68`, `above 7e18 True`, `q == 2p-1 True`, `p, q prime True`, `passes 7 bases True`, `isprime False`, and the first prime witness, 7 and 11.

## 5. What to put in a problem statement

At the IOI itself nothing in this article reaches a statement: the Syllabus keeps primes out of task descriptions and inverses out of tasks. National olympiads, training camps and online judges are another matter. They write "P is a prime" or "it is guaranteed that $M = 998{,}244{,}353$" every week, their validators enforce it, and their editorials sometimes cite a result that was conditional until November 2026. We propose three habits and the sentences to go with them.

**For the validator.** The guarantee "P is prime" belongs to the setters and is enforced by the validator, so the sentence that names the evidence belongs in the validator's comment, with the test, its range and the kind of evidence from Table 2:

> `// P < 2^64 certified prime by the strong test to the bases 2, 325, 9375, 28178, 450775, 9780504, 1795265022, which decides every n < 2^64 (Sinclair 2011 on Feitsma's list; a computation, see miller-rabin.appspot.com).`

Above $2^{64}$ the honest comment names Baillie-PSW and calls it probabilistic, or names the Bach-bound test and calls it a theorem given the Lean-verified GRH for Dirichlet L-functions. Silence is the only wrong option.

**For the editorial.** When a solution or an analysis relies on a result proved under a hypothesis, two sentences suffice:

> This solution relies on [result, author, year], proved under [the hypothesis, named by its family: the Riemann hypothesis for Dirichlet L-functions of every modulus]. As of [date], that hypothesis is [a theorem certified in Lean and replayed by independent proof checkers (layer A) / claimed in a Lean development that no human has reviewed (layer O) / claimed without a machine-checked proof (layer X) / open].

The family matters because the letters GRH do not name one. The companion ledger found the same three letters used, across the literature, for Dirichlet, Dedekind, Hecke, Artin and Kummer L-functions, and only the first family is certified (Nájera Ramírez, 2026b). Bach's witness bound, the least quadratic non-residue below $\ln^2 p$, a prime in every interval $[x, x + (22/25)\sqrt{x}\ln x]$ and the least prime in a progression below $(\varphi(q)\ln q)^2$ are layer A. Artin's conjecture on primitive roots, which a coach might expect in the same basket, needs the Riemann hypothesis for Dedekind zeta functions of Kummer fields and sits in layer O (Nájera Ramírez, 2026a, Table 6). Writing "now unconditional" for the second kind is wrong on 13 December 2026; the model sentence makes the error hard to commit.

**For the committee.** Never let the hypothesis carry the task. Even in layer A, the deterministic test is a theorem with a loose bound and a high cost; the statement's guarantee should rest on what the validator ran, and the validator should run the fastest test whose evidence the committee is willing to name. A committee that adopts the three sentences above has done, for its own contest, what the Syllabus does for the IOI: it has written down where the guarantee ends.

## 6. Conclusion and venue

Nothing changed in the exam, and the Syllabus and the task record say so in writing. What changed is the kind of guarantee a coach can describe for three tools that students run identically: a computation nobody replicated, a refereed computation with a heuristic clock, and a theorem whose only hypothesis is now a kernel-checked statement. The two 68-bit composites make the first row of the slide tangible without casting doubt on the library that documents its own range, and the three model sentences of Section 5 let a committee say which row it stands on.

The natural venue is Olympiads in Informatics, the refereed open-access journal of the IOI community published with Vilnius University (ISSN 1822-7732 print, 2335-8955 online), in its volume 21 for the conference of IOI 2027, which Germany will host (IOI, 2026). Volume 20 (2026) carries thirteen articles, eight research papers and five reports. Three of the eight take artificial intelligence as their subject: Mykhalko and colleagues on GPT-4o and GPT-5.4 solving Eolymp tasks, Pankov and Tagaeva on tasks that appeal to human "senses", and Tabesh and Saghafian on an AI problem generator; the companion article counted four, and on our reading the fourth mentions AI in passing. None of the thirteen concerns number theory; the phrase occurs three times in the volume, in a solution hint and in a curriculum list, and "primality" once, in the same list (Olympiads in Informatics, 2026). Across the journal's paper index of twenty volumes the one title about hashing is Pachocki and Radoszewski (2013), who wrote that "one should always keep in mind that hashing is a heuristic algorithm"; no title names primes, primality or number theory. Forišek, maintainer of the Syllabus and member of the journal's editorial board, published the word-size deterministic test in 2015 in a SOFSEM student forum, outside the journal (Forišek and Jančina, 2015). The hole is documented; this article fills its pedagogical part and the companion toolkit the technical one.

## Code and data availability

The Annex script is `papers/14_ioi_syllabus_2026/code/verify_68bit_composites.py` in the project repository; the two composites, the search that found them and the deterministic 128-bit test are in the companion article's public folder `01-ntgrh-kit` at https://github.com/luisrodolfomx/najera-aimath. The sources quoted in this article (Syllabus PDF and TeX, KACTL and AtCoder Library files, the cp-algorithms source, volume 20 of the journal, the two olympiad papers, the Crossref records and the IOI task list) were downloaded on 13 December 2026 and read as data.

## AI declaration

The author used Claude (Anthropic) to retrieve and read the sources, to draft the text and to write and run the verification script, under the author's direction and review. The author is responsible for every statement, quotation and number. The Lean archive is due to Alpöge and Claude, its certification to the Lean FRO and the Mathlib Initiative, and the replays cited here to Sutherland.

## References

Alpöge, L., & Claude (2026). Lean 4 archive proving the Riemann hypothesis and the generalized Riemann hypothesis for Dirichlet L-functions, announced 20 November 2026 (alpo.ge/remark.pdf). As recorded by Sutherland (2026).

AtCoder (2026). AC Library, file `atcoder/internal_math.hpp`, function `is_prime_constexpr`. https://github.com/atcoder/ac-library (accessed 13 December 2026).

Bach, E. (1990). Explicit bounds for primality testing and related problems. Mathematics of Computation, 55(191), 355-380. https://doi.org/10.1090/S0025-5718-1990-1023756-8

cp-algorithms (2026). Primality tests. https://cp-algorithms.com/algebra/primality_tests.html (last update 18 September 2026; accessed 13 December 2026).

Forišek, M. (2026). IOI Syllabus: current version, PDF and TeX source. https://algo.sk/ioi-syllabus/ (last modified 15 August 2026; accessed 13 December 2026).

Forišek, M., & Jančina, J. (2015). Fast primality testing for integers that fit into a machine word. In Student Research Forum Papers and Posters at SOFSEM 2015, Pec pod Sněžkou, Czech Republic, 24-29 January 2015. CEUR Workshop Proceedings, 1326, paper 020-Forisek.pdf, pp. 20-30. https://ceur-ws.org/Vol-1326/

Greathouse, C. R. (2024). Re: Are there known false positives for GP ispseudoprime()? Message to the pari-users list, 8 July 2024. https://pari.math.u-bordeaux.fr/archives/pari-users-2407/msg00012.html

International Olympiad in Informatics (2025). The IOI Syllabus, version 2025, in force for IOI 2025, 2026 and 2027. https://ioinformatics.org/page/syllabus/12; PDF https://ioinformatics.org/files/ioi-syllabus-2025.pdf (accessed 13 December 2026).

International Olympiad in Informatics (2026). Tasks of IOI 2018 to 2026, https://stats.ioinformatics.org/tasks/; IOI 2027 host, https://ioinformatics.org/page/ioi-2027 (accessed 13 December 2026).

Izykowski, W. (2011). Deterministic variants of the Miller-Rabin primality test. https://miller-rabin.appspot.com/ (accessed 13 December 2026).

Jaeschke, G. (1993). On strong pseudoprimes to several bases. Mathematics of Computation, 61(204), 915-926. https://doi.org/10.1090/S0025-5718-1993-1192971-8

Jeřábek, E. (2016). Integer factoring and modular square roots. Journal of Computer and System Sciences, 82(2), 380-394. https://doi.org/10.1016/j.jcss.2015.08.001

KACTL (2019). KTH Algorithm Competition Template Library, files `content/number-theory/MillerRabin.h` (dated 2019-03-28) and `content/number-theory/ModMulLL.h` (dated 2019-04-24). https://github.com/kth-competitive-programming/kactl (accessed 13 December 2026).

Lean community (2026). Lean verification of the Riemann Hypothesis. Joint statement of the Lean FRO and the Mathlib Initiative, 21 November 2026. https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ (accessed 13 December 2026).

Miller, G. L. (1976). Riemann's hypothesis and tests for primality. Journal of Computer and System Sciences, 13(3), 300-317. https://doi.org/10.1016/S0022-0000(76)80043-8

Nájera Ramírez, L. R. (2026a). A deterministic number-theory toolkit for competitive programming after the 2026 proofs: unconditional worst-case bounds up to 128 bits. Version 1.1, 13 December 2026. Zenodo. Concept DOI 10.5281/zenodo.25165875; version 1.1 DOI 10.5281/zenodo.25168957.

Nájera Ramírez, L. R. (2026b). Which GRH? A human-audited dependency ledger of conditional algorithms in computational number theory and complexity after the 2026 proofs. Version 1.0, 13 December 2026. Zenodo. DOI 10.5281/zenodo.25165899; concept DOI 10.5281/zenodo.25165898.

Olympiads in Informatics (2026). Volume 20. International Olympiad in Informatics and Vilnius University. ISSN 1822-7732 (print), 2335-8955 (online). https://ioinformatics.org/files/volume20.pdf (accessed 13 December 2026).

Pachocki, J., & Radoszewski, J. (2013). Where to use and how not to use polynomial string hashing. Olympiads in Informatics, 7, 90-100. https://ioinformatics.org/journal/INFOL119.pdf

Rabin, M. O. (1980). Probabilistic algorithm for testing primality. Journal of Number Theory, 12(1), 128-138. https://doi.org/10.1016/0022-314X(80)90084-0

Sorenson, J. P., & Webster, J. (2017). Strong pseudoprimes to twelve prime bases. Mathematics of Computation, 86(304), 985-1003. https://doi.org/10.1090/mcom/3134; arXiv:1509.00864.

Sutherland, A. V. (2026). RH Lean proof: verification files. https://math.mit.edu/~drew/grh/ (last updated 27 November 2026; accessed 13 December 2026).
