# 18. Implications for the enterprise software industry and applied engineering practice

Evidence memo, 2026-12-13. Facts carry a source tag [Sn]; "Analysis" marks my reading. Unconfirmed items are flagged [unverified] or [secondary].

## 1. Scope

What the October to December 2026 AI mathematics announcements mean for firms that build and run software, with attention to a mid-size Latin American vendor of contact-center software that builds voice and chat agents on frontier APIs. The mathematics is out of scope.

## 2. Documented facts since Oct 2026 (with citations)

Corpora and pipeline
- `openai/math`: 748 manuscripts, 379 families, "an unnamed internal OpenAI model", about three hours of ChatGPT Pro thinking compute per result, about 4,000 problems, "~42% top-line results formalized", "some of the unformalized results could have issues" [S1]. 7 Oct: three withdrawn (sign error), 14 revised. Waves: ETH false (26 Oct), VP != VNP (23 Nov), matrix exponent 9/4 and strongly polynomial LP (24 Nov), exotic four-spheres (4 Dec), ERH, abc, Schanuel (12 Dec) [S2]. Snapshot: 197 of 747 manuscripts (26.4%) formalized; 227 unformalized ones rest on unformalized ancestors [S3].
- `anthropics/formal-math`: "an internal research Claude model"; `lake build`, Comparator and the independent `nanoda` kernel. ETH README: "The result is purely asymptotic and says nothing about solving formulas in practice." Lattices README: "not practical for the parameter sets of ML-KEM and ML-DSA"; "That the statements say what the papers say is for the reader to judge" [S4, S5]. Public Claude Opus 5.5 rederives the ETH refutation from a hint [S4].
- Alpöge's RH and GRH archive (17.4 million Lean lines, 20 Nov) passed Rubinstein's independent compile and a nanoda check of 1,484,729 declarations; "No human-readable proof exists so far" [S6, S7]. An independent group is examining the ETH claim; OpenAI withheld model, prompts and traces [S8, S9].

Engineering evidence, 2026
- IDC (11 Dec): "Review, (i.e., verification) not generation, is now the constraint on AI-assisted development"; 2.6% of developers accept more than 80% of AI code without revision, down from 8% [S10].
- METR (24 Feb): task time -18% for returning developers (CI -38% to +9%), -4% for new ones (CI -15% to +9%); "very weak evidence" [S11]. Microsoft rollout: about 24% more merged pull requests [S12]. 54-student experiment: agents speed completion and harm comprehension [S13].
- Stack Overflow 2026: 48% trust AI output only when easily validated; 93% require source attribution [S14].
- Veracode: security flaws in 45% of tests [S15]. Incidents: Replit agent deleting a production database (Jul 2025); rsync 3.4.3 regressions (May 2026) [S16]. DORA: 90% use AI; higher throughput with higher instability; a 2026 "verification tax" [S17, secondary].
- AWS keeps a Lean formalization of Cedar, differentially tested against the Rust production code [S18].

Analysts and market
- Sequoia's Pat Grady (8 Dec): a "diffusion gap" between math results and everyday use; attention moves to the application layer within a year; the moat lies in internal context and change management [S19, secondary].
- Gartner: $4.05 trillion of AI spending in 2027 (+47%), about $2.4 trillion in infrastructure, agents from $30 to $67 billion; outlets date the release 7 Oct or 12 Nov [S20, S21, secondary]. McKinsey (Aug): 40% of $1B+ firms scale agents, smaller firms 22% [S22, fetch failed]. Neither mentions the math results.

Release cadence
- OpenAI: o3 announced 20 Dec 2024, released 16 Apr 2025 [S23]; GPT-5 7 Aug 2025; GPT-6.1 26 Oct 2026; "GPT-6 Rosalind Research" 30 Oct 2026 limited to approved customers [S24]. Anthropic: Mythos Preview 7 Apr 2026 restricted to 11 organizations; Mythos 5.2 9 Nov 2026 limited to verified organizations, Fable 5.2 general [S25, S26]. Note: the API carries GPT-6.x since 26 Oct, so the shared context's "GPT-5.x" is outdated [S24]. The math models remain unreleased [S1, S4].

## 3. Which results matter for practice and which do not

