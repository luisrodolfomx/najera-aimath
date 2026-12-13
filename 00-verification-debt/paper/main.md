% Verification debt in machine-generated mathematics: provenance, release regimes and trust in the OpenAI and Anthropic corpora (October to December 2026)
% Luis Rodolfo Nájera Ramírez
% M.Sc. in Computer Science and Telecommunications; B.Eng. in Computer Systems (ESCOM, Instituto Politécnico Nacional). Doctoral candidate, Doctorado en Gestión e Innovación Tecnológica, Universidad Tecnológica Latinoamericana en Línea (UTEL), Mexico City; Chief Technology Officer, Sisvox Soft México, Mexico City. Corresponding author: www.luisrodolfo@gmail.com. ORCID: 0009-0008-7239-9969

Version 1.0, 13 December 2026. Preprint.

## Abstract

Between 6 October and 12 December 2026 two artificial-intelligence laboratories released, as public repositories, hundreds of machine-generated mathematical results that include claimed proofs of the Riemann hypothesis, the abc conjecture, Schanuel's conjecture, the refutation of the Exponential Time Hypothesis and the separation of Valiant's classes VP and VNP. This article treats the releases as a natural experiment in how a scientific system absorbs knowledge produced faster than it can be understood. We build a reproducible dataset from the OpenAI mathematics corpus (747 current manuscripts in 379 result families, snapshot of 12 December 2026), the Anthropic formal-math repository (six Lean projects) and the Lean archives released by Levent Alpöge with Claude. We define verification coverage at three units of analysis, an internal provenance graph of 598 citations among machine-generated manuscripts, and *exposure*, the number of unverified manuscripts on which a result transitively rests. We audit the citation parser against the LaTeX sources and test every headline statistic against alternative definitions, collapsed citation cycles, two permutation null models with 10,000 draws, bootstrap intervals and a logistic regression. Four findings stand out. First, coverage depends on the unit chosen: 26.4 percent of manuscripts, 66.5 percent of families and "about 42 percent" of top-line results by the publisher's own count. Second, the corpus increasingly builds on itself: the mean number of earlier corpus manuscripts behind a new result rose from 1.3 (95 percent bootstrap interval 1.1 to 1.5) in October to 27.4 (25.8 to 28.8) in December, and the claimed proof of the Riemann hypothesis rests on 29 earlier machine-generated manuscripts, four of them without formal verification. Third, 227 unverified manuscripts (41 percent of the unverified total) depend on at least one other unverified manuscript, and verification status clusters along dependency chains: within release waves, observed exposure is 15 percent higher than under random reassignment of formalization status (z = 4.3, p = 0.0001). Fourth, the most-cited manuscripts of the October release are unverified, yet across the corpus in-degree and formalization status are uncorrelated (Spearman rho = 0.05, p = 0.19). We characterise three release regimes (informal-first with partial formalization, formal-first with continuous integration, and formal-only), document two cases in which unverified machine results have entered human-authored preprints, give the recently proposed concept of verification debt its first corpus-level measurement, and state, as implications, what the measures suggest for journals, prize committees, research evaluation and organisations outside the frontier laboratories.

**Keywords:** AI-generated mathematics; formal verification; Lean; provenance; technical debt; science of science; research policy; open science.

## 1. Introduction

On 12 December 2026 the public repository `openai/math` added twelve manuscripts whose titles would, in any previous year, have been the mathematical news of a decade: "Schanuel's conjecture", "The abc conjecture", "The Mumford–Tate conjecture for abelian varieties" and "The extended Riemann hypothesis for Dedekind zeta functions" (OpenAI, 2026a). The manuscripts carry no human author. They were produced by an unnamed internal model that, according to the repository's README, spent on average about three hours of compute per result and was posed roughly 4,000 problems (OpenAI, 2026b). Three weeks earlier, a mathematician employed by Anthropic, Levent Alpöge, had announced a proof of the Riemann hypothesis written with the model Claude and released only as 17.4 million lines of code for the Lean proof assistant (Rubinstein, 2026a). One day after OpenAI claimed to refute the Exponential Time Hypothesis, Anthropic published its own refutation, with "Claude" as the sole author of the paper (Anthropic, 2026).

The mathematical community reacted with a mixture of awe and alarm. Peter Sarnak said he would not call the results theorems until humans verified and understood them; twenty-eight Fields medalists signed a declaration on the "severe misalignment" of artificial intelligence in mathematics; Terence Tao spoke of a transition from "Math 1.0" to "Math 2.0" (Wikipedia contributors, 2026a). Whatever the eventual verdict on each proof, one structural fact is already visible: results are being produced faster than the people who could judge them can read them. The bottleneck of mathematical knowledge production has moved from discovery to verification and understanding.

This article studies that bottleneck empirically. We ask three questions. (RQ1) How much of the machine-generated corpus is machine-verified, and how does the answer depend on what one counts? (RQ2) How do machine-generated results depend on one another, and how does the absence of verification propagate through those dependencies? (RQ3) How do the release practices of the two laboratories, and of an individual releasing formal archives, differ as regimes for establishing trust, and what do their timings reveal about competitive dynamics?

To answer them we build a reproducible dataset from three sources: the OpenAI corpus (747 current manuscripts, 379 families, five release waves between 6 October and 12 December 2026), the Anthropic `formal-math` repository (six Lean projects, four of them with papers authored by "Claude") and the Lean archives published by Alpöge (a 17.4 million-line proof on 20 November, a compact rewrite on 25 November and forty-one statement-only files on 7 December). We parse the manuscripts' LaTeX sources to recover 598 citations among machine-generated manuscripts, join them with the publisher's formalization catalogue, and compute, for every manuscript, its transitive dependencies and the number of those dependencies that lack a formal proof. We then subject the measures to the checks that a quantitative science-of-science study owes its readers: a manual audit of the citation parser, alternative definitions of "verified", a treatment of citation cycles, permutation null models, bootstrap intervals and regression.

The contribution is threefold. Empirically, we provide the first full-corpus provenance analysis of a machine-generated mathematical literature that combines transitive dependency structure with verification status across all five release waves, and we document a rapid growth in self-reliance: the December results rest on dozens of earlier machine outputs. Earlier readings of the October snapshot (Laufer, 2026; yuyauchuncn-dot, 2026) examined the citation graph and the coverage denominators separately; we build on both and add inferential checks that neither performed. Conceptually, we take *verification debt*, a term that software engineering uses for unchecked AI-generated code and that Celik and Al-Hashimi (2026) recently proposed for human and AI research partnerships, and we give it an operational measurement on a real knowledge corpus, with *exposure* as the per-result indicator. For policy and management, we characterise three release regimes and state implications for journals, prize committees, research evaluation systems and for firms and universities that will consume, audit or build upon machine-generated results without producing them. Throughout, we separate what the data show from what we infer and from what we recommend.

The article belongs to innovation studies and the science of science (Fortunato et al., 2018) more than to mathematics. We take no position on whether the claimed theorems are true. We measure how the claims are organised, verified and released, since those properties bound how much trust the rest of the system can place in them and at what cost.

## 2. Background and related work

### 2.1 Machine-generated mathematics in 2026

The events studied here have precedents in machine-assisted discovery (Davies et al., 2021; Romera-Paredes et al., 2024; Trinh et al., 2024) and in large formal proofs checked by computers (Gonthier, 2008; Hales et al., 2017). They differ in scale and in authorship. Table 1 summarises the timeline reconstructed from repository commit histories and third-party records; Figure 1 places the releases of the three sources on one axis.

**Table 1.** Timeline of releases, 6 October to 12 December 2026 (UTC dates from repository commits unless stated).

| Date | Actor | Event |
|---|---|---|
| 6 Oct | OpenAI | `openai/math` created; 722 manuscripts in 372 families (release R1) |
| 7 Oct | OpenAI | Three manuscripts withdrawn for a sign error; 14 revised; 13 citation updates |
| 26 Oct | OpenAI | R2: local smoothing and Kakeya; "The Exponential Time Hypothesis is False" |
| 27 Oct | Anthropic | `eth`: "A 2^o(n) Time Algorithm for 3-SAT", paper by Claude, Lean proof |
| 20 Nov | Alpöge with Claude | Riemann hypothesis and GRH for Dirichlet L-functions: 175,187 Lean files, 17.4 M lines |
| 21 Nov | Rubinstein; Lean FRO and Mathlib Initiative | Independent kernel checks pass; joint certification of statement and proof |
| 23 Nov | Anthropic | `vp-vnp`: VP ≠ VNP, paper by Claude, Lean proof (20:04 UTC) |
| 24 Nov | OpenAI | "VP and VNP are different" (01:14 UTC); R3: nine manuscripts incl. matrix multiplication exponent 9/4, strongly polynomial linear programming |
| 25 Nov | Sernau (Anthropic) with Claude | Compact rewrite of the Riemann proof: 112,827 lines (76,149 lines of code) |
| 30 Nov | Anthropic | `lattices`: four papers with quasi-polynomial quantum lattice algorithms |
| 2 Dec | Anthropic | `isp-hilbert-spaces`: negative answer to the invariant subspace problem on ℓ² |
| 4 Dec | OpenAI | R4: six manuscripts on exotic four-spheres (smooth four-dimensional Poincaré conjecture false) |
| 7 Dec | Alpöge with Claude | Announcement of abc, Vojta, Bombieri–Lang, Zilber–Pink, ERH; 41 statement-only Lean files |
| 12 Dec | OpenAI | R5: twelve manuscripts incl. Schanuel, abc, extended Riemann hypothesis; cites Alpöge's statements and disclaims priority |

Sources: OpenAI (2026a, 2026b); Anthropic (2026); Lean community (2026); Rubinstein (2026a, 2026b); nasqret (2026).

Two features of the OpenAI release matter for what follows. The publisher describes the manuscripts as "a form of raw research data" and states that "some of the unformalized results could have issues" (OpenAI, 2026b). And the corpus cites itself: manuscripts refer to earlier manuscripts of the same corpus through a dedicated citation key (`OAI:<manuscript>`), which makes most of the internal dependency structure recoverable by machine. Section 3.3 measures how much of it.

### 2.2 Formal verification as trust infrastructure

