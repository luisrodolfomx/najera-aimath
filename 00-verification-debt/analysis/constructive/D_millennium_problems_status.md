# Status map of the seven Clay Millennium Prize Problems as of 13 December 2026

Method. Every dated claim was checked on 13 Dec 2026 against pages I opened (section 12); secondary-only items are flagged. "Kernel-checked" means a Lean proof replayed against a stated challenge file; it says nothing about whether that file captures the informal theorem. My training data ends in June 2026, so nothing here rests on memory.

## 1. Summary table

| Problem | Claimed? | By whom (date) | Verified how | Expert consensus | Distance to prize |
|---|---|---|---|---|---|
| Riemann hypothesis | Yes: RH, GRH (Dirichlet), ERH (Dedekind zeta) | Alpöge with Claude (20 Nov); OpenAI model, family 384 (12 Dec) | Lean, standard axioms; Lean FRO + Mathlib certification 21 Nov; rebuilds by Sutherland, Rubinstein; OpenAI library replayed on an MIT page 12 Dec | Formal correctness broadly accepted; no human-readable proof; Nielsen objection disputed | No Qualifying Outlet yet; earliest award about 2029 |
| P versus NP | No | Adjacent only: ETH refuted (OpenAI, Anthropic, 26 Oct); VP ≠ VNP (both, 23 Nov) | Lean, both labs | Fortnow: "far out of reach for man or machine" | Open |
| Navier–Stokes | Blow-up with forcing (OpenAI, 8 Sep, statements C, D); without forcing (Buckmaster, Alpöge, 20 Nov) | OpenAI; Buckmaster and Alpöge with Claude and OpenAI models | OpenAI: Lean via GPT-6 Astra, prose and Lean diverge (Bastounis et al.); B–A: partial Lean, numerical certificate unreleased | Forced case does not reach A, B; unforced case unconfirmed | OpenAI disclaims prize; CMI "unhurried" |
| Yang–Mills | Existence only | OpenAI (26 Oct; Lean 10 Nov); Sussman, Alpöge with Claude (9 Nov; Lean 20 Nov) | Lean; Shepherding Committee (Douglas, Gross, Jaffe, Klebanov, Nekrasov) | Short-distance control praised; long-distance uniqueness and mass gap missing | Far |
| Hodge | CM abelian varieties (032); Milne rationality (001) | OpenAI (30 Sep; Lean 26 Oct) | Lean for CM result; three related manuscripts withdrawn 7 Oct | Unrefereed | Far |
| Birch and Swinnerton-Dyer | Full BSD formula when some p-power Selmer corank is 0 or 1; density-one twists | OpenAI, families 002, 006 (23 Sep to 7 Oct) | No Lean marker seen | Unrefereed; no expert assessment found | Far |
| Poincaré (3-dim.) | Solved | Perelman 2003; prize 2010, declined | Peer review | Settled | Awarded |
| Smooth 4-dim. Poincaré (not a Clay problem) | Claimed false | OpenAI, family 381 (4 Dec) | Lean `smooth_dimension_four_false`; third-party build 5 Dec | Review pending | Not eligible |

## 2. Riemann hypothesis

(i) Claims. On 20 Nov Levent Alpöge released a Lean library of about 17.4 million lines (175,187 modules) proving Mathlib's `RiemannHypothesis` and GRH for Dirichlet L-functions, found "together with Claude". Luke Sernau (Anthropic) released a 76,000-line rewrite on 25 Nov. On 7 Dec Alpöge posted 41 Lean statement files (ERH for every number field, Dedekind's conjecture, Artin holomorphy, abc, Vojta), each ending in `sorry`, proofs promised. On 12 Dec OpenAI added family 384, a 145-page manuscript on ERH for Dedekind zeta functions with a 199,784-line Lean library. Earlier partials: Alpöge–Furman (Anthropic `zeta23`, Aug) put more than two thirds of zeros on the line; OpenAI's October release claimed zero-free regions (11/12 per the README, 7/8 per Wikipedia).

