# Memo 10. Local smoothing, Kakeya and restriction in all dimensions

13 Dec 2026. Web search ran out midway; later checks used direct fetches of primary documents and pdftotext on the OpenAI PDF. [uncertain] marks unconfirmed items.

## 1. Scope

Consequences of "Local smoothing for the Euclidean wave equation" (author "OpenAI", dated 25 Oct 2026, added to github.com/openai/math on 26 Oct, result family 079) for Euclidean harmonic analysis, dispersive PDE, incidence geometry and additive combinatorics, and applied mathematics; reactions of harmonic analysts; verification status. Proof correctness is not assessed.

## 2. The claimed results and their verification status as of 13 Dec 2026

Claims. Theorem 1.1: for n >= 2, 2 <= p < infinity and eps > 0, ||U(T)f||_{L^p(R^n x [1,2])} <= C ||J^{s+(p)+eps} f||_p with s+(p) = max(0, (n-1)/2 - n/p); eps = 0 at p = 2. Everything rests on Theorem 1.2, a critical annular estimate at p_c = 2n/(n-1) with loss [log(2+N)]^{2/p_c}, proved with a conserved positive current and a quaternionic Monge-Ampere equation on fibers. Corollaries: Bochner-Riesz for 1 <= p <= infinity in the strict range delta > max(0, n|1/p - 1/2| - 1/2); maximal Bochner-Riesz and Stein's square function for p >= 2; extension estimates L^a -> L^b for sphere, truncated cone and compact paraboloid in the open range b > 2n/(n-1), b > ((n+1)/(n-1)) a'; Schrodinger local smoothing in n-1 dimensions; the Kakeya maximal conjecture (L^n -> L^n(S^{n-1}), loss delta^{-eps}); full Hausdorff dimension of every Kakeya set; the Nikodym maximal estimate.

