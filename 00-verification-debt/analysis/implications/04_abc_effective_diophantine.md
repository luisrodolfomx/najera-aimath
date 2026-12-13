# 04. Effective abc, Vojta, Bombieri–Lang and Zilber–Pink: consequences for algorithms, logic and number theory

Evidence memo, 13 December 2026. Uncertain statements are marked [uncertain].

## 1. Scope

What changes for algorithms, logic and Diophantine number theory if the 12 December 2026 OpenAI manuscripts (abc, Vojta/strong Bombieri–Lang, effective Zilber–Pink) are correct, kept separate from Levent Alpöge's 7 December announcement (Lean statements only). Covered: the classical conditional literature, the computational meaning of the constants, Mochizuki/IUT, and the publication gap.

## 2. The claimed results and their verification status as of 13 Dec 2026

OpenAI (papers dated 11 Dec, posted 12 Dec, author "OpenAI", unnamed internal model, no human review):

- abc, Theorem A: for real ε > 0 and N = 1 + ⌈1/ε⌉, every coprime a + b = c satisfies c ≤ max{tow₆(10¹⁵N), rad(abc)^(1+ε)}, tow being iterated powers of 2. For rational ε the least K_ε is primitive-recursively computable.
- Theorem D: at most exp(exp(exp(C/η))) dyadic height ranges contain a triple with rad(abc) ≤ c^{1−η}, C = 10¹².
- Theorems B and C (binary forms and marked curves over number fields of bounded degree) give abc over every fixed number field; "We do not claim effective error constants in these two theorems."
- Vojta paper, Theorem A: for points of degree ≤ r, an algorithm computes a proper closed exceptional set and an additive constant; "We give no bound for the running time." Corollary 1.1 gives abc with computable C'(η). Theorem C (strong Bombieri–Lang) is explicitly ineffective: "neither an algorithm to compute E(X,D) nor effective finiteness on its complement."
- Zilber–Pink: computable degree bound on optimal subvarieties and an algorithm listing them.

