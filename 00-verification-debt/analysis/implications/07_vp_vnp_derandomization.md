# 07. VP ≠ VNP and the quasi-polynomial permanent bound: derandomization, PIT, GCT and Boolean complexity

Evidence memo, 13 December 2026. Unverified statements are marked [flag].

## 1. Scope

What the November 2026 claims that VP ≠ VNP (Anthropic, 23 Nov; OpenAI, 23 and 24 Nov) and the accompanying quasi-polynomial permanent lower bounds imply for: Kabanets–Impagliazzo (KI) hardness versus randomness and polynomial identity testing (PIT); Agrawal's generators and the depth-reduction chasms; algebraic natural proofs; geometric complexity theory (GCT); Bürgisser's links to Boolean complexity, the Blum–Shub–Smale (BSS) model and GRH; determinantal complexity; the tau-conjectures. It compares the two labs' statements and Lean coverage; it does not assess the proofs.

## 2. The claimed results and their verification status (13 Dec 2026)

**Anthropic, formal-math/vp-vnp (23 Nov, 20:04 UTC; author "Claude").** Theorem 1.1: an absolute c > 0 and, for each characteristic p, a threshold m0 such that over every field of characteristic p and all m ≥ m0, every circuit for HC_m, and for PERM_m when p ≠ 2, has more than m^{c (log m)^{1/3}} gates. Corollary 1.2: VP ⊊ VNP over every field. Theorem 1.4: the same for approximating circuits over k((ε)), hence VNP ⊄ closure(VP) over every field. Lean: every numbered statement except Remark N.6 (Lean 4.33.1, Mathlib 0df444a, standard axioms only). README: "no human mathematician has checked the proof". Paper: "Lower bounds for the permanent have consequences for the derandomization of polynomial identity testing [KI04], but we have not worked out what our bound gives there."

**OpenAI, openai/math family 379.** *VP and VNP are different* (23 Nov edition, result dated 6 Nov, commit 24 Nov 01:14 UTC): border circuits for an explicit VNP family need exp(Ω((log n)^{5/4})) gates over every field; Corollary 1.2 transfers this to HC, PERM (characteristic ≠ 2), exact and border determinantal complexity, and orbit-closure exclusion. history.md: the 24 Nov papers "subsume" it. *Circuit lower bounds for Hamiltonian cycle and the permanent* (24 Nov), Theorem 1.1: degree-component border size of HC_N at least exp(c (log N)^2/(log log N)^2) for all N ≥ N0(χ); same for Per_N when χ ≠ 2. *Paths, trees and grids* (24 Nov): VF ⊊ VBP ⊊ VP ⊊ VNP over every field. Lean: `vp_ne_vnp`, `strict_inclusions`, eventual N^C exact bounds for every C. Not formalized: the explicit quasi-polynomial bounds and their approximating versions. [flag] Declaration name `OAI.Computability.VPVNP.Standalone.vp_ne_vnp` unconfirmed.

Ordering: exp(Ω((log m)^{5/4})) < m^{c (log m)^{1/3}} < exp(c (log m)^2/(log log m)^2), all quasi-polynomial; Ryser gives 2^{O(m)}. Border models differ: Anthropic approximates over k((ε)), counting variables and constants as gates; OpenAI uses Zariski closures of degree components over the algebraic closure, counting binary operations only, with unbounded intermediate degree.

**Reception.** Fortnow (24 Nov) writes "Lean-verified"; Aaronson (24–25 Nov) accepts Lean-certified lab results "barring information to the contrary"; both say P vs NP is untouched. Raz (ECCC TR26-359, 3 Dec) already builds on "OpenAI's recent breakthroughs".

## 3. Known conditional results that depended on them

(a) **KI 2004** (ECCC TR02-055). Boolean half: PIT in P, or in NSUBEXP infinitely often, implies NEXP ⊄ P/poly or PERM has no polynomial-size arithmetic circuits. Arithmetic half: superpolynomial hardness of PERM gives deterministic subexponential identity testing (the abstract says "formula"; the primer arXiv:2506.19604, Thm 3.1, gives the circuit version: 2^{Ω(n)} hardness of an explicit multilinear family yields black-box PIT in 2^{polylog n} time; designs cannot beat quasi-polynomial time). Needed: multilinearity, hardness for all large n, evaluability, Kaltofen factoring, which fails in small positive characteristic (Andrews 2020 partial fix) [flag].

(b) **Agrawal 2005**: certain explicit generators imply the permanent bound. **Depth-reduction chasms** (Agrawal–Vinay 2008; Koiran 2012; Tavenas 2015; Gupta–Kamath–Kayal–Saptharishi 2016): 2^{ω(√d log d log n log s)} bounds at depth three or four imply superpolynomial general bounds.

