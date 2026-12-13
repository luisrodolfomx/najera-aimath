# 16. Innovation economics and strategy: AI-generated mathematics as a technology-management case

Evidence memo, 2026-12-13. Facts (section 2) are kept apart from analysis (sections 3 to 6). Statements I could not confirm are marked [uncertain].

## 1. Scope

Innovation-economics reading of the OpenAI (openai/math) and Anthropic (formal-math, Alpöge) releases of Sep to Dec 2026: cost of a result, the lab race with public timestamps, verification as complementary asset, production regimes with AlphaFold as precedent, consequences outside the frontier (Mexico), thesis questions. Repositories were read directly and counted locally. The search quota ran out mid-task; Elsevier, NBER and nobelprize.org returned HTTP 403, so two Research Policy citations are from memory and marked.

## 2. Documented facts since Sep 2026 relevant to economics and strategy

Corpora and compute

- openai/math was created 2026-10-06 (GitHub API; 19,610 stars on 13 Dec). README: 748 manuscripts in 379 families; "each result used three hours of ChatGPT Pro thinking compute"; "approximately 4,000 problems"; "Some outputs build upon earlier results produced by the models"; manuscripts are "raw research data"; "We defer to the math community completely on matters of credit, precedence, and concurrent work." Model "unreleased"; license Apache-2.0.
- lean/formalization.yaml lists 199 manuscripts with a formalized main result, 26.6% of 748. The README's "~42% top-line results formalized" counts families, a different unit.
- history.md: 7 Oct, three manuscripts withdrawn for a sign error, 14 revised; 26 Oct, ETH-false, released at an Impagliazzo-led working group's request; 23 Nov, "VP and VNP are different" with the note "This result was obtained on November 6, 2026"; 24 Nov, nine manuscripts; 4 Dec, six; 12 Dec, twelve (Schanuel, abc, extended RH) stating that on 7 Dec Alpöge announced Claude-derived results on "several of the problems treated here" and "We wanted to share our own approach."
- anthropics/formal-math was created 2026-08-06 (API; 2,444 stars): six Lean projects, four with "Claude" as author, Apache-2.0.
- Alpöge's RH library (20 Nov; 175,187 modules, about 17 million lines) was declared correct by the Lean FRO and Mathlib Initiative on 21 Nov on four criteria (statement equals Mathlib's RiemannHypothesis; compiles; independent kernel checks). Michael Rubinstein (Waterloo) reproduced the check on university servers on 21 Nov and the 794-module compact edition (Sernau et al., Anthropic, 25 Nov) on 26 Nov; the comparator run took about five hours. Preprints (arXiv 2611.37492, 2611.37167) question vacuous witnesses; the dispute is open [uncertain].

Costs

- ChatGPT Pro tiers cost $100, $200 and $500 a month (OpenAI help center); no per-hour price exists. SemiAnalysis estimated a fully used $200 plan could cost OpenAI up to $14,000 a month to serve (via CloudZero) [third-party estimate].
- UK AcadMathSci preprint (Reisinger et al., 28 Oct 2026): routine attempts cost "a few pounds to a few hundred pounds per problem"; "the cost per solved problem fell by 60–78% between June and October 2026"; a Navier–Stokes run of about 130 billion output tokens is "roughly £5M at list prices"; "only 11% report institutional funding for their primary AI tool"; OpenAI's October attempt "succeeded in roughly one case in ten".
- Cost of Knowledge (Andrew and Baker, Sydney, 15 Oct 2026): conservative full cost of US$70,000 for one social-science article at a US public doctoral university.

Infrastructure, reactions, precedents

- Lean FRO: founded July 2023 under Convergent Research; funders include Gerko ($5M; another $5M went to a Mathlib Initiative, 2025), Sloan, Merkin, Simons, Harmonic, Amazon (2026, largest) and XTX.
- "A Severe Misalignment of AI in Mathematics" (mathandai.org, 11 Sep 2026): 28 Fields medalists listed today, 25 at launch (Scientific American, 14 Sep). Association for Human Mathematics (ahmath.org, Sep 2026) claims 1,200+ members who "refuse to collaborate with AI corporations". Tao's "Math 2.0" (blog, 10 Oct 2026): proof scarcity has become proof abundance; the "informal gift economy is not compatible with this 21st century".
- Nee et al. (arXiv 2609.04872): mathematics arXiv submissions Jan to Aug 2026 ran 11.9% above a synthetic control.
- AlphaFold precedent: database released July 2021; 200M+ structures, 3M+ users in 190+ countries, 1M+ in low- and middle-income countries; Nobel Chemistry 2024 (DeepMind, 25 Nov 2025). Hill and Stein (NBER w35143, 2026, via RePEc): basic research on proteins lacking prior structures rose 15–40% relative to others.
- Hao, Xu, Li and Evans (arXiv 2412.07727, accepted at Nature): AI-using scientists publish 3.02x more and earn 4.84x citations while the topic space shrinks 4.63%.

