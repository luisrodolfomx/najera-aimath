# 08. Strongly polynomial LP and the failure of the polynomial Hirsch conjecture: consequences for optimization, OR and algorithmic game theory

Evidence memo, 13 Dec 2026, on family 380 of github.com/openai/math (added 24 Nov 2026). Items marked [uncertain] or [unverified] rest on one or secondary sources.

## 1. Scope

"Strongly polynomial" means the number of exact scalar operations (add, subtract, multiply, divide, compare) is polynomial in the numbers of variables n and constraints m, independent of bit size, and on rational data all intermediate numbers have polynomial bit length. The manuscript uses the Blum–Shub–Smale uniform model with control charged at bit cost. Smale's ninth problem asks for such an algorithm deciding Ax >= b over the reals. Prior partial results: Tardos 1986, Megiddo, Vavasis–Ye 1996 and Dadush–Huiberts–Natura–Végh (condition-measure bounds), Végh and Olver–Végh 2017 (generalized flows), Dadush–Koh–Natura–Olver–Végh (two nonzeros per row or column), Ye 2011 and Post–Ye (MDPs), Hansen–Miltersen–Zwick 2010 (discounted games).

## 2. The claimed results and their verification status as of 13 Dec 2026

Manuscript (a), "Strongly polynomial linear programming". Theorem 1: for arbitrary real A, b, c a deterministic strongly polynomial algorithm returns a strictly complementary primal–dual pair, or a feasible point plus improving ray, or a Farkas certificate with support at most 1 + rank A. It searches over coordinate rescalings ("prices") and calls polynomially many rational LPs whose bit lengths depend on the dimensions alone. Section 6.6 gives a search tree of O(N^60 log(NR+1)) probes; no total exponent is stated (Li, Tang and Fang derive about 797). It also claims monotone LCP (Theorem 5), convex QP (Corollary 6), max-norm contraction fixed points (Theorem 8), tropical feasibility (Corollary 12), and Theorem 11: strongly polynomial deterministic turn-based mean-payoff games, strongly polynomial MDPs with real transition probabilities, two-player stochastic games polynomial in the probability bits, hence simple stochastic games and parity games in P.

Manuscript (b), "Superpolynomial graph diameter of simple polytopes". Theorem 1.1: for every s(n) = n^{o(1)} there are bounded simple rational polytopes with exactly n facets, dimension n^{o(1)} and s(n)-move diameter n^{omega(1)}. Theorem 1.2 prescribes d and E = n - d independently. Corollary 14.3: packing LPs {x >= 0, Bx <= 1} with 2d facets in which 0 and the all-ones vector are the unique minimizer and maximizer of the coordinate sum, yet every edge path between them is superpolynomial.

