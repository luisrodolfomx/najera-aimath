# Memo 05: The ETH refutation and fine-grained, parameterized and practical complexity

Status date: 13 December 2026. [secondary] marks claims resting on third-party reports (primary PDF not openable by my tools); [unresolved] marks conflicting sources.

## 1. Scope

What the claimed refutation of the Exponential Time Hypothesis (ETH), and with it the Strong ETH (SETH) in its k-SAT form, does to conditional lower bounds in fine-grained and parameterized complexity, what it does for practice (SAT solving, cryptanalysis), and how the field reacted between 26 October and 13 December 2026. VP vs VNP is in a separate memo.

## 2. The claimed results and their verification status as of 13 Dec 2026

**OpenAI.** Family 378 of `openai/math` holds the preprint "The Exponential Time Hypothesis is False" (dated 17 Oct, revised 25 Oct, pushed 26 Oct 2026). Abstract: a deterministic algorithm exactly counts satisfying assignments of any k-CNF, for every fixed k >= 2, in time (n+m)^{O_k(1)} 2^{n/(log n)^{1/2+o(1)}} and polynomial space. Theorem 1.1 is reported as 2^{O_k(n log log n/sqrt(log n))} in general and 2^{O_{k,D}(n/sqrt(log n))} when m <= Dn [secondary: lilting.ch]. The Lean scope document (`lean/docs/378.md`) states a weaker bound, (L+1)^{O_k(1)} 2^{O_k(n (log log n)^2/sqrt(log n))}, with polynomially many visited cells. The Comparator file `SubexponentialSAT.lean` never mentions ETH; the step from subexponential counting to "ETH is false" is informal in OpenAI's library (unaltuzun reproduction). Secondary sources say it also claims to refute SETH, Gap-ETH, NSETH and #ETH [secondary].

**Anthropic.** `anthropics/formal-math/eth`, "A 2^{o(n)} Time Algorithm for 3-SAT" by Claude, committed 27 Oct 2026 03:07 UTC [secondary timing]. `MainResults.lean` defines `ETH := 0 < s 3` and proves `ETHIsFalse` and `MainTheorem`: one `Turing.FinTM2` machine and one constant C independent of k count every k-CNF with m >= 2 clauses and n >= 4 variables within 2^{C min(k m/sqrt(log m), k^2 n log log n/sqrt(log n))} steps. Three standard axioms; Lean/Mathlib v4.33.1; Comparator and the `nanoda` kernel. The README says the result "is purely asymptotic and says nothing about solving formulas in practice" and that "no machine checks that this file says what the paper says" (Appendix E lists differences). Whether the paper addresses the Orthogonal Vectors (OV) conjecture is [unresolved]: lilting.ch says it states OV is not refuted; the Hexagon abstract page shows OV only in a reference.

**Mazor and Pass.** ECCC TR26-347, "Counting from Geographic Information Retrieval: An Elementary Refutation of ETH" (received 25 Nov, published 27 Nov 2026, 18 pages). It counts 3-SAT solutions in time subexponential in the clause count m and applies the Impagliazzo-Paturi-Zane (IPZ) sparsification lemma. No Lean. Per John D. Cook, the authors credit ChatGPT heavily.

**Verification.** Impagliazzo, Paturi and Williams agreed with OpenAI to examine the claim, with no NDAs or authorship: "Our involvement should not be taken as certification of the claim" [secondary]. Their site ethdiscussion.blog (posts by Paturi and Zane) has a kickoff (26 Oct), a "Lean Replications" post saying only that proofs compiled (30 Oct), a results thread with 34 comments (1 Nov), and the released OpenAI prompt (12 Nov). No verdict is posted as of 13 Dec. Independently: unaltuzun rebuilt both libraries with only standard axioms; cslib's complexitylib has `not_ETH` and `not_SETH` and since 30 Oct labels its ETH/SETH-conditional theorems vacuous while noting OVH is "neither proved nor refuted". Fortnow (28 Oct): "safe to assume now that the exponential-time hypothesis is toast". Aaronson (24 Nov) lowered his P != NP credence from 97% to 95%. I found no Williams blog post; lilting.ch quotes him saying "claimed refutation" [secondary].

Formally verified bound per source: OpenAI, counting in 2^{O_k(n (log log n)^2/sqrt(log n))} poly(L), ETH corollary informal; Anthropic, the full min{k^2 n log log n/sqrt(log n), k m/sqrt(log m)} bound plus `ETHIsFalse`; Mazor-Pass, none.

## 3. Known conditional results that depended on them