(ii) Verification. Lean FRO and the Mathlib Initiative, 21 Nov: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct", via `comparator` and `con-leche --compare` on an inert export. Sutherland's page: all modules compile; the five headline theorems use only `propext`, `Classical.choice`, `Quot.sound`; Dedekind, Hecke and automorphic cases were not checked there. Rubinstein replayed 1,484,729 declarations with nanoda. For OpenAI's library an anonymous MIT page (12 Dec, 21:00 UTC) reports comparator "Your solution is okay!" and 2,008 of 2,008 modules accepted by two kernels, with the RH challenge using Mathlib's type; it warns that the ERH statement quantifies over continuations of the Dedekind series. The brief's note that Rubinstein re-ran these checks appears in one secondary source only. Informal side: no journal paper exists; Rubinstein's outline documents reduce RH to unproved hypotheses that "rest on the formal proof".

(iii) Experts. Tao: the proof "appears to use the full power of modern developments on the Langlands program and arithmetic geometry". Maynard: "a historic milestone" if correct. Sarnak warned about monopolization by AI companies; Granville and Radziwill criticized the lack of human understanding. J. L. Nielsen (PhilArchive) argues the predicate `anyGeometry` is always True and appears 118 times in 24 files, so the proof is invalid; Schiller's audit (arXiv 2611.37492, 27 Nov) confirms the predicate sits in the dependency closure, argues this does not invalidate a kernel-accepted derivation, and adds that the audit "is not a certification of the claimed proof". On OpenAI's manuscript, Loeffler: "It really doesn't seem to use any of the methods of contemporary number theory at all."

(iv) Distance. If the challenge files mean what they appear to mean, the mathematics is settled and the remaining gap is explanatory. (vi) Method: Wikipedia and Croatian lecture notes describe a "descendant" of Stepanov's finite-field method, with multiplicity replaced by a chain of about √X theta lifts between unitary groups, plus Arakelov theory, Bost's slope inequality and Siegel–Weil. OpenAI's route uses "arithmetic tensor geometry", a December outgrowth of its November "Euclidean tensor geometry" (family 379). Transfer prospects: section 9.

## 3. P versus NP

(i) Nobody has claimed P = NP or P ≠ NP. Adjacent results: OpenAI's "The Exponential Time Hypothesis is False" (26 Oct) and Anthropic's `eth/` Lean project (k-CNF counting in 2^{O(min{k²n log log n/√log n, km/√log m})} steps); VP ≠ VNP by Anthropic (70 pages, Lean, 23 Nov) and OpenAI (obtained 6 Nov, posted 23 Nov). Aaronson reports lower bounds exp(Ω(log^{4/3} n)) and exp(Ω(log^{5/4} n)), far below the expected exponential ones.

(ii) Anthropic's CI checks `lake build`, no `sorry` outside statement files, and Palomar's comparator; no human audit of VP ≠ VNP is reported. Impagliazzo, Paturi and Ryan Williams announced an ETH review.

(iii) Fortnow (24 Nov): the year's most important complexity result, yet "settling the P v NP question remains far out of reach for man or machine"; (3 Dec) "don't hold your breath". Aaronson's P ≠ NP confidence went 97% to 95% after ETH, then 96%; he wrote that a proof "is not far".

(iv) VP ≠ VNP does not imply its Boolean analogue. Rule 5(b) accepts a resolution in either direction.

## 4. Navier–Stokes existence and smoothness

(i) OpenAI, 8 Sep: a smooth fluid at rest under "a smooth force applied to it" develops a singularity; the page says this "resolves the Navier–Stokes Millennium Prize problem by establishing statement 'C' (and also 'D')" and also "We do not intend to claim the Millennium Prize for this result." Buckmaster and Alpöge posted forced Euler, Boussinesq and porous-medium blow-up the same day; OpenAI "recognize[s] the priority of their work on forced Euler". On 20 Nov Buckmaster and Alpöge posted a 79-page unforced Navier–Stokes blow-up, which would negate A and B.

