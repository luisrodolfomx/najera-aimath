# 06. Consequences of ω = 9/4 for algebraic complexity, numerical linear algebra, ML and HPC

Evidence memo, 13 December 2026, checked against the sources in section 8. [unverified] marks what I could not confirm; [inference] marks my own deduction.

## 1. Scope

OpenAI's manuscript "The matrix multiplication exponent is nine fourths" (24 Nov 2026) claims ω = 9/4 over every field with a matching lower bound. It covers the model of computation, the results parameterized by ω, which lower-bound consequences follow, the tensor conjectures, GPU and machine-learning relevance, and the Fourier and integer-multiplication companions, separating Lean-verified, paper-only and exposition-confirmed claims.

## 2. The claimed results and their verification status as of 13 Dec 2026

**Model (intro.tex).** Formal arithmetic circuits over a field F: variable inputs, constants from F, gates that add, subtract, multiply, or divide by a nonzero rational function; outputs must equal the product entries as rational-function identities, also over finite fields; cost counts nonscalar gates.

**Paper-only claims.** For n ≥ 2, at least ⌈n^{9/4}/2⌉ nonscalar gates; geometric border rank at least n^{9/4}; asymptotic rank n^{9/4}; bilinear algorithms need ⌈n^{9/4}⌉ products; rectangular border rank at least max{ab, bc, ca, (abc)^{3/4}}, giving 1/2 ≤ α_F ≤ 2/3. Proof by contradiction: an exponent below 9/4 would compress tensor networks testing list distinctness below a volume bound priced with the companion "Euclidean geometry in the asymptotic spectrum of tensors"; a bilinearization lemma (factor 2) adds division and all fields.

**Lean-verified.** `ComparatorChallenges/MatrixExponent.lean` states, and `SpectralBooks/ExactExponent.lean` proves, over every field: `formalOmega F 1 1 1 = 9/4`, `formalAlpha F = 1/2`, and a closed rectangular formula, for division-free straight-line programs (add, sub, mul; binary gates cost 1) with correctness as an identity in `MvPolynomial`. The challenge file's `sorry` placeholders are the Comparator design [inference]. Daniel Weis reports building the library at commit 3344da5 with standard axioms only; nobody I found ran the Comparator.

**Not in Lean.** Division gates, the constant ⌈n^{9/4}/2⌉, the border-rank and bilinear statements, the geometry beyond the mean-width lemma. Two tensions: consequences.tex derives only α_F ∈ [1/2, 2/3] while lean/docs/107.md asserts α_F = 1/2 [equality argument not located]; and Sun (arXiv:2610.13971, math.GM) claims border rank ≤ 2^{2n+1} for 2^n×2^n, so 2^{17} at n = 256 against the paper's 2^{18}; one of the two is wrong.

**Upper bound, confirmed many times.** OpenAI (2 Oct, over C); Lü; Amanov, van den Berg and Zuiddam (every field, with a barrier: their rules cannot beat 9/4); Pass (constructive, "remains galactic"); Shpilka (explicit algorithms, base size ≤ 2^{(1/ε)^{O(1)}}); Li; Doğan, Lysikov, Sakabe and Walter (sorry-free Lean library qit-lmu/omega); Zuiddam's Lean repository. Prior record 2.371177 (Dupont et al.).

**Lower bound, unverified by humans.** Scientific American (1 Dec): "yet to be fully understood and verified"; Maier: checked only by its authors; the blogs report without checking.

## 3. Known conditional results that depended on them

| Result | Hypothesis | Source |
|---|---|---|
| Inversion, determinant, Gaussian elimination in O(n^ω) | any MM algorithm of exponent ω | Strassen 1969 |
| LU/LUP in O(M(n)) | M(n) ≥ n^a, a > 2 | Bunch and Hopcroft 1974 |
| Characteristic polynomial, Hermite and Smith forms in n^{ω+o(1)} | same | Wikipedia [log factors unverified] |
| LU, QR, inversion, least squares, eigenproblems, SVD normwise stable in O(n^{ω+η}) | MM in O(n^{ω+η}), any η > 0 | Demmel, Dumitriu, Holtz 2007 |
| Transitive closure and Boolean MM in O(n^ω) | integer embedding | Munro 1971; Fischer and Meyer 1971 |
| APSP: undirected O(n^ω log n); directed Õ(M^{1/(4−ω)} n^{2+1/(4−ω)}); triangles O(n^ω), Õ(m^{2ω/(ω+1)}) | square and rectangular MM | Seidel 1995; Zwick 1998; Itai and Rodeh 1978; Alon, Yuster, Zwick 1994 |
| CFG recognition O(n^ω); improving it gives a k-Clique breakthrough | clique algorithms optimal | Valiant 1975; Lee 2001; Abboud, Backurs, Vassilevska Williams 2015 |
| Directed unweighted APSP in O(n^{2.5}) | α ≥ 1/2 | Uznański, Oct 2026 |
| Asymptotic rank conjecture ⇒ ω = 2 and ⇒ set cover conjecture false | ARC | Björklund and Kaski 2023 |
| Barriers: laser method on CW powers stops at 2.3078; irreversible intermediates and bounded-exponent abelian groups cannot reach 2 | method restrictions | Ambainis, Filmus, Le Gall 2015; Christandl, Vrana, Zuiddam 2021; Blasiak et al. 2017 |