A proof checked by the kernel of a proof assistant such as Lean 4 (de Moura and Ullrich, 2021) establishes that a formal statement follows from the system's axioms by the rules of its logic. The guarantee is strong and narrow. It says nothing about whether the formal statement means what the informal theorem says, a property we call statement fidelity, and it says nothing about whether any human understands why the theorem holds (Avigad, 2024; Tao, 2025). The 2026 corpora make both limits visible. For OpenAI's Navier–Stokes manuscript of October, Bastounis, Circelli and Hansen (2026) showed that the Lean development does not correspond to the natural-language proof. A third-party audit of 245 formalized families in the same corpus found 210 consistent at statement level, 5 where the formal "main result" is a supporting lemma, 5 weaker or partial, 21 families labelled as formalized without a formalized headline, and 2 relying on large bespoke definitions (borism, 2026). For OpenAI's December libraries, independent replays are recorded by Sutherland (2026): the extended Riemann hypothesis development (1,081 modules) passed the comparator check and kernel replays; the abc development (1,189 modules) passed its three abc challenges while one auxiliary challenge failed the comparator; the Schanuel development passed export-level checks while per-module kernel replays ran out of memory. A re-run of the Riemann checks by Rubinstein was reported by CellCog (Rubinstein, 2026c). All of these pages state that whether the formal statements say what the papers claim is a separate question. For Alpöge's Riemann proof, the statements were anchored to the community library Mathlib (The mathlib Community, 2020), and on that basis the Lean FRO and the Mathlib Initiative certified that "the statement is correct" and "the Lean proof is valid" on an inert export of the proof (Lean community, 2026); a dispute about vacuous auxiliary predicates followed and was examined, without a certification either way, by Schiller (2026).

Three mechanisms have emerged to narrow the gap between proof checking and trust. Comparator tools compare a proof's final statements with a challenge file written against Mathlib alone, so that the trusted surface is small enough for a reader to inspect. Independent kernels (nanoda, lean4lean, con-leche and others) re-check exported proof terms with code written separately from Lean. And registries such as Palomar fix tool versions and run the comparison in a sandbox. Anthropic's repository runs all three in continuous integration and documents, project by project, every deviation between paper and proof (Anthropic, 2026). The OpenAI catalogue lists comparator configurations for 291 main results but records its own review status as "unchecked" and its method as "agent" (OpenAI, 2026c). A growing set of audits examines the OpenAI corpus. MechAlign reviewed 201 formalized main results for mismatches between claim and Lean encoding (Shen et al., 2026); a Zenodo-archived audit reports that 99.998 percent of the corpus's Lean files compile while only a small fraction of a 100-claim sample passed its semantic checks (mif4x4, 2026); an audit released on 13 December 2026 finds that 454 of 456 comparator configurations omit or disable the independent nanoda kernel and that 227 configurations are absent from the formalization catalogue (Olivier, 2026); and Eigner, Süli and Hollós (2026) propose a human-in-the-loop checking framework motivated by the same release. Two independent readings of the October snapshot anticipated parts of our analysis: Laufer (2026) built the internal citation network of the initial 722 manuscripts and noted its self-citation and cycles, and the openai-math-audit project (yuyauchuncn-dot, 2026) observed that the most-cited manuscripts lacked Lean entries and that the publisher's coverage figure admits three denominators. We update both to the December snapshot, add verification status to every node and path, test the hub observation statistically, and extend the comparison to the other two regimes.

### 2.3 Citation cascades, error propagation and verification debt

Four literatures frame the analysis.

The first treats citation networks as the trace of knowledge flows. Garfield (1955) proposed citation indexing to follow ideas through the literature; Price (1965) showed that networks of papers have highly skewed in-degree distributions, which he later modelled as cumulative advantage (Price, 1976), the mechanism Merton (1968) called the Matthew effect; the science of science has since made such networks its main empirical object (Fortunato et al., 2018). The same literature warns that a citation is a weak signal of use: Moravcsik and Murugesan (1975) found by reading citing passages that a large share of citations are perfunctory, Simkin and Roychowdhury (2003) estimated from propagating misprints that many citers copy references without reading the cited work, and Bornmann and Daniel (2008) review what citation counts measure. These findings bear on our construct: an internal citation in Corpus A is a bibliography entry written by a machine, and we read it as a dependency after checking, where the sources allow, that the body text uses a specific statement of the cited manuscript (Section 3.3).

The second literature studies how errors and unsupported claims propagate through citation. Greenberg (2009) traced a network of 242 papers around one biomedical claim and showed how citation bias, amplification and invention turned four primary data papers, some of them contradictory, into an unquestioned fact. Ioannidis (2005) argued that in fields with small effects and flexible designs most published findings are false, and Nissen et al. (2016) modelled how publication bias can "canonize" false claims as facts once enough positive citations accumulate. The retraction literature measures what happens when an error is found: retracted biomedical articles lose about two thirds of their citations but continue to be cited (Furman, Jensen and Murray, 2012), and the penalty extends to the authors' earlier work (Lu et al., 2013; Azoulay, Bonatti and Krieger, 2017), while most retractions trace to misconduct (Fang, Steen and Casadevall, 2012). Our Section 4.5 describes a cascade of a different kind: a single publisher withdrawing a root error and its two dependents, and updating thirteen citing manuscripts, within one day.

The third literature is technical debt. Cunningham (1992) named the future cost incurred when software is shipped before it is made sound. The phrase *verification debt* has been used since early 2026 for AI-generated code that is produced faster than it can be reviewed, and Celik and Al-Hashimi (2026) proposed it for research: validation work that remains outstanding before a contribution can be relied upon, to be tracked in a topology that records provenance, dependencies and verification status so that corrections propagate through dependent claims. Their commentary cites the OpenAI releases as motivation and proposes a framework; it measures nothing. We supply the measurement: on a corpus where dependencies and verification status are machine-readable, verification debt becomes a quantity.

The fourth literature concerns the economics and sociology of credit. The complementary-assets view of innovation (Teece, 1986) predicts that when the core capability (here, the discovery model) is kept proprietary while outputs are released, value accrues to whoever controls the assets needed to use the outputs; verification capacity is such an asset. Priority and credit are the currency of research (Merton, 1957; Latour and Woolgar, 1979; Dasgupta and David, 1994). Machine-generated corpora break assumptions in each: no human author claims priority, the publisher "defers to the math community completely on matters of credit" (OpenAI, 2026b), and citations within the corpus connect outputs of the same system.

## 3. Data and methods

### 3.1 Corpora and snapshots

Corpus A is the `openai/math` repository at commit `0a7d702b` (12 December 2026). We cloned only the manuscript map (`CONTENTS.md`), the release history, the formalization catalogue (`lean/formalization.yaml`), each manuscript's README and the LaTeX and BibTeX sources in its `build` directory; no code from the repository was executed. The snapshot contains 779 manuscript directories. Of these, 747 are linked from the manuscript map and treated as current (the map's header states 748; one slug is linked twice); 3 are withdrawn; 29 are superseded editions kept for the record after the 7 October revisions. Corpus B is `anthropics/formal-math` at commit `6bb031d7` (2 December 2026): six self-contained Lean projects for which we count Lean files, lines and `sorry` placeholders, and record authorship, paper availability and verification pipeline from each project's README. Corpus C comprises the Alpöge archives as documented by independent checkers: the 20 November proof (175,187 files; 17,374,215 lines), the 25 November compact rewrite (794 modules; 112,827 lines) and the 7 December statement-only archive, which we downloaded (41 files, 7,424 lines, every theorem closed by `sorry`) (Rubinstein, 2026a, 2026b; nasqret, 2026). The full commit hashes, the SHA-256 digest of the statement archive and the snapshot time (13 December 2026, 06:16 UTC) are recorded in `data/raw/SNAPSHOT.txt`.

### 3.2 Formal definitions

*Manuscript set and status.* Let $D$ be the set of 779 manuscript directories in the snapshot. Each directory name (slug) ends in a date; the *stem* $\sigma(d)$ is the slug without its date. A directory is *current* if the manuscript map links its PDF; *withdrawn* if it is not current and its README contains the word "withdrawn"; *superseded* otherwise. Let $C \subset D$ be the current set, $|C| = 747$. The *successor* $\pi(d)$ of a directory is the current directory with the same stem and the latest date, when one exists; 29 superseded editions and 3 withdrawn manuscripts have no current successor only when no current directory shares their stem.

*Citation relation.* For every current manuscript $a$ with a `build` directory, let $K(a)$ be the set of strings matched by the regular expression `OAI:([A-Za-z0-9.\-]+?)(?=[\s,}\]\)]|$)` in its `.tex` and `.bib` files, with trailing periods and hyphens removed. The pattern is the publisher's own internal citation key. Each key $k$ is resolved to a directory: $k$ itself if $k \in D$, else the directory with the same stem; in the snapshot no key failed to resolve. The resolved directory is replaced by its successor when it has one. The pair $(a, b)$ is an edge when $b$ resolves and $\sigma(b) \neq \sigma(a)$; self-citations and citations between editions of the same manuscript are therefore dropped. The edge set $E$ has 598 distinct pairs, obtained from 617 bibliography entries that carry an internal key (duplicates arise when a manuscript lists two editions or two entries for the same target). We read the edge $a \to b$ as "$a$ depends on $b$"; Section 3.3 tests that reading.

*Provenance graph, ancestors and descendants.* $G = (C, E)$ is a directed graph. The *ancestors* $\mathrm{anc}(a)$ are the manuscripts reachable from $a$ along edges, excluding $a$ itself; the *descendants* $\mathrm{desc}(a)$ are defined dually on the reversed graph. The *in-degree* $d^-(a)$ is the number of current manuscripts that cite $a$. Strongly connected components are computed with Tarjan's algorithm; a *cycle* is a component of size at least two. Because edges are dated by release and companion manuscripts cite one another, $G$ is not acyclic.

*Formalization indicators.* The baseline indicator $\phi(a) = 1$ when the manuscript's PDF is listed as a source in the formalization catalogue, which records papers "with a formalized main result" (199 sources; 197 among current manuscripts), and $\phi(a) = 0$ otherwise. Two alternative indicators are used in Section 5.1: $\phi_2(a) = 1$ when the manuscript map links a Lean documentation page for the family of $a$; $\phi_3(a) = 1$ when at least one manuscript of the family of $a$ has $\phi = 1$.

*Exposure.* For a current manuscript $a$, the number of unformalized ancestors is $u(a) = \sum_{b \in \mathrm{anc}(a)} (1 - \phi(b))$ and the exposure is

$x(a) = (1 - \phi(a)) \cdot (1 + u(a)).$

An unformalized manuscript with no unformalized ancestor has exposure 1; a formalized manuscript has exposure 0 by convention. The convention reflects that a kernel-checked proof is self-contained whatever its informal citations say. We report $u(a)$ for formalized manuscripts as well, since it measures how much of the human-readable argument rests on unverified material even when the formal proof does not.

*Release waves.* Manuscripts are assigned to waves by the date in their slug: R1 up to 7 October; R2 from 26 to 29 October; R3 November; R4 from 1 to 6 December; R5 from 7 to 12 December. One current manuscript ("Tangent flow uniqueness", dated 24 September 2026 in a non-standard slug format) is not assigned and is excluded from wave-level tables; it is included in every corpus-level figure.