Lean status. `lean/docs/383.md` lists Lean files for abc (classical, effective, higher abc over `NumberField`, four-term exception), Vojta and Zilber–Pink; repo-wide about 42% of top-line results are formalized and "Some of the unformalized results could have issues." An independent re-check at math.mit.edu/~drew/abc/ (21:39 UTC 12 Dec; Wikipedia attributes it to Andrew Sutherland) rebuilt commit 0a7d702ba75d (1,189 modules, 248,201 lines) with lean4lean replay and Comparator: the three abc challenges pass; `MinimalFourTermException` fails Comparator on an auxiliary proof term; all 11 theorems use only the three standard axioms. The page calls statement faithfulness "a separate question, not settled by these checks." This contradicts the shared-context line that no outside party had re-run the abc Lean files. [uncertain: a secondary source says the Lean `EffectiveABC` cutoff differs in form from the paper's tow₆ display; a HN comment quoting Zulip says "abc and vojta both fail v4.36.0 lake comparator", conflicting with the MIT page.]

Alpöge: 41 Lean 4 files, 7,424 lines, every proof `sorry`; 33 give constants explicitly (Rubinstein: "Nothing on this page is evidence that the statements are true"). OpenAI cites the archive: "The present work makes no claims of priority."

## 3. Known conditional results that depended on them

| Result | Hypothesis actually used | Source |
|---|---|---|
| Mordell/Faltings via Belyi maps; effective abc gives effective height bounds | abc over number fields, bounded degree | Elkies 1991; OpenAI abc §1.4 [uncertain: Elkies PDF is an unreadable scan] |
| Roth with ε replaced by κ(log q)^{−1/2}(log log q)^{−1}; truncated Vojta for fixed curves | abc over number fields | Bombieri 1994; van Frankenhuijsen 1999, 2002 |
| Effective Siegel, explicit in the places | abc over a fixed number field | Surroca 2004 |
| No Siegel zeros for L(s, (−d/·)) | uniform abc over number fields, explicit in the discriminant | Granville–Stark 2000 |
| Infinitely many non-Wieferich primes, every base | abc over Q | Silverman 1988 |
| Erdős–Woods: k = 3 up to finitely many exceptions; motivation: J. Robinson's question on defining arithmetic from successor and coprimality (Woods 1981) | abc over Q, even "some ε < 1" | Langevin 1993; Waldschmidt 2004 [uncertain: logic step reported secondhand] |
| Weak Hall \|x³ − y²\| ≥ C(ε) max^{1/6−ε}; strong Hall (no ε) does NOT follow | abc over Q | Hall 1971; Langevin 1996 |
| FLT for n ≥ 6 from c < rad²; generally n ≤ 3(1+ε) + log K_ε / log c | explicit abc | Granville–Tucker 2002 |
| Fermat–Catalan finiteness (χ ≤ −1/42), Beal; fixed (p,q,r) unconditional | abc over Q | Darmon–Granville 1995 |
| Uniform bound B(g,K) on #C(K), genus ≥ 2 | strong Bombieri–Lang | Caporaso–Harris–Mazur 1997 (confirmed in OpenAI Vojta §1.4) |
| Nagell–Ljunggren, Goormaghtigh, Waring g(k) = I(k) | Baker's explicit c ≤ (6/5)R(log R)^ω/ω! | Baker 1998/2004; Laishram–Shorey |
| Unconditional today: log c ≪ r^{1/3}(log r)³ | Baker's method | Stewart–Yu 2001 |

## 4. What becomes unconditional and what does not

Assuming the OpenAI proofs stand (no human has read them):

Unconditional over Q with an explicit, tower-sized constant: Fermat–Catalan, Pillai, weak Hall, infinitely many non-Wieferich primes, Erdős–Woods with k = 3 up to explicitly bounded exceptions, Dąbrowski/Brocard, modified Szpiro. FLT follows only for exponents beyond a tower-type bound, far weaker than the 1.615·10¹⁴ of Mochizuki–Fesenko–Hoshi–Minamide–Porowski (Kodai 2022, resting on disputed IUT) and irrelevant next to Wiles.

Computability versus usability: K_ε is computable and the maximizing triples are listable, so finite searches become decision procedures in principle. In practice the first level of tow₆(10¹⁵N) has about 3·10¹⁴ decimal digits; no enumeration up to it is possible, nor up to Theorem D's triple exponential. Baker's ω-refined explicit form is not implied, so Laishram–Shorey applications stay conditional.

Over number fields: abc for each fixed field follows with ineffective constants (Theorem B); Vojta Corollary 1.1 makes the constant computable for bounded degree, with no running-time bound. Hence effective Mordell, Siegel and Roth-type bounds become computable in principle [uncertain: nobody has checked that those derivations transfer effectivity unchanged]. Granville–Stark needs explicit discriminant uniformity, which Theorem B lacks; the separate ERH manuscript would remove Siegel zeros directly if correct.

Not effective: strong Bombieri–Lang finiteness and the CHM bound B(g,K) (existence only, as the paper states). Nothing becomes unconditional from Alpöge's statement files.

Logic: Woods' definability program needs Erdős–Woods for a fixed k with all exceptions known. The new result bounds the exceptions without listing them, so the consequence holds in principle only [uncertain].

## 5. Novelty check

Already posted: (a) Zenodo 25134529 (M. V. Prizmic, 13 Dec, "produced with the assistance of Claude", not refereed) compiles OpenAI's modules and derives Fermat–Catalan, Pillai, weak Hall, non-Wieferich, Dąbrowski, Brocard and several Erdős problems in Lean, plus Artin via ERH; (b) `senamakel/conjectures-lean` PR #11 (26 Nov 2026) formalized abc ⇒ Silverman, powerful triples, Brocard conditionally; (c) Wikipedia's abc page notes the preprint and the MIT compile; (d) aggregators mention Fermat and Mordell generically. Hacker News (531 points, 495 comments) and Woit's thread discuss priority, definition faithfulness (Will Sawin: "the probability of the definition being wrong is essentially zero" for abc) and Bryant–Tupper attribution. [uncertain: no arXiv or Mathstodon sweep was possible.]

Gap: no document maps each classical corollary to the hypothesis form it needs (abc/Q, uniform abc/K, bounded-degree Vojta, Baker's ω-form), to what the 12 Dec theorems supply, and to usability (tower vs 10³⁰ vs Zhou's 400 under IUT). Erdős–Woods and its logic consequence, effective Mordell with the new constants, and the FLT exponent implied by Theorem A appear nowhere.

Mochizuki/IUT: OpenAI writes "Our proof is independent of that theory." Mochizuki's RIMS page shows no reaction (latest: 7 Dec talk slides; April 2026 "Formalization of IUT" slides). Woit deletes IUT comments as "junk". A machine-checked independent abc removes IUT's role as the sole route to abc while saying nothing about IUT's correctness. Two GitHub IUT-formalization repos make unverified claims [uncertain].

## 6. Candidate publishable contributions

1. "Checked, effective, usable: an effectivity ledger for the abc corollaries after December 2026." Target: Notices of the AMS (Communication) or arXiv math.NT/math.HO. Content: the §3 table with hypothesis forms, the FLT exponent from Theorem A, tower arithmetic, comparison with MFHMP 2022 and Zhou 2025, optional Lean file deriving Erdős–Woods (k = 3, bounded exceptions) from `ClassicalABC`. Feasibility: high, 4–8 weeks; Prizmic's files give a template.
2. "Distributed verification of AI-generated proofs: a provenance timeline of the abc claims, 7–13 Dec 2026." Target: Research Policy, Science and Public Policy or Minerva; arXiv cs.CY first. Content: actors (Alpöge statements, OpenAI release, MIT recheck within 11 hours, Zenodo downstream within 24 hours), what each artefact certifies, the statement-faithfulness bottleneck. Feasibility: high, 6–10 weeks; fits Technology Management and Innovation directly.
3. "From bounded search to decision procedures: tower-type constants and primitive-recursive optimality in machine-checked Diophantine bounds." Target: Computability in Europe or the journal Computability. Feasibility: medium; needs a logician co-author.

## 7. Risks and caveats

No mathematician has reviewed the 82-page and 113-page informal proofs; the repo withdrew three manuscripts on 7 Oct 2026 after a sign error. Lean checks certify challenge statements whose hand-made definitions in `SharpHigherABC` are unaudited; one challenge fails Comparator. Alpöge's proofs may appear and differ; priority disputes are live. Most press sources are AI-written aggregators with inconsistent dates. The Elkies scan and the Kodai abstract were unreadable to me; the Erdős–Woods logic statement comes from a survey.

## 8. Sources

- https://github.com/openai/math (README; history.md; CONTENTS.md; lean/docs/383.md; lean/OAI/NumberTheory/ABC/Main.lean)
- https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf (text extracted locally)
- https://raw.githubusercontent.com/openai/math/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf (text extracted locally)
- https://github.com/openai/math/tree/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026
- https://math.mit.edu/~drew/abc/
- https://zenodo.org/records/25134529
- https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/
- https://news.ycombinator.com/item?id=50867875
- https://www.math.columbia.edu/~woit/wordpress/?p=16037 and ?p=15277
- https://terrytao.wordpress.com/
- https://www.kurims.kyoto-u.ac.jp/~motizuki/news-english.html
- https://en.wikipedia.org/wiki/Abc_conjecture ; https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Woods_number ; https://en.wikipedia.org/wiki/Bombieri%E2%80%93Lang_conjecture
- https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/abcLahoreProceedings.pdf ; https://arxiv.org/pdf/math/0312440
- https://pazuki.perso.math.cnrs.fr/index_fichiers/Elkies91.pdf (scan, unread)
- https://wrap.warwick.ac.uk/165297 (Mochizuki et al., Kodai Math. J. 45 (2022) 175–236, DOI 10.2996/kmj45201)
- https://arxiv.org/pdf/2503.14510 (Zhou 2025, seen in search)
- https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0012-7094-01-10815-6.pdf (Stewart–Yu 2001, seen in search)
- https://github.com/senamakel/conjectures-lean/pull/11
- https://redreamality.com/blog/abc-conjecture-openai-preprint-lean-check/ ; https://cellcog.ai/blog/openai-abc-riemann-proofs/ ; https://magica.com/news/openai-abc-conjecture-proof-machine-checks ; https://ai-tldr.dev/releases/openai-math-abc-conjecture/ ; https://letsdatascience.com/news/openai-posts-unreviewed-manuscript-claiming-proof-of-abc-con-d93fa8be (secondary)