## 3. Theoretical lenses and how each applies

- Method of invention. Cockburn, Henderson and Stern (2018) framed deep learning as an "invention of a method of inventing"; Bianchini, Müller and Pelletier (2022) and Agrawal, McHale and Oettl (2024), both Research Policy, extend it to science [from memory, pages not opened]. Observed yield: 748 manuscripts and 379 families from about 4,000 problems give 19% and 9%, matching the UK "one in ten". Order-of-magnitude estimate [uncertain]: at $5–20 serving cost per Pro-hour (from the SemiAnalysis figure), a result costs $15–60 in marginal inference and $150–600 per kept family once failed attempts are charged. A human paper costs months of salary. Training (fixed, billions) and human verification are excluded; the labs externalize the latter.
- Race and disclosure. Loury (1979), Dasgupta and Stiglitz (1980) and Fudenberg et al. (1983) model preemption; Baker and Mezzetti (2005) model disclosure as a race strategy. Timestamped releases work as prior-art publication: "obtained on November 6" and the 12 Dec "own approach" are preemptive signals; "defer to the math community on credit" disclaims formal priority while the timestamp stands. Merton (1957) and Dasgupta and David (1994): priority is open science's currency, which the labs spend without joining its institutions.
- Complementary assets. Teece (1986): the closed model is the appropriable core; outputs go out under Apache-2.0 because value is captured through the model and the capability signal, while verification (Lean, Mathlib, FRO, volunteer checkers) is an asset the labs do not own. The 7 Oct error cascade and the lead's finding that December results rest on 27 earlier manuscripts on average (1.3 in October) show increasing returns to the corpus and correlated error risk at once.
- Regimes. Gibbons et al. (1994) Mode 2 fits the lab plus FRO plus volunteer-checker configuration; Nelson and Winter (1982) explain why refereeing routines fail under proof abundance; Furman and Stern (2011) and Williams (2013) frame open databases as cumulative-research infrastructure.

## 4. Analysis: what changes for labs, universities, governments and firms

Labs. Mathematics is the cheapest domain for demonstrating capability because formalized output is self-certifying. The dominant strategy is open outputs, closed model, fast timestamps, deferral of credit disputes to a community with no standing to adjudicate them, and verification cost shifted to public infrastructure.

Universities. The scarce input moves from proof production to problem choice, statement formalization, audit and exposition (Tao; Reisinger et al.; Lehalle, arXiv 2611.12943). Volunteer refereeing cannot absorb 748 manuscripts; the UK menu (tokens on grants, sector licences, an observatory, credit guidance) is the first institutional response.

Governments outside the frontier. SECIHTI's 2026 agenda covers an AI ethics declaration with ATDT (Jan), a national AI policy (Aug) and the Coatlicue supercomputer; nothing addresses formal verification (communiqués seen in search). The Lean events page lists one Latin American event (CICM 2025, Brasília). Rubinstein's replication shows independent checking needs a university cluster and a few trained people, within reach of UNAM, CIMAT or IPN [uncertain: Lean groups in Mexico not verified]. A national verification node is a low-capital, high-skill complementary asset; olympiad pipelines are the talent source.

Firms. Dependence on one vendor's unreleased model concentrates bargaining power (the UK paper cites a June 2026 access withdrawal); verification and audit services are a plausible market.

## 5. Novelty check

Existing: AlphaFold diffusion (Hill and Stein; IGL); AI-use productivity (Hao et al.); arXiv output shift (Nee et al.); policy snapshot (Reisinger et al.); essays on proofs and papers (Lehalle; Fukui, arXiv 2611.38553; Weinreich, arXiv 2608.02859); technical audits of the RH archive (arXiv 2611.37492, 2611.37167, 2611.38669); the Jiang et al. survey (arXiv 2607.07779). Gap: no study treats the two corpora as a strategic race with timestamped disclosure, measures cost per verified result, analyzes dependency and error propagation in a machine-generated corpus, treats verification as a complementary asset, or addresses peripheral-country strategy.