*Coverage at three units.* Manuscript-level coverage is $\kappa_M = |C|^{-1} \sum_{a \in C} \phi(a)$. Family-level coverage is $\kappa_F = |\mathcal{F}|^{-1} \sum_{F \in \mathcal{F}} \lambda(F)$, where $\mathcal{F}$ is the set of 379 families and $\lambda(F) = 1$ when the family has a Lean documentation page. The publisher's unit is the "top-line result", for which it reports 300 of 719 on 7 October and "about 42 percent" thereafter; the unit is not reproducible from the snapshot. As a reproducible proxy we also report $\kappa_3 = |C|^{-1} \sum_{a \in C} \phi_3(a)$, the share of manuscripts that belong to a family with at least one catalogued formal result.

*Hubs.* A hub is a manuscript ranked high either by in-degree (the fifteen highest are listed in `hubs.csv`) or by number of descendants (Figure 5 shows the ten unformalized manuscripts with the most descendants). Section 5.5 tests whether hubs differ from the rest in formalization status.

*Cross-laboratory timing.* For paired claims (ETH, VP ≠ VNP, the Riemann hypothesis) we record commit timestamps in both repositories and the public announcement dates for Alpöge's archives.

### 3.3 Audit of the citation parser

The citation relation is only as good as its extraction. We audited it in three steps against the LaTeX sources of the snapshot (`src/citation_audit.py`; results in `citation_audit.json`, summarised in Table 2).

*Source coverage.* Of 747 current manuscripts, 63 (8.4 percent, all from R1) ship no LaTeX source and appear in the graph only as targets. A further 512 ship a wrapper with the preamble, the bibliography and `\input` commands whose body files are absent from the repository, so their citations are observable in the bibliography and not in the text. The remaining 172 ship the body text; 168 of the 598 edges have such a source.