(ii) OpenAI: "Lean formalization and verification took an additional 17 hours via GPT-6 Astra". Bastounis, Circelli and Hansen (arXiv 2610.08144, 6 Oct) find the Lean proof "does not correspond to the NL proof" (four extra derivatives in prose, five in Lean); Science notes this does not show the result is wrong. The B–A Lean README: "The formal statement stops at a weak profile", the formalization "contains no data", the interval-arithmetic verification is "not part of the formalization", and the Lean proofs do not follow the paper's.

(iii) Constantin, Ignatova and Vicol (17 Sep) argue OpenAI's method does not extend to real-analytic forcing, hence misses A and B. Buckmaster: "I don't think they've done their sort of due diligence at all." Twenty-eight Fields Medalists (11 Sep) warned against treating open problems as benchmarks. Wikipedia: the unforced result "has not been confirmed yet".

(iv) The forced result addresses the literal text of C and D, which allow a force; how CMI reads that is the institutional question. The unforced claim matches the problem's intent and is unverified. (v) CMI, 11 Sep: the problem "has apparently been settled"; "The process is deliberately unhurried".

## 5. Yang–Mills existence and mass gap

(i) OpenAI announced on 26 Oct that a model constructed pure Yang–Mills theory in four dimensions; a Shepherding Committee released the Lean code on 10 Nov (`yang-mills-group/OpenAI-YM-20261028`) and an English write-up on 25 Nov. Sussman and Alpöge, with Claude, posted a 1,400-page construction on 9 Nov and a Lean version on 20 Nov. OpenAI's 6 Oct release included a sigma model with a mass gap, a simpler theory.

(ii) Repository README: `YangMills.jointExistence` yields Wightman properties W0–W3; "A positive mass gap ... [is] outside its scope"; "The standalone Comparator executable was not run"; 100,168 of 250,319 declarations replayed. The committee (third statement 9 Nov) reportedly said it did not yet fully understand the proof.

(iii) Quanta, 9 Dec: Imbrie calls the short-distance result a "huge accomplishment" and the long-distance part "a bit of a cop-out"; Bauerschmidt: "really only scratching the surface".

(iv) Both constructions fix unique limits at short distances only; the prize requires the axioms plus a positive gap, which nobody claims.

## 6. Hodge conjecture

(i) OpenAI family 032, "The rational Hodge conjecture for CM abelian varieties" (30 Sep; Lean added 26 Oct, namespaces fixed 29 Oct), and family 001, Milne's rationality conjecture (23 Sep). Withdrawn 7 Oct "because a sign error invalidates a stabilization-trace cancellation argument": "Algebraicity of Weil classes on split abelian eightfolds", "Algebraicity of Kuga–Satake Correspondences for K3 Surfaces", "The rational Hodge conjecture for products of K3 surfaces".

(ii) The CM result is the only Hodge item with a Lean file (the community index I opened showed no marker, probably stale); the withdrawn trio had none. I found no published check that the Lean statement matches the paper.

(iii) Lekili and Sheridan (7 Dec): the withdrawn arguments used homological mirror symmetry and misread the sign convention in Ekholm–Eliashberg–Murphy–Smith; the single positive self-intersection point "destroys their argument". Milne reportedly wrote that OpenAI's results "prove my contention" (secondary).

(iv) CM abelian varieties are a thin slice; general abelian varieties, let alone arbitrary smooth projective varieties, remain open.

## 7. Birch and Swinnerton-Dyer

(i) Family 002: "Exact Birch–Swinnerton-Dyer Formula from Low Selmer Corank" (3 Oct, 94 pp.) claims the full leading-term formula, with no hypotheses on reduction, torsion, isogenies, CM or residual images, for every E/Q whose q^∞-Selmer corank is 0 or 1 at some prime q, with Ш finite; "The Selmer converse for elliptic curves at every prime" (24 Sep). Family 006: Goldfeld's density conjecture (analytic ranks 0 and 1 each of density 1/2 in every twist family) and mean analytic rank 1/2. Together these give full BSD for a density-one set of twists; that wording is a corollary rather than a manuscript title.

(ii) No Lean marker seen; the anaxia-research tracker lists all as "not refereed". (iii) No named expert assessment surfaced. (iv) The Clay statement asks rank = ord_{s=1} L for all E/Q. Human results (Gross–Zagier, Kolyvagin, Skinner–Urban, Jetchev–Skinner–Wan) cover analytic rank ≤ 1 under hypotheses; the AI claims drop hypotheses and add the formula, while rank ≥ 2 stays untouched.

