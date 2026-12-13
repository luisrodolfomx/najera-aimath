# 13. Transcendence, odd zeta values and Mumford-Tate: implications memo

Evidence memo, written 2026-12-13. [UNCERTAIN] marks statements resting on secondary sources, my own inference, or Lean statements I have not read.

## 1. Scope

The eight manuscripts of family 382 ("Arithmetic tensor geometry, periods and transcendence") in github.com/openai/math, added 12 December 2026 (preprint folders dated 11 December). Questions: what was known before, which published conditional theorems now lose their hypothesis, and what stays conjectural or paper-only. Trust levels kept apart: Lean Comparator statement, paper-only claim, and human-proved downstream theorem whose hypothesis is now claimed.

## 2. The claimed results and their verification status as of 13 Dec 2026

The README states 748 manuscripts in 379 families, "~42% top-line results formalized", and that "some of the unformalized results could have issues"; manuscripts are "raw research data". CONTENTS.md lists the eight titles and links lean/docs/382.md.

That page lists 24 Comparator statements. Relevant here: complex Schanuel; p-adic Schanuel "on the p-adic exponential disk" for every prime; algebraic independence of e and pi, and of e+pi and e*pi; transcendence of e^e and 2^e; complex, strong and p-adic four exponentials; algebraic independence of complex and of p-adic logarithms; "Leopoldt's rank formula for fundamental units" and the Gross-Kuz'min "sum-zero hyperplane" formula for every number field and prime; joint algebraic independence of pi and all odd zeta values; Hoffman basis over Q and Q-bar "in each weight and across all weights"; Zagier's dimension formula over Q; irrationality of every odd zeta value and transcendence of zeta(3); plus Diophantine approximation items.

Listed as NOT covered: general tensor bounds, adelic comparison of Hodge filtrations, the monodromy theorem for period relations, Mumford-Tate, decidability of the real exponential field, Gross's leading-term formula, the local dimension formula for the p-adic exponential graph. No axioms or sorry notes are listed, so I cannot confirm their absence [UNCERTAIN].

Human review: CellCog (12-13 Dec) found no published outside check of the Schanuel files. Scientific American (12 Dec) quotes Hector Pasten: "the proof by OpenAI is very short" and it "has been verified", which I read as the Lean check [UNCERTAIN]; David Loeffler: the work "really doesn't seem to use any of the methods of contemporary number theory at all"; Michael Harris on arithmetic tensor geometry: "Time will undoubtedly tell whether or not this is the kind of theory anyone will want to study." Wikipedia pages on Schanuel, Leopoldt and Mumford-Tate already record the claim as unverified. No arXiv paper, expert blog or Lean Zulip thread on family 382 surfaced.

## 3. Known conditional results that depended on them (with precise hypotheses and citations)

Before 12 Dec: Apéry (1979) zeta(3) irrational; Ball-Rivoal infinitely many odd zeta values irrational; Zudilin (Russian Math. Surveys 56:4, 2001) one of zeta(5), zeta(7), zeta(9), zeta(11) irrational; none known transcendental. Brown (Annals 175, 2012): motivic Hoffman elements form a basis of motivic MZVs, giving Hoffman's spanning statement and the upper bound dim <= d_N (Goncharov, Terasoma); Zagier's lower bound open. Leopoldt: abelian extensions of Q and of imaginary quadratic fields (Ax, Brumer); Mihailescu's CM announcements unaccepted. Gross-Kuz'min: abelian case (Greenberg 1973), cubic fields. Mumford-Tate: CM type, elliptic curves, dimension <= 3, several further classes; open in dimension 4. Catalan's G and Euler's gamma: irrationality unknown (Wikipedia, 13 Dec).

Conditional theorems whose hypothesis is now claimed:

(a) Macintyre and Wilkie (1996, Kreiseliana 441-467): real Schanuel implies decidability of the first-order theory of the real exponential field. Berarducci and Gallinaro (arXiv 2603.08365, 2026): under Schanuel, T_exp is axiomatized by definably complete exponential fields with exp' = exp. Macintyre (1990, per Wikipedia): Schanuel implies no hidden iterated exponential identities among exponential constants.

(b) Nelson (arXiv 1308.4637, 2013), Theorem 6.4: "For a finite Galois extension of Q, the p-adic Schanuel Conjecture implies Leopoldt's Conjecture." Dasgupta-Kakde (arXiv 2408.08178): the Matrix Coefficient Conjecture implies four exponentials, Leopoldt and Gross-Kuz'min (search summaries) [UNCERTAIN on wording].

