# Memo 03. Schanuel's conjecture: consequences for decidability, formal verification, SMT and computer algebra

Evidence memo, 13 December 2026. Markers: [VERIFIED] = source opened; [REPORTED] = seen only in search snippets or press; [BACKGROUND] = prior knowledge, not re-verified online (search budget ran out twice).

## 1. Scope

Which algorithmic results in logic, verification and symbolic computation were conditional on Schanuel's conjecture, which variant each needs (real, complex, p-adic, or the "weak" effective form), which part was conditional (termination, correctness, or both), and what changes if the OpenAI manuscript of 11 December 2026 is correct. Baseline: Karimov, Nieuwveld, Ouaknine, Vahanwala and Worrell, "Algorithmic Applications of Schanuel's Conjecture" (2025) [VERIFIED, read in full].

## 2. The claimed results and their verification status (13 Dec 2026)

- Manuscript "Schanuel's conjecture" (dated 9 Dec, folder `Schanuels-conjecture-December-11-2026`, family 382) [VERIFIED, PDF read]. Theorem 1.1 is complex Schanuel: trdeg Q(z, e^z) >= rk_Q z. Corollaries: algebraic independence of e, pi, log pi, e^pi, pi^e (1.2); logarithms of algebraic numbers and four exponentials (1.3); decidability of Th(R, <, +, ., exp) (1.4). The argument rests on the companion informal preprint "Monodromy and algebraic relations among periods", not formalized.
- Corollary 1.4 is derived through Berarducci and Gallinaro, arXiv:2603.08365v3 (complete recursive axiomatization under real Schanuel), itself an unreviewed 2026 preprint; Macintyre–Wilkie 1996 is cited alongside [VERIFIED]. Real Schanuel follows by restricting Theorem 1.1 to real tuples.
- Lean scope per OpenAI's `lean/docs/382.md` [VERIFIED]: Lean proves Schanuel over C and "on the open disk of convergence of the p-adic exponential" for every p, four exponentials, e and pi, odd zeta values, Leopoldt and Gross–Kuz'min. Explicitly not covered: "decidability of the real exponential field", the monodromy theorem, Mumford–Tate, general tensor bounds.
- Independent replay at math.mit.edu/~drew/schanuel/ (unsigned, 12 Dec) [VERIFIED]: 14 theorems, 5,993 modules, 1.41 M lines above Mathlib; build clean; standard axioms only; export-level checkers pass; per-module kernel replays incomplete (1,896 and 1,177 of 5,993, out of memory). Whether formal statements match the papers is "a separate question".
- README: ~42% of top-line results formalized; "Some of the unformalized results could have issues" [VERIFIED]. No human review of the informal proof found.
- Alpöge (7 Dec): 41 statement-only Lean files, every proof `sorry`; `SkolemProblem.lean` asserts decidability of Skolem with a computable bound; `SkolemPositivity.lean` covers further positivity cases; no file touches Schanuel or exponential fields (per Rubinstein) [VERIFIED]. A route to Skolem unrelated to Schanuel.

## 3. Known conditional results (hypothesis; conditional part; citation)

First-order theories
- Th(R_exp) decidable: real Schanuel; termination only; equivalent to "weak Schanuel" (an effective bound eta for nonsingular roots of exponential systems). Macintyre–Wilkie 1996; Wilkie 1997 [VERIFIED via survey and Wikipedia].
- T_el = R with exp and sin, cos restricted to [0, n]: unpublished Macintyre–Wilkie result; the survey "believes" it needs complex Schanuel for termination only [VERIFIED].
- Th(Z_p, p-adic exp): p-adic Schanuel (Mariaule 2013) [VERIFIED via survey].
- Existential Presburger arithmetic with sine: Schanuel for correctness and termination (Blanchard–Hieronymi 2024) [VERIFIED via survey].

Computer algebra
- Richardson, "How to Recognize Zero", J. Symbolic Comput. 24(6) 1997: zero test for elementary numbers over C; correctness unconditional, termination needs complex Schanuel [VERIFIED via survey and Chow].
- Chow 1998/99, "What is a closed-form number?": Schanuel implies the real root of x + e^x = 0 and the roots of 2x^5 - 10x + 5 are not EL numbers, so "closed-form algebraic" coincides with solvable by radicals [VERIFIED, PDF read].
- Risch constant problem [BACKGROUND]; the manuscript cites Jaoui–Kirby 2025, not read.

