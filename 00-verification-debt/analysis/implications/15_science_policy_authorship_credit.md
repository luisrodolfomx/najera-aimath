# 15. Science policy, authorship, credit, prizes and research evaluation

Evidence memo, 13 December 2026. Section 2 reports only what was checked against a source opened or seen that day; uncertain items are marked **Uncertain**. Sections 3 to 7 are my analysis.

## 1. Scope

Covered: AI-authorship rules of publishers, journals and arXiv; Clay rules and the 4 Dec 2026 Clay statement; Fields/Abel/Breakthrough; priority in the concurrent postings (ETH 26 Oct, VP≠VNP 23 Nov, RH 20 Nov and 12 Dec); the "research data" framing; hiring, tenure, PhD evaluation; funders; proposed norms and registries; SECIHTI/SNII. Limits: the search quota ran out mid-task; COPE, IMS, ACM and AMS Notices pages blocked fetching, so those rest on secondary sources.

## 2. Documented positions and decisions since Sep 2026 (with citations)

**Labs.** OpenAI's README: manuscripts "produced by an unnamed internal OpenAI model"; "best understood as a form of raw research data, rather than polished academic papers"; "We defer to the math community completely on matters of credit, precedence, and concurrent work" [1]. An OpenAI spokesperson: "the paper is the result of work from everyone at OpenAI" [16]. Anthropic's VP≠VNP folder: "discovered by an internal research Claude model... Both were written by AI models, and no human mathematician has checked the proof"; author line "Claude (Anthropic)" [3]. OpenAI's RH manuscript reportedly says "The present work makes no claims of priority" (**Uncertain**: via a secondary blog [4]).

**Concurrent postings.** ETH: OpenAI posted 26 Oct, Anthropic hours later under "Claude, Anthropic."; both say the core idea was found on 16 Oct [5]. VP≠VNP: Anthropic first on 23 Nov, OpenAI "a few hours later"; OpenAI's history file dates its result to 6 Nov; Anthropic's date is unknown [6]. Alpöge dates RH to 16 Nov [16].

**Journals and publishers (Oct to Dec 2026).** Annals of Mathematics: "All manuscripts must include an AI USE DECLARATION"; "AI agents cannot be named authors" [7]. Bernoulli (from 8 Nov): "Only humans may be listed as authors"; mandatory statement on AI "in proof development, writing and exposition" [8]. IMS journals (EJP, ECP, AIHP, from 8 Nov): humans-only authorship, mandatory statement, possible bans (**Uncertain**: IMS page blocked; via Papex [9]). MSP draft (1 Nov): identify "which results, proofs, computations, or passages" AI produced; no authorship clause [10]. LMS (Dec 2026): declaration naming the model; no AI author [11]. Five probability journals closed submissions on 19 Oct over volume the SMF links to AI [12]. Springer Nature and Elsevier bar AI authorship; Elsevier (Dec 2026): "Authorship comes with responsibilities that only a person can hold" [13][14]. STOC 2027: "Only human individuals may be listed as authors"; non-anonymous; "Proofs must be provided that can enable the main mathematical claims of the paper to be fully verified" [15]. arXiv: two submissions a month from 1 Oct because "AI tools are making it easy for authors to flood arXiv" [17]; no AI author [18]. **Uncertain**: a new endorsement rule appears in one secondary source only; COPE's 2023 no-AI-author position is still the one cited; no AMS journal rule found, though the AMS reprinted the IMU-endorsed Leiden Declaration ("Affirm the humanity of authorship") [19].

**Registries.** Hexagon: "Artificial-intelligence systems cannot be contributors"; a submitter "takes responsibility for the submission"; acceptance "is not a judgment about its correctness, quality, or novelty" [20]. Palomar "records mathematical claims from fixed versions of their source files, checks their proofs with Lean" [21]; Anthropic's CI uses it [2]. **Uncertain**: Palomar's launch date and sponsors come from secondary pages.

**Prizes.** Clay rules (2018): consideration requires publication in a "Qualifying Outlet" (refereed, named editorial board, or MathSciNet-listed), two years, and "general acceptance"; a Prize goes "to one person" or is "divided among multiple solvers of a Problem or their heirs"; eligibility: "Any person who is not a disqualified person"; CMI "will pay special attention to... insights published prior"; if it "cannot come to a decision about... its attribution", no Prize [22]. Clay statement (4 Dec): Alpöge's announcement is "a moment of enormous historic significance"; the rules "were devised at a time when the use of computers and the efficacy of formal proof verification" were less developed, and they "describe the process for evaluating what has been achieved and for assigning credit" [23]. President Bridson told the BBC a decision is pending (**Uncertain**: via The Decoder [24]). No Fields, Abel or Breakthrough statement on AI found [25].