## 4. What becomes unconditional and what does not

If the lower bound stands, ω = 2 is false in the algebraic model, the asymptotic rank conjecture is false (it implies ω = 2), and the Björklund and Kaski dichotomy leaves the set cover conjecture standing [inference]. Strassen's conjecture for tight tensors fails, as the paper and Tomar note; Strassen's direct sum conjecture was already refuted by Shitov (2017).

All upper bounds in section 3 become numbers: n^{2.25+o(1)} for determinant, inversion, LUP, transitive closure, Boolean MM, triangles and Valiant parsing; n^{2.25} log n for Seidel; m^{1.385} for sparse triangles; Zwick's directed APSP n^{2.571}, improved to n^{2.5} by the rectangular results. Stability in the same time needs the new algorithm to be Demmel-stable, which nobody has analyzed [unverified].

What does not follow. (i) No Boolean lower bound: the theorem needs formal polynomial identities over a field, while Boolean circuits and word-RAM exploit bit structure and table lookup. Gasarch: no proof for Boolean circuits; Fortnow: algebraic circuits "could be much weaker". (ii) No lower bound for Boolean MM or transitive closure; combinatorial BMM stays separate (Abboud et al. 2024). (iii) Inversion and determinant inherit the bound through the Strassen 1969 and Baur and Strassen 1983 reductions [textbook, not re-fetched]. (iv) One Boolean item: Weis derives Ω(N (log N)^σ) for element distinctness in fan-in-two Boolean circuits from Theorem 2.2 (ManyList), with non-explicit σ.

Practice is unchanged. Pass calls his algorithm galactic; Juraev's exact Rust build of it beats Strassen only at side about 10^{1,078,625}; Strassen itself wins near 500 to 512. GPU libraries use blocked cubic kernels [no vendor statement found]; AlphaTensor gains (10 to 20%) are constant-factor. The lower bound removes the basis for "near-quadratic someday" FLOP projections in exact arithmetic; sparse, approximate and low-precision multiplication stay outside the theorem.

Companions. Finite abelian Fourier transforms need N(log N)^{1/2+o(1)} binary linear gates (both bounds in Lean). Multitape integer multiplication runs in n(1+log n)^{1/2+o(1)}, below Harvey and van der Hoeven's O(n log n); its Ω(n√log n) lower bound is conditional on a variable-count Weak ETH, compatible with OpenAI's "ETH is false" claim [inference], and uses the same Euclidean pricing.

## 5. Novelty check

Since 24 Nov: Scientific American (1 Dec; four experts quoted); Maier (30 Nov; Lean scope; omits determinant, inversion, Boolean models); Quimby on dev.to (several errors); Gasarch, Kalai, Aaronson; alphaxiv comments; Wikipedia, MathWorld. Follow-ups: Weis, Tomar, Anand, Wang et al., Vrana and Zuiddam, Uznański. Gap: no source tabulates the ω-dependent literature with exact hypotheses and model mismatches, separates the verification layers claim by claim, examines the Sun conflict or the α discrepancy, or quantifies the practical ceiling. No refereed treatment of the lower bound exists.

## 6. Candidate publishable contributions

A. "Verification debt in a headline theorem: a layered audit of ω = 9/4". Map each sub-claim to Lean, paper or exposition; rebuild the library, run the Comparator, reproduce the Weis and Zuiddam builds. Venue: Journal of Automated Reasoning or a CPP/ITP short paper. Feasibility: 1 to 2 months, machine time only. Best idea.

B. "A finite-size referee for the n^{9/4} border-rank bound". At n = 32 the bound demands border rank ≥ 2435 while Sun claims ≤ 2048; if Sun's degeneration is explicit, a numerical check decides. Venue: arXiv cs.CC note, then SIMAX. Feasibility: 1 to 3 months.

C. "From exponent to kernel: ω = 9/4 and GPU practice". Constants from Pass, Shpilka and Juraev against Strassen and AlphaTensor. Venue: Communications of the ACM Viewpoint. Feasibility: 1 to 2 months.

D. "Conditional-result cascades as diffusion". Measure with OpenAlex how fast ω-parameterized papers restate 9/4 and how hedging changes after Lean. Venue: Research Policy or Scientometrics. Feasibility: 2 to 3 months.