Hypotheses: ETH, s_3 > 0. SETH (k-SAT form), lim_k s_k = 1. Unbounded-width SETH ("CNF-SAT hypothesis"): CNF-SAT with n variables and poly(n) clauses needs 2^{(1-o(1))n}. OV conjecture: OV in dimension omega(log n) needs n^{2-o(1)}; Williams (2005) derives it from unbounded-width SETH.

Resting on ETH through the IPZ sparsification lemma: the SNP picture in which k-SAT, k-Colorability, Independent Set, Vertex Cover and Clique are SERF-complete (IPZ, JCSS 2001, cited in TR26-347); Cai-Juedes: Vertex Cover in 2^{o(k)} poly iff ETH fails; Chen et al.: no f(k) n^{o(k)} Clique; Lokshtanov-Marx-Saurabh 2^{o(k log k)} bounds; Marx: treewidth DP optimal for CSP; the 29 bounds in the ETH chapter of Cygan et al. Stated under SETH: edit distance (Backurs-Indyk), Frechet distance (Bringmann), diameter approximation and the OV family; their proofs reduce from OV or unbounded-width CNF-SAT. Independent hypotheses: APSP, 3SUM, k-Clique, hyperclique, Set Cover Conjecture.

## 4. What becomes unconditional and what does not

If the refutation stands:

- Unconditional positive results: subexponential exact counting for every fixed k, hence 2^{o(n)} algorithms for the SNP-complete problems in their IPZ parameterization. Unrefereed posts: Vertex Cover in 2^{O(k log log k/sqrt(log k))} poly (Sukruth); Exact-One Hitting Set in 2^{o(r)} (Chen-Jiang-Zhu); NTIME(t) in DTIME(2^{O(t/sqrt(log t))}) (Subercaseaux-Strassle); 2^{o(n)} IPS refutations (Szeider); E^NP circuit lower bounds (OpenAI abstract). Kundu et al. (2 Dec) derive 2^{o(k)} poly algorithms for d-Hitting Set, Cluster Editing and Max Leaf Spanning Tree from explicit SAT and counting hypotheses.
- Vacuous as stated, conclusions not refuted (Fortnow): every "under ETH/Gap-ETH/#ETH/k-SAT SETH, X needs ..." theorem. Clique n^{Omega(k)}, Hamiltonian Cycle or Subset Sum 2^{Omega(n)}, treewidth optimality: all lose support, none is contradicted. The SAT algorithm yields no n^{o(k)} Clique algorithm (Ye, arXiv 2605.10219 v3; Szeider) and nothing for Subset Sum or TSP, because encodings blow up the variable count (Fortnow).
- Unaffected: OV-based bounds (edit distance, Frechet, diameter), because OV follows from unbounded-width SETH and the k-dependent exponents (k^2 in Anthropic's bound, O_k in OpenAI's) leave it open; W[1]-hardness and FPT != W[1]; Weak ETH, shown equivalent to Stearns-Hunt's SH by the MIT Hardness Group, under which an s^b blowup reduction still gives a 2^{N^{1/b-eps}} bound; the Set Cover Conjecture and CNF-SAT hypothesis (Szeider).
- Refuted in the same weeks by human-authored papers, two of them reusing an identity decomposition from the OpenAI proof [secondary: Szeider]: the k-Clique hypothesis (Vassilevska Williams-Zamir, 6 Nov); the hyperclique conjecture (Alman, Li, Pant, Pratt, Williams, 3 Nov; Fischer, 2 Nov, "almost entirely due to AI"), with Max-k-SAT in 2^{(1-eps)n} for every k; and 3SUM and APSP (Alman-Vassilevska Williams, 5 Oct). Szeider's k x k Clique Hypothesis (no 2^{o(k log k)} algorithm) survives all of these and recovers 20 of the 29 Cygan et al. bounds verbatim; Molter recovers others under FPT != W[1].

Practice: nothing changes. Dias and Lima: the bound beats 2^n only past n of about 10^32 even with constant 2, and the certified constants need log_2(n+m) > 10^9. Szeider: OpenAI's main construction is exhaustive search until n > 2^{10^10}. Majdoddin: Anthropic's crossover lowered to about 2^{420} clauses at density one, with a structural barrier near 2^{6000} variables. Knapsack and subset-sum cryptanalysis keep 2^{n/2} as the benchmark. The December elliptic-curve announcements are unrelated to ETH.

## 5. Novelty check

Already posted: Fortnow's post; the ethdiscussion.blog results thread; MIT Hardness Group on SH; Szeider's three notes; Molter on FPT != W[1]; Kundu et al.; Karthik C.S.'s announced "PolyFPT" survey; DeMeo on algebraic CSP; Dias-Lima and Majdoddin on constants; complexitylib's vacuity note; popular explainers (seen in search, not evaluated).