**Community.** Fields Medallists' declaration (11 Sep): rushed announcements raise "severe attribution and plagiarism questions" (**Uncertain**: 25 to 28 signatories across sources) [26][27]. AHM (20 Nov): "no human being can reasonably claim to be responsible for, or even to understand, such a document" [28]. Tao: priority to whoever first gives a "publicly available scientific exposition"; "We can't go by just how many papers you have in the top journals anymore" [29]. Gowers: "the whole 'credit system' will surely collapse", yet humans still deserve credit "since careers can depend on it" [30]. Kra: "Authorship remains a human role, reflecting intellectual involvement, understanding, and accountability" [16].

**Hiring and training.** TCS hiring statement, 208 faculty, 92 institutions: judge "at most three works from July 2026 onwards" and "Actively assess thorough understanding"; JHU Mathematics: "We do not assign positive weight to written work in the absence of evidence that the authors understand its contents" [31][32]. Ghrist: "I don't know how we assign credit" [33].

**Funders.** Simons $15M initiative (15 Oct), $5M each from OpenAI and Anthropic, to "examine, understand, and build on results produced by AI" [34][35]. No NSF, ERC or EPSRC policy found. The UK Academy for the Mathematical Sciences (28 Oct) recommends "Guidance for hiring, promotion and funding panels on AI-assisted outputs and credit", vivas, and that "credit should attach to the framing, for example through dated public records of problems" [36].

**Latin America.** SECIHTI's 2026 SNII criteria never mention artificial intelligence; Art. 10 counts registered products against Anexo 1 ranges, then qualitative review; an article is original work "publicado en revistas... sujeta a procesos rigurosos de evaluación por pares" [37]. **Uncertain**: CONICET, CNPq, CAPES unchecked (quota).

## 3. Open governance questions (authorship, priority, prizes, evaluation)

1. Authorship: every rule found requires an accountable human who understands the work; both lab outputs fail by design, so as released they cannot enter any Qualifying Outlet. Who may submit a human write-up of a model's proof, under what credit line?
2. Priority: internal discovery dates (16 Oct, 6 Nov, 16 Nov) are self-reported; public timestamps are commits. Exposition-first (Tao) and first-posting rules give different answers for ETH and VP≠VNP.
3. Prizes: Clay §8 contemplates persons and heirs; a model is neither; Alpöge disclaims the details. §8(b)-(c) let CMI add prior-insight authors or decline on attribution grounds. The two-year clock has not started.
4. Evaluation: paper-counting systems (SNII ranges, grant metrics) reward prompting volume; understanding-based assessment exists in a few departments only.

## 4. Analysis: likely institutional responses and their consequences

Expect a three-layer regime: declaration rules naming the model and locating AI-produced proofs; understanding-based assessment (chalk talks, vivas, "three works since July 2026") spreading from TCS to mathematics and funder guidance; and registries (Palomar, Hexagon) as timestamped records that journals link to. Credit then migrates from proving to framing, exposing and verifying, which favors senior researchers and weakens early-career signals. The Clay prize can be reached only through a human-authored refereed exposition; the likely path is a digest paper citing the archive, with CMI using §8(b) to credit the AI-assisted origin in the citation rather than as recipient. SNII-type systems will meet AI-assisted articles before any rule exists; Art. 10's qualitative review becomes the only filter.

## 5. Novelty check: existing scholarly work and the gap

Scholarly work found: Weinreich (Notices-accepted essay; proposes "reserving hire lines for mathematicians who eschew AI", "valuing AI-free papers more highly in tenure promotion", and "co-ownership of mathematical ideas") [38]; Pal and Park, hiring game theory [39]; Payan et al., greCAPTCHA [40]; Glickenstein and Koberda on PhD training [41][42]; Jin, Ke and Sui (substantive AI disclosure in arXiv math rose from 1.39% to 14.09% by Aug 2026) [43]; Nee et al. [44]; Binkyte et al., "AI as a Research Object" provenance framework, no mathematics [45]; Fukui [46]; Schiller's audit ("it is not a certification of the claimed proof") [47]. Gap: no study documents how credit and priority were assigned in the Oct to Dec 2026 episodes; none maps Clay or journal rules onto model-authored claims; no provenance schema links registry entries to credit; nothing on Latin American paper-counting systems.

## 6. Candidate publishable contributions

1. **"Who gets the theorem? Credit, priority and prize rules after the 2026 AI proof releases."** Document analysis of the ETH, VP≠VNP and RH episodes against Clay §4 to §8, eight journal policies, STOC 2027 and the TCS hiring statement. Target: Minerva or Science and Public Policy. Feasibility: high, 6 to 8 weeks.
2. **"Provenance records as credit infrastructure for AI-generated mathematics."** A research-object schema (natural and formal statement, kernel, checker, model, human roles, timestamps) piloted on `openai/math`, `anthropics/formal-math` and Palomar. Target: Quantitative Science Studies or JCDL. Feasibility: medium, 2 to 3 months.
3. **"Counting papers in the age of machine proofs: SNII-type evaluation in Latin America."** SECIHTI criteria against the new declaration regimes. Target: Revista CTS. Feasibility: high, 4 to 6 weeks.