## 6. Candidate publishable contributions

1. "Preemption in the open: timestamped disclosure in the OpenAI–Anthropic mathematics race." Research Policy. Event study of release timing around rival announcements from commit, history.md and arXiv dates. 1–2 months; all data public.
2. "Standing on its own shoulders: cumulative dependency and error propagation in an AI research corpus." Quantitative Science Studies. The lead's dependency graph (27 vs 1.3) plus the 7 Oct withdrawal cascade. 1–2 months.
3. "The cost of a theorem: marginal cost, yield and verification in machine-generated mathematics." TF&SC. Cost model with sensitivity ranges. 2–3 months; serving cost is unobservable.
4. "Verification as complementary asset: Lean, Mathlib and value capture." Technovation. Case study of FRO funding, the 21 Nov certification and independent checkers. 2–3 months.
5. "Diffusion of AI-generated theorems into human literature." QSS. Citation tracking of the 748 preprints and time-to-verification per family. 3 months; early signal only.
6. "Peripheral science under proof abundance: a verification-capacity strategy for Mexico." Technovation or TF&SC. 2–3 months.

## 7. Risks and caveats

Compute figures are self-reported and unaudited; no lab discloses cost. The 42% and 26.6% shares use different denominators; my family count (373) differs from the README's 379. The RH certification is contested in preprints. Two Research Policy citations were not opened today. Mexico's formalization capacity was not verified. Diffusion studies have under three months of data; the declaration and AHM suggest part of the field may refuse to cite, biasing any diffusion measure.

## 8. Sources

Opened: https://github.com/openai/math ; https://raw.githubusercontent.com/openai/math/main/history.md ; https://raw.githubusercontent.com/openai/math/main/README.md ; https://raw.githubusercontent.com/openai/math/main/CONTENTS.md ; https://raw.githubusercontent.com/openai/math/main/lean/formalization.yaml ; https://api.github.com/repos/openai/math ; https://github.com/anthropics/formal-math ; https://api.github.com/repos/anthropics/formal-math ; https://www.unite.ai/openai-adds-12-manuscripts-claiming-riemann-and-abc-proofs/ ; https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ ; https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ ; https://lean-lang.org/fro/about/ ; https://www.renaissancephilanthropy.org/insights/lean-fro-and-mathlib-receive-10m-from-xtx-markets-founder-alex-gerko-to-further-advance-the-use-of-ai-for-mathematical-research ; https://www.acadmathsci.org.uk/wp-content/uploads/2026/10/Mathematical_Sciences_AI_AcadMathsSci_Oct2026_preprint_final.docx.pdf ; https://help.openai.com/articles/9793128-about-chatgpt-pro-tiers ; https://www.sydney.edu.au/news-opinion/news/2026/10/15/what-the-public-invests-to-produce-research.html ; https://mathandai.org ; https://ahmath.org ; https://www.scientificamerican.com/article/25-winners-of-maths-nobel-prize-decry-the-ai-invasion-of-their-discipline/ ; https://terrytao.wordpress.com/2026/10/10/math-2-0/ ; https://teorth.github.io/tao-web/ai-views.html ; https://alpo.ge ; https://www.anthropic.com/news ; https://deepmind.google/blog/alphafold-five-years-of-impact/ ; https://ideas.repec.org/p/nbr/nberwo/35143.html ; https://arxiv.org/abs/2609.04872 ; https://arxiv.org/abs/2611.12943 ; https://arxiv.org/abs/2608.02859 ; https://arxiv.org/abs/2611.38553 ; https://arxiv.org/abs/2607.07779 ; https://arxiv.org/abs/2412.07727 ; https://leanprover-community.github.io/events.html

Seen in search results only: https://www.nber.org/chapters/c14006 ; https://www.cloudzero.com/blog/how-much-does-chatgpt-cost/ ; https://arxiv.org/pdf/2611.37492 ; https://arxiv.org/pdf/2611.37167 ; https://arxiv.org/pdf/2611.38669 ; https://www.innovationgrowthlab.org/wp-content/uploads/2025/11/ai_in_science_af2_igl_full.pdf ; https://www.secihti.mx/wp-content/uploads/2026/01/Comunicado_conjunto_Secihti_ATDT_IA_29012026.pdf ; https://enbc.secihti.mx/wp-content/uploads/2026/08/Comunicado-No.-55-CIENCIA-13-08-2026.pdf ; https://www.nber.org/papers/w35143 (403)