Discrete dynamics and automata
- Skolem for simple LRS: termination needs the Skolem conjecture and p-adic Schanuel; certificates make the output unconditional (Bilu et al., MFCS 2022) [VERIFIED].
- R_exp-definable invariants for linear loops with R_exp targets: via Th(R_exp); unconditional for semialgebraic targets (Almagor et al., ICALP 2018) [VERIFIED].
- MSO of (N, <, a_1^N, ..., a_d^N) for d >= 3; hypergeometric membership (Kenison 2024); containment for finitely ambiguous probabilistic automata; big-O for bounded languages: all via Th(R_exp), termination only; for big-O Schanuel "appears to play a necessary role" [VERIFIED via survey].

Continuous dynamics
- Bounded continuous Skolem (Chonev–Ouaknine–Worrell, ICALP 2016 / J. ACM 2023): the direct algorithm uses Schanuel for correctness and termination; the T_el,N route would be correctness-unconditional and relies on the unpublished proof. No complexity bound. Unbounded with one frequency, or two frequencies and simple roots, reduces to bounded; two or more frequencies in general is open and would imply computability of Diophantine-approximation types of all real algebraic numbers [VERIFIED].
- o-minimal invariants for continuous LDS with semialgebraic error sets: conditional; the variant omitting a bounded initial segment is unconditional (Almagor et al., ICALP 2020) [VERIFIED].
- Time-bounded reachability in CTMDPs: Schanuel via T_el,N; an unconditional procedure would yield unconditional bounded continuous Skolem (Majumdar, Salamati, Soudjani, ICALP 2020) [VERIFIED].
- Pseudo-Skolem and pseudo-orbit problems are decidable with no Schanuel hypothesis (D'Costa et al., MFCS 2021) [VERIFIED]; unaffected.

Hybrid systems, SMT, proof assistants
- o-minimal hybrid systems have finite bisimulations (Lafferriere, Pappas, Sastry 2000; Brihaye et al. 2004); computing them over R_exp needs decidability of Th(R_exp), hence real Schanuel [BACKGROUND].
- dReal is delta-complete for bounded SMT with transcendental functions and ODEs, unconditionally (Gao, Avigad, Clarke 2012) [VERIFIED]. Exact (delta = 0) decidability of existential NRA+exp exists only through Macintyre–Wilkie. MetiTarski, cvc5/MathSAT incremental linearization and Z3 are sound and incomplete for exp by design [BACKGROUND].
- Mathlib has Lindemann–Weierstrass (`Complex.linearIndependent_exp`), no Schanuel, no decision procedure for exp [VERIFIED]; Isabelle and Coq likewise [BACKGROUND].

## 4. What becomes unconditional and what does not

All of this is conditional on the unreviewed informal proof; "unconditional" means "no longer conditional on Schanuel".

Becomes unconditional (real or complex Schanuel suffices, complex is Lean-checked): decidability of Th(R_exp) and computability of weak-Schanuel's eta; Richardson's zero test terminates on every elementary number; Chow's Conjectures 1 and 2; every Th(R_exp)-routed result above; bounded continuous Skolem and CTMDP time-bounded reachability (the direct algorithm's correctness gap closes); T_el, if the unpublished Macintyre–Wilkie proof holds.

Partially: Skolem for simple LRS loses one of two hypotheses (p-adic Schanuel on the disk of convergence is Lean-checked) and still needs the Skolem conjecture. Whether that form matches Mariaule's hypothesis is unverified [UNCERTAIN].