(c) Brown (arXiv 1407.5165, section 3.2): injectivity of the period map on motivic MZVs is "a variant of Grothendieck's period conjecture" and "in turn implies a conjecture due to Zagier". Section 1.2: "Grothendieck's period conjecture is not currently known, so there is no well-defined group action on multiple zeta values." Coaction statements on Feynman periods (Brown, arXiv 1512.06409; Panzer-Schnetz, arXiv 1603.04289) are therefore stated for motivic lifts.

(d) Cantoral-Farfan and Commelin (arXiv 1905.04086): Mumford-Tate for an abelian variety A implies algebraic Sato-Tate for A. Surveys (arXiv 1602.08354) present Mumford-Tate as the equivalence of Hodge and Tate for A [UNCERTAIN: search summaries].

(e) Wei and Wei (arXiv 2612.03572, 2 Dec 2026): under Schanuel, classification of algebraic Gudermann pairs and transcendence of xi_r when the Euler-secant moment C_r is algebraic.

## 4. What becomes unconditional and what does not

Everything below assumes the Lean statements encode the conjectures faithfully; nobody has published that check.

- e+pi, e*pi, e^e, 2^e transcendental; e and pi algebraically independent: Lean-checked.
- Every odd zeta value and zeta(3)/pi^3 transcendental: one line from the Lean-checked joint independence (zeta(3) = alpha*pi^3 with alpha algebraic gives a nonzero rational polynomial relation after taking conjugates). My inference.
- pi^pi, pi^e, e^pi, log pi: paper-level Schanuel corollaries (CONTENTS.md lists e, pi, log pi, e^pi, pi^e as jointly independent). Not in the Comparator list.
- Decidability of R_exp: real Schanuel is a special case of the Lean statement and Macintyre-Wilkie is human-proved. The paper claims it; the Lean page excludes it.
- Zagier's formula and Hoffman basis over Q: Lean-checked. With Brown's 2012 upper bound this forces injectivity of the period map on motivic MZVs, so the period conjecture holds for the MZV part of MT(Z) and the motivic Galois group acts faithfully on actual MZVs. My inference, matching Brown's section 3.2 [UNCERTAIN whether "across all weights" equals Hoffman's direct-sum statement].
- Physics: the coaction statements become statements about numbers, for the MZV sector only. Whether phi^4 periods form a comodule stays conjectural; elliptic and modular Feynman periods are untouched.
- Computer algebra: reduction to the Hoffman basis is a canonical normal form, so equality of MZV expressions is decidable by reducing both sides. The datamine (arXiv 0907.2557) reached weight 22; what changes is that no hidden relation can exist in any weight. An effective reduction algorithm is still needed [UNCERTAIN on complexity]. Kontsevich-Zagier in general remains open.
- Leopoldt and Gross-Kuz'min, every field and prime: Lean statements exist; whether they are the conjectures or reformulations needs a human reading. Downstream: Colmez's equivalence gives a simple pole of the p-adic Dedekind zeta at s = 1 for totally real fields; independent Z_p-extensions number r2 + 1 (standard, no source opened) [UNCERTAIN]; Gross's leading-term formula is paper-only.
- Mumford-Tate: paper-only, as is its 125-page monodromy input. If accepted: algebraic Sato-Tate for all abelian varieties over number fields, and Hodge and Tate become equivalent for them. Neither Hodge nor Tate is thereby proved.
- Still open regardless: irrationality of Euler's gamma (Schanuel is silent; my inference); transcendence of Catalan's G (family 005 of 24 Sep 2026 has Catalan.lean for irrationality only; Declic reported "Catalan" absent from formalization.yaml).

## 5. Novelty check: what has already been published or posted about these implications since the announcements

Found: Scientific American (12 Dec; Pasten, Loeffler, Harris); OfficeChai (13 Dec; calls the odd zeta paper "one of the better-checked results"); CellCog (12-13 Dec; "none found" for outside checks); Sulat (13 Dec); a 73-comment Hacker News thread (decidability versus feasibility, PR skepticism); Wikipedia edits. An HN comment alleges the tensor geometry overlaps Bryant-Tupper "diversity theory" [UNCERTAIN].

Not found: any treatment of Feynman-amplitude consequences, MZV normal forms, Iwasawa-theoretic consequences of Leopoldt, Sato-Tate consequences of Mumford-Tate, or a list of conditional theorems that lose their hypothesis. Gap: no trust-layered dependency map from Lean statements to published conditional theorems exists.

## 6. Candidate publishable contributions