## 7. Risks and caveats

The lower bound is unrefereed and AI-authored with no named human author; the README calls the collection "raw research data" and says unformalized results "could have issues". Statement fidelity is unaudited (VibeMathed). The Sun conflict and the α discrepancy are open. Secondary coverage overstates; Boolean transfer is a tempting error. Maier reports three withdrawn OpenAI manuscripts in October [second-hand]. My limits: no local PDF extraction, search budget exhausted mid-task, Hacker News unread.

## 8. Sources

- OpenAI paper: https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/README.md; same folder: build/{main,intro,consequences,history,obstruction}.tex, build/references.bib
- Lean: https://raw.githubusercontent.com/openai/math/main/lean/docs/107.md; https://raw.githubusercontent.com/openai/math/main/lean/ComparatorChallenges/MatrixExponent.lean; https://raw.githubusercontent.com/openai/math/main/lean/OAI/LinearAlgebra/SpectralBooks/ExactExponent.lean; same folder, RectangularCircuitModel.lean
- Companions (README and build/main.tex or intro.tex under https://github.com/openai/math/blob/main/preprints/): Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors, An-exponential-bound-for-sunflowers, The-logarithmic-exponent-of-finite-Fourier-transforms, The-logarithmic-exponent-of-integer-multiplication-on-tapes, Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent, Paths-trees-and-grids-separate-Valiants-hierarchy (all -November-24-2026), The-Exponential-Time-Hypothesis-is-False-October-25-2026; root https://github.com/openai/math
- Expositions and Lean: https://arxiv.org/abs/2611.09716; https://arxiv.org/html/2611.09716v1; https://github.com/qit-lmu/omega; https://arxiv.org/abs/2611.04175; https://eccc.weizmann.ac.il/report/2026/298/; https://eccc.weizmann.ac.il/report/2026/281/; https://arxiv.org/abs/2610.28627; https://arxiv.org/html/2610.28627v2; https://arxiv.org/abs/2610.30054; https://arxiv.org/abs/2610.18914; https://arxiv.org/abs/2610.10494; https://arxiv.org/abs/2610.13971; https://github.com/jzuiddam/omega-nine-quarters-all-fields; https://vibemathed.com/problem/matrix-multiplication-exponent-9-4; https://arxiv.org/a/zuiddam_j_1.html
- Follow-ups: https://github.com/danielweis/list-distinctness-circuits; https://hexagonmath.org/abs/2612.00226; https://arxiv.org/abs/2611.36285; https://arxiv.org/abs/2611.37796; https://arxiv.org/abs/2611.34664; https://arxiv.org/abs/2611.38525; https://github.com/TheWingTheWong/ninefourths; https://github.com/alanoursland/euclidean_tensor_spectrum; https://www.alphaxiv.org/abs/2611.matrix-multiplication-exponent-lower-bound
- Press and blogs: https://www.scientificamerican.com/article/openais-new-math-breakthrough-might-yield-better-ai-someday/; https://www.scientificamerican.com/article/math-war-erupts-as-openai-undercuts-anthropic-proof-claims/; https://mlq.ai/news/openai-posts-claimed-proofs-of-schanuels-and-abc-conjectures/; https://interestingengineering.com/culture/openai-exact-2-25-matrix-multiplication-exponent; https://akmaier.substack.com/p/matrix-multiplication-has-an-exponent; https://dev.to/max_quimby/why-omega94-matters-more-than-riemann-for-ai-3534; https://blog.computationalcomplexity.org/2026/11/reflections-on-lower-bound-on-matrix.html; https://scottaaronson.blog/?p=10379; https://gilkalai.wordpress.com/2026/12/09/the-sunflower-conjecture-matrix-multiplication-factoring-large-girth-graphs-and-a-million-other-things/; https://github.com/spartacus242/frontier-knowledge/issues/293
- Reference results: https://arxiv.org/abs/2608.16884; https://arxiv.org/abs/2404.16349; https://arxiv.org/abs/2310.11926; https://arxiv.org/abs/1812.06952; https://arxiv.org/abs/1605.06702; https://arxiv.org/abs/1411.5414; https://arxiv.org/abs/1504.01431; https://arxiv.org/abs/2311.09095; https://arxiv.org/abs/1206.1530; https://arxiv.org/abs/1601.08229; https://arxiv.org/abs/1712.08660; https://arxiv.org/abs/math/0612264; https://arxiv.org/abs/math/0603207; https://deepmind.google/discover/blog/discovering-novel-algorithms-with-alphatensor/; https://mathworld.wolfram.com/MatrixMultiplicationExponent.html; en.wikipedia.org pages: Computational_complexity_of_matrix_multiplication, Galactic_algorithm, Strassen_algorithm, Seidel%27s_algorithm, Transitive_closure, Triangle-free_graph, LU_decomposition
