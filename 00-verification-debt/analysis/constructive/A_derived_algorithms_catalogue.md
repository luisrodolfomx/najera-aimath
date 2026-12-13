# Derived algorithmic corollaries of the Oct-Dec 2026 machine-checked claims: a catalogue

Research note, 2026-12-13. Every theorem below is conditional on the cited claim; none of the four source claims has completed human review of its informal proof.

## 1. Scope and conventions

Source claims, as read on 2026-12-13:

- **C1 (#k-SAT).** Anthropic `formal-math/eth`, Corollary 11 and Appendix E: one deterministic Mathlib multi-stack Turing machine counts the satisfying assignments of any k-CNF (m >= 2, n >= 4) within `T_A(k,n,m) = 2^(C min{ k m / sqrt(log m), k^2 n log log n / sqrt(log n) })` steps, C absolute and non-explicit; checked by kernel, leanchecker and nanoda. OpenAI (25 Oct, Theorem 1.1): `(n+m)^O_k(1) 2^(O_k(n log log n / sqrt(log n)))`, and `2^(O(n/sqrt(log n)))` when m <= Dn; its Lean part proves a weaker bound. I use `T_A` for explicit rates because its k-dependence is stated.
- **C2 (LP).** OpenAI 24 Nov: deterministic, explicit LPs with real coefficients, step count polynomial in the numbers of variables and constraints (exponent not stated), rational bit lengths polynomial, strictly complementary output. Lean covers rational RAM programs only. Li, Tang and Fang (arXiv 2612.15390, 9 Dec) refine to `O(n m^2 + m^50)` operations.
- **C3 (GRH).** Alpöge and Claude, 20 Nov: RH and GRH for all Dirichlet L-functions, Lean, replayed by Rubinstein and Sutherland, certified by Lean FRO and Mathlib. OpenAI 12 Dec: five Lean theorems (RH; GRH for primitive Dirichlet characters; ERH for the Dedekind zeta function of every number field; finite-order Hecke L-functions; Artin L-functions, as zeros and poles in the strip lying on the line), replayed by Sutherland. Primitive characters suffice for all Dirichlet characters.
- **C4 (omega = 9/4).** OpenAI 24 Nov: exponent 9/4 over every field; at least `ceil(n^(9/4)/2)` nonscalar multiplication or division gates needed in formal arithmetic circuits; asymptotic rank of the square multiplication tensor n^(9/4). Lean covers the exponent for division-free circuits; the finite-size bound and the rank statements are informal.

Conventions: v vertices, e edges, s sets, u universe size; "explicit rate" hides only C; strongly polynomial in the Tardos sense; O~ hides polylogarithmic factors; bit complexities assume fast multiplication.

## 2. Family A: from #k-SAT via sparsification and SERF reductions

**Theorem A1 (size-resolved counting of independent sets, cliques, vertex covers).** Assuming C1, for each s the number of independent sets of size s in a v-vertex graph is computable deterministically in `2^(O(v log log v / sqrt(log v))) poly(v)`, and in `2^(O(v / sqrt(log v))) poly(v)` when e = O(v). Same for cliques and vertex covers.
*Sketch.* Anthropic's Corollary 7 encoding: an O(v)-gate counter circuit for |S| = s, Tseitin clauses of width 3, one clause per edge; parsimonious, n' <= c v, m' = O(v+e). Apply `T_A(3, n', m')`. Cliques via the complement, vertex covers via complements of independent sets of size v-s.
*Novelty.* The form O(2^(delta v)) for every delta is Anthropic's Corollary 7 (27 Oct) and OpenAI's Corollary 1.3 (25 Oct). Explicit rates not found.

**Theorem A2 (proper k-colorings).** Assuming C1, proper k-colorings are counted in `2^(O(k^3 v log log v / sqrt(log v)))` (Anthropic's kv-variable, width-k encoding), and in `2^(O(b^3 v log log v / sqrt(log v)))` with b = ceil(log2 k) using a b-bit code per vertex (width-2b edge clauses, width-b code clauses). The latter is subexponential for k up to `2^(o((log v)^(1/6) / (log log v)^(1/3)))`. For chromatic number (k up to v) neither encoding beats 2^v poly (Björklund, Husfeldt, Koivisto 2009), so chromatic number gains nothing from C1 by these routes.
*Novelty.* 2^o(v) for fixed k stated by both papers and by Kundu, Panolan, Saurabh, Xue, Zehavi (arXiv 2612.03668, 2 Dec, no rate). The k-range and rates not found.

**Theorem A3 (dominating sets).** Assuming C1, dominating sets of size s are counted in `2^(O(v log log v / (log v)^(1/6))) poly(v)`; for maximum degree Delta also in `2^(O(Delta v / sqrt(log v)))`.
*Sketch.* Anthropic's Corollary 7 proof: domination clauses of width deg+1, shortened by Calabro, Impagliazzo, Paturi (2006) branching with parameter w, giving `2^(O(v log w / w))` leaves, each a w-CNF on at most c v variables, counted in `T_A(w, cv, .)`. Minimizing `v (log w / w + w^2 log log v / sqrt(log v))` at `w = Theta((sqrt(log v))^(1/3))` up to log log factors gives the exponent (arithmetic flagged for checking). The Delta-bound is the m-term of `T_A` with k = Delta+1, m = O(v).
*Novelty.* Anthropic states O(2^(delta v)) for every delta; rate not found.

**Theorem A4 (set cover with bounded frequency; d-hitting set).** Assuming C1, with s sets and each element in at most f sets, set covers of size t are counted in `2^(O(max(f,4)^2 s log log s / sqrt(log s)))` (one clause per element plus a counter on the set variables). Set cover with sets of size at most d (equivalently d-Hitting Set on universe u) is solved and counted in `2^(O(d^2 u log log u / sqrt(log u)))`.
*Novelty.* d-Hitting Set "subexponential in the universe via standard encodings" is stated by Kundu et al. (2 Dec) without rate; Exact-One Hitting Set with rate `2^(O(r log log r / sqrt(log r)))` by Chen, Jiang, Zhu (arXiv 2611.00994, 31 Oct). The bounded-frequency statement was not found.

**Negative result A5 (Hamiltonian cycle).** No known reduction gives Hamiltonian cycle a `2^(o(v))` algorithm from C1. Connectivity encodings need Omega(v log v) auxiliary variables of width Theta(log v), and `T_A` with k = Theta(log v), n' = Theta(v log v) exceeds 2^v. The NTIME route (Strassle and Subercaseaux, arXiv 2611.11832, 9 Nov: `NTIME[t] in DTIME[2^(O(t log log t / sqrt(log t)))]`) with t = Theta((v+e) log v) is also superexponential. The ETH-based `2^(Omega(v))` lower bound loses its hypothesis; the best algorithms remain 1.657^v (Björklund 2014) and 2^v poly for counting. Fortnow (28 Oct) made the analogous point for TSP and Subset Sum; Hamiltonian cycle not found discussed.

**Observation A6 (SETH-based lower bounds).** C1 gives s_k = 0 for every k, so k-SAT-SETH is false (Anthropic Corollary 5). The lower bounds for Orthogonal Vectors (Williams 2005), edit distance (Backurs and Indyk 2015), Fréchet distance (Bringmann 2014) and diameter (Roditty and Vassilevska Williams 2013) rest on unbounded-width CNF-SAT or on OVC; both survive, as Anthropic (section 1) and DeMeo (29 Oct) note. The counting algorithm gives nothing for them: an OV instance on N vectors encodes with 2 log N index variables and clause width Theta(log N), so the exponent `k^2 n'` is Theta(log^3 N) and the bound is `N^polylog(N)`; the m-term is worse. This width-blowup explanation was not found stated.

Collateral results already published by others: E^NP circuit lower bounds (both papers; Wu and Wang, 2 Nov), quantum-circuit simulation (Meichanetzidis et al., 30 Nov), sum-check provers (Goenka and Jhanwar, 30 Nov), #perfect matchings in `2^(o(v+e))` (OpenAI Corollary 1.3), which removes the #ETH hypothesis from Dell et al. (2014), and a second refutation (Mazor and Pass, ECCC TR26-347, 25 Nov).

## 3. Family B: from strongly polynomial LP

**Theorem B1 (zero-sum matrix games).** Assuming C2, optimal mixed strategies and the value of an m x n matrix game are computed in strongly polynomial time. *Sketch.* The Dantzig LP has n+1 variables and m+1 constraints, written in O(mn) operations; Adler (2013) gives the converse reduction, so games are exactly as hard as LP. *Novelty.* Adler and von Stengel (arXiv 2612.00930, 1 Dec) revisit the equivalence with the OpenAI claim as motivation, without stating the corollary; not found otherwise. OpenAI's page lists turn-based mean-payoff games and Kalai (28 Nov) reports a Theorem 3 on stochastic zero-sum perfect-information games; those are new algorithms rather than LP reductions and are outside this note.

**Theorem B2 (MDPs with the discount factor in the input).** Assuming C2, a discounted MDP with |S| states, |A| actions and arbitrary rational or real discount gamma in [0,1) is solved in strongly polynomial time; so are multichain average-reward MDPs. *Sketch.* d'Epenoux's LP (1963): |S| variables, |S||A| constraints with coefficients 1, -gamma P and r, built in O(|S|^2 |A|) operations; policies read off from a strictly complementary dual. Average reward: the Denardo-Fox multichain LP. This removes the fixed-gamma restriction of Ye (2011) and Hansen, Miltersen, Zwick (2013) and the determinism restriction of Post and Ye (2015). Robust MDPs with rectangular polyhedral uncertainty (Zhong and Ye, arXiv 2610.02131, 1 Oct) have a polynomial-size LP at fixed discount and become strongly polynomial there. *Novelty.* Not found.

**Theorem B3 (minimum-cost generalized flow).** Assuming C2, min-cost generalized flow is strongly polynomial. Maximum generalized flow already was (Végh 2017; Olver and Végh 2020); the cost version was listed as open there. The LP is explicit with m variables and n+m constraints. *Novelty.* Not found.

**Theorem B4 (linear fractional programming).** Assuming C2, max (c x + c0)/(d x + d0) over a polyhedron with d x + d0 > 0 is strongly polynomial via the Charnes-Cooper (1962) transformation to one LP with n+1 variables. *Novelty.* Not found.

**Theorem B5 (LP-rounding approximations become strongly polynomial).** Assuming C2: (i) uncapacitated facility location within 1.488 (Li 2013), previously 1.61 strongly polynomial by the greedy of Jain, Mahdian, Saberi; (ii) multiway cut within 1.2965 (Sharma and Vondrák 2014), previously 2 - 2/k via isolating cuts (Dahlhaus et al. 1994); (iii) correlation clustering on complete graphs within 2.06 (Chawla, Makarychev, Schramm, Yaroslavtsev 2015), previously 3 by Pivot (Ailon, Charikar, Newman 2008). *Sketch.* Each uses one explicit LP of polynomial size; rounding uses comparisons, arithmetic on LP values and O(1)-precision random bits, so it is strongly polynomial (randomized). Caveat: methods needing a vertex solution (Jain's iterative rounding) require a strongly polynomial vertex-finding step; standard for explicit LPs (null-space direction, ratio test, at most n rounds), unverified here for the implicit cut LP. *Novelty.* Not found.

## 4. Family C: from RH/GRH/ERH

Hypothesis labels: GRH-D (Dirichlet L-functions; Alpöge 20 Nov and OpenAI 12 Dec), ERH-K (Dedekind zeta of every number field; OpenAI 12 Dec only), GRH-H (finite-order Hecke; OpenAI 12 Dec only). Effective Chebotarev (Lagarias and Odlyzko 1977) uses ERH-K for the relevant field.

| # | Theorem (unconditional, assuming the cited claim) | Classical source and hypothesis | Covered by | Novelty |
|---|---|---|---|---|
| C1 | Miller's deterministic test in O~(log^4 n) bit operations (2 ln^2 n bases, one O~(log^2 n) exponentiation each), beating AKS O~(log^6 n) (Lenstra and Pomerance 2019). With Qin and Sun (arXiv 2612.17054, 10 Dec): `O(L^3 e^(O(sqrt(ln L ln ln L))))`, and O~(L^3) if the Zhou-Wang-Wang lattice preprint holds (unverified) | Miller 1976, Ankeny 1952, Bach 1990; GRH-D | Alpöge; OpenAI | Criterion with Bach's constant made unconditional in Lean by amrehan/grh-miller (23 Nov), no complexity bound; anthem87/arcs-miller conditional. Bit bounds not found |
| C2 | Least quadratic non-residue < 2 ln^2 p; deterministic square roots mod p in O~(log^3 p) (Tonelli-Shanks); Factoring in PPA and PPP (Jeřábek 2016) | Bach 1990; RH for the quadratic character only | Alpöge; OpenAI | Jeřábek "unlocked" in the assuming-rh catalogue (PR 32, 21 Nov); square-root bound not found |
| C3 | Primitive root mod p given the factorization of p-1: test candidates up to Shoup's bound `O(r^4 (log r + 1)^4 log^2 p)`, r = omega(p-1); total `O~(r^5 (log r)^4 log^4 p) <= O~(log^9 p)` | Shoup 1992, Bach 1997; GRH-D mod p | Alpöge; OpenAI | Not found. Flag: exponent of Shoup's bound to be checked against the paper |
| C4 | Irreducible polynomial of degree n over F_p deterministically in poly(n, log p) | Adleman and Lenstra 1986; ERH-K (effective Chebotarev) | OpenAI 12 Dec only | Not found. Flag: whether abelian fields suffice (then GRH-D) not checked |
| C5 | Deterministic factoring of degree-n polynomials over F_q in `(n^(log n) log q)^O(1)` | Evdokimov 1994 via Rónyai 1988, Huang 1991; ERH-K | OpenAI 12 Dec only | Not found |
| C6 | Class group of an imaginary quadratic field, discriminant D, in expected `L_|D|(1/2, sqrt 2)` (Las Vegas); arbitrary degree per Buchmann 1990 | Hafner and McCurley 1989; Bach's generator bound 12 ln^2 |D| needs GRH-H of K, equivalently ERH-K of the Hilbert class field | OpenAI 12 Dec only; Alpöge does not suffice | Not found; assuming-rh lists it as conditional (21 Nov). A GitHub README seen in search cites Alpöge for an exact class group; that inference needs the Hecke statement |
| C7 | Hilbert's Nullstellensatz over C is in AM, hence in the second level of PH | Koiran 1996; ERH-K (effective Chebotarev); also parametric HN in AM (Aït El Manssour et al. 2024) | OpenAI 12 Dec only | Not found; 2025-26 sources still treat it as conditional |

The Bach-Shallit (1996) catalogue of ERH-conditional results is the checklist; items that only need GRH-D are covered twice, items needing ERH-K or GRH-H rest on the single 12 Dec release whose informal proof has had one day of exposure.

## 5. Family D: from omega = 9/4

**Theorem D1 (exact exponents).** Assuming C4, in the nonscalar arithmetic-circuit model over any field, the exponents of determinant, inversion, LUP decomposition, characteristic polynomial and matrix powering equal 9/4. Upper bounds: Strassen 1969 (inversion, determinant), Bunch and Hopcroft 1974 (LUP), Keller-Gehrig 1985 O(n^omega log n) and Neiger and Pernet 2021 deterministic O(n^omega) for the characteristic polynomial, O(n^omega log k) for A^k. Lower bounds transfer: matrix multiplication reduces to inverting a 3n x 3n block unitriangular matrix with O(n^2) extra operations (Strassen 1969), and inversion reduces to determinant by Baur and Strassen (1983), whose derivative lemma yields all adjugate entries at about five times the determinant's cost plus n^2 divisions. So determinant and inversion need `Omega(n^(9/4))` nonscalar operations, constant about 1/10 for determinant (flagged). *Caveats.* Lean covers division-free circuits; upper-bound divisions are removed by Strassen (1973) with polylogarithmic overhead; the informal lower bound counts divisions. No Boolean transfer: the lower bound says nothing about bit complexity. The upper bound gives O~(n^(9/4) log ||A||) bit operations for integer determinant (Storjohann 2005) only if the bilinear algorithm's constants have polynomial bit size, unverified for C4. *Novelty.* Not found.

**Observation D2.** C4's informal claim that the asymptotic rank of the n x n multiplication tensor is n^(9/4) contradicts Strassen's asymptotic rank conjecture. The theorems of Björklund and Kaski (2024) and Pratt (2024), "asymptotic rank conjecture implies the set cover conjecture fails", become vacuous; the set cover conjecture is untouched. *Novelty.* Not found.

## 6. Novelty table

| Corollary | Stated publicly since Oct 2026? |
|---|---|
| A1-A3 qualitative (IS, Clique, VC, DS, k-Col in O(2^(delta v)), with counts) | Yes: Anthropic Cor. 7 (27 Oct); OpenAI Cor. 1.3 (25 Oct); DeMeo blog (29 Oct) |
| A1-A4 explicit rates; A2 k-range; A4 bounded frequency | Not found |
| A4 d-Hitting Set qualitative | Yes: Kundu et al. (2 Dec); Exact-One HS with rate: Chen, Jiang, Zhu (31 Oct) |
| A5 Hamiltonian cycle negative | Not found (analogue for TSP by Fortnow, 28 Oct) |
| A6 OVC and CNF-SETH survive | Yes: Anthropic sec. 1; DeMeo. Width explanation not found |
| NTIME simulation | Yes: Strassle and Subercaseaux (9 Nov) |
| B1 matrix games | Context only: Adler and von Stengel (1 Dec) |
| B2-B5 | Not found |
| C1 criterion unconditional | Yes: amrehan/grh-miller (23 Nov); bit bounds not found |
| C2 Jeřábek factoring | Yes: assuming-rh PR 32 (21 Nov) |
| C2 square roots, C3-C7 | Not found |
| D1, D2 | Not found |

## 7. Ranked publishable corollaries

1. **B2**, discounted MDPs with the discount in the input, and multichain average-reward MDPs, strongly polynomial. Clean, resolves a question open since Ye (2011), zero proof risk beyond C2.
2. **C7**, HN over C in AM unconditionally, with the explicit dependence on ERH-K rather than GRH-D; the first unconditional sub-PSPACE bound for HN.
3. **C6**, unconditional subexponential class group computation, including the observation that Alpöge's GRH-D does not suffice and the 12 Dec Hecke statement is required.
4. **A3 and A5**, explicit dominating-set rate `2^(O(v log log v / (log v)^(1/6)))` next to the negative Hamiltonian-cycle result, which maps the limit of C1's transfer.
5. **D1 and D2**, tight 9/4 exponents for determinant and inversion via Baur-Strassen with the lower-bound transfer, and the vacuity of the asymptotic-rank-versus-set-cover theorems.

Proposed title: "Unconditional corollaries of the 2026 machine-checked claims on #k-SAT, linear programming, GRH and omega: a catalogue with explicit bounds". Venue: arXiv cs.CC (cross-list cs.DS, math.NT), then the SIGACT News complexity column or Information Processing Letters; Theoretical Computer Science if B5 and D1 are expanded with full proofs.

## 8. Sources

Opened: github.com/openai/math and github.com/anthropics/formal-math (READMEs); openai/math preprints READMEs for Strongly-polynomial-linear-programming-November-24-2026 and The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026; the raw main_full_version.tex of The-Exponential-Time-Hypothesis-is-False-October-25-2026; raw anthropics/formal-math/main/eth/paper.pdf (text extracted locally); blog.computationalcomplexity.org/2026/10/the-exponential-time-refutation.html; williamdemeo.org/blog/the-eth-refutation-and-its-impact/; eccc.weizmann.ac.il/report/2026/347/; arxiv.org/abs/ 2611.00994, 2611.00517, 2611.02560, 2611.03880, 2611.41330, 2611.41566, 2610.02131, 2612.00930, 2612.03668, 2612.09198, 2612.15390, 2612.17054; math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/; gilkalai.wordpress.com (28 Nov post); github.com/amrehan/grh-miller (release v1.0.0); github.com/anthem87/arcs-miller; github.com/RiskAverseTech/assuming-rh/pull/32; en.wikipedia.org/wiki/OpenAI_bulk_release_of_mathematical_papers; mlq.ai (MIT audit article, 12 Dec).

Seen in search results only: arxiv.org/abs/2611.11832; 2612.00887; 2610.41622; letsdatascience.com and aiweekly.co items on the 12 Dec release; the MOSEK white paper. The 12 Dec ERH README returned 404 at the guessed path; its scope is taken from the brief and the secondary reports.