Gap: no citation-level ledger of the fine-grained (SETH-side) literature that records, per published lower bound, the exact hypothesis form its proof uses (k-SAT SETH, unbounded-width CNF-SAT, OV, Gap-ETH, k-Clique, hyperclique, APSP, 3SUM), its current status (vacuous, re-anchorable, intact), and which refutation event caused it. Szeider did this for one textbook chapter. No study treats the re-anchoring process itself as a provenance phenomenon.

## 6. Candidate publishable contributions

1. "A hypothesis ledger for fine-grained complexity after October 2026": survey plus public dataset (80 to 120 papers). Venue: SIGACT News complexity column or arXiv cs.CC. Feasible in 2 to 3 months; low risk.
2. "Galactic proofs and the re-anchoring of conditional knowledge": TM&I case study of how a field managed belief under unverified AI results. Venue: Research Policy, Minerva or Science and Public Policy. Feasible in 2 to 3 months; best fit to the doctoral programme.
3. "What Lean verified and what it did not": statement-fidelity audit of the three refutations. arXiv cs.LO/cs.CC note, 1 month; partly anticipated in blog comments.
4. "Why your SAT solver did not change": CACM Viewpoint on crossover points. 1 month; lowest novelty.

Best single idea: item 1, with item 2 on the same dataset.

## 7. Risks and caveats

- No expert verdict exists; a flaw would void sections 4 to 6. An 8 Nov cut-rank objection is unanswered as far as I saw.
- I could not open either preprint PDF; Theorem 1.1 and the SETH/Gap-ETH/NSETH claims rest on secondary reports. The Anthropic OV statement is unresolved.
- The results thread is unrefereed; several entries are AI-generated drafts. Several same-period refutations are human-authored; attributing them to AI would be an error.
- "Vacuous" is a logical status; many conclusions may hold under Weak ETH, OV or k x k Clique. Section 3 attributions are from background knowledge.

## 8. Sources

Opened: https://github.com/openai/math ; https://raw.githubusercontent.com/openai/math/refs/heads/main/CONTENTS.md ; https://raw.githubusercontent.com/openai/math/refs/heads/main/lean/docs/378.md ; https://raw.githubusercontent.com/openai/math/refs/heads/main/lean/ComparatorChallenges/SubexponentialSAT.lean ; https://github.com/unaltuzun/exponential-time-hypothesis-verify ; https://github.com/anthropics/formal-math ; https://github.com/anthropics/formal-math/tree/main/eth ; https://raw.githubusercontent.com/anthropics/formal-math/main/eth/MainResults.lean ; https://hexagonmath.org/2610.00577v1 ; https://eccc.weizmann.ac.il/report/2026/347/ ; https://eccc.weizmann.ac.il/report/2026/333/ ; https://www.johndcook.com/blog/2026/11/28/elementary-refutation-of-eth/ ; https://ethdiscussion.blog/ ; https://ethdiscussion.blog/2026/11/01/announce-your-results/comment-page-1/ ; https://blog.computationalcomplexity.org/2026/10/the-exponential-time-refutation.html ; https://blog.computationalcomplexity.org/ ; https://scottaaronson.blog/ ; https://arxiv.org/abs/2611.00517 ; https://arxiv.org/abs/2611.02650 ; https://arxiv.org/abs/2611.03880 ; https://arxiv.org/abs/2611.05082 ; https://arxiv.org/abs/2611.09764 ; https://arxiv.org/abs/2610.06783 ; https://arxiv.org/abs/2610.41622 ; https://arxiv.org/abs/2611.26080 ; https://arxiv.org/abs/2612.03668 ; https://arxiv.org/abs/2611.41566 ; https://arxiv.org/abs/2611.41330 ; https://arxiv.org/abs/2611.00994 ; https://arxiv.org/abs/2605.10219 ; https://zenodo.org/records/24088151 ; https://zenodo.org/records/24243988 ; https://github.com/cslib-community/complexitylib/pull/1822 ; https://williamdemeo.org/blog/the-eth-refutation-and-its-impact/ ; https://lilting.ch/en/articles/eth-exponential-time-hypothesis-refuted-openai-anthropic ; https://community.openai.com/t/the-exponential-time-hypothesis-is-false/1410073

Seen in search results only: https://arxiv.org/abs/2611.11832 ; https://github.com/laurajoyhutchins/gir-lean ; https://www.lee-miller.com/eth (403) ; https://cellcog.ai/blog/claude-refutes-eth-3-sat/ ; https://www.datacamp.com/blog/ai-exponential-time-hypothesis ; https://artificialsingularity.com/posts/exponential-time-hypothesis-refuted-by-ai/ ; https://thenextweb.com/news/openai-exponential-time-hypothesis-false-kakeya-yang-mills