Lean. lean/formalization.yaml lists strongly_polynomial_feasibility, strongly_polynomial_optimization and six Hirsch declarations (including not_polynomialHirsch, theorem_1_1, theorem_1_2). The LP statements quantify over rational matrices only, with one fixed RAM program and existential constants giving step count c(m+d+1)^e and polynomial bit growth; the exponent is not pinned. Not formalized: the real-coefficient theorem (Smale's actual question), Theorems 5, 8, 11, Corollaries 6 and 12. The top-level files contain no "sorry" or "axiom" (ComparatorChallenges files do, by design); I did not build the library or run axiom checks [unverified]. The Lean header cites "Theorem 1.1 of A strongly polynomial algorithm for linear programming", while the PDF has another title and Theorem 1, suggesting draft drift [uncertain].

Human assessment. No peer review. Kalai (28 Nov) offers "quick impressions" without claiming to have checked proofs. Huiberts (27 Nov): "I have not looked at the proof, but I see they have a Lean certificate so I believe the claim". MOSEK's TR-1-2026 (Friberg, Andersen, 7 Dec) recasts the method as facial reduction on the homogeneous self-dual embedding, isolates the unexplained core as Assumption 3.1 (the extremal pricing test) and states this "does not independently verify that Smale's ninth problem has been resolved." Fearnley (arXiv 2612.02217) exposits one ingredient. Li–Tang–Fang (arXiv 2612.15390, AI-assisted) reach O(nm^2 + m^50) on OpenAI's pipeline. Comin (arXiv 2612.09645, unreviewed) claims O(m + n^175) for mean-payoff games refining "OpenAI's recursive price search". The klamike/stronglypolynomial repository asserts the upstream Lean formalizes a variant with 2^600 + 1 probes per node [unverified].

## 3. Known conditional results that depended on them

1. Adler 2013: zero-sum games reduce trivially to LP; LP feasibility reduces to at most n zero-sum games of size (m+n+3) by a Cook-type reduction strongly polynomial for real data, and to one Dantzig game by a Karp-type reduction strongly polynomial only for algebraic data. Hence strongly polynomial real zero-sum games and real LP are equivalent.
2. Allamigeon, Benchimol, Gaubert, Joswig 2014: a strongly polynomial combinatorial simplex algorithm (pivot rule depending only on combinatorial data) yields strongly polynomial mean-payoff games. The same group showed that no log-barrier (2018) or self-concordant barrier (STOC 2022) interior point method is strongly polynomial.
3. Ye (Simons, Nov 2023): "Is there a strongly polynomial-time algorithm for MDP regardless the discount factor?" and "Is the policy iteration method strongly polynomial for the deterministic MDP?" Hansen–Miltersen–Zwick note strategy iteration is exponential with the discount as input.
4. Natura (arXiv 2602.06958, Feb 2026): circuit diameter is O(m^2 log m); a matching circuit augmentation algorithm would give strongly polynomial LP.
5. A pivot rule bounded by poly(n, d) from every vertex on every simple polytope would imply polynomial edge diameter. Kalai–Kleitman 1992 gives n^{log d + 2}; Kalai now writes d^{omega(1)} <= Delta(d, 2d) <= d^{O(log d)}.

## 4. What becomes unconditional and what does not

Conditional on Theorem 1 (machine-checked for rational data only): LP feasibility and optimization; zero-sum matrix games with real payoffs (Adler's easy direction); MDPs with the discount factor as input, even with real transition probabilities, answering Ye's first question; fractional packing and covering and every explicitly given LP; generalized flows, two-nonzero LPs and the Tardos, Vavasis–Ye and Dadush et al. bounds, subsumed in kind, not in constants.

Claimed by the manuscript, unformalized: monotone LCP, convex QP, deterministic mean-payoff games, parity games and simple stochastic games in P, tropical feasibility. The brief's assumption that mean-payoff games and LCP are "not implied" is contradicted by the manuscript's own text; the accurate label is "claimed, not certified". Non-monotone P-matrix LCP is not claimed; two-player stochastic games with real probabilities are left open (Section 10).

Not implied: strong polynomiality of any specific classical algorithm (policy iteration, simplex under any rule). By Corollary 14.3 any method confined to edges of the given polytope needs superpolynomially many pivots, so no pivot rule is polynomial in the edge-following model; Kalai relays Adler's caveat that vertex-following on a transformed polytope is not excluded. Circuit walks escape the lower bound; interior-point lower bounds stand since the method is neither path-following nor pivoting. Practice: Huiberts reports about 300 times more pivots than solving directly and no transferable ideas; MOSEK sees at most "heuristic variants"; nothing found from Gurobi, HiGHS or CPLEX. Huiberts relays an AI-derived smallest-counterexample dimension of 10^(10^19) [unverified]. For TCS, LP stays P-complete (Dobkin–Lipton–Reiss 1979); the result places LP in the BSS analogue of P with polynomial bit growth and says nothing about P versus NP.

## 5. Novelty check

Posted since 24 Nov: Kalai's and Huiberts' posts, the MOSEK note, Fearnley, Li–Tang–Fang, Comin, the klamike library, cslib-frontier issue #9001 (statement layer merged, proofs pending), a Hacker News thread (180 points, 48 comments), Wikipedia edits. Not found: statements by Santos, Végh, Dadush, Ziegler, Megiddo, Ye or Adler in their own voice; any vendor besides MOSEK; a systematic map of which conditionals fire; a Lean-versus-manuscript fidelity audit. Fortnow's and Aaronson's blogs had no LP posts; MathOverflow and Reddit were not checked [uncertain coverage].

## 6. Candidate publishable contributions

1. "What a machine-checked strongly polynomial LP algorithm does and does not settle: a dependency map for OR and algorithmic game theory." Operations Research Letters or Optimization Letters; 1–2 months; synthesis plus reading the Lean statements. Best idea.
2. "Statement fidelity between Lean certificates and model-written manuscripts: openai/math family 380." AITP or AI4Math workshop, or a Journal of Automated Reasoning note; needs a partial Lean build and #print axioms on eight declarations; 2–3 months.
3. "Verification as innovation infrastructure: how optimization practitioners absorb AI-generated theory." Research Policy, Technovation or TASM; documents plus 8–12 interviews; 3 months; fits Technology Management and Innovation.
4. Experimental replication of the price search on small LPs (Huiberts' 300x claim). SEA or ACM JEA; riskier; 3 months or more.

## 7. Risks and caveats

The real-coefficient theorem is unformalized; the Lean exponent is existential; I did not build or axiom-check. The games, QP and LCP claims would settle major open problems and are unverified. Follow-up arXiv papers build on OpenAI's pipeline; Kalai's post is impressionistic; Huiberts relies on the certificate and AI summaries. The exponents (60 for the tree, about 797 total, 50 after improvement) exclude practical use; OR audiences may overread "strongly polynomial". The manuscript cites Awoniyi's unreviewed arXiv claim (2503.12041) as "proposed"; it is not prior resolution.

## 8. Sources

- https://github.com/openai/math (README; CONTENTS.md family 380; both November-24-2026 preprint folders: README, build/main.tex, paper.pdf read via pdftotext; lean/docs/380.md; lean/formalization.yaml; lean/README.md; lean/ComparatorChallenges/*; lean/OAI/Optimization/LinearProgramming/*; lean/OAI/Geometry/Hirsch/Main.lean; lean/lean-toolchain; lean/lakefile.lean)
- https://gilkalai.wordpress.com/2026/11/28/the-polynomial-hirsch-conjecture-is-false-and-other-big-news-on-linear-programming/ ; https://sophie.huiberts.me/blog/2026/hirsch/ ; https://docs.mosek.com/whitepapers/strong_poly_explain.pdf
- https://arxiv.org/abs/2612.15390 ; https://arxiv.org/abs/2612.02217 ; https://arxiv.org/abs/2612.09645 ; https://arxiv.org/abs/2611.35463
- https://github.com/klamike/stronglypolynomial ; https://github.com/cslib-community/cslib-frontier/issues/9001 ; https://news.ycombinator.com/item?id=50644980
- https://optimization-online.org/wp-content/uploads/2010/06/2659.pdf (Adler) ; https://arxiv.org/abs/1309.5925 ; https://arxiv.org/abs/1708.01544 ; https://web.stanford.edu/~yyye/MDPopenqs.pdf ; https://arxiv.org/abs/1008.0530 ; https://arxiv.org/abs/1912.06252 ; https://arxiv.org/abs/2602.06958 ; https://arxiv.org/abs/1611.01778 ; https://arxiv.org/abs/2503.12041
- https://en.wikipedia.org/wiki/Smale%27s_problems ; https://en.wikipedia.org/wiki/Hirsch_conjecture ; https://en.wikipedia.org/wiki/Strongly-polynomial_time
- https://blog.computationalcomplexity.org/ ; https://scottaaronson.blog/ ; https://gilkalai.wordpress.com/2026/12/ ; https://lance.fortnow.com/openai-math-tcs.htm ; https://raw.githubusercontent.com/trolando/oink/master/CHANGELOG.md