(c) **Kumar–Ramya–Saptharishi–Tengse** (STACS 2022): exponential hardness of PERM implies VNP has no efficiently computable equations.

(d) **GCT.** Mulmuley–Sohoni Conjecture 7.1 (padded perm_m outside the orbit closure of det_{m^c}) is equivalent to VNP ⊄ closure(VBP) (BLMW11; Bürgisser 2024, Thm 7.3); occurrence obstructions cannot prove it (Ikenmeyer–Panova 2017; Bürgisser–Ikenmeyer–Panova 2019).

(e) **Bürgisser 2000** (TCS 235): if Valiant's hypothesis fails over k, nonuniform NC equals nonuniform PH and PH collapses to Σ2; in characteristic zero this assumes GRH (Anthropic: NP ⊄ P/poly implies VP ≠ VNP over C "provided that the Riemann hypothesis for Dedekind zeta functions holds"). Bürgisser 2024, §4.4: VNP_C ⊄ closure(VP_C) implies P_R ≠ PAR_R and P_C ≠ PAR_C in the BSS model (Bür04, Cor. 4.5) [flag: from the overview only].

(f) **Tau.** Shub–Smale 1995: tau-conjecture ⇒ P_C ≠ NP_C. Bürgisser 2009: tau-conjecture ⇒ VP^0 ≠ VNP^0. Koiran 2011, Tavenas 2014: real tau-conjecture ⇒ VP ≠ VNP.

## 4. What becomes unconditional and what does not

If the claims hold:

- **Subexponential PIT.** Deterministic black-box PIT for poly-size, poly-degree circuits over Q in time 2^{n^{o(1)}}, via the KI generator with PERM or HC; both bounds hold for all large m, as KI needs. My count [flag; in no source]: hardness 2^{(log v)^a} in v variables forces seed length 2^{O((log n)^{1/a})}, so the Anthropic bound gives time 2^{exp(O((log n)^{3/4}))} and the 24 Nov OpenAI bound 2^{exp(O(√(log n) · log log n))}. Quasi-polynomial PIT needs 2^{v^{Ω(1)}} hardness and does not follow. Over fixed finite fields factoring is the obstacle [flag]. Apparently the first unconditional such algorithm [flag].
- **KI's Boolean half becomes vacuous.** PIT ∈ P no longer yields NEXP ⊄ P/poly through KI, because the disjunct "PERM is hard" now holds; likewise for ECCC TR26-313 and arXiv:2611.07972 [flag: search summaries only].
- **GCT.** VNP ⊄ closure(VP) implies VNP ⊄ closure(VBP), hence the Mulmuley–Sohoni conjecture over C with quasi-polynomial border determinantal complexity (Anthropic Remark N.6, unformalized; OpenAI Cor. 1.2). Neither proof yields equations or obstructions; both say so.
- **BSS and constant-free.** P_C ≠ PAR_C and P_R ≠ PAR_R via Bür04 Cor. 4.5 [flag as in 3(e)]; VP^0 ≠ VNP^0 as a special case.
- **Determinantal complexity.** dc and border dc of perm_m become superpolynomial, subsuming asymptotically the cubic bound (OpenAI, dated 24 Sept 2026; Lean: m ≥ 1408, order ≥ m^3/(5529600e); Sheshadri ECCC TR26-287, 29 Oct, odd characteristic; Ju arXiv:2612.16495, 10 Dec). Thresholds m0, N0 are not explicit in the texts I read; for concrete m the cubic bound remains the best effective statement [flag].

Not following: P ≠ NP, NP ⊄ P/poly, #P ⊄ P/poly (Fortnow: "VP ≠ VNP does not imply this Boolean separation"); the tau-conjectures and P_C ≠ NP_C (conclusions proved, hypotheses untouched); the KRST barrier, which needs exponential hardness [flag: quasi-polynomial sufficiency unchecked]; Agrawal's specific generators. GRH: the 20–21 Nov Lean claim (Alpöge with Claude; Lean FRO and Mathlib statement; reproduction of "RH and Dirichlet GRH", arXiv:2611.39024; dispute arXiv:2611.37492) covers Dirichlet L-functions, while Bürgisser needs Dedekind zeta functions [flag: coverage unverified]. Either way GRH entered only the Boolean-to-algebraic direction, whose conclusion now holds unconditionally.

## 5. Novelty check