Best single idea: contribution 1; the evidence is public and timestamped, no scholarly treatment exists, and it can be submitted before norms settle.

## 7. Risks and caveats

Signatory counts, posting gaps and Palomar's launch differ across sources. Four primary pages were blocked. Internal discovery dates cannot be verified. Policies change monthly, so every rule must be date-stamped. No position is taken on mathematical correctness.

## 8. Sources

1. https://github.com/openai/math/blob/main/README.md
2. https://github.com/anthropics/formal-math
3. https://github.com/anthropics/formal-math/tree/main/vp-vnp
4. https://cellcog.ai/blog/openai-abc-riemann-proofs/
5. https://dataconomy.com/2026/11/04/openai-and-anthropic-claim-ai-disproved-the-exponential/
6. https://www.heise.de/en/news/Math-race-Anthropic-and-OpenAI-offer-near-simultaneous-proofs-of-VP-VNP-11536759.html
7. https://annals.math.princeton.edu/submission-guidelines
8. https://www.bernoullisociety.org/publications/bernoulli-journal/policy-on-ai-3
9. https://papex.org/blog/math-journals-ai-policy-after-submission-pause
10. https://msp.org/publications/ai/
11. https://www.lms.ac.uk/publications/policies/AI
12. https://smf.emath.fr/actualites-smf/19-10-26-communique-fermeture-journaux-de-probabilites
13. https://www.springernature.com/gp/policies/editorial-policies/ai-manuscript-preparation
14. https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals
15. https://acm-stoc.org/stoc2027/stoc2027-cfp.html
16. https://www.quantamagazine.org/updates/transformation/
17. https://blog.arxiv.org/2026/10/01/updated-rate-limit-policy/
18. https://info.arxiv.org/help/moderation/index.html
19. https://www.ams.org/journals/notices/202608/rnoti-p644.pdf (seen in search; fetch blocked)
20. https://hexagonmath.org/about
21. https://palomar-registry.org/
22. https://www.claymath.org/wp-content/uploads/2022/03/millennium_prize_rules_0.pdf
23. https://www.claymath.org/news/millennium-prize-problems-update/
24. https://the-decoder.com/pre-ai-prize-rules-leave-the-clay-mathematics-institute-unsure-who-gets-1-million-for-the-riemann-proof/
25. https://phys.org/news/2026-07-fields-medal-awarded-young-mathematicians.html
26. https://mathandai.org/
27. https://actu.epfl.ch/news/a-severe-misalignment-of-ai-in-mathematics/
28. https://www.ahmath.org/statements
29. https://teorth.github.io/tao-web/ai-views.html
30. https://gowers.wordpress.com/2026/09/17/why-i-didnt-sign-the-fields-medallists-letter/
31. https://njbergam.github.io/tcs-hiring-statement/
32. https://blog.computationalcomplexity.org/2026/11/how-will-we-judge.html
33. https://www.thedp.com/article/2026/12/penn-solutions-millennium-prize-navier-stokes-riemann-career
34. https://openai.com/index/sharing-ai-progress-in-mathematics/
35. https://grantedai.com/blog/simons-math-ai-institutes-500000-december-1-2026
36. https://www.acadmathsci.org.uk/wp-content/uploads/2026/10/Mathematical_Sciences_AI_AcadMathsSci_Oct2026_preprint_final.docx.pdf
37. https://secihti.mx/wp-content/uploads/2026/04/Criterios-Especificos-de-Evaluacion-del-Sistema-Nacional-de-Investigadoras-e-Investigadores.pdf
38. https://arxiv.org/abs/2608.02859
39. https://arxiv.org/abs/2610.35802
40. https://arxiv.org/abs/2609.20481
41. https://arxiv.org/abs/2609.21132
42. https://arxiv.org/abs/2609.28140
43. https://arxiv.org/abs/2608.24961
44. https://arxiv.org/abs/2609.04872
45. https://arxiv.org/abs/2604.11261
46. https://arxiv.org/abs/2611.38553
47. https://arxiv.org/abs/2611.37492
Also consulted:
48. https://retractionwatch.com/2026/10/08/openai-withdraws-preprints-722-manuscripts-unsolved-math-problems/
49. https://scottaaronson.blog/?p=10169
50. https://en.wikipedia.org/wiki/OpenAI_bulk_release_of_mathematical_papers
51. https://proofsandprompts.com/2026/10/22/the-rules-cannot-change-only-for-young-mathematicians-ai-and-the-future-of-a-mathematical-career/