Still open even granting Schanuel: unbounded continuous Skolem with two or more frequencies; general Skolem and Positivity for LRS (Alpöge's proofs withheld); any complexity bound (Macintyre–Wilkie is a dovetailed search; eta has no explicit bound); theories with unrestricted sine (undecidable). In Lean nothing about decidability is formalized: the kernel knows Schanuel and does not know Tarski's answer.

## 5. Novelty check

Searches on 13 Dec (extended mode, budget-limited) found: press items (officechai, mlq.ai, letsdatascience, i10x) repeating the abstract's Macintyre–Wilkie sentence and noting that decidability sits outside the Lean scope [REPORTED]; the HN thread 50869920, whose only computational remarks are a claim that the Android calculator's constructive reals rely on Schanuel (Boehm's PLDI 2020 abstract mentions "partial decision procedures", no Schanuel [UNCERTAIN]) and an unelaborated "cool algorithmic implication" [VERIFIED]. No MathOverflow, Lean Zulip or arXiv item on consequences for Skolem, SMT, CAS or proof assistants; nothing from the survey authors or solver and CAS teams.

Gaps relative to the survey: it omits hybrid systems, SMT solvers, proof assistants, Chow's closed-form numbers, the Risch constant problem, pseudo-orbits and the unbounded continuous Skolem frontier, and it predates both the Alpöge statements and the OpenAI claim. No one has published a result-by-result ledger of variant, conditional component and formal backing.

## 6. Candidate publishable contributions

1. "A verification ledger for Schanuel-conditional algorithms after December 2026": about 20 results with variant, conditional component, Lean status and open residue. Venue: ACM SIGLOG News or Bulletin of the EATCS. Feasibility: high, 4 to 6 weeks of desk work. Recommended.
2. "Decidable in principle, unchanged in practice": what exact decidability of NRA+exp gives SMT and CAS users (no bounds; delta-completeness was already unconditional). Venue: SMT Workshop 2027 or ISSAC poster. Feasibility: high, 2 months, with small dReal and Richardson-prototype experiments.
3. "Provenance of unconditionality": how machine-generated, partly kernel-checked proofs change the epistemic status of thirty years of conditional decision procedures. Venue: AI & Society or Minds and Machines. Feasibility: medium, 3 months.

## 7. Risks and caveats

- The decisive content is an informal AI-written preprint; Lean confirms the headline theorem relative to a statement whose correspondence to the paper is unreviewed; per-module replays are incomplete; three manuscripts were withdrawn in October for a sign error.
- Corollary 1.4 depends on a second unreviewed 2026 preprint; the classical Macintyre–Wilkie route avoids that dependency.
- Any publication must write "conditional on the 2026 claim"; decidability gives no complexity bounds, so claims of practical impact on solvers or CAS would be overreach.
- Priority is contested (Alpöge's Skolem statements; concurrent Berarducci–Gallinaro work).
- [BACKGROUND] items must be re-verified before submission; Springer and ScienceDirect pages could not be opened.

## 8. Sources

Opened: people.mpi-sws.org/~jnieuwve/Papers/algorithmic-schanuel25.pdf; github.com/openai/math (README); raw.githubusercontent.com/openai/math/refs/heads/main/CONTENTS.md; github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/README.md; raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf; raw.githubusercontent.com/openai/math/refs/heads/main/lean/docs/382.md; math.mit.edu/~drew/schanuel/; news.ycombinator.com/item?id=50869920; www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/; en.wikipedia.org/wiki/Tarski%27s_exponential_function_problem; en.wikipedia.org/wiki/Richardson%27s_theorem; arxiv.org/abs/1506.00695; arxiv.org/abs/math/9805045 (and PDF); arxiv.org/abs/2603.08365; arxiv.org/abs/2612.01938; arxiv.org/abs/2611.11404; arxiv.org/abs/1802.09263; arxiv.org/abs/2004.11661; arxiv.org/abs/1204.3513; drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2021.34; drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2020.133; drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2022.20; research.google/pubs/towards-an-api-for-the-real-numbers/; leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/Transcendental/Lindemann/Basic.html; magica.com/news/openai-schanuel-proof-claim-formal-checks.

Seen in search results only: officechai.com/ai/schanuels-conjecture-openai/; mlq.ai/news/openai-posts-claimed-proofs-of-schanuels-and-abc-conjectures/; letsdatascience.com/news/openai-posts-unreviewed-manuscript-claiming-proof-of-abc-con-d93fa8be; i10x.ai/news/openai-riemann-hypothesis-abc-conjecture-schanuel-proofs-lean-check; github.com/jaredec/todayinai/issues/162; link.springer.com/chapter/10.1007/978-3-031-97439-7_5 (not opened).