Timeline (OpenAI's account): output 18 Oct, Lean 19 Oct, release 26 Oct; manuscripts are "a form of raw research data"; no shepherd group.

Lean. `lean/ComparatorChallenges/LocalSmoothing.lean` states six theorems, each closed with `sorry` by design; `.../LocalSmoothing/Comparator.lean` discharges them by delegating to the OAI modules LocalSmoothing (16 files), BochnerRiesz, Restriction, Kakeya (29 files) and SquareFunction; it has no `sorry` or `axiom`. The six statements: Theorem 1.1; Bochner-Riesz, spherical extension and Stein square function in their strict ranges; Kakeya maximal; `IsKakeyaSet F -> dimH F = n` with no measurability. Not formalized: Nikodym, cone and paraboloid restriction, Schrodinger, maximal Bochner-Riesz, the log power of Theorem 1.2, curved-Kakeya consequences. The full axiom footprint is uncompiled [uncertain]. The paper never mentions Lean. The community site oai-math-revised states "Nobody has checked whether the Lean statements say what the paper claims" (updated 11 Dec; human notes "No notes yet").

Dependencies. The bibliography cites three corpus manuscripts: [62] 4D Kakeya Hausdorff (24 Sep), [63] Kakeya maximal in 3D (23 Sep), [64] "Elliptic capacity propagation and Fourier restriction to the sphere" (24 Sep); [62] and [63] appear as "separate" comparison results, so the Kakeya corollary does not rest on them. The pipeline counts six dependencies; I located three and did not find the in-text use of [64] [uncertain]. The family also holds a 3D "Critical local smoothing" manuscript (24 Sep). The LOT system (humanfia/kakeya-four-dimensions-lean) reports a sorry-free formalization of the 4D theorem (22 Oct, self-reported "FAITHFUL"); none for family 079.

Human engagement. Xiangyu Wang (UIUC) posted an exposition (arXiv:2611.30274, 23 Nov) that leaves open whether one or two logarithms are needed at p_c, claims no independent verification, and used ChatGPT and Claude. Kulkarni (arXiv:2611.41538, 30 Nov) says the manuscript "resolves the Kakeya conjecture in full" yet still proves a sticky-set bound for n >= 5. Alex Iosevich (Rochester) told Al Jazeera (27 Oct) that OpenAI "appeared to have" cracked the conjecture, a "historic development" (the shared context says "major" [discrepancy flagged]); the article's "previously only proved in three dimensions" conflicts with OpenAI's page (two dimensions, 2019). No statement by Guth, Hong Wang or Zahl was found; Tao's 1 Nov post is Calegari's guest essay on the releases generally; Tao's 6 Oct Mastodon post says open problems "are now being harvested at large scale in an unsustainable fashion". Wikipedia: "not peer reviewed".

## 3. Known conditional results that depended on them

All hold if the manuscript is correct.

- Sogge (Invent. Math. 104, 1991; Beltran-Hickman-Sogge, Props. 39-40): local smoothing for e^{it sqrt(-Delta)} in R^n implies Bochner-Riesz in R^n.
- Tao (Duke Math. J. 96, 1999): Bochner-Riesz implies Stein's restriction conjecture for the sphere. The Kakeya-Nikodym maximal equivalence is from memory [uncertain]; the manuscript reaches Nikodym by a projective change of variables.
- Bourgain (1991) and Beckner-Carbery-Semmes-Soria (1989): restriction implies Hausdorff Kakeya and Kakeya maximal bounds (randomization).
- Tao's survey (math/0311181), Problem 3.3(a): Kakeya maximal implies Minkowski dimension n for Besicovitch sets.
- Nadjimzadah (arXiv:2609.06299, v2 20 Oct 2026): if the Kakeya set conjecture holds in all dimensions, curve families whose curved Kakeya sets have full dimension are dense among Hormander-type families; Section 9.4 invokes it.
- Rogers (Adv. Math. 219, 2008), per a search snippet [uncertain]: Schrodinger local smoothing is equivalent to paraboloid restriction; Section 12 derives it through Lee-Rogers-Seeger (2013).
- Katz-Laba-Tao (via Kulkarni): X-ray estimates imply Minkowski bounds; the conclusion is now unconditional, the X-ray estimate is not.

## 4. What becomes unconditional and what does not

Unconditional (given correctness): the chain local smoothing => Bochner-Riesz => restriction => Kakeya closes in every dimension. Previously Bochner-Riesz and restriction were settled only for n = 2 (Carleson-Sjolin; Zygmund 1974) and Kakeya for n <= 3 (Davies; Wang-Zahl 2025); Sogge's 2026 laudatio still calls higher-dimensional Bochner-Riesz open. Also: Stein square function for all p >= 2 (Lee-Rogers-Seeger had p >= 2 + 4/n); Kakeya maximal where Hickman-Rogers-Zhang had partial bounds; curved Kakeya for dense families.

Not implied:
- Endpoints. Section 8 shows Sobolev order zero fails for 2 < p <= p_c, so eps stays; the optimal log power at p_c lies between 1/p_c and 2/p_c (open). Bochner-Riesz at the critical index, the restriction critical line b = ((n+1)/(n-1)) a' for n >= 3, and weak-type endpoints are excluded (the Lean statements are strict; Tao's survey sees "no hope" at p' = 2n/(n-1)). Maximal Bochner-Riesz for p < 2 is unclaimed.
- Decoupling: Bourgain-Demeter is an input; no new decoupling or reverse square function is claimed.
- Variable coefficients: the Beltran-Hickman-Sogge FIO conjecture stays open; Minicozzi-Sogge show some 3-manifolds need p >= 10/3; even-dimensional manifold cases remain partial (Gan-He-Li-Wu; X. Wang 2026).
- Furstenberg sets in R^n, n >= 3, remain open (Ren-Wang settled the plane); Kakeya is the special case.
- Finite-field Kakeya was Dvir's theorem (2008). Sum-product theory (Bourgain 1999; Katz-Tao; Bourgain-Katz-Tao 2004) was used to bound Kakeya, so nothing new flows back.
- Applied mathematics. Compressed sensing (Candes-Romberg-Tao 2004) rests on sparsity-based uncertainty principles; I found no paper linking it to Kakeya or restriction. Tomography rests on X-ray inversion and Sobolev stability, while Kakeya maximal bounds are dual L^n estimates with eps loss: a conceptual link only. Bochner-Riesz L^p summability of Fourier integrals is settled in the strict range, without constants. No direct engineering consequence identified.

## 5. Novelty check

Posted since 26 Oct: X. Wang's exposition; Kulkarni's citation plus alternative partial proof; AI-generated "unreviewed" notes on oai-math-revised, no human notes; LeanReviewBench (arXiv:2611.30361, 23 Nov), a benchmark for formal-informal statement alignment over 18 Lean projects that does not treat this family; press coverage without a consequences map. Gap: no human audit of the six Lean statements against the conjectures; no inventory of conditional theorems made unconditional; no account of the September 3D and 4D manuscripts' supersession; no study of the "harvesting" effect on the human Kakeya program. Lean Zulip, MathOverflow and Guth or Zahl statements were not searched [coverage gap].

## 6. Candidate publishable contributions

1. "Formal coverage versus informal claim: a provenance audit of OpenAI's local smoothing family". Target: AI4Math workshop (ICLR or NeurIPS 2027) or ITP/CPP workshop. Method: mine family 079; citation graph with post-announcement revisions of human preprints (Guth-Wang-Zahl v2 11 Oct, Nadjimzadah v2 20 Oct, X. Wang v4 16 Oct); coverage matrix of eleven claimed corollaries against six formal statements. Feasibility high, 4-6 weeks, public data. Best single idea.
2. Statement-fidelity audit of the six Lean declarations with a harmonic analyst co-author, LeanReviewBench-style prompts plus human review. Feasibility moderate, 2-3 months.
3. "Conjecture harvesting and research displacement": the Kakeya community's response (Kulkarni, Tao, Calegari), Sep-Dec 2026. Target: Research Policy or Minerva. Feasibility moderate; interviews needed.
4. Press-accuracy note for JCOM. Feasibility high; low impact.

## 7. Risks and caveats

No published human verification exists; Lean certifies derivations from statements whose fidelity is unchecked; OpenAI withdrew three of 722 earlier manuscripts a day after release (press report); retraction risk is real. I read the abstract, Sections 1.1-1.4, Section 8 headings and bibliography, not all 59 pages. The three-versus-six dependency count is unresolved. Press quotations came through summarizing fetches; re-read before citing.

## 8. Sources

- https://openai.com/index/building-scientific-understanding-with-academic-communities/
- https://github.com/openai/math (README, CONTENTS.md, history.md, lean catalogue and docs/079, LocalSmoothing challenge and Comparator files, 25 Oct preprint folder)
- https://mathcommunity.github.io/oai-math-revised/papers/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/
- https://arxiv.org/abs/2611.30274 ; https://arxiv.org/abs/2611.41538 ; https://arxiv.org/abs/2611.30361 ; https://arxiv.org/abs/2609.06299 ; https://arxiv.org/abs/2609.34675 ; https://arxiv.org/abs/2609.40161 ; https://arxiv.org/abs/2601.14411
- https://arxiv.org/abs/1909.10693 ; https://arxiv.org/abs/1908.05589 ; https://arxiv.org/abs/1812.11616 ; https://arxiv.org/abs/2502.05973 ; https://arxiv.org/abs/2512.09397
- https://ar5iv.labs.arxiv.org/html/math/0311181 ; https://ar5iv.labs.arxiv.org/html/math/0008098 ; https://arxiv.org/abs/math/0301343 ; https://arxiv.org/abs/0803.2336 ; https://arxiv.org/abs/math/0409186 ; https://arxiv.org/abs/1805.02775 ; https://arxiv.org/abs/2308.08819
- https://github.com/humanfia/kakeya-four-dimensions-lean ; https://thsis.org/ledger/openai-math-074
- https://www.aljazeera.com/economy/2026/10/27/ai-makes-discoveries-in-mathematics-computer-science-physics-openai-says
- https://www.scientificamerican.com/article/dueling-proofs-from-openai-and-anthropic-astound-scientists/
- https://madrobot.blog/2026/10/27/openai-ai-proofs-kakeya-eth-yang-mills-claude/
- https://terrytao.wordpress.com/2026/11/01/mathematics-has-changed-lets-act-like-it/ ; https://mathstodon.xyz/@tao/117395268889583356
- https://www.quantamagazine.org/updates/transformation/ ; https://en.wikipedia.org/wiki/Restriction_conjecture ; https://en.wikipedia.org/wiki/Kakeya_set