Searched 13 Dec: both repositories and papers, Aaronson, Fortnow and Gasarch, Lowengrub, Wikipedia, the ECCC 2026 listing, arXiv, oai-math-revised, State of Proof, press. Anthropic leaves the KI consequence open in print; OpenAI cites KI only in a bibliography; Fortnow and Aaronson do not discuss PIT (Fortnow: "what this means for GCT in the future I could not say"); Lowengrub explains the proof only; Raz's TR26-359 is the only technical follow-up found. No source works out the PIT running time, the vacuity of KI's Boolean half, the BSS corollary or the Dedekind-versus-Dirichlet mismatch. Caveats: US-only engine, failed fetches.

## 6. Candidate publishable contributions

1. *What the 2026 VP ≠ VNP claims make unconditional: an explicit accounting* (arXiv cs.CC or ECCC note): PIT bounds per theorem, field and quantifier caveats, KI vacuity, BSS corollary, unformalized dependencies. 4–8 weeks; high scoop risk; algebraic-complexity co-author advisable.
2. *Conditional theorems as provenance objects: a dependency graph of results conditioned on VP ≠ VNP, GRH and tau after machine-checked claims* (Research Policy or Scientometrics short communication): about 30 conditional results, each tagged with the formal statement that discharges it (exact or border, characteristic, formalized or not). 2–3 months; fits Technology Management and Innovation; low scoop risk.
3. *Statement fidelity across two formalizations of one theorem* (ITP or CPP): gate counting, degree conventions, border definitions, quantifier order. 1–2 months; needs Lean reading.

Best single idea: item 2, with item 1 as its technical core.

## 7. Risks and caveats

- No human review of either proof; Lean checks proofs against formal definitions, as both labs say. A definitional mismatch voids everything downstream.
- The quantitative bound driving PIT is formalized by Anthropic and unformalized by OpenAI; determinantal corollaries are unformalized on both sides.
- OpenAI's cubic paper is dated 24 Sept 2026; "October" fits Sheshadri's extension.
- My PIT parameters ignore constants and design cost; rederive before publication [flag].
- Adjacent Boolean claims in the same repositories (Anthropic "eth"; Mazor–Pass TR26-347) are out of scope.

## 8. Sources

Opened: https://github.com/anthropics/formal-math, https://raw.githubusercontent.com/anthropics/formal-math/main/vp-vnp/README.md, https://raw.githubusercontent.com/anthropics/formal-math/main/vp-vnp/paper.pdf, https://raw.githubusercontent.com/anthropics/formal-math/main/vp-vnp/Challenge.lean, https://github.com/openai/math, https://raw.githubusercontent.com/openai/math/main/history.md, https://raw.githubusercontent.com/openai/math/main/CONTENTS.md, https://github.com/openai/math/blob/main/preprints/VP-and-VNP-are-different-November-23-2026/README.md, https://github.com/openai/math/blob/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/README.md, https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/README.md (plus each paper.pdf), https://raw.githubusercontent.com/openai/math/main/lean/docs/379.md, https://github.com/openai/math/blob/main/lean/docs/108.md, https://raw.githubusercontent.com/openai/math/main/lean/OAI/Computability/VPVNP/Separation.lean, https://raw.githubusercontent.com/openai/math/main/lean/OAI/Hierarchy/Strict.lean, https://eccc.weizmann.ac.il/report/2002/055/, https://arxiv.org/html/2506.19604, https://arxiv.org/html/2406.06217v1, https://portal.mardi4nfdi.de/wiki/Publication:1978701, https://arxiv.org/abs/2012.07056, https://arxiv.org/abs/1604.06431, https://eccc.weizmann.ac.il/report/2026/287/, https://eccc.weizmann.ac.il/report/2026/359/, https://arxiv.org/abs/2612.16495, https://arxiv.org/abs/2611.39024, https://eccc.weizmann.ac.il/year/2026/, https://scottaaronson.blog/, https://blog.computationalcomplexity.org/2026/11/vp-vnp.html, https://www.daniellowengrub.com/blog/2026/11/29/vnp, https://en.wikipedia.org/wiki/VP_vs._VNP_problem, https://mathcommunity.github.io/oai-math-revised/, https://stateofproof.org/collections/openai-math-2026.

Seen in search results only: https://arxiv.org/abs/2611.07972, https://eccc.weizmann.ac.il/report/2026/313/, https://arxiv.org/pdf/2611.37492, https://x.com/leanprover/status/2124159121645801562, https://researchr.org/publication/Agrawal05%3A0, https://www.matweb.cz/en/two-ai-labs-claim-to-have-proved-that-vp-is-not-vnp/, https://arxiv.org/html/2610.40484, https://github.com/cslib-community/cslib-frontier/issues/891.