1. "Trust layering in AI-generated mathematics: a dependency audit of OpenAI family 382." Target: Research Policy or Technology Analysis and Strategic Management, with an arXiv math.HO preprint. Method: enumerate the conditional theorems of section 3, classify each by trust level, document the Lean-statement-to-paper mapping. Feasibility: high, 4-8 weeks.
2. "A provably correct normal form for multiple zeta values: from the Hoffman basis to a decision procedure." Target: ISSAC 2027 short paper or ACM Communications in Computer Algebra. Prototype a reducer cross-validated against the datamine. Feasibility: medium, 2-3 months; requires reading HoffmanBasis.lean.
3. "Who verifies the verifier: statement matching as the bottleneck of formal AI mathematics." Target: AI and Society. Case study: October 2026 incidents (three retractions, weaker formalizations) versus family 382. Feasibility: high, 4-6 weeks.

## 7. Risks and caveats

A Lean check proves the encoded statement, not the paper's claim; October 2026 produced formalizations weaker than claims and three same-day retractions. "p-adic Schanuel on the disk" may be narrower than Nelson's Conjecture 3.1. The Leopoldt and Gross-Kuz'min Lean statements may be reformulations. Mumford-Tate and its monodromy input have no formal check. No named expert has endorsed the mathematics; the quoted number theorists are cautious or skeptical. Wikipedia already cites the claim, so circular sourcing is a danger. Every implication in section 4 is conditional on acceptance.

## 8. Sources

- https://github.com/openai/math (README via raw)
- https://raw.githubusercontent.com/openai/math/refs/heads/main/CONTENTS.md
- https://raw.githubusercontent.com/openai/math/refs/heads/main/lean/docs/382.md
- https://raw.githubusercontent.com/openai/math/refs/heads/main/lean/docs/005.md
- https://www.scientificamerican.com/article/math-war-erupts-as-openai-undercuts-anthropic-proof-claims/
- https://officechai.com/ai/beyond-riemann-and-abc-openai-also-claims-%CE%B65-is-irrational-and-proofs-of-the-mumford-tate-leopoldt-and-bombieri-lang-conjectures/
- https://cellcog.ai/blog/openai-abc-riemann-proofs/
- https://news.sulat.com/2026/12/13/openai-math-repository/
- https://hn.today/s/openai-claims-a-proof-of-schanuels-conjecture-pdf
- https://news.ycombinator.com/item?id=50868282 (seen in search results)
- https://en.wikipedia.org/wiki/Schanuel%27s_conjecture
- https://en.wikipedia.org/wiki/Leopoldt%27s_conjecture
- https://en.wikipedia.org/wiki/Mumford%E2%80%93Tate_group
- https://en.wikipedia.org/wiki/Ring_of_periods
- https://en.wikipedia.org/wiki/Catalan%27s_constant
- https://en.wikipedia.org/wiki/Euler%27s_constant
- https://en.wikipedia.org/wiki/OpenAI_bulk_release_of_mathematical_papers
- https://ar5iv.labs.arxiv.org/html/1407.5165 (Brown, Motivic periods and P^1 minus three points)
- https://arxiv.org/abs/1102.1312 (Brown, Mixed Tate motives over Z; seen in search results)
- https://ar5iv.labs.arxiv.org/html/1308.4637 (Nelson)
- https://arxiv.org/abs/2303.02037 (Dasgupta)
- https://arxiv.org/abs/2408.08178 (Dasgupta-Kakde)
- https://arxiv.org/abs/1905.04086 (Cantoral-Farfan, Commelin)
- https://arxiv.org/abs/1602.08354 (Cantoral-Farfan survey)
- https://arxiv.org/abs/2603.08365 (Berarducci, Gallinaro)
- https://arxiv.org/abs/2612.03572 (Wei, Wei)
- https://arxiv.org/abs/0907.2557 (Bluemlein, Broadhurst, Vermaseren, MZV datamine)
- https://arxiv.org/abs/1603.04289 (Panzer, Schnetz)
- https://arxiv.org/abs/1512.06409 (Brown, IHES notes)
- https://arxiv.org/abs/2511.19992 (Kardos, Moch, Schnetz, HyperFORM)
- https://mathnet.ru/eng/rm427 (Zudilin 2001; seen in search results)
- https://www.declic.media/en/news/openai-722-manuscrits-maths-preuves-formalisees/ (seen in search results)
- https://arxiv.org/abs/2201.08203 (rank of Leopoldt's and Gross's regulator maps; seen in search results)