## 8. Poincaré conjecture and the smooth 4-dimensional case

Perelman proved the 3-dimensional conjecture (2003); the prize was offered in 2010 and declined; CMI lists it as the only solved problem. On 4 Dec OpenAI added family 381 (six manuscripts; lead paper 177 pages) claiming infinitely many exotic 4-spheres via Khovanov homology, which would falsify the smooth 4-dimensional Poincaré conjecture. The Lean theorem `smooth_dimension_four_false` (merged 5 Dec, commit `231fff3d84`) proves existence of one smooth manifold homotopy-equivalent and not diffeomorphic to S⁴, using torus fillings and a nonabelian monopole count; infinitude and the Yamabe invariant are unformalized. Is It Solved rebuilt it on 5 Dec with standard axioms. Manolescu's reaction is reported via Nature (secondary). Rule 5(d): a paper that does not address the official question "will not be considered", so no prize route exists.

## 9. Clay rules and the AI authorship question

The 26 Sep 2018 rules (PDF read in full) require all of: publication "by a Qualifying Outlet" (refereed, named editorial board, published refereeing process, MathSciNet listing; relaxable under 6(f) on expert advice); "at least two (2) years" since that publication; "general acceptance in the global mathematics community"; and a satisfactory answer to the official description. CMI "will not accept Proposed Solutions submitted directly" and "will not consider supplementary material" (6d), which matters for 17-million-line archives. Evaluation has two sequential stages: community acceptance (survival of "rigorous examination ... for a minimum of two (2) years"), then "a special advisory committee ... of no fewer than three (3) members, at least two of which are experts". Awards: "no Prize", "one person", or a prize "divided among multiple solvers of a Problem or their heirs"; CMI "will pay special attention to the question of whether a Prize solution depends crucially on insights published prior". "Person" is undefined; "heirs" implies natural persons, so an AI system or a lab is no obvious recipient, and Alpöge is the only plausible named awardee for RH. CMI since Oct: 2 Dec podcast with Bridson; 4 Dec update calling Alpöge's announcement a moment of enormous historic significance, the path to human understanding arduous, and the rules older than formal verification while their principles hold. Bridson to the BBC (2 Dec): "The rules of the prize were drawn up in a pre-AI era"; nothing decided. Earliest conceivable RH award: 2029, given a 2027 journal publication.

Transfer of the new tools (task item vi). Alpöge's theta-lift descendant of Stepanov and OpenAI's arithmetic tensor geometry both exploit discrete arithmetic structure (lattices, heights, automorphic lifts, tensor rank). Navier–Stokes has none; its remaining work is analytic (stability of a blow-up profile, interval-arithmetic certificates), where AI contributes through formalization and computer-assisted proof. Yang–Mills needs infrared renormalization-group control of a measure; neither toolkit touches long-distance uniqueness. P vs NP is the partial exception: Euclidean tensor geometry already produced the algebraic lower bounds of family 379, so tensor methods plausibly extend VP/VNP-type bounds, yet Boolean separations face relativization, natural proofs, algebrization and the algebraic-to-Boolean gap Fortnow stresses. Assessment: low plausibility for Navier–Stokes and Yang–Mills, moderate for algebraic complexity, low for P vs NP itself. Uncertainty is high because neither toolkit has a human-readable exposition.

## 10. Novelty check

Maps found: Wikipedia's "Millennium Prize Problems" and "List of mathematical discoveries made with artificial intelligence" (tables, no rules analysis, no Hodge or BSD entries); Papex (15 Oct, updated 25 Nov; good on rules and statements A–D, thin elsewhere, promotional ending); kingy.ai (11 Sep, updated 25 Nov; omits 4-dim. Poincaré, BSD corank, Hodge CM); FourWeekMBA (commercial). Fukui (arXiv 2611.38553) and Liu (arXiv 2611.29811) are essays. No Notices of the AMS or SIAM News piece surfaced; print or paywalled items may exist. No scholarly map combines primary verification pages, the rules text and partial-result distances.