*Precision.* We drew 30 edges at random (seed 20261213) and read the sources. In all 30, the internal key sits in a genuine bibliography entry for the target manuscript (16 `@misc` records, 14 `\bibitem` entries). In 8 of the 30 the source ships its body; in 7 of those 8 the entry is cited in the text, and all 7 citations point to a specific theorem, lemma or section of the target (for example "\cite[Theorem 1.1, §§1.3 and 3]" in the Riemann manuscript's use of the matrix-multiplication manuscript). In the remaining case the entry is in the `.bib` file and the shipped body does not cite it. Precision at the bibliography level is thus 30 of 30; where the text can be read, the citations are organic in the sense of Moravcsik and Murugesan (1975) in 7 of 8 cases; for the 430 edges whose source ships no body, body-level use is an inference.

*Recall.* We searched every bibliography entry of every current manuscript for links to a corpus preprint (`github.com/openai/math/blob/main/preprints/`) without an internal key. There are 21, all among the six manuscripts of the 4 December release on exotic four-spheres (family 381), which cite their companions by URL and the words "companion manuscript". The baseline parser therefore reports that no R4 manuscript cites the corpus, an artefact. We keep the baseline graph as the primary object, since it follows the publisher's own key, and report every affected statistic under the *augmented graph* $E^{+}$ (619 edges) in Section 5.2. No other missed pattern was found.

*Time order.* Of the 598 edges, 346 (57.9 percent) join manuscripts with the same slug date, 205 (34.3 percent) point to an earlier-dated manuscript and 47 (7.9 percent) point to a later-dated one. Companion manuscripts are written together and dated by release, so the graph is not time-ordered; the ancestor relation records logical dependence and carries no chronological meaning.

**Table 2.** Audit of the citation parser (Corpus A, 747 current manuscripts, 598 edges).

| Item | Value |
|---|---|
| Current manuscripts without LaTeX source (all R1) | 63 (17 cited internally; 13 formalized) |
| Current manuscripts with bibliography only (body not shipped) | 512 |
| Current manuscripts with body text shipped | 172 (R1 145; R2 1; R3 8; R4 6; R5 12) |
| Edges whose source ships its body | 168 of 598 |
| Bibliography entries carrying an internal key | 617 (598 distinct edges after merging editions and duplicates) |
| Keys that failed to resolve | 0 |
| Random sample of 30 edges: key found in a bibliography entry for the target | 30 of 30 (16 `.bib`, 14 `\bibitem`) |
| Sample: sources shipping their body | 8 of 30 |
| Sample: entry cited in the body, given body shipped | 7 of 8 (all 7 cite a specific theorem, lemma or section) |
| Internal references without a key (URL only) | 21 edges, 6 manuscripts, all within family 381 (R4) |
| Edges to a same-dated / earlier-dated / later-dated target | 346 / 205 / 47 |

### 3.4 Robustness and inference procedures

All robustness analyses are implemented in `src/robustness.py` with fixed seed 20261213 and read only the released tables.

*Alternative denominators.* Exposure and its distribution are recomputed with $\phi_2$ (family has a Lean documentation page) and $\phi_3$ (family has at least one catalogued manuscript) in place of $\phi$.

*Cycles.* Members of the same strongly connected component are mutual ancestors and therefore count toward one another's exposure. We recompute exposure on the condensation of $G$: for each manuscript the ancestors are restricted to manuscripts outside its own component. This removes the contribution of companion manuscripts that cite one another.

*Null models.* We ask whether formalization status is placed at random with respect to the dependency structure. Three statistics are observed: $S_1$, the mean exposure over all 747 manuscripts (1.651); $S_2$, the number of unformalized manuscripts with at least one unformalized ancestor (227); $S_3$, the number of formalized manuscripts with at least one unformalized ancestor (61). Under the *unrestricted null* the 197 formalization labels are permuted across all 747 manuscripts. Under the *within-wave null* they are permuted within each release wave, which preserves the per-wave counts of Table 4 and asks whether, given how much of each wave is formalized, the formalized manuscripts are those with fewer unformalized ancestors. Each null uses 10,000 draws. The two-sided p-value is $(1 + \#\{b : |S^{(b)} - \bar S| \geq |S_{obs} - \bar S|\}) / 10001$, with $\bar S$ the null mean; we also report the null standard deviation and $z = (S_{obs} - \bar S)/\mathrm{sd}$ as a standardised effect size.

*Uncertainty of wave-level statistics.* For each wave, the mean number of ancestors receives a percentile bootstrap interval from 10,000 resamples of the wave's manuscripts; shares receive Wilson 95 percent intervals. Waves R2 to R5 contain 2, 9, 6 and 12 manuscripts, so their intervals are wide and are reported as such.

*Hubs and formalization.* We compute Spearman rank correlations between formalization status and in-degree, and between formalization status and number of descendants, for the whole corpus and within R1; a Mann–Whitney test of in-degree between formalized and unformalized manuscripts; Fisher exact tests on 2 × 2 tables that cross formalization with membership in a hub set (in-degree at least 5, the fifteen highest in-degrees, cited at least once, at least 10 descendants), overall and within R1; and a logistic regression of $\phi$ on $\log(1 + d^-)$, an indicator of release in R2 to R5, and $\log$ of family size, fitted by Newton–Raphson with Wald standard errors and a likelihood-ratio test against the intercept-only model. A second specification replaces in-degree with the number of descendants, and a third is fitted within R1 only, where the wave indicator is constant.

*Software.* Parsing uses the Python standard library; robustness analyses use numpy 2.4 and scipy 1.17; figures use matplotlib. The robustness script asserts that it reproduces the exposure distribution of the released summary before any analysis runs.

## 4. Results

### 4.1 Coverage depends on the unit of analysis (RQ1)

Table 3 gives the headline counts for Corpus A. The share of results with a machine-checked main statement is 26.4 percent when manuscripts are counted and 66.5 percent when families are counted; the publisher's own unit gives about 42 percent, and our reproducible proxy, the share of manuscripts in a family with at least one catalogued formal result, gives 41.2 percent (308 of 747). All four are correct; they answer different questions, as the October audit first noted with the figures of that time (yuyauchuncn-dot, 2026). The family figure is the most generous for two reasons. A family with eight manuscripts counts as covered if one of them has a formal main result: 313 current manuscripts sit in a covered family while lacking a formalization of their own. And 108 of the 252 covered families have a Lean documentation page without any catalogued manuscript, so the page documents partial results. For a reader asking "can I rely on this manuscript?", the manuscript-level figure is the relevant one, and it says that roughly three of every four manuscripts in the corpus carry no formal proof of their main claim.

**Table 3.** Corpus A at the 12 December 2026 snapshot.

| Quantity | Value |
|---|---|
| Manuscript directories (current / withdrawn / superseded) | 779 (747 / 3 / 29) |
| Result families (identifiers up to 384; five absent) | 379 |
| Manuscripts with formalized main result | 197 (26.4 %) |
| Families with a Lean documentation page | 252 (66.5 %) |
| Of which without any catalogued manuscript | 108 |
| Manuscripts in a family with at least one catalogued manuscript | 308 (41.2 %) |
| Formalized main-result declarations in the catalogue | 291 |
| Publisher's stated coverage of "top-line results" | about 42 % |
| Internal citation edges among current manuscripts | 598 (619 with URL-only citations) |
| Manuscripts citing at least one corpus manuscript | 345 (46.2 %) |
| Manuscripts cited by at least one corpus manuscript | 345 (46.2 %); 402 never cited; maximum in-degree 15 |
| Edges crossing family boundaries | 174 (29.1 %) |
| Citation cycles (strongly connected components of size ≥ 2) | 59, largest of size 7, 152 manuscripts; 15 span two or more families; 16 mix formalized and unformalized members |
| Maximum number of transitive dependencies of one manuscript | 33 |

Coverage also varies across release waves (Figure 3; Table 4). The large October release is formalized at 24.1 percent (Wilson 95 percent interval 21.1 to 27.4). The small November and December releases that carry the most famous claims are formalized at 100 percent at the manuscript level, with the exception of the exotic four-spheres family of 4 December, where one of six manuscripts has a catalogued main result. With 2, 9, 6 and 12 manuscripts, the later waves are a handful of editorial decisions, and their intervals say so. The pattern is consistent with a publisher that, after the October withdrawals, attached formal proofs to the results most likely to be scrutinised; the data cannot distinguish that reading from a change in the kinds of problems attempted.

**Table 4.** Release waves of Corpus A (baseline graph). Intervals: Wilson 95 percent for shares; percentile bootstrap 95 percent (10,000 resamples) for means.

| Wave (dates) | Manuscripts | Families | Formalized (95 % interval) | Share citing the corpus | Mean transitive dependencies (95 % interval) | Share with an unformalized dependency (95 % interval) |
|---|---|---|---|---|---|---|
| R1 (6 to 7 Oct) | 717 | 371 | 173, 24.1 % (21.1 to 27.4) | 45.2 % | 1.27 (1.10 to 1.45) | 37.2 % (33.8 to 40.8) |
| R2 (26 to 29 Oct) | 2 | 2 | 2, 100 % (34.2 to 100) | 100 % | 5.5 (5.0 to 6.0) | 100 % (34.2 to 100) |
| R3 (23 to 24 Nov) | 9 | 2 | 9, 100 % (70.1 to 100) | 77.8 % | 14.8 (8.4 to 19.0) | 77.8 % (45.3 to 93.7) |
| R4 (4 Dec)\* | 6 | 1 | 1, 16.7 % (3.0 to 56.4) | 0 % | 0.0 | 0 % (0 to 39.0) |
| R5 (12 Dec) | 12 | 3 | 12, 100 % (75.7 to 100) | 100 % | 27.4 (25.8 to 28.8) | 100 % (75.7 to 100) |

\* Baseline parser. With the URL-only citations of Section 3.3 added, R4 has 100 % citing, a mean of 5.0 dependencies and 100 % with an unformalized dependency (Table 8). One current manuscript with a non-standard slug date is not assigned to a wave.

### 4.2 The corpus builds on itself (RQ2)

Almost half of the current manuscripts cite another manuscript of the corpus (Laufer, 2026, found the same for the October release), and 174 of the 598 internal edges cross family boundaries, so the dependencies are not confined to companion papers written together. Citation received is concentrated: 402 manuscripts are never cited internally, 217 are cited once, and a handful are cited up to fifteen times. The most cited manuscript, "Log abundance in characteristic zero" (family 34), has no formal proof. Among manuscripts that cite the corpus, the mean number of ancestors is 4.0 (bootstrap 95 percent interval 3.4 to 4.7).

The longitudinal pattern is the growth of self-reliance (Figure 3, right panel). A manuscript of the October release rests on average on 1.3 earlier corpus manuscripts; a manuscript of the November release on 14.8; a manuscript of the 12 December release on 27.4, with a bootstrap interval of 25.8 to 28.8 that does not overlap with any earlier wave. The December results were obtained with a tool, "arithmetic tensor geometry", that the same system built in November for the matrix multiplication exponent and then extended to transcendence and Diophantine problems (OpenAI, 2026a). Figure 4 shows the transitive dependencies of the three best-known December claims: 32 manuscripts linked by 92 internal citations, spanning from September to December. The claimed proof of the extended Riemann hypothesis cites, directly or through intermediates, 29 earlier corpus manuscripts (13 from October, 1 from late October, 7 from November, 8 from December); the abc manuscript 29; Schanuel's conjecture 27; the effective Zilber–Pink manuscript 33 (Table 5).

**Table 5.** Headline results and their provenance inside Corpus A.

| Result (edition) | Main result in Lean | Transitive dependencies | Of which unformalized |
|---|---|---|---|
| Extended Riemann hypothesis for Dedekind zeta functions (11 Dec) | yes | 29 | 4 |
| The abc conjecture (11 Dec) | yes | 29 | 3 |
| Schanuel's conjecture (11 Dec) | yes | 27 | 3 |
| Mumford–Tate conjecture for abelian varieties (11 Dec) | yes\* | 27 | 3 |
| Effective Zilber–Pink for mixed Shimura varieties (11 Dec) | yes | 33 | 8 |
| Matrix multiplication exponent is 9/4 (24 Nov) | yes | 19 | 3 |
| Circuit lower bounds for the permanent; VP ≠ VNP (24 Nov) | yes | 19 | 3 |
| Strongly polynomial linear programming (24 Nov) | yes (rational data; the real-data theorem and the game-theoretic corollaries are unformalized) | 0 | 0 |
| The Exponential Time Hypothesis is False (25 Oct) | yes (a weaker counting bound; the ETH corollary and Theorem D.1 are informal) | 5 | 1 |
| Local smoothing for the Euclidean wave equation (25 Oct) | yes | 6 | 6 |
| Exotic four-spheres detected by Khovanov homology (4 Dec) | no (family: 1 of 6 manuscripts; three comparator targets) | 0 (5 with URL-only citations) | 0 (5) |
| The quasi-Riemann hypothesis (5 Oct) | no (family covered) | 0 | 0 |

\* The catalogue lists the manuscript as a source, while the family's Lean documentation states that the Mumford–Tate conjecture itself is not among the comparator statements.

The unformalized ancestors of the Riemann manuscript are "Integer multiplication below n log n", "A cubic lower bound for border determinantal complexity of the permanent", "Constant-factor hardness of uniform sparsest cut" and "The quasi-Riemann hypothesis". Each is a result of the October release whose family is covered at the family level but whose own main theorem has no catalogued formal proof. Since the Riemann development is kernel-checked, these citations do not weaken the formal proof; they do mean that the 145-page human-readable argument quotes four machine-generated results that no machine has checked and no human has refereed.

The presence of theoretical computer science among the ancestors of a number-theory proof runs through the corpus's central hub. "Arithmetic tensor geometry" (11 December; 104 pages) has 11 transitive dependents, among them every number-theory headline of 12 December, and 20 ancestors of its own, 17 of them results on tensors, circuits, Fourier transforms, Unique Games and integer multiplication released in October and November. Its Sections 9 to 15 obtain the key "flat" bounds by verifying bounded nondeterministic computations through sorted memory traces, sorting networks and a "controller" program applied to itself "as in Kleene's recursion theorem", a diagonal argument imported from the November tensor paper (OpenAI, 2026d). The complexity theorist Ryan O'Donnell drew public attention to this on 12 December, noting that the transcendence, abc, Riemann, Schanuel and Vojta claims all rest on quasilinear Cook–Levin verification combined with self-simulation (O'Donnell, 2026). Two consequences follow for verification debt. Refereeing the informal argument requires expertise spanning computational complexity and number theory, which narrows the pool of qualified readers. And although the Lean library contains modules named Compiler, Tensor and TensorRate under its Transcendence directory, consistent with the informal route, a comparator check of the final statement does not establish that the formal proof follows that route at all.

### 4.3 Exposure and hubs

Figure 2 gives the distribution of exposure. Of 747 current manuscripts, 197 have exposure 0 (formalized), 323 have exposure 1 (unformalized, with no unformalized dependency) and 227 have exposure 2 or more. Put differently, 41.3 percent of the 550 unformalized manuscripts rest on at least one other unformalized manuscript of the same machine-generated corpus, and the maximum exposure is 21. The mean exposure among unformalized manuscripts is 2.24. A further 61 formalized manuscripts cite unformalized ancestors in their informal text.

Exposure is concentrated around a few October hubs (Figure 5). Six manuscripts of three families on Kähler minimal model programs and Iitaka subadditivity (families 33, 34 and 36) each have 25 to 27 transitive dependents, and none of the six is formalized. The same families were among those revised on 7 October after the publisher found proof repairs necessary (OpenAI, 2026a). Two October results from theoretical computer science, "Constant-factor hardness of uniform sparsest cut" and "Integer multiplication below n log n", each support 21 later manuscripts and lie on the dependency path of the Riemann, abc and Schanuel manuscripts. In the language of software engineering, these are the modules with the highest debt-weighted fan-in: the places where an error would propagate furthest.

These facts describe the October release and the specific hubs named. They do not generalise to a rule that the corpus formalizes its hubs less often. Section 5.5 shows that, across all waves, in-degree and formalization status are uncorrelated, and that manuscripts with ten or more descendants are formalized more often than the rest, since the November tensor manuscripts that anchor the December results are all formalized. The October reading of yuyauchuncn-dot (2026), that the most-cited manuscripts lacked Lean entries, holds for the October hubs and does not hold for the corpus as a whole.

### 4.4 Two cases of trust propagation beyond the corpus

The provenance graph stops at the boundary of the corpus. Two cases show that unverified machine results have already crossed it into human-authored preprints, in both directions of trust.

*Family 142: deterministic factoring over prime fields.* The manuscript "Deterministic polynomial factorization over prime fields" (4 October, family 142, release R1) claims an unconditional deterministic algorithm that fully factors any polynomial over $\mathbb{F}_p$ in polynomial time, with exponent $10^{12}$, and states that its analytic input is a uniform zero-free region for Hecke L-functions proved in a companion manuscript of the same release, "Primitive roots for every admissible integer base" (family 29). In our data the manuscript has no catalogued formal result, its family has no Lean documentation page, and its exposure is 6: all five of its ancestors are unformalized (the family-29 manuscript, itself of exposure 5; three manuscripts of family 11 on prime predecessors; and "The quasi-Riemann hypothesis", whose family is covered while the manuscript's own main theorem is not catalogued). No manuscript of the corpus cites it (in-degree 0, zero descendants). Outside the corpus, two human-authored preprints cite it with an explicit trust statement: Imran (2026) notes that the claim and its companion have not been peer reviewed and that the paper does not rely on either, and Spaenlehauer (2026) records that the claim has not been reviewed or validated by the community and that no formalization of its proof is available. Both statements are paraphrased from a reading of the two preprints; quotation marks are omitted. A claim that would close a problem open since Berlekamp's work of 1967 has thus spent ten weeks in the corpus with exposure 6, no formal proof, no descendants and two human citations that treat the absence of a formalization as the operative criterion.

*Theorem D.1 of the ETH manuscript.* "The Exponential Time Hypothesis is False" (25 October, family 378, release R2) has a catalogued formal main result, which covers a weaker counting bound; its Appendix D states Theorem D.1, a contraction algorithm for Boolean tensor networks, which is not among the comparator statements of the family's Lean documentation. Inside the corpus the manuscript has in-degree 4 and 19 descendants: 7 of the 9 November manuscripts and all 12 of the December manuscripts, including every headline of Table 5. Outside the corpus, a line of human cryptanalysis rests on Theorem D.1: Akshima et al. (2026) prove a subexponential-time algorithm for the elliptic-curve discrete logarithm over prime fields conditional on it, state that the result is asymptotic, conditional and galactic, and give no improvement for curves in deployed use; Shunia (2026) uses the same theorem for a deterministic factoring bound. Here the formal proof of the manuscript's main result confers no verification on the theorem that others use: trust propagates along the informal statement and bypasses the kernel-checked one. The two cases are small in number and large in stakes, and they motivate the diffusion study proposed in Section 7.5.

### 4.5 Error correction: the 7 October cascade

The one documented failure so far is instructive. On 7 October, one day after the initial release, the publisher found that a sign error in "Algebraicity of Weil classes on split abelian eightfolds" invalidated an argument used by two dependent manuscripts, and withdrew all three; fourteen other manuscripts received proof repairs or corrected statements, and thirteen more were updated to cite the revised editions (OpenAI, 2026a). None of the three withdrawn manuscripts had a Lean formalization. In the snapshot, no current manuscript cites a withdrawn one, and the 29 superseded directories remain accessible. The cascade therefore worked as a dependency-aware retraction: a root error, its two descendants, and a ring of citation updates, completed in a day. It also shows the mechanism that exposure measures. Had the Weil-classes manuscript been as central as the most depended-upon unformalized hub of Section 4.3, the cascade would have touched 27 manuscripts, 3.6 percent of the current corpus.

### 4.6 Three release regimes (RQ3)

Table 6 compares the three sources as regimes for establishing trust.

**Table 6.** Release regimes compared.

| Dimension | OpenAI `openai/math` | Anthropic `formal-math` | Alpöge with Claude |
|---|---|---|---|
| Unit of release | Informal manuscript (PDF + LaTeX), grouped in families | Lean project with Challenge/Solution split and a paper | Lean archive; later statements only |
| Volume (snapshot) | 747 manuscripts, 379 families | 6 projects (4 by "Claude", 2 formalizing human preprints) | 5 theorems (RH, GRH); 41 statements |
| Formal coverage of headline claims | 26 % of manuscripts; 100 % in R3 and R5 | 100 % by construction (CI fails on `sorry`) | 100 % (proof) / 0 % (statements of 7 Dec) |
| Statement anchoring | Comparator challenge files, partly from the Formal Conjectures library | Mathlib-only Challenge files; DEVIATIONS.md and PaperIndex.lean | Mathlib's `RiemannHypothesis` |
| Independent re-check | Publisher: "unchecked"; third parties partial | CI with comparator and nanoda; Palomar registry (except `lattices`) | Rubinstein and Sutherland replays; Lean FRO and Mathlib certification; community repository |
| Human-readable argument | Yes (manuscripts up to 145 pages) | Yes (papers by Claude; the ISP argument read by Anthropic researchers) | No at release; third-party guides of 265 and 61 pages |
| Authorship | "OpenAI" | "Claude (Anthropic)" | Human with Claude |
| Error handling observed | 3 withdrawals, 14 repairs in one day; public history file | None documented | Three archive versions; dispute on vacuous predicates |
| Size of Lean footprint | Single library, 291 main results | 3,753 (ISP) to 894,633 (lattices) lines per project | 17.4 M lines, rewritten to 112,827 |

A fourth regime lies outside our data and deserves mention. Between 2 and 4 December 2026 Google DeepMind released, without an accompanying paper, Lean formalizations of roughly 25,000 human-authored papers generated by its own models, built on a shared library in which results that would require missing theory are stated as tagged axioms called megatheorems; its README states that the formalizations were generated autonomously and that mistakes in statements are expected (Google DeepMind, 2026b). That regime formalizes the human literature with machines; the three regimes studied here generate new claims with machines. Both raise the same statement-fidelity question, and the 13 December audit already treats the two largest corpora together (Olivier, 2026). The regimes are also connected. Anthropic's invariant-subspace paper credits the idea of its construction to a machine-generated OpenAI manuscript of 27 September 2026 that its model encountered through a human survey of the OpenAI corpus (Anthropic, 2026), so Corpus B already builds on Corpus A across laboratory boundaries; within two days of that release an operator theorist posted a 48-page self-contained exposition (Badea, 2026). The regimes trade off different things. The informal-first regime maximises volume and human readability at the cost of a verification debt that we have measured. The formal-first regime produces few results, each with a small trusted surface and a documented list of deviations between paper and proof, which is the most auditable form we observed; its weakest point is the `lattices` project, released without registry submission and with 385 `sorry` placeholders in statement files. The formal-only regime produces a certified theorem with no argument that a human could read, and within days a market of third-party guides, dashboards and compact rewrites appeared around it; the 7 December statement-only release inverts the regime, offering claims without proofs.

### 4.7 Timing between laboratories

The two laboratories released the same results within hours. Anthropic's refutation of the Exponential Time Hypothesis followed OpenAI's by about one day (27 versus 26 October). Anthropic's VP ≠ VNP commit landed at 20:04 UTC on 23 November; OpenAI's at 01:14 UTC on 24 November, the same calendar day in United States time. On the Riemann hypothesis the order reversed: Alpöge's archive appeared on 20 November, and OpenAI's manuscript twenty-two days later, with a section that cites Alpöge's statements and "makes no claims of priority, insofar as this notion is applicable" (OpenAI, 2026a). Both laboratories also report internal discovery dates that precede their commits: the two refutations of the Exponential Time Hypothesis each date the core idea to 16 October according to the papers, and OpenAI's history file dates its VP ≠ VNP result to 6 November (OpenAI, 2026a). Those dates are self-reported and unverifiable; the commits are the only public timestamps. We do not know whether the near-simultaneity reflects shared problem lists, shared literature, or mutual observation; all three are compatible with the data. Mutual observation has at least anecdotal support: Terence Tao has reported, citing contacts at OpenAI as relayed by the press, that a rumour of Anthropic approaching a Millennium Prize problem triggered a large reallocation of compute at OpenAI in September (Tao, 2026); we treat that account as secondary. What the data do show is that priority, the oldest currency of science (Merton, 1957), is being set aside by one publisher and claimed only implicitly, through timestamps, by the other.

## 5. Robustness and sensitivity

### 5.1 Alternative denominators

Table 7 recomputes coverage and exposure under the three formalization indicators of Section 3.2. The qualitative picture survives every choice. Under the most generous indicator, family-level Lean documentation ($\phi_2$), 510 manuscripts (68.3 percent) count as verified, and still 103 manuscripts have exposure 2 or more, with a maximum of 16. Under the intermediate indicator ($\phi_3$), which matches the publisher's "about 42 percent", 184 manuscripts have exposure 2 or more. The mean exposure among unverified manuscripts is nearly invariant (2.20 to 2.26) across the three definitions: the denominator changes how many manuscripts carry debt, and leaves almost unchanged how deep the debt is for those that do. The number of verified manuscripts that cite unverified ancestors falls from 61 to 41 and 16 as the definition loosens.

**Table 7.** Coverage and exposure under three formalization indicators (747 current manuscripts).

| Indicator of "verified" | Verified, n (share) | Exposure 0 / 1 / ≥ 2 | Max exposure | Mean exposure among unverified | Unverified resting on an unverified ancestor | Verified citing an unverified ancestor |
|---|---|---|---|---|---|---|
| $\phi$: catalogued main result (baseline) | 197 (26.4 %) | 197 / 323 / 227 | 21 | 2.24 | 227 | 61 |
| $\phi_3$: family has a catalogued manuscript | 308 (41.2 %) | 308 / 255 / 184 | 20 | 2.26 | 184 | 41 |
| $\phi_2$: family has a Lean documentation page | 510 (68.3 %) | 510 / 134 / 103 | 16 | 2.20 | 103 | 16 |

### 5.2 Citation cycles and the URL-only citations

Table 8 reports two sensitivity checks on the graph itself. Collapsing the 59 strongly connected components (152 manuscripts) changes the exposure of 82 manuscripts. The number with exposure 2 or more falls from 227 to 177, the mean exposure among unformalized manuscripts from 2.24 to 1.96, and the number of formalized manuscripts citing unformalized ancestors from 61 to 46; the maximum stays at 21. About one fifth of the exposure counted at baseline therefore comes from companion manuscripts that cite one another, and the rest from chains that run across releases and families. Adding the 21 URL-only citations found by the audit moves five R4 manuscripts from exposure 1 to exposure 5, raises the count with exposure 2 or more to 232, and leaves every other statistic in Table 3 unchanged (the cross-family count stays at 174, since the new edges are all within family 381). Table 5's row for the exotic four-spheres manuscript is corrected accordingly.

**Table 8.** Sensitivity of exposure to citation cycles and to the parser's recall.

| Variant | Edges | Manuscripts whose exposure changes | Exposure 1 | Exposure ≥ 2 | Max | Mean exposure among unformalized | Formalized citing an unformalized ancestor |
|---|---|---|---|---|---|---|---|
| Baseline graph | 598 | 0 | 323 | 227 | 21 | 2.24 | 61 |
| Strongly connected components collapsed | 598 | 82 | 373 | 177 | 21 | 1.96 | 46 |
| URL-only citations added (augmented graph) | 619 | 5 (all R4) | 318 | 232 | 21 | 2.28 | 61 |

### 5.3 Null models for the placement of formalization

Table 9 reports the permutation tests. Under the unrestricted null, in which the 197 formalization labels are scattered at random over the corpus, the observed mean exposure (1.651) is indistinguishable from chance (null mean 1.742, SD 0.084, z = −1.09, p = 0.28), and so is the count of unformalized manuscripts resting on unformalized ancestors (227 against 223.4, p = 0.63). One statistic does differ: formalized manuscripts cite unformalized ancestors less often than chance (61 against 80.0, SD 6.5, z = −2.94, p = 0.0035). Two opposing patterns are mixed in this null. The late waves, which carry the deepest dependency chains, are fully formalized, which lowers exposure relative to chance; and within waves, as the second null shows, unformalized manuscripts sit on deeper unformalized chains than chance, which raises it.

The within-wave null isolates the second pattern by preserving the per-wave formalization counts. Observed mean exposure is then 15 percent higher than expected (1.651 against 1.438, SD 0.049, z = 4.34, p = 0.0001), and formalized manuscripts cite unformalized ancestors far less often than expected (61 against 90.2, SD 6.1, z = −4.76, p = 0.0001); the count of unformalized manuscripts resting on unformalized ancestors is higher than expected without reaching conventional significance (227 against 217.2, z = 1.44, p = 0.16). We read this as clustering of verification status along dependency chains: within a release, manuscripts without a formal proof tend to rest on others without one, and manuscripts with a formal proof on others with one. Catalogue decisions are taken by family and comparator target, and 71 percent of internal citations stay within a family, so family-level decisions are a sufficient mechanism; we have not tested alternatives. The debt is thus more concentrated than its headcount suggests: paying it down along chains would remove more exposure than paying it down at random.

**Table 9.** Permutation tests on the placement of formalization status (10,000 draws each; seed 20261213).

| Statistic | Null model | Observed | Null mean (SD) | Null 2.5 to 97.5 percentile | z | p (two-sided) |
|---|---|---|---|---|---|---|
| $S_1$ mean exposure, all manuscripts | unrestricted | 1.651 | 1.742 (0.084) | 1.582 to 1.909 | −1.09 | 0.28 |
| $S_1$ mean exposure, all manuscripts | within wave | 1.651 | 1.438 (0.049) | 1.344 to 1.533 | 4.34 | 0.0001 |
| $S_2$ unformalized resting on an unformalized ancestor | unrestricted | 227 | 223.4 (7.1) | 210 to 237 | 0.50 | 0.63 |
| $S_2$ unformalized resting on an unformalized ancestor | within wave | 227 | 217.2 (6.8) | 204 to 230 | 1.44 | 0.16 |
| $S_3$ formalized citing an unformalized ancestor | unrestricted | 61 | 80.0 (6.5) | 67 to 92 | −2.94 | 0.0035 |
| $S_3$ formalized citing an unformalized ancestor | within wave | 61 | 90.2 (6.1) | 78 to 102 | −4.76 | 0.0001 |

### 5.4 Uncertainty of wave-level statistics

The intervals in Table 4 show which wave-level statements are supported. The rise in mean dependencies from R1 (1.27; 1.10 to 1.45) to R5 (27.4; 25.8 to 28.8) rests on non-overlapping intervals; the R3 figure (14.8; 8.4 to 19.0) is imprecise, since the nine November manuscripts split into a tensor group with 19 ancestors each and three manuscripts with none. The formalization shares of R2, R3 and R5 are 100 percent with lower bounds of 34, 70 and 76 percent; the R4 share of 16.7 percent has an interval of 3 to 56 percent; the R1 figures are precise to about three percentage points. Comparisons of October with December are therefore supported; statements about any single later wave describe between 2 and 12 manuscripts and are not estimates of a rate.

### 5.5 Are the hubs unformalized?

The October audits and our Section 4.3 report that the most-cited manuscripts lack formal proofs. Tables 10 and 11 test the general claim. Across the 747 current manuscripts, the Spearman correlation between in-degree and formalization status is 0.048 (p = 0.19), and between number of descendants and formalization 0.068 (p = 0.065); within R1 both are zero (−0.004 and 0.008). A Mann–Whitney test finds no difference in in-degree between formalized and unformalized manuscripts (p = 0.19; means 0.92 and 0.76). The share formalized is 23.6 percent among never-cited manuscripts, 33.2 percent among those cited once, 20.2 percent among those cited two to four times and 50.0 percent (7 of 14) among those cited five or more times. The 2 × 2 tables point the same way: manuscripts with in-degree at least 5 are formalized at twice the rate of the rest (odds ratio 2.9, Fisher p = 0.062), the fifteen most-cited at 46.7 percent (odds ratio 2.5, p = 0.081), and manuscripts with ten or more descendants at 71.4 percent against 24.2 percent (odds ratio 7.8, p < 0.001). Within R1 the hubs are formalized less often (1 of 8 with in-degree at least 5), with an odds ratio of 0.45 whose interval includes 1 (p = 0.69).

**Table 10.** Formalization status by hub membership (Fisher exact tests, two-sided).

| Group | Formalized in group | Formalized outside group | Odds ratio | p |
|---|---|---|---|---|
| In-degree ≥ 5 (all waves) | 7 of 14 (50.0 %) | 190 of 733 (25.9 %) | 2.86 | 0.062 |
| Fifteen highest in-degrees (all waves) | 7 of 15 (46.7 %) | 190 of 732 (26.0 %) | 2.50 | 0.081 |
| Cited at least once (all waves) | 102 of 345 (29.6 %) | 95 of 402 (23.6 %) | 1.36 | 0.068 |
| At least 10 descendants (all waves) | 25 of 35 (71.4 %) | 172 of 712 (24.2 %) | 7.85 | $1.4 \times 10^{-8}$ |
| In-degree ≥ 5, within R1 | 1 of 8 (12.5 %) | 172 of 709 (24.3 %) | 0.45 | 0.69 |
| Cited at least once, within R1 | 84 of 327 (25.7 %) | 89 of 390 (22.8 %) | 1.17 | 0.38 |

The logistic regression (Table 11) resolves the apparent contradiction. Once release wave and family size are held fixed, in-degree is positively associated with formalization (odds ratio 1.55 per unit of $\log(1 + d^-)$, 95 percent interval 1.07 to 2.24, p = 0.022), release in R2 to R5 multiplies the odds by 22.6 (8.2 to 62.4), and each unit of $\log$ family size divides them by two (odds ratio 0.50, 0.38 to 0.65): manuscripts in large families are formalized less often, consistent with the catalogue recording one or a few main results per family. The model explains little variance (McFadden pseudo-$R^2$ = 0.083; likelihood-ratio $\chi^2$ = 71.4 on 3 degrees of freedom), and within R1 the in-degree coefficient loses significance (odds ratio 1.33, 0.90 to 1.96, p = 0.16) while family size keeps it. The claim that survives is narrow: the October hubs named in Section 4.3 are unformalized and carry the largest counts of dependents in the corpus; the corpus as a whole shows no tendency to leave its most-cited manuscripts unformalized, and its November hubs are all formalized.

**Table 11.** Logistic regressions of formalization status (odds ratios with 95 percent Wald intervals; Newton–Raphson fit).

| Predictor | All waves, in-degree model | All waves, descendants model | R1 only, in-degree model |
|---|---|---|---|
| $\log(1 + \text{in-degree})$ or $\log(1 + \text{descendants})$ | 1.55 (1.07 to 2.24), p = 0.022 | 1.42 (1.13 to 1.79), p = 0.003 | 1.33 (0.90 to 1.96), p = 0.16 |
| Release in R2 to R5 | 22.6 (8.2 to 62.4), p < 0.001 | 20.1 (7.2 to 55.7), p < 0.001 | (constant) |
| $\log$ family size | 0.50 (0.38 to 0.65), p < 0.001 | 0.49 (0.38 to 0.64), p < 0.001 | 0.52 (0.40 to 0.68), p < 0.001 |
| n; LR $\chi^2$ (df); McFadden $R^2$ | 747; 71.4 (3); 0.083 | 747; 75.0 (3); 0.087 | 717; 25.5 (2); 0.032 |

## 6. Threats to validity

*Construct validity.* Formalization is not verification. The baseline indicator records that the publisher's catalogue lists a comparator target for the manuscript; it does not record that the target states the headline theorem (borism, 2026, found one covered family in seven with a weaker, partial or auxiliary target), that the comparison was run with an independent kernel (Olivier, 2026, finds it disabled in 454 of 456 configurations), or that any human has read the proof. Statement fidelity between the Lean target and the informal theorem is outside our measurement for all three corpora; where third parties have checked it, we cite them. Exposure counts manuscripts, not logical dependence: a cited manuscript may supply one lemma or the whole argument, and all unformalized ancestors weigh the same. The parser audit shows that, where the text can be read, citations point to specific statements in 7 of 8 cases, which supports the dependency reading without proving it for the 430 edges whose body is not shipped. The convention that formalized manuscripts have exposure 0 is a modelling choice; the quantity $u(a)$ reported alongside it shows what the choice hides (61 formalized manuscripts with unformalized ancestors).

*Internal validity.* The citation relation has measured precision of 30 of 30 at the bibliography level and a known recall gap of 21 within-family edges in R4; both are reported, and every affected figure is given under both graphs. Sixty-three current manuscripts without LaTeX sources cannot cite anything in our graph, so the share of manuscripts citing the corpus (46.2 percent) is a lower bound on the share among manuscripts whose sources are available (345 of 684, or 50.4 percent). Citations to the 29 superseded editions are redirected to their current successors, whose content may differ from the cited edition. Companion manuscripts cite one another, so 152 manuscripts lie in cycles; Section 5.2 shows that collapsing them removes about one fifth of the exposure at baseline. Wave assignment uses the date in the slug, and 47 edges point to later-dated manuscripts; the graph is a dependency graph, not a time series of influence. Formalization status is taken from the catalogue at one commit; the catalogue version is v0.4, and earlier versions differed.

*External validity.* The study covers two laboratories, one individual and ten weeks. Waves R2 to R5 are 29 manuscripts in total, so every statement about "later releases" describes a handful of editorial decisions; the intervals in Table 4 are the honest size of that limit. The three regimes are the only ones with public releases of machine-generated claims at the time of the snapshot; the DeepMind corpus of machine-formalized human papers is a fourth regime we did not analyse. Findings about this corpus need not transfer to future releases of the same publisher, whose catalogue and citation conventions already changed between October and December (the URL-only citations of R4 are one such change).

*Reliability.* The snapshot is identified by commit hashes (`0a7d702ba75db81ba09de7600adeefcd637588c1` for Corpus A, `6bb031d7ecd6f25331359cd20e5d4333f389da9b` for Corpus B) and by the SHA-256 digest of the Alpöge statement archive, all recorded in `data/raw/SNAPSHOT.txt` with the snapshot time. The dataset builder uses only the Python standard library; the robustness script fixes its seed and asserts that it reproduces the released exposure distribution before running. Re-running the builder on a sparse clone at the same commit reproduces every number in Tables 3 to 5; the audit script requires the clone and reproduces Table 2. Figures are generated by code from the released tables.

## 7. Discussion

### 7.1 Verification debt as a property of a corpus

Technical debt became a working concept in software engineering once it was treated as a quantity that teams could track and pay down. Celik and Al-Hashimi (2026) argued that verification debt should play the same role for AI-assisted research and asked for representations in which provenance, dependencies and verification status are recorded together. The machine-generated corpora studied here are, unintentionally, such representations, and our measures give the concept operational content: coverage says how much of the debt exists; exposure says where it is concentrated; the dependency graph says how it would propagate. For Corpus A the debt is large (three quarters of manuscripts under the strict indicator, one third under the most generous), structured (concentrated in a few October hubs and clustered along chains, Section 5.3) and growing in depth (each release rests on more of the previous ones). Trust also propagates beyond the corpus: within days of the 4 December release, the Formal Conjectures library maintained by Google DeepMind tagged the smooth four-dimensional Poincaré conjecture as solved, citing the OpenAI Lean file, on the strength of statement matching alone, while the shipped comparator configurations for that family leave the independent kernel disabled (Google DeepMind, 2026a); and Section 4.4 shows two unverified theorems entering human preprints. In our judgement, the growth in depth is the property that should concern research managers most: a literature that builds on its own unverified outputs would, over time, have a correctness that is a single correlated bet. That is an implication of the structure, not an observed failure; the one failure observed so far was caught and corrected in a day.

The analysis also clarifies what formal verification buys. For the 197 formalized manuscripts the debt on the *formal* claim is paid, whatever their informal citations and subject to the statement-fidelity rate measured by borism (2026). For the human-readable argument it is not: 61 formalized manuscripts, including the Riemann manuscript, quote unverified machine results, and the within-wave null shows that this number is lower than chance would produce (90), which is consistent with formalization decisions that follow dependency chains. Understanding still inherits the debt that checking has paid.

### 7.2 Cascades, distortions and the economics of checking

The citation literature offers three comparisons. First, Greenberg's (2009) mechanisms of distortion (citation bias, amplification and invention) operate in human literatures through many authors acting independently. In Corpus A one system writes every bibliography, and where the text is available the citations are specific and organic, so the perfunctory citation documented by Moravcsik and Murugesan (1975) and Simkin and Roychowdhury (2003) is a lesser risk here. The risk is amplification without verification: the six Kähler hubs accumulate 25 to 27 dependents each, and the structure that lets a reader see the accumulation is explicit in a way human literatures never offer. Second, the canonization dynamic of Nissen et al. (2016), in which repeated positive citation turns a claim into a fact, has an analogue in the tagging of the four-dimensional Poincaré conjecture as "solved" in a conjecture library after a single release; our data show one such event. Third, retracted human papers keep being cited (Furman, Jensen and Murray, 2012); the 7 October cascade left no residual citation, which a single publisher with machine-readable dependencies can achieve and a distributed literature cannot. The two cases in Section 4.4 mark the limit: once a machine result is cited by a human preprint, the publisher's cascade no longer reaches it, and the human authors' trust statements become the only record of its status.

The economic reading follows Teece (1986): verification is now the scarce complementary asset, and our measures price it in a crude but reproducible way. Of 550 manuscripts without a formal main result, 227 rest on other unchecked manuscripts and cannot be checked in isolation, and the within-wave test shows that the unchecked manuscripts are more interdependent than chance. A checker who starts from the hubs in Figure 5 reduces exposure for the most manuscripts per unit of effort; one who starts at random reduces it least. That is a scheduling implication for whoever pays the debt, and the kind a dependency graph can support.

### 7.3 Implications for journals, prizes and evaluation

The following are implications drawn from the measures, not findings of the study. Institutions have begun to move. Every journal policy we located requires an accountable human author and a declaration of AI use; the Annals of Mathematics added an explicit AI-use declaration, five probability journals suspended submissions on 19 October 2026 and reopened under human-authorship rules (Société Mathématique de France, 2026), and arXiv limited authors to two submissions per month from 1 October 2026 (arXiv, 2026). A statement signed by 208 theoretical computer scientists limits hiring evaluation to at most three works dated from July 2026 and requires assessment of understanding (TCS Hiring Statement, 2026). Mexico's 2026 criteria for the national researcher system count registered articles before qualitative review and do not mention artificial intelligence (SECIHTI, 2026).

Three implications follow. First, journals that accept machine-generated or machine-assisted results could require the three artefacts that the formal-first regime already produces: a Mathlib-anchored statement file small enough to read, an independent kernel replay on an inert export, and a deviations document that lists every difference between paper and proof. Our data show that the informal-first regime does not produce them by default and that third parties produce them unevenly. Second, prize committees face a definitional problem. The Clay Mathematics Institute's rules require publication in a qualifying refereed outlet and two years of general acceptance, and name recipients as persons or their heirs (Clay Mathematics Institute, 2018); on 4 December 2026 the Institute called Alpöge's announcement historic, described the step from a machine-checked proof to human understanding as arduous, and kept its deliberately unhurried process (Clay Mathematics Institute, 2026). None of this contemplates a corporate author that disclaims priority, and the certification of a statement by a library maintainer is a new kind of refereeing. Third, research evaluation systems that count outputs, including those common in Latin America, will have to decide whether a verified machine result, an unverified one and a human paper that explains a machine result are the same unit. Our measures suggest they are not, and that the explanatory paper now carries a distinct and scarce value; the 265-page guide and the 48-page exposition cited above are early examples.

### 7.4 Implications for firms and universities outside the frontier

Both laboratories keep the discovery model proprietary and release its outputs. In the complementary-assets framework (Teece, 1986) this is a familiar strategy: value flows to whoever controls the assets needed to use the outputs, and here those assets are verification capacity, formalization expertise, and the ability to turn a certified theorem into an argument that humans and software can reuse. Within five days of Alpöge's release, third parties had produced independent checks, a 265-page guide and a compact rewrite; the same will be needed for every headline result in Table 5. For universities and firms in countries that will not train frontier models, this is an opening, in our judgement: building capacity in formal proof, statement auditing and dependency analysis costs less than building models, and it is where the debt documented here would be paid down. The dependency graph released with this article is a starting map for such work.

### 7.5 Further work

The dataset is a snapshot of repositories that change weekly, and the provenance graph sees only explicit citations. Three extensions are immediate. A statement-fidelity audit would sample formalized manuscripts and compare the comparator statement with the informal theorem, extending the borism (2026) audit to the November and December releases and to the other two regimes; the within-wave clustering found here suggests sampling along dependency chains. A diffusion study would track citations of corpus manuscripts in human-authored papers, measuring how machine-generated results enter the human literature and whether verified results diffuse faster than unverified ones; Section 4.4 gives two seeds, and signs exist outside arXiv: a six-page note posted on GitHub on 12 December 2026 under a pseudonymous account, attributed in the PDF to a Stanford number theorist, proves the twin prime and Goldbach conjectures over function fields in discussion with a frontier model and cites a machine-generated Hexagon note by Claude and Alpöge for a key bound (Lichtman, 2026, attribution unverified); arXiv's submission cap may be pushing such work to code-hosting platforms, outside the usual indexing. A weighted exposure would replace the count of unformalized ancestors with a measure of how much of each argument is imported, using the pin-cites that 7 of 8 readable citations provide. All three are feasible with the released code.

## 8. Conclusion

Between October and December 2026 a machine-generated mathematical literature appeared that is large, self-citing and unevenly verified. We measured its verification debt and found that it depends on the unit of analysis, that within releases it clusters along dependency chains, and that it grows in depth as each release builds on the last: the claimed proof of the Riemann hypothesis rests on twenty-nine earlier machine outputs. The measures survive alternative definitions of verification, the collapse of citation cycles and the correction of a parser gap; one earlier claim, that the corpus leaves its most-cited manuscripts unverified, holds for the October hubs and not for the corpus as a whole, and we have weakened it. We compared three release regimes and found that the one producing the fewest results, Anthropic's formal-first repository, is the most auditable, while the one producing the most, OpenAI's informal-first corpus, carries the most debt. The bottleneck of mathematics has moved from discovery to verification and understanding. The measures introduced here are a first instrument for managing it.

## Data and code availability

The processed tables (`manuscripts.csv`, `edges.csv`, `edges_augmented.csv`, `families.csv`, `waves.csv`, `headline_results.json`, `robustness.json`, `citation_audit.json`), raw snapshots with commit hashes, and the parsing, audit, robustness and figure scripts (`src/build_dataset.py`, `src/citation_audit.py`, `src/robustness.py`, `src/make_figures.py`) are available in the article's public repository, https://github.com/luisrodolfomx/najera-aimath (folder `00-verification-debt`), and are linked from the author's academic page, https://luisrodolfo.com/investigacion.html. No code from the analysed repositories was executed.

## Declaration on the use of artificial intelligence

The author used Claude (Anthropic) as a research assistant for data extraction scripts, literature search and drafting under the author's direction; all analyses, interpretations and the final text are the author's responsibility. No AI system is an author of this article.

## Author biography

Luis Rodolfo Nájera Ramírez holds a Master of Science in Computer Science and Telecommunications and a degree in Computer Systems Engineering from ESCOM, Instituto Politécnico Nacional. He is a doctoral candidate in Technology Management and Innovation at UTEL and Chief Technology Officer of Sisvox Soft México, a contact-center software company. He was team leader of the Mexican delegation to the International Olympiad in Informatics (2022, 2023) and a medallist of the Ibero-American Olympiad in Informatics.

## Acknowledgements

The author thanks the maintainers of the public repositories, audits and verification dashboards cited, whose records made the analysis possible.

## References

Akshima, Bacho, R., Huang, Y., Kiltz, E., Nishaburi, A., Nooripoor, M., Tittelbach, J., & Wiedijk, F. (2026). A subexponential time algorithm for elliptic curve discrete logarithm. Version 1.0, 2 December 2026, Ruhr University Bochum and Max Planck Institute for Security and Privacy. https://github.com/bochum-crypto/subexponential-ecdl (accessed 13 December 2026). Also listed as IACR ePrint 2026/3187; the identifier comes from search results for the archive, and the ePrint page itself was not consulted.

Annals of Mathematics (2026). Submission guidelines, including the AI use declaration. https://annals.math.princeton.edu/submission-guidelines (accessed 13 December 2026).

Anthropic (2026). formal-math: machine-checked Lean 4 formalizations published by Anthropic. GitHub repository, commit 6bb031d7, 2 December 2026. https://github.com/anthropics/formal-math (accessed 13 December 2026).

arXiv (2026). Updated rate limit policy, 1 October 2026. https://blog.arxiv.org/2026/10/01/updated-rate-limit-policy/ (accessed 13 December 2026).

Avigad, J. (2024). Mathematics and the formal turn. Bulletin of the American Mathematical Society, 61(2), 225–240.

Azoulay, P., Bonatti, A., & Krieger, J. L. (2017). The career effects of scandal: evidence from scientific retractions. Research Policy, 46(9), 1552–1569.

Badea, C. (2026). Quasinilpotent and quasidiagonal operators without invariant subspaces on real and complex Hilbert spaces. arXiv:2612.11974, 7 December 2026. A 48-page self-contained exposition of the counterexample by the same author appeared on 4 December 2026 as Hexagon preprint 2612.00458; the text cites both as Badea (2026).

Bastounis, A., Circelli, F., & Hansen, A. C. (2026). Navier–Stokes lost in translation: why Lean verification of AI autoformalisation does not guarantee correct natural language proofs. arXiv:2610.08144, 6 October 2026.

borism (2026). Statement-level audit of 245 formalized families in openai/math. GitHub, openai-math-slop, issue 2, 5 November 2026. https://github.com/borism/openai-math-slop/issues/2 (accessed 13 December 2026).

Bornmann, L., & Daniel, H.-D. (2008). What do citation counts measure? A review of studies on citing behavior. Journal of Documentation, 64(1), 45–80.

Celik, A., & Al-Hashimi, B. M. (2026). Managing verification debt: a framework for responsible human–AI research partnerships. arXiv:2611.29434, 22 November 2026.

Clay Mathematics Institute (2018). Rules for the Millennium Prizes. https://www.claymath.org/wp-content/uploads/2022/03/millennium_prize_rules_0.pdf (accessed 13 December 2026).

Clay Mathematics Institute (2026). Millennium Prize Problems update, 4 December 2026. https://www.claymath.org/news/millennium-prize-problems-update/ (accessed 13 December 2026).

Cunningham, W. (1992). The WyCash portfolio management system. OOPSLA '92 Addendum to the Proceedings, 29–30.

Dasgupta, P., & David, P. A. (1994). Toward a new economics of science. Research Policy, 23(5), 487–521.

Davies, A., Veličković, P., Buesing, L., et al. (2021). Advancing mathematics by guiding human intuition with AI. Nature, 600, 70–74.

de Moura, L., & Ullrich, S. (2021). The Lean 4 theorem prover and programming language. In Automated Deduction, CADE 28 (LNCS 12699, pp. 625–635). Springer.

Eigner, G., Süli, P. P., & Hollós, R. (2026). Trust, but verify, audit and attribute: a human-in-the-loop framework for checking AI-produced research results. arXiv:2611.13042, 9 November 2026.

Fang, F. C., Steen, R. G., & Casadevall, A. (2012). Misconduct accounts for the majority of retracted scientific publications. Proceedings of the National Academy of Sciences, 109(42), 17028–17033.

Fortunato, S., Bergstrom, C. T., Börner, K., et al. (2018). Science of science. Science, 359(6379), eaao0185.

Furman, J. L., Jensen, K., & Murray, F. (2012). Governing knowledge in the scientific community: exploring the role of retractions in biomedicine. Research Policy, 41(2), 276–290.

Garfield, E. (1955). Citation indexes for science: a new dimension in documentation through association of ideas. Science, 122(3159), 108–111.

Google DeepMind (2026a). Formal Conjectures: a collection of formalized conjectures in Lean (entry for the smooth four-dimensional Poincaré conjecture, December 2026). GitHub repository. https://github.com/google-deepmind/formal-conjectures (accessed 13 December 2026).

Google DeepMind (2026b). Formal Papers and PaperLib: an open collection of machine-checked formalizations in Lean 4 (repositories formal-papers and formal-papers-2026, created 2 to 4 December 2026). https://github.com/google-deepmind/formal-papers (accessed 13 December 2026).

Gonthier, G. (2008). Formal proof, the four-color theorem. Notices of the American Mathematical Society, 55(11), 1382–1393.

Greenberg, S. A. (2009). How citation distortions create unfounded authority: analysis of a citation network. BMJ, 339, b2680.

Hales, T., Adams, M., Bauer, G., et al. (2017). A formal proof of the Kepler conjecture. Forum of Mathematics, Pi, 5, e2.

Imran, M. (2026). Exact quantum splitting and the structure of finite algebras. arXiv:2608.30340, version 2, 16 October 2026. Cited in Section 4.4 in paraphrase; the wording was not collated against the PDF.

Ioannidis, J. P. A. (2005). Why most published research findings are false. PLoS Medicine, 2(8), e124.

Latour, B., & Woolgar, S. (1979). Laboratory Life: The Social Construction of Scientific Facts. Sage.

Laufer, B. (2026). OpenAI's most cited mathematician is OpenAI: what can we learn from the citation network of 722 math papers? Applied Overthinking, 8 October 2026. https://appliedoverthinking.substack.com/p/openais-most-cited-mathematician (accessed 13 December 2026).

Lichtman, J. D. (2026, attributed). A short proof of the twin prime and Goldbach conjectures over F_q[T]. PDF in the GitHub repository primitiveprime/TwinGoldFqt, 12 December 2026 (authorship stated in the PDF; the account is pseudonymous). https://github.com/primitiveprime/TwinGoldFqt (accessed 13 December 2026).

Lean community (2026). The Riemann hypothesis: statement of the Lean FRO and the Mathlib Initiative, 21 November 2026. https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ (accessed 13 December 2026).

Lu, S. F., Jin, G. Z., Uzzi, B., & Jones, B. (2013). The retraction penalty: evidence from the Web of Science. Scientific Reports, 3, 3146.

Merton, R. K. (1957). Priorities in scientific discovery: a chapter in the sociology of science. American Sociological Review, 22(6), 635–659.

Merton, R. K. (1968). The Matthew effect in science. Science, 159(3810), 56–63.

mif4x4 (2026). Measuring the gap: formal vs semantic validity in AI-generated mathematics. Audit of the OpenAI Math Release, Zenodo, doi:10.5281/zenodo.24555576, 26 November 2026. https://github.com/mif4x4/math-openai-audit (accessed 13 December 2026).

Moravcsik, M. J., & Murugesan, P. (1975). Some results on the function and quality of citations. Social Studies of Science, 5(1), 86–92.

nasqret (2026). riemann-rev: status dashboard, guide and map of the formal proof of the Riemann hypothesis announced by Levent Alpöge on 20 November 2026. GitHub repository. https://github.com/nasqret/riemann-rev (accessed 13 December 2026).

Nissen, S. B., Magidson, T., Gross, K., & Bergstrom, C. T. (2016). Publication bias and the canonization of false facts. eLife, 5, e21451.

O'Donnell, R. (2026). Post on X, 12 December 2026: on the use of quasilinear Cook–Levin verification and self-simulation in the arithmetic tensor geometry paper. https://x.com/BooleanAnalysis/status/2131838635955687909 (accessed 13 December 2026).

Olivier, A. (2026). Counterproof-Formal: independent, offline-reproducible audit of DeepMind's formal-papers-2026 and OpenAI's openai/math. GitHub repository, 13 December 2026. https://github.com/antoine-olivier/counterproof (accessed 13 December 2026).

OpenAI (2026a). History of the mathematics manuscript collection. `openai/math`, file history.md, 12 December 2026. https://github.com/openai/math/blob/main/history.md (accessed 13 December 2026).

OpenAI (2026b). Readme of the mathematics manuscript collection. `openai/math`, 12 December 2026. https://github.com/openai/math (accessed 13 December 2026).

OpenAI (2026c). formalization.yaml: catalog of papers with a formalized main result (version v0.4). `openai/math`, lean/formalization.yaml (accessed 13 December 2026).

OpenAI (2026d). Arithmetic tensor geometry. `openai/math`, preprint of 11 December 2026, 104 pages. https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf (accessed 13 December 2026).

OpenAI (2026e). The Exponential Time Hypothesis is False. `openai/math`, preprint of 25 October 2026 (Theorem D.1, p. 53); Lean documentation lean/docs/378.md. https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf (accessed 13 December 2026).

OpenAI (2026f). Deterministic polynomial factorization over prime fields. `openai/math`, preprint of 4 October 2026 (family 142). https://github.com/openai/math/blob/main/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/ (accessed 13 December 2026).

Price, D. J. de S. (1965). Networks of scientific papers. Science, 149(3683), 510–515.

Price, D. J. de S. (1976). A general theory of bibliometric and other cumulative advantage processes. Journal of the American Society for Information Science, 27(5), 292–306.

Romera-Paredes, B., Barekatain, M., Novikov, A., et al. (2024). Mathematical discoveries from program search with large language models. Nature, 625, 468–475.

Rubinstein, M. O. (2026a). Alpöge/Claude proof of the Generalized Riemann Hypothesis: outlines, guides and checks. University of Waterloo. https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ (accessed 13 December 2026).

Rubinstein, M. O. (2026b). Alpöge's 41 Lean files described, draft 0.5, 7 December 2026. University of Waterloo. https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/ (accessed 13 December 2026).

Rubinstein, M. O. (2026c). Re-run of the Lean checks for OpenAI's extended Riemann hypothesis development, 12 December 2026, as reported by CellCog, "OpenAI claims proofs of abc and Riemann: what's checked". https://cellcog.ai/blog/openai-abc-riemann-proofs/ (accessed 13 December 2026).

SECIHTI (2026). Criterios específicos de evaluación del Sistema Nacional de Investigadoras e Investigadores. Secretaría de Ciencia, Humanidades, Tecnología e Innovación, Mexico. https://secihti.mx/wp-content/uploads/2026/04/Criterios-Especificos-de-Evaluacion-del-Sistema-Nacional-de-Investigadoras-e-Investigadores.pdf (accessed 13 December 2026).

Shen, H., Qiu, R., Zhi, L., & Gao, X.-S. (2026). MechAlign: evaluating semantic alignment at the project level in mathematical formalization. arXiv:2610.35269, 26 October 2026.

Schiller, E. (2026). Does a trivially true predicate invalidate a kernel-checked proof? An independent build and dependency audit of the Alpöge Lean archive for the Riemann hypothesis. arXiv:2611.37492, 27 November 2026.

Shunia, J. (2026). An improved subexponential bound for deterministic integer factorization. Hexagon preprint 2610.00711, 31 October 2026; title as listed on the Hexagon server. https://hexagonmath.org/2610.00711v1 (accessed 13 December 2026).

Simkin, M. V., & Roychowdhury, V. P. (2003). Read before you cite! Complex Systems, 14(3), 269–274.

Société Mathématique de France (2026). Communiqué: fermeture temporaire des journaux de probabilités, 19 October 2026. https://smf.emath.fr/actualites-smf/19-10-26-communique-fermeture-journaux-de-probabilites (accessed 13 December 2026).

Spaenlehauer, P.-J. (2026). Deterministic root-finding over finite fields with elliptic curves. arXiv:2610.32508, 23 October 2026. Cited in Section 4.4 in paraphrase; the wording was not collated against the PDF.

Sutherland, A. V. (2026). Independent checks of the Lean libraries for the extended Riemann hypothesis, the abc conjecture and Schanuel's conjecture (openai/math, December 2026). https://math.mit.edu/~drew/erh/ , https://math.mit.edu/~drew/abc/ and https://math.mit.edu/~drew/schanuel/ (accessed 13 December 2026).

Tao, T. (2026). Terence Tao on AI: a living summary of public statements. https://teorth.github.io/tao-web/ai-views.html (accessed 13 December 2026).

Tao, T. (2025). Machine-assisted proof. Notices of the American Mathematical Society, 72(1), 6–13.

TCS Hiring Statement (2026). A statement on hiring and evaluation in theoretical computer science after July 2026, signed by 208 faculty at 92 institutions. https://njbergam.github.io/tcs-hiring-statement/ (accessed 13 December 2026).

Teece, D. J. (1986). Profiting from technological innovation: implications for integration, collaboration, licensing and public policy. Research Policy, 15(6), 285–305.

The mathlib Community (2020). The Lean mathematical library. In Proceedings of the 9th ACM SIGPLAN International Conference on Certified Programs and Proofs (CPP 2020), 367–381.

Trinh, T. H., Wu, Y., Le, Q. V., He, H., & Luong, T. (2024). Solving olympiad geometry without human demonstrations. Nature, 625, 476–482.

yuyauchuncn-dot (2026). openai-math-audit: an independent reading of openai/math (data as read 15 October 2026). GitHub repository. https://github.com/yuyauchuncn-dot/openai-math-audit (accessed 13 December 2026).

Wikipedia contributors (2026a). OpenAI bulk release of mathematical papers. Wikipedia, revision of 12 December 2026. https://en.wikipedia.org/wiki/OpenAI_bulk_release_of_mathematical_papers (accessed 13 December 2026).

Wikipedia contributors (2026b). Millennium Prize Problems. Wikipedia, revision of December 2026. https://en.wikipedia.org/wiki/Millennium_Prize_Problems (accessed 13 December 2026).

## Figure captions

**Figure 1.** Release timeline of the three sources, 28 September to 20 December 2026. Marker area for OpenAI scales with the number of manuscripts released. Dotted lines mark paired claims released by both laboratories.

**Figure 2.** Distribution of exposure across the 747 current manuscripts of Corpus A (baseline graph and indicator). Exposure 0: main result formalized in Lean; exposure 1: unformalized with no unformalized dependency; exposure k ≥ 2: unformalized and resting on k − 1 unformalized corpus manuscripts. Section 5 reports the distribution under alternative indicators, with cycles collapsed and with the URL-only citations added.

**Figure 3.** Release waves of Corpus A: manuscripts released (log scale), share with a formalized main result, and mean number of transitive dependencies on earlier corpus manuscripts (baseline graph; intervals in Table 4; the R4 value is 5.0 under the augmented graph).

**Figure 4.** Transitive dependencies of the 12 December 2026 headline results (extended Riemann hypothesis, abc, Schanuel) inside Corpus A: 32 manuscripts and 92 internal citations, placed by edition date. Blue: main result formalized; orange: no formalization.

**Figure 5.** The ten unformalized manuscripts of Corpus A with the most transitive dependents. All ten belong to the October release; Section 5.5 shows that the corpus as a whole does not formalize its most-cited manuscripts less often.