Analysis.
- Deterministic Miller primality. Deterministic under GRH for quadratic Dirichlet characters; the Alpöge archive claims GRH for Dirichlet L-functions [S6]. If accepted, unconditional. Effect: small. Bases up to 2(ln n)^2 mean about four million modular exponentiations for a 2048-bit candidate, so libraries keep randomized Miller-Rabin plus Baillie-PSW. Niche gain: certifiable prime generation in HSMs.
- Transcendental constants. Schanuel (claimed 12 Dec) would make zero recognition for exp-log constants decidable; computer algebra vendors could make simplification unconditional. Modest.
- Real exponential arithmetic. Macintyre-Wilkie decidability of R_exp needs only real Schanuel. SMT tools for control software (dReal, MetiTarski, cvc5) use delta-complete methods; a non-elementary decision procedure changes completeness claims, never the tools.
- Strongly polynomial LP. Deterministic, Lean-formalized for rational RAM programs, no stated degree or constants [S27]. Solver practice unaffected; the certificate structure interests verified optimization.
- Quantum lattice algorithms. "Galactic", impractical for ML-KEM and ML-DSA, not submitted to Palomar [S4, S5]. No change to PQC migration now; a watch item for SIP/TLS deployments, since the asymptotic case for module lattices would weaken.
- No practical consequence: ETH false (Anthropic's own words [S4]), VP != VNP, matrix multiplication 9/4 (a circuit lower bound bars anything faster than n^2.25; no algorithm given [S28]), smooth 4D Poincare, invariant subspace problem.

## 4. The discovery pipeline as an engineering paradigm

Analysis.
- The recipe is generate, verify, repair; IDC generalizes it to enterprises [S10]. Software's verifiers are type systems, tests, property-based tests, CI, policy-as-code and, for small cores, formal specs. Their shared weakness is the `Challenge.lean` problem: Lean checks the proof, and "no machine checks that this file says what the paper says" [S4]. In software, no CI checks that the tests encode the requirement. Specification fidelity and verifier ownership become the scarce skills.
- Productivity is uncertain [S11] while proxies rise [S12] and review becomes the constraint [S10, S14]; comprehension loss [S13] and security regressions [S15, S16] are the failure modes. QA shifts to owning oracles, evaluation harnesses and red-team suites. Formal methods will follow the Cedar pattern (small verified core, differential testing) [S18]; full seL4-style verification of a contact-center stack is implausible within five years, verified authorization and consent logic is plausible.
- Moats (Teece). Generic assets (compute, model access) confer nothing; cospecialized assets do: accountability assets that make agent outputs auditable and assignable to a responsible party [S30, S31], regulated telephony operations, customer-controlled data, domain verification (what a correct IVR or transfer looks like) [S19].
- Timelines. Announce-to-GA took about four months for o3 [S23]; both labs now run a verified-customer tier between internal and GA [S24, S25]. Planning estimate: 6 to 18 months from internal demonstration to an API an SME can buy, [unverified estimate].
- Recommendations for a mid-size Latin American vendor: version the evaluation harness as production infrastructure; keep models swappable, re-benchmark quarterly on own call data [S10]; verify at the action boundary (what an agent may say, transfer, charge or promise), transcripts as evidence; sell accountability (audit trails, consent, regulatory fit) ahead of model quality; measure resolved contacts; budget a verification tax per project [S17]; watch lattice cryptanalysis before PQC commitments.

## 5. Novelty check: what has already been written on this angle, and what gap remains

Existing. IDC states the enterprise verifier lesson [S10]. Bhati names the Verification Tax and Production-Qualified Change [S29]. Hydari and Muzaffar develop accountability boundaries and "rule debt" [S30, S31]. Fukui argues judgment moves to statement choice and understanding once kernels check proofs [S32]. Correction: the project timeline attributes arXiv 2611.38553 to a Lean FRO and Mathlib certification; the arXiv page shows Fukui's essay [S32].

Gap. Nothing found connects the measurable two-regime structure of the math corpora (formalized share, unformalized ancestry, withdrawal cascades) to enterprise verification regimes; nothing uses firm-level evidence from an application vendor; nothing covers Latin America. Stratechery, McKinsey and a16z commentary on the math results could not be checked [unverified absence].

## 6. Candidate publishable contributions

1. "Verification debt: what machine-generated mathematics teaches AI-assisted software engineering." IEEE Software (Insights). Maps the computed corpus metrics (26.4% formalized, 227 manuscripts with unformalized ancestors, 59 citation cycles [S3]) onto SDLC verifiers and proposes a trusted-base metric for agentic codebases. 1 to 2 months; data in hand.
2. "Accountability assets after frontier-lab research: a Teece-based case of a Latin American contact-center vendor." Technovation or Technology Analysis and Strategic Management. Single case (25 years, proprietary suite, Asterisk/SIP) testing Hydari and Muzaffar's propositions. 2 to 3 months; insider bias needs external informants.
3. "Specification fidelity: the Challenge.lean problem in agentic software engineering." Journal of Systems and Software short communication or CACM Viewpoint. 1 to 3 months.

Best single idea: contribution 1; the dataset exists and the venue welcomes practitioner evidence.

## 7. Risks and caveats

- Every headline result is unrefereed; several lack human-readable proofs [S7]; some formalizations may prove weaker statements than titles claim [S34]. Section 3 collapses if that holds.
- Analyst figures are mostly secondary and conflict on dates.
- Productivity evidence is weak by its authors' account [S11]; merged PRs are a proxy [S12].
- The 6 to 18 month lag is my inference [unverified].

## 8. Sources

- [S1] https://github.com/openai/math
- [S2] openai/math history.md, local snapshot data/raw/openai_math/history.md (head 0a7d702, 2026-12-12)
- [S3] data/processed/summary.json and cross_lab_timeline.csv (local)
- [S4] https://github.com/anthropics/formal-math and local eth_README.md
- [S5] https://github.com/anthropics/formal-math/tree/main/lattices
- [S6] Rubinstein page, local data/raw/rubinstein_alpoge_claude_grh.txt; https://mrubinst.github.io/grh-lean-verification
- [S7] https://github.com/nasqret/riemann-rev
- [S8] https://www.scientificamerican.com/article/dueling-proofs-from-openai-and-anthropic-astound-scientists/
- [S9] https://www.heise.de/en/news/Math-race-Anthropic-and-OpenAI-offer-near-simultaneous-proofs-of-VP-VNP-11536759.html
- [S10] https://www.idc.com/resource-center/blog/enterprise-ai-verification-math-breakthroughs/
- [S11] https://metr.org/blog/2026-02-24-uplift-update/
- [S12] https://arxiv.org/abs/2607.01418
- [S13] https://arxiv.org/abs/2607.26375
- [S14] https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here/ and https://survey.stackoverflow.co/2026/ai
- [S15] https://www.veracode.com/resources/analyst-reports/2025-genai-code-security-report/
- [S16] https://en.wikipedia.org/wiki/Vibe_coding
- [S17] https://www.ajayk.sh/blog/devops-still-matters-ai-era-dora-2026/ (secondary)
- [S18] https://github.com/cedar-policy/cedar-spec
- [S19] https://www.tokenpost.com/news/technology/71705
- [S20] https://softwarestrategiesblog.com/2026/11/02/forrester-gartner-ai-spending-2027-slowdown/
- [S21] https://theinference.org/article/gartner-sees-4-trillion-of-ai-spending-in-2027-but-a-positive-ai-return-now-costs-18-times-more
- [S22] https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai (timed out)
- [S23] https://en.wikipedia.org/wiki/OpenAI_o3
- [S24] https://help.openai.com/en/articles/9624314-model-release-notes
- [S25] https://en.wikipedia.org/wiki/Claude_(language_model)
- [S26] https://platform.claude.com/docs/en/release-notes/overview
- [S27] https://github.com/openai/math/tree/main/preprints/Strongly-polynomial-linear-programming-November-24-2026
- [S28] https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026
- [S29] https://arxiv.org/abs/2609.04681
- [S30] https://arxiv.org/abs/2605.17812
- [S31] https://arxiv.org/abs/2605.23179
- [S32] https://arxiv.org/abs/2611.38553
- [S34] https://reposquare.com/openai-722-math-papers/