## 11. Publishable contribution

Title: "Seven problems, three kinds of evidence: the Millennium Prize Problems after the 2026 AI claims". Venue: Notices of the AMS (feature, about 3,500 words, table as a dated artifact); alternatives: SIAM News for a Navier–Stokes and Yang–Mills focus, or Minerva / Research Policy for the prize-institution and machine-authorship angle. Feasibility in 1–3 months: high for Notices if dated to a fixed cutoff with a reproducibility appendix (challenge files, kernels, comparator runs); the main risk is churn, since Alpöge's 41 proofs and CMI decisions may land mid-review; a living table in a public repository would absorb it.

## 12. Sources (opened or seen on 13 Dec 2026)

- https://github.com/openai/math ; https://github.com/openai/math/blob/main/history.md ; https://github.com/openai/math/blob/main/CONTENTS.md
- https://github.com/anthropics/formal-math
- https://www.claymath.org/millennium-problems/ ; https://www.claymath.org/millennium-problems/rules/ ; https://www.claymath.org/wp-content/uploads/2022/03/millennium_prize_rules_0.pdf ; https://www.claymath.org/news/ ; https://www.claymath.org/news/millennium-prize-problems-update/ ; https://www.claymath.org/news/navier-stokes-announcement/ ; https://www.claymath.org/news/podcast-interview-what-next-for-the-millennium-prizes/
- https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ ; https://math.mit.edu/~drew/grh/ ; https://math.mit.edu/~drew/erh/ ; https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ ; https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/
- https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis ; https://en.wikipedia.org/wiki/OpenAI_bulk_release_of_mathematical_papers ; https://en.wikipedia.org/wiki/Millennium_Prize_Problems ; https://en.wikipedia.org/wiki/Navier%E2%80%93Stokes_existence_and_smoothness ; https://en.wikipedia.org/wiki/Yang%E2%80%93Mills_existence_and_mass_gap ; https://en.wikipedia.org/wiki/List_of_mathematical_discoveries_made_with_artificial_intelligence
- https://openai.com/index/navier-stokes-solution/ ; https://rits.shanghai.nyu.edu/ai/openai-navier-stokes-proof-credit-dispute/ ; https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/README.md ; https://arxiv.org/abs/2610.08144
- https://github.com/yang-mills-group/OpenAI-YM-20261028 ; https://www.quantamagazine.org/ai-comes-for-quantum-field-theory-partially-solving-yang-mills-millennium-problem-20261209/ ; https://mlq.ai/news/openai-and-anthropic-ai-models-partially-solve-yang-mills-physics-problem/
- https://www.quantamagazine.org/the-ai-avalanche-continues-to-sweep-over-math-20261211/ ; https://www.scientificamerican.com/article/math-war-erupts-as-openai-undercuts-anthropic-proof-claims/ ; https://cryptoslate.com/openais-proof-against-a-major-four-dimensional-math-conjecture-passes-independent-verification/
- https://proofsandprompts.com/2026/12/07/on-the-openai-retractions/ ; https://kisonecat.github.io/openai-math/all.html ; https://github.com/anaxia-research/The-Birch-and-Swinnerton-Dyer-BSD-conjecture/blob/main/literature/11_unrefereed_claims_2026.md
- https://arxiv.org/abs/2611.37492 ; https://philarchive.org/archive/NIEIOT-2v6 ; https://github.com/sounkou-bioinfo/rh-claude-alpoge-graphs ; https://arxiv.org/abs/2611.38553 ; https://arxiv.org/abs/2611.29811
- https://blog.computationalcomplexity.org/ ; https://scottaaronson.blog/ ; https://www.pmf.unizg.hr/_news/82685/grh.pdf
- https://xenospectrum.com/en/clay-institute-riemann-proof-prize-rules/ ; https://ai-tldr.dev/releases/openai-math-erh-lean-checks-pass/ ; https://papex.org/blog/has-ai-solved-a-millennium-prize-problem ; https://kingy.ai/millennium-prize-problems-ai/ (secondary)
