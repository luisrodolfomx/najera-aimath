% A ledger of fine-grained complexity hypotheses after the 2026 claims
% Luis Rodolfo Nájera Ramírez
% M.Sc. in Computer Science and Telecommunications; B.Eng. in Computer Systems (ESCOM, Instituto Politécnico Nacional). Doctoral candidate, Doctorado en Gestión e Innovación Tecnológica, Universidad Tecnológica Latinoamericana en Línea (UTEL), Mexico City; Chief Technology Officer, Sisvox Soft México, Mexico City. Corresponding author: [email]

Version 1.0, 14 December 2026. Preprint.

## Abstract

On 26 and 27 October 2026 two laboratories released, one day apart, machine-generated refutations of the Exponential Time Hypothesis (ETH): a deterministic algorithm that counts the satisfying assignments of any $k$-CNF on $n$ variables in time $2^{o(n)}$ for every fixed $k$. OpenAI's manuscript carries a Lean proof of a weaker counting bound whose statement does not mention ETH and whose review status is "unchecked"; Anthropic's project carries a Lean proof of the proposition `ETHIsFalse` itself, checked in continuous integration against a Mathlib-only statement file, with a documented list of deviations between paper and proof and no human known to have read it. Fifteen years of conditional lower bounds in fine-grained and parameterized complexity rest on ETH, on its strong form SETH, and on hypotheses about 3SUM, All-Pairs Shortest Paths and $k$-Clique. We do not ask what is true now. We audit 39 published lower bounds against their primary sources where we could reach them, quote the hypothesis each one states, determine the weakest hypothesis each proof uses, and record two outcomes per row: what remains if the refutation stands and what remains if it falls. The decisive distinction is between two hypotheses that share the name SETH. The $k$-SAT form ($s_\infty = 1$) is refuted by both claims; the unbounded-width CNF-SAT form, from which Williams derived the Orthogonal Vectors hypothesis in 2005, is untouched, because both claimed exponents grow with the clause width. Of the 39 rows, 6 lose their hypothesis and have their conclusion contradicted, 10 lose their hypothesis with the conclusion open, 12 survive because their proofs use CNF-SAT or Orthogonal Vectors, 9 concern hypotheses independent of ETH, and 2 are of other kinds. Nothing in the ledger is unconditional, before or after October 2026. We record that the 3SUM, APSP, $k$-Clique, hyperclique and Set Cover hypotheses were claimed refuted in the same ten weeks by other preprints, two of which cite the unreviewed ETH algorithms as theorems, and that no 2026 algorithm improves on exhaustive search below $n \approx 10^{10\,000}$ by its authors' own account.

**Keywords:** fine-grained complexity; Exponential Time Hypothesis; SETH; Orthogonal Vectors; conditional lower bounds; machine-generated mathematics; verification debt.

## 1. Introduction

A conditional lower bound is an implication: if hypothesis $H$ holds, then problem $X$ has no algorithm faster than $t(n)$. Since Impagliazzo and Paturi (2001) defined the Exponential Time Hypothesis and Impagliazzo, Paturi and Zane (2001) proved the Sparsification Lemma, the theory of algorithms has built a large edifice of such implications. ETH gives the shape of the exponent for Clique, Dominating Set and constraint satisfaction parameterized by treewidth (Lokshtanov, Marx and Saurabh, 2011; Marx, 2010). Its strong form, SETH, gives the exact base of exponential algorithms (Cygan et al., 2016; Lokshtanov, Marx and Saurabh, 2018) and, through the Orthogonal Vectors problem, the exact exponent of polynomial algorithms for edit distance, longest common subsequence, Fréchet distance and graph diameter (Backurs and Indyk, 2018; Abboud, Backurs and Vassilevska Williams, 2015; Bringmann, 2014; Roditty and Vassilevska Williams, 2013). Two other hypotheses, on 3SUM and on All-Pairs Shortest Paths, anchor a parallel edifice (Gajentaan and Overmars, 1995; Vassilevska Williams and Williams, 2018). The ICM survey of Vassilevska Williams (2018) is the standard map, and it states plainly: "There are no known reductions between CNF-SAT, APSP and 3-SUM: they are potentially unrelated."

On 26 October 2026 the repository `openai/math` published a manuscript titled "The Exponential Time Hypothesis is False" (OpenAI, 2026a). On 27 October 2026 the repository `anthropics/formal-math` published "A $2^{o(n)}$ Time Algorithm for 3-SAT", with "Claude" as its author (Anthropic, 2026). Both give a deterministic algorithm that counts the satisfying assignments of a $k$-CNF in time $2^{o(n)}$ for every fixed $k$. Neither has been refereed. A working group led by Impagliazzo, Paturi and Williams agreed to examine OpenAI's proof and wrote on its first day that "Our involvement should not be taken as certification of the claim" (ETH Discussion, 2026); as of 13 December 2026 its site reports that the Lean proofs compile and announces no verdict. Lance Fortnow wrote on 28 October that "it is safe to assume now that the exponential-time hypothesis is toast" and, in the same post, that "The fact that ETH and SETH fail doesn't mean their implications are false" (Fortnow, 2026). On 30 October a community Lean library annotated its fine-grained modules with the sentence "Every ETH-conditional lower bound and `OVH_of_SETH` is therefore vacuous" and merged the annotation under "Agent approval, not human approval" (cslib community, 2026).

An earlier plan for this article waited for a verdict. The plan was wrong for a reason the field itself supplies: the fate of a conditional lower bound does not depend on the truth of the hypothesis it names. It depends on which hypothesis its proof uses, and that is a matter of reading, available today. A bound stated "under SETH" whose proof reduces from Orthogonal Vectors is true under the Orthogonal Vectors hypothesis whatever happens to SETH; a bound stated "under ETH" whose proof reduces from sparse 3-SAT loses its support if 3-SAT is in $2^{o(n)}$, and its conclusion may or may not be contradicted by the same algorithm. The question "which hypothesis does this proof need" has the structure of the question "which GRH does this algorithm need" that we audited in the fifth article of this series (Nájera Ramírez, 2026a), and it admits the same discipline: quote the hypothesis, read the proof, grade the reading, and record the outcome under each scenario.

Section 2 fixes the hypotheses and their logic, quotes the two claims in their informal and formal statements, assigns each to a trust layer and compares them. Section 3 presents the ledger: 39 rows, each with the hypothesis as stated, the hypothesis used, a verified source, a grade, the best unconditional algorithm, and the two outcomes. Section 4 says what survives in both scenarios. Section 5 says what does not follow and how the ledger degrades if the claims fall. Section 6 lists what we could not read. The ledger is released as a dataset with a schema.

## 2. The hypotheses and the claims

### 2.1 Definitions and logic

We quote the definitions from the primary sources, which we read.

Impagliazzo and Paturi (2001, p. 367): "For $k \geq 3$, define $s_k = \inf\{\delta : \text{there exists } O(2^{\delta n}) \text{ algorithm for solving } k\text{-SAT}\}$. Define ETH (Exponential-Time Hypothesis) for $k$-SAT as follows: for $k \geq 3$, $s_k > 0$." Their Theorem 1 states that "For all $k \geq 3$, $s_k > 0$", "For some $k$, $s_k > 0$" and "$s_3 > 0$" are equivalent, so ETH is the single statement $s_3 > 0$. The paper poses as an open problem whether $s_\infty = \lim_k s_k$ equals 1. Calabro, Impagliazzo and Paturi (2009) named it: "[IP01] proposed the open question whether $s_\infty = 1$, which we will call the Strong Exponential-Time Hypothesis (SETH)". Since $s_k \leq s_{k+1} \leq 1$, SETH says that for every $\varepsilon > 0$ there is a $k$ with $s_k > 1 - \varepsilon$. SETH implies ETH: if $s_\infty = 1$ then some $s_k > 0$, hence $s_3 > 0$. Contrapositively, $\neg$ETH implies $\neg$SETH, and both 2026 papers draw this consequence (Anthropic, 2026, Corollary 5: "$s_k = 0$ for every $k \geq 3$. Hence $s_\infty = 0$, and both ETH and SETH are false."; OpenAI, 2026a: "Theorem 1.1 refutes ETH, SETH, Gap-ETH, and NSETH").

The literature states SETH in a second way. Vassilevska Williams (2018, Hypothesis 1) writes: "For every $\varepsilon > 0$ there exists an integer $k \geq 3$ such that CNF-SAT on formulas with clause size at most $k$ (the so called $k$-SAT problem) and $n$ variables cannot be solved in $O(2^{(1-\varepsilon)n})$ time even by a randomized algorithm." This is the $k$-SAT form. Bringmann (2014) assumes "the Strong Exponential Time Hypothesis or, more precisely, that there is no $O^*((2-\delta)^N)$ algorithm for CNF-SAT for any $\delta > 0$", and Alman and Williams (2015, Section 4.2) define SETH as "there is no universal $\delta < 1$ such that for all $c$, CNF-SAT with $n$ variables and $cn$ clauses can be solved in $O(2^{\delta n})$ time." This is the CNF-SAT form: the clause width is unbounded. The $k$-SAT form implies the CNF-SAT form, since a $k$-CNF is a CNF. The converse is not known. Cygan et al. (2016, Section 2) are explicit: "it is consistent with current knowledge that SETH fails and yet CNF-Sat (without restriction on the clause width) does not have $2^{\varepsilon n}\,\mathrm{poly}(m)$-algorithms for any $\varepsilon < 1$: If SETH fails, then $k$-CNF-Sat has, say, $k^k 1.99^n$-time algorithms for every $k$, which does not seem to translate to a $2^{\varepsilon n}\,\mathrm{poly}(m)$-time algorithm for CNF-Sat for any $\varepsilon < 1$." Written in 2011, that sentence describes October 2026 exactly, with $1.99^n$ replaced by $2^{o(n)}$.

The Orthogonal Vectors hypothesis descends from the CNF-SAT form. Williams (2005, Theorem 5.1): "Let $f$ be time constructible. If the cooperative subset query problem with $d = |U|$ and $k = \max\{|D_1|, |D_2|\}$ is solvable in $\tilde{O}(f(d) k^{2-\varepsilon})$ time, then CNF-SAT is in $\tilde{O}(f(m) 2^{(1-\varepsilon/2)n})$ time, where $m$ is the number of clauses and $n$ is the number of variables." The paper adds that "the cooperative subset query problem is equivalent to the following linear algebra problem", the Orthogonal Vectors Problem. The word SETH does not occur in Williams (2005). Vassilevska Williams (2018, Theorem 3.1) restates the reduction for $k$-OV and draws the moral that governs this ledger: "Also, $k$-OV is potentially strictly harder than SETH. Thus, even if SETH turns out to be false, the $k$-OV Hypothesis might still hold."

The 3SUM and APSP hypotheses are, as far as anyone knows, unrelated to all of the above. Vassilevska Williams (2018, Section 2.1) states them as Hypothesis 2, "3-SUM on $n$ integers in $\{-n^4, \ldots, n^4\}$ cannot be solved in $O(n^{2-\varepsilon})$ time for any $\varepsilon > 0$ by a randomized algorithm", attributed to Gajentaan and Overmars (1995), and Hypothesis 3, "No randomized algorithm can solve APSP in $O(n^{3-\varepsilon})$ time for $\varepsilon > 0$ on $n$ node graphs with edge weights in $\{-n^c, \ldots, n^c\}$ and no negative cycles for large enough $c$." Carmosino et al. (2016), as the survey reports, prove that under the nondeterministic hypothesis NSETH there is no deterministic fine-grained reduction from OV to 3SUM or to APSP, which is the formal content of "potentially unrelated". The survey also states the $k$-Clique Hypothesis (Hypothesis 6) and the Hitting Set hypothesis (Hypothesis 5), neither known to follow from SETH.

The logic the ledger applies is short. A refutation of ETH refutes SETH in the $k$-SAT form, #ETH, Gap-ETH and (for a deterministic algorithm) NSETH. It says nothing about the CNF-SAT form, about OV, about HS, about 3SUM, APSP or $k$-Clique, unless the refuting algorithm's exponent stays bounded as the clause width grows. Section 2.4 checks that it does not.

### 2.2 The two claims, verbatim

**OpenAI.** The manuscript lives at `preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf` in `openai/math`, added in commit `42907c9e999cc00d6abe7a50bfc1023250edd1b9` of 26 October 2026, 20:35 UTC ("Update math/cs papers, formalizations, and verification data"); we read it at the snapshot commit `0a7d702ba75db81ba09de7600adeefcd637588c1` of 12 December 2026. The title page reads "Date: 17 October 2026, revised 25 October 2026", author "OpenAI". The abstract: "We give a deterministic algorithm for exactly counting the satisfying assignments of an arbitrary $k$-CNF formula. For every fixed $k \geq 2$, on a formula with $n$ variables and $m$ clauses, our algorithm uses space $\mathrm{poly}_k(n, m)$ and runs in time $(n+m)^{O_k(1)} 2^{n/(\log n)^{1/2+o(1)}}$. Our algorithm refutes the Exponential Time Hypothesis (ETH), which postulates that deciding 3-SAT on $n$ variables requires $2^{\Omega(n)}$ time in the worst case." The main theorem:

> **Theorem 1.1.** For each fixed $k \geq 2$, there exists a deterministic algorithm that, given a $k$-CNF $F$ on $n \geq 20$ declared variables with $m$ clauses, computes $\#F$ as defined in (1.1) in $(n+m)^{O_k(1)} 2^{O_k(n \log\log n/\sqrt{\log n})}$ bit operations and $(n+m)^{O_k(1)}$ bits of space. For each fixed $D > 0$, its running time on inputs with $m \leq Dn$ is $(n+m)^{O_{k,D}(1)} 2^{O_{k,D}(n/\sqrt{\log n})}$.

The theorem is existential in the algorithm ("there exists a deterministic algorithm") and its constants are hidden in $O_k$. Section 1.1.1 draws the consequences: "Theorem 1.1 refutes ETH, SETH, Gap-ETH, and NSETH. Indeed, testing whether the exact count is positive or zero decides both satisfiability and unsatisfiability in deterministic $2^{o(n)}(n+m)^{O_k(1)}$ time for every fixed $k$". Section 1.1.2 adds #ETH. `CONTENTS.md` lists the manuscript as family 378, "Disproof of the Exponential Time Hypothesis", and the release history states: "An independent working group of computer scientists led by Russell Impagliazzo, Ramamohan Paturi, and Ryan Williams will examine and explain the proof" (OpenAI, 2026b).

The Lean side is narrower. The scope document `lean/docs/378.md` states: "For fixed $k \geq 2$, Lean proves that a deterministic machine exactly counts satisfying assignments of a canonically encoded $k$-CNF on $n$ variables in time $(L+1)^{O_k(1)} 2^{O_k(n(\log\log n)^2/\sqrt{\log n})}$, where $L$ is the encoding's bit length", and then: "For $m$ clauses, the October 25 manuscript gives the sharper time bound" (OpenAI, 2026c). The comparator file `SubexponentialSAT.lean` defines CNF formulas, a `PrimitiveMachine`, an encoding and a `runtimeBound`, and states one theorem, `exact_count_and_sat (k : ℕ) (hk : 2 ≤ k)`: there exist a machine and positive constants `C A S : ℝ`, `d e : ℕ` such that on every width-$k$ formula the machine halts with the count within `runtimeBound C A d (formulaBitLength F) n` steps, where `runtimeScale n = n · (log log(n+16))² / √log(n+16)`, visiting polynomially many cells. The file contains no definition of ETH, of $s_k$, or of "3-SAT is in $2^{o(n)}$". The catalogue `lean/formalization.yaml` (v0.4) lists the declaration `OAI.Algorithms.SubexponentialSAT.SqrtLogSpace.exact_count_and_sat` in `OAI/Algorithms/SubexponentialSAT/SqrtLogSpace/Final.lean` against the configuration `SubexponentialSAT.json`; its global blocks read `status: scope: "Partial progress."`, `automation: methods: - method: agent` and `review: status: unchecked` (OpenAI, 2026d). The constants are existentially quantified in Lean and unstated in the paper; an independent note records that "The preprint states no constants" (Dias and Lima, 2026).

**Anthropic.** The project lives in the folder `eth/` of `anthropics/formal-math`, added in commit `16a5ce41304fcdaea4e0be7c132e1c361dc26da5` of 27 October 2026, 03:07 UTC ("Add eth: paper and Lean 4 formalization of "A 2^o(n) Time Algorithm for 3-SAT" (#31)"); we read it at the snapshot commit `6bb031d7ecd6f25331359cd20e5d4333f389da9b` of 2 December 2026. The folder holds `paper.pdf`, `MainResults.lean`, `Challenge.lean`, `Solution.lean`, `comparator.json`, `proof/` and `scripts/`; there is no file named `Statement.lean`, and the statement file is `MainResults.lean`. The paper is dated 26 October 2026, its author line reads "Claude, Anthropic", and its abstract states: "We refute the Exponential Time Hypothesis (ETH) by presenting a deterministic algorithm for 3-SAT on $n$ variables that runs in $2^{o(n)}$ time. Our algorithm in fact solves the harder problem #3-SAT, providing a count of the number of satisfying assignments. The result was discovered by an internal research Claude model and has been formalized in Lean 4." The main theorem:

> **Theorem 1 (Main Theorem).** There is a deterministic algorithm that, given a $k$-CNF with $m$ clauses in which $n$ variables occur, computes the number of satisfying assignments of these $n$ variables in time $2^{O(\min\{k^2 \cdot n \cdot \log\log n/\sqrt{\log n},\; km/\sqrt{\log m}\})}$, where the $O(\cdot)$ hides an absolute constant.

Section 7 defines the hypotheses in the notation of Impagliazzo and Paturi: "Let $s_k$ be the infimum of all $\delta \geq 0$ such that some deterministic algorithm decides $k$-SAT on $n$ variables in time $O(2^{\delta n})$, and let $s_\infty = \sup_{k \geq 3} s_k$. The Exponential Time Hypothesis (ETH) is the statement that $s_k > 0$ for all $k \geq 3$. The Strong Exponential Time Hypothesis (SETH) is the statement $s_\infty = 1$." Corollary 5 states: "$s_k = 0$ for every $k \geq 3$. Hence $s_\infty = 0$, and both ETH and SETH are false." Corollary 6 states that #ETH is false, and Corollary 7 that Independent Set, Clique, Vertex Cover, Dominating Set and $k$-Coloring on $n$-vertex graphs are decidable in $O(2^{\delta n})$ for every $\delta > 0$.

The formal statements are in `MainResults.lean`, which "imports Mathlib and nothing else" and "has definitions only: no theorem, no proof". It defines `s (k : ℕ) : ℝ≥0∞ := ⨅ (δ : ℝ≥0) (_ : InTime k δ), (δ : ℝ≥0∞)` over Mathlib's `Turing.FinTM2` machines with finite stack alphabets, then `def ETH : Prop := 0 < s 3` and `def ETHIsFalse : Prop := ¬ ETH`; `MainTheorem` asserts one machine `M` and one constant `C : ℕ` such that for every `k ≥ 1`, every `n ≥ 4` and every `k`-CNF `φ` with at least two clauses in which every variable occurs, `M` outputs the count within `⌊2^{C · min(k·m/√log₂ m, k²·n·log₂ log₂ n/√log₂ n)}⌋` steps. `Challenge.lean` states `theorem MainResults.ethIsFalse : MainResults.ETHIsFalse := by sorry` and `theorem MainResults.mainTheorem : MainResults.MainTheorem := by sorry`, with a docstring that reads in part: "Let $s_3$ be the infimum of all $\delta \geq 0$ such that some deterministic Turing machine decides 3-SAT on $n$ variables, with any number of clauses, none written twice, within $c \cdot 2^{\delta n}$ steps for some constant $c$ and every $n$. The hypothesis (Impagliazzo and Paturi) says $s_3 > 0$. The theorem says that this fails: $s_3 = 0$, that is, for every $\delta > 0$ there is such a machine." The head comment argues that a random-access machine simulates the stack machine with bounded overhead, so "$s_3$ for algorithms in the usual sense is at most $s_3$ as defined here, and $s_3 = 0$ here gives $s_3 = 0$ there"; the simulation "is not part of the Lean statements or proofs".

The verification pipeline is documented. `comparator.json` lists the two theorem names, permits the axioms `propext`, `Quot.sound`, `Classical.choice`, and sets `enable_nanoda: true`. The repository's CI runs `lake build` on the pinned toolchain (Lean and Mathlib `v4.33.1`) with no `sorry` outside `Challenge.lean`, then the Palomar acceptance check: the comparator with a matched `lean4export`, the independent `nanoda` kernel and the `landrun` sandbox (Anthropic, 2026, repository README and `comparator-check.sh`). The GitHub check run `verify (eth)` on commit `16a5ce41` completed with conclusion `success` at 03:31 UTC on 27 October 2026, twenty-four minutes after the push. Appendix E of the paper prints `MainResults.lean` and records what was checked: the proofs "rest on no axiom beyond Lean's three standard ones", "All 1,050 Lean modules of the development have been built together from nothing", and "Whether the two definitions say what they are meant to say, that the Exponential Time Hypothesis is false and the Main Theorem, no machine can check; that is for the reader of the listing to judge. The Lean development was written by AI models and reviewed by other instances of the same models; at the time of writing no person is known to have checked it". The appendix lists the differences between the Lean route and the printed proof, among them that "in Step 5, Lean's own analysis of Appendix C's procedure replaces Calabro's cited results [Cal09], with thresholds we take to be Calabro's, not checked against the dissertation" and that "AI models, not a mechanical check, compared the Lean proof with the printed one". `proof/PaperIndex.lean` maps every numbered statement of the paper to its Lean counterpart and says where the two differ.

### 2.3 Trust layers

The fifth article of this series defined three layers for the Riemann claims: A, certified by a third party on a Mathlib-anchored statement (the Lean FRO and Mathlib Initiative statement on Alpöge's proof); O, claimed with a Lean proof whose review status is "unchecked"; X, claimed without Lean. We apply the same letters and add the distinction between release regimes drawn in the zeroth article (Nájera Ramírez, 2026b).

OpenAI's refutation is layer O, informal-first, written O/I: a Lean proof exists for a counting bound weaker than Theorem 1.1, the comparator statement does not mention ETH, the inference from the counting bound to "ETH is false" is informal, and the publisher's catalogue records `review: status: unchecked`.

Anthropic's refutation is also layer O, written O/F for formal-first. It is not layer A for two reasons. No third party has certified the statement: the Lean FRO statement that made Alpöge's proof layer A has no counterpart here, and the paper says that no person is known to have checked the development. And the fidelity of the formal statement to the informal one rests on a reader's judgement of a 150-line file plus the unformalized simulation argument; a comparator checks that the proved theorem has exactly the statement in `Challenge.lean`, and that is all a comparator can check. It differs from O/I in two ways. The proposition proved is `ETHIsFalse` itself, on Mathlib's own Turing machines, so the kernel-checked object is the headline claim and not a lemma on the way to it. And the deviations between paper and proof are listed by the authors in an auditable document, and the CI pipeline that passed (comparator, independent kernel, sandbox) is public and re-runnable. O/F has a small trusted surface and a documented deviation list; O/I has neither; neither has a human reader of record.

The layers matter for the ledger in one way. Where a row's fate is "the conclusion is contradicted", the contradiction rests on the claims; a reader who trusts only layer A may treat every such row as "falls, conclusion open" until a verdict exists. The ledger marks the rows so that the downgrade is mechanical.

### 2.4 What the two claims refute, and what they do not

The two theorems refute the same thing. Both give, for every fixed $k$, a deterministic counting algorithm in time $2^{o(n)}$; both derive $s_k = 0$ for every $k$, hence $\neg$ETH, $\neg$SETH in the $k$-SAT form and $\neg$#ETH; OpenAI adds Gap-ETH and NSETH explicitly, and both follow for Anthropic's algorithm by the same one-line argument (an exact deterministic decision procedure solves the gap problem and certifies unsatisfiability). They differ in form. OpenAI's constant depends on $k$ ($O_k$); Anthropic's exponent has an explicit $k^2$ factor and an absolute constant, and offers a second bound in the number of clauses, $km/\sqrt{\log m}$. OpenAI's main body proves the weaker exponent $n(\log\log n)^2/\sqrt{\log n}$ and the sharper one in Appendix D; Anthropic's Lean proof covers the sharper bound. Both are explicit recursions whose constants are not computed.

Neither claim touches the CNF-SAT form of SETH, and both say so. Anthropic (2026, Section 1): "Theorem 1 does not refute the Orthogonal Vectors hypothesis, which SETH implies and on which many lower bounds in fine-grained complexity rest [Wil05, BI18, Vas18]. In a literature search carried out by Claude, we found more than 800 papers that prove at least one result of their own only under ETH or under a hypothesis that implies it, such as SETH or Gap-ETH; we did not count results that are also proved under a hypothesis that we do not refute, such as Orthogonal Vectors." OpenAI (2026a, Section 1.1.3): the lower bounds for Fréchet distance, diameter approximation and treewidth "also follow from the hypothesis that unrestricted CNF-SAT admits no $2^{(1-\varepsilon)n}\,\mathrm{poly}(n, m)$-time algorithm for any constant $\varepsilon > 0$ [Bri14, RV13, LMS18]. Theorem 1.1 gives a running-time guarantee for each fixed clause width $k$, while this hypothesis allows the width to grow with $n$." The arithmetic is immediate: with $k = \log n$, Anthropic's exponent $k^2 n \log\log n/\sqrt{\log n}$ exceeds $n$, and OpenAI's $O_k$ is unbounded in $k$. A CNF with clauses of width $\log n$ gets no saving from either theorem. This is why the Orthogonal Vectors hypothesis, and everything reduced from it, stands.

### 2.5 Formally vacuous, practically intact

When $H$ is refuted, the implication $H \Rightarrow L$ becomes true for a trivial reason, and the status of $L$ is whatever other arguments make it. There are three cases, and the ledger separates them.

In the first, the algorithm that refutes $H$ also achieves the running time that $L$ excluded, so $L$ is false if the claim holds. The 3-Coloring bound of Lokshtanov, Marx and Saurabh (2011, Theorem 3.2), "Assuming ETH, there is no $2^{o(n)}$ time algorithm for 3-Coloring", is of this kind: Anthropic's Corollary 7 decides $k$-Coloring in $O(2^{\delta n})$ for every $\delta$, and OpenAI's Corollary 1.3 counts proper colourings in $2^{o(v)}$.

In the second, $H$ is refuted and nothing is known about $L$. The Clique bound of Chen et al. (2006), "There is no $f(k) \cdot n^{o(k)}$-time algorithm for $k$-Clique, unless ETH fails" (as stated by Marx, 2010, Theorem 1.5), is of this kind: the reduction runs from Clique to SAT, so a fast SAT algorithm gives nothing for Clique. Fortnow's "It gives nothing new for Subset Sum or Traveling Salesman" describes this case.

In the third, $H$ as named is refuted and $H'$ as used is not. Backurs and Indyk (2018) state: "if the edit distance can be computed in time $O(n^{2-\delta})$ for some constant $\delta > 0$, then the satisfiability of conjunctive normal form formulas with $N$ variables and $M$ clauses can be solved in time $M^{O(1)} 2^{(1-\varepsilon)N}$ for a constant $\varepsilon > 0$. The latter result would violate the Strong Exponential Time Hypothesis (SETH)". The conclusion of the proved implication is a CNF-SAT algorithm of unbounded width, which no 2026 algorithm supplies. The theorem is intact; the label SETH, read in the $k$-SAT form, is the only casualty. We call this re-anchoring, and it requires no new proof.

A fourth status cuts across these: no algorithm of 2026 changes any computation anyone will run. Anthropic (2026, Section 1): "for arbitrary 3-CNF formulas with $m = 5n$ clauses, the bound we prove does not improve on the $2^n$ of exhaustive search unless $n > 10^{10\,000}$, and the bound in $n$ alone, which holds for any number of clauses, does not unless $n > 10^{10^8}$ (see the ends of Appendices A and D). Our general approach seems unlikely to yield any general improvement unless $n > 10^7$, however it is instantiated. [...] Thus our result says nothing about solving formulas in practice." OpenAI states no constants; Dias and Lima (2026) estimate that its general bound beats $2^n$ "only beyond $n \approx 10^{32}$ for $C = 2$", and Majdoddin (2026) lowers Anthropic's clause-count crossover to "about $2^{420}$ clauses". The lower bounds in the ledger were used as reasons not to search for faster algorithms and as explanations of why heuristics are necessary. Every such use survives: a bound that is formally vacuous because its hypothesis fails at $n > 10^{10\,000}$ is, for every input in existence, as good a reason as it was in September. The outcome columns record the logical status; this paragraph records the practical one, which is the same in every row.

## 3. The ledger

### 3.1 Method

Each row is a published conditional lower bound or a family of bounds proved together. The columns are: the problem; the bound; the hypothesis as the source states it, quoted; the weakest hypothesis the proof uses, as far as we could determine; the hypothesis class; the source and how we verified it; the epistemic grade; the best unconditional algorithm we know; the outcome if the refutation stands; the outcome if it falls; other 2026 events bearing on the hypothesis; and notes. The schema (`data/schema.md`) defines the outcome vocabulary of Section 2.5.

Grades follow the fifth article. [V]: we read the primary source and the quotation is from it. [S]: we read a secondary source that quotes or describes the primary one, and the row names it. [I]: the hypothesis used, or the outcome, is our inference, and the row says where. Of the 39 rows, 29 are [V], 10 are [S], and 4 carry an inference. Where a reference was not read, its bibliographic data were checked against the Crossref record for its DOI, or against zbMATH or the published table of contents where no DOI exists, and the row or the reference list says so.

The row set is the canonical one: the survey of Lokshtanov, Marx and Saurabh (2011), read in the authors' copy, with Marx (2010) and Pătraşcu and Williams (2010) on the ETH side; the SETH-side papers of Section 1 together with Alman and Williams (2015), Abboud and Vassilevska Williams (2014), Abboud, Bringmann, Hermelin and Shabtay (2019), Cygan et al. (2016) and Backurs et al. (2018), all read; and, on the 3SUM, APSP and Clique sides, the ICM survey with Kopelowitz, Pettie and Porat (2016), Grønlund and Pettie (2014), Williams (2014), Abboud, Backurs and Vassilevska Williams (2018) and the 2026 preprints of Section 4.2. Section 6 lists the sources we did not read.

### 3.2 Counts

**Table 1.** Rows by outcome if the refutation of ETH stands.

| Outcome | Rows | Rows (ids) |
|---|---|---|
| Falls, conclusion contradicted | 6 | E01, E02, E03, E06, E14, S12 |
| Falls, conclusion open | 10 | E04, E05, E07, E09, E10, E11, E12, E13, E15, S11 |
| Falls as stated; re-proposed as a base hypothesis | 1 | E08 |
| Falls, barrier removed | 1 | N01 |
| Survives re-anchored (SETH named; CNF-SAT or OV used) | 5 | S02, S04, S07, S08, S10 |
| Survives (CNF-SAT or OV stated) | 7 | S01, S03, S05, S06, S09, S13, S14 |
| Not applicable (hypothesis independent of ETH) | 9 | O01, T01, T02, T03, A01, A02, K01, K02, S15 |

**Table 2.** Rows by hypothesis class, as stated and as used.

| Hypothesis as stated | Rows | Hypothesis the proof uses | Rows |
|---|---|---|---|
| ETH | 13 | ETH | 13 |
| #ETH, Gap-ETH | 2 | #ETH, Gap-ETH | 2 |
| SETH, $k$-SAT form | 10 | SETH, $k$-SAT form | 2 (S11, S12) |
| SETH, CNF-SAT form, or OV named directly | 5 | CNF-SAT or OV | 13 |
| HS, 3SUM, APSP, $k$-Clique, hyperclique, SeCoCo, NSETH | 9 | the same | 9 |

The second table is the finding. Ten rows name SETH in the $k$-SAT form, the form the claims refute. Only two of them, Subset Sum (S11) and the Hitting Set family (S12), use that form in their proofs; both start from a $k$-CNF for fixed $k$ and apply the Sparsification Lemma, which needs bounded width. The other eight reduce from Orthogonal Vectors or from an arbitrary CNF, and the word SETH in their statements cites a stronger hypothesis than the proof requires. If the refutation stands, the fine-grained edifice built on SETH loses two rooms and a nameplate.

### 3.3 Reading the ledger by outcome

*Conclusion contradicted (6 rows).* The $2^{o(n)}$ bounds for 3-Coloring, Independent Set, Vertex Cover, Clique and Dominating Set on $n$-vertex graphs (E01 to E03) are false if either claim holds, because Impagliazzo, Paturi and Zane (2001, Theorems 4 and 5) made these problems SERF-complete for SNP, the mechanism that carries a subexponential algorithm from 3-SAT back to them; Anthropic (2026, Corollary 7) states the consequence for all five, noting that Dominating Set needed an argument of its own. Vertex Cover parameterized by $k$ (E06) joins them by our inference: a $2k$-vertex kernel followed by the $2^{o(n)}$ algorithm runs in $2^{o(k)} n^{O(1)}$. Counting perfect matchings in sparse bipartite graphs (E14) is contradicted by OpenAI's Corollary 1.3. The Hitting Set, Set Splitting and NAE-SAT bounds of Cygan et al. (2016, Theorem 1.1) are the most instructive: they are stated as equivalences with SETH, so if $s_k = 0$ for every $k$, the bounds for bounded set size fail, and OpenAI (2026a, Section 1.1.3) draws the consequence for Set Splitting. For unbounded set sizes nothing follows, by the remark quoted in Section 2.1.

*Conclusion open (10 rows).* Hamiltonian Path (E04), the planar $2^{o(\sqrt n)}$ bounds (E05), Feedback Vertex Set and Longest Path (E07), Closest String and Distortion (E09), Clique and Dominating Set in $n^{o(k)}$ (E10, E11), CSP by treewidth (E12), $d$-SUM in $N^{o(d)}$ (E13) and the Gap-ETH inapproximability results (E15) lose their hypothesis and keep an open conclusion. In every one the reduction runs from the target problem to SAT; Pătraşcu and Williams (2010, Corollary 5.1) is the clearest example, since their Theorem 5.1 reduces $k$-SAT to $d$-SUM. Subset Sum (S11) is the one SETH-side row here, and it is doubly without support: its proof needs the $k$-SAT form, and its alternative anchor, the Set Cover Conjecture (Cygan et al., 2016, Theorem 1.2 (iv)), was itself claimed refuted on 3 December 2026 (Section 4.2).

*Re-anchoring (12 rows).* Edit distance (S02), LCS and DTW (S03), edit distance with arbitrary costs (S04), Fréchet distance (S05), diameter approximation (S06, S07), regular expression matching (S08), Hamming closest pair (S09), the SETH-based dynamic bounds (S10), $k$-Dominating Set in $n^{k-\varepsilon}$ (S13) and treewidth optimality (S14) all stand, with the Orthogonal Vectors hypothesis itself (S01). Seven already state the CNF-SAT form or OV. Abboud, Backurs and Vassilevska Williams (2015) wrote, a decade early, the sentence that resolves their row: "We will base our results on the following conjecture, which is possibly more plausible than SETH: it is known to be implied by SETH, yet might still be true even if SETH turns out to be false." Pătraşcu and Williams (2010) never invoke SETH: their Hypothesis 1 implies that "CNF-SAT has an improved algorithm", one in $O^*(2^{\delta n})$ for some $\delta < 1$. For the other five rows the label is the $k$-SAT form and the proof is from OV; the ledger records the reduction step in each case.

*Independent hypotheses (9 rows).* The Hitting Set hypothesis (O01), the 3SUM rows (T01 to T03), the APSP rows (A01, A02), the $k$-Clique and hyperclique rows (K01, K02) and the Set Cover Conjecture consequences (S15) are untouched by anything that happens to ETH. Their 2026 is a separate story, told in Section 4.2.

*Two singular rows.* The $k \times k$ Clique bound (E08) falls as stated and was re-proposed within a week as a hypothesis in its own right: Szeider (2026) states "the $k \times k$ Clique Hypothesis, which states that $k \times k$ Clique has no algorithm with running time $2^{o(k \log k)}$", notes that ETH implied it, and recovers with it, Weak ETH and two further hypotheses "20 of the 29 lower bounds in the ETH chapter" of Cygan et al. (2015) verbatim. The NSETH barrier (N01) is the one row whose fall is good news: Carmosino et al. (2016) showed that under NSETH no deterministic fine-grained reduction from OV to 3SUM or APSP exists; OpenAI's claim refutes NSETH, so the barrier is gone, consistent with the 3SUM and APSP hypotheses having fallen by other means in the same month.

### 3.4 Misleading cases

Four patterns would mislead a reader who keyed on the hypothesis named in a theorem's statement.

*One word, two hypotheses.* Alman and Williams (2015) and Roditty and Vassilevska Williams (2013) both write "SETH". The former define it as a statement about CNF-SAT with $cn$ clauses for all $c$; the latter state it as $s_\infty = 1$ and then prove a theorem whose conclusion is a CNF-SAT algorithm. Abboud and Vassilevska Williams (2014, Conjecture 3) and Backurs et al. (2018) define it in the $k$-SAT form and reduce from OV. A classifier that reads the word and not the definition would put all four rows in one class; they are in two classes as stated and in one class as used.

*Same problem, two anchors, two fates.* Dominating Set has an ETH-based bound, no $f(k) n^{o(k)}$ (E11), and a CNF-SAT-based bound, no $n^{k-\varepsilon}$ (S13). Pătraşcu and Williams (2010, Section 2) point out that the ETH-based result "does not say anything a priori about the complexity of CNF-SAT". If the refutation stands, the weaker bound falls and the sharper one stands.

*Equivalence transfers both ways.* The APSP class (A01) is defined by subcubic equivalences (Vassilevska Williams and Williams, 2018; Williams, 2014, Corollary 1.1). A refutation of the APSP hypothesis therefore gives truly subcubic algorithms for every member, and the conclusion of each bound is contradicted, if the claim holds. The 3SUM-hard geometric problems (T01) are one-directional reductions, and a refutation of the 3SUM hypothesis leaves their conclusions open. Both classes carry "not applicable" in the ETH column and opposite fates in the other-events column.

*A barrier is not a bound.* The Carmosino et al. (2016) result (N01) has the grammatical shape of a conditional lower bound and the content of an obstruction; a mechanical classifier would count it among the vacuous theorems, and it is the one case in which vacuity is progress.

## 4. What survives either way

### 4.1 The Orthogonal Vectors hypothesis and the CNF-SAT form of SETH

Whatever happens to the two claims, the following stand on 13 December 2026 as they stood in September: the hypothesis that CNF-SAT with unbounded clause width needs $2^{(1-o(1))n}$ time; the $k$-OV hypothesis, derived from it by Williams (2005); the Hitting Set hypothesis of Abboud, Vassilevska Williams and Wang (2016), not known to follow from SETH; and the 13 rows whose proofs reduce from one of these (Section 3.3), from edit distance to dynamic programming on bounded treewidth. If the refutation stands, these are the backbone of fine-grained complexity, and they were the backbone before, since the papers that proved them already derived them from OV or CNF-SAT; the community annotation that called "every ETH-conditional lower bound" vacuous was careful, in the same sentence, to say that "OVH itself is neither proved nor refuted" (cslib community, 2026). If the refutation falls, they are what they were.

### 4.2 3SUM, APSP, and the hypotheses that fell by other hands

The 3SUM and APSP hypotheses are logically independent of ETH as far as anyone knows (Vassilevska Williams, 2018, Section 2.1; Carmosino et al., 2016), and the ETH claims leave them where they were. That is the whole of what the ETH question says about them, recorded as "not applicable" in nine rows. We would mislead the reader if we stopped there.

Three weeks before the ETH claims, on 5 October 2026, Alman and Vassilevska Williams posted "Truly Subquadratic 3SUM and Truly Subcubic APSP via Triangles in Sparse Lopsided Graphs" (arXiv 2610.06783), a human-authored paper whose first page states: "Claude, an AI model developed by Anthropic, discovered the algorithm that refutes the 3SUM, APSP, and Exact Triangle hypotheses. The authors then worked to understand, simplify, strengthen, and extend the algorithm, derive additional consequences, and make the presentation accessible." It claims deterministic $O(n^{1.9992})$ time for 3SUM and $O(n^{2.9995})$ for APSP, and adds that "Claude also verified this paper's main results using the Lean 4 proof assistant with the Mathlib library." The Lean project is `3sum-apsp/` in `anthropics/formal-math` (commit `e1a4e65081`, 6 October 2026; CI run 26, success). Its README states five claims about programs of a word RAM in a 139-line file that "imports nothing and contains no proof", among them `Theorem_22_3SUM : ThreeSum.SolvedInTime 1.9992`, and says of the constants: "they are large, and for most theorems no value is given" (Anthropic, 2026, `3sum-apsp/README.md`). This refutation has the epistemic shape of the ETH ones, with one difference for provenance: the paper has human authors who "take full responsibility".

Within the following nine weeks, three more hypotheses of the ledger were claimed refuted by human-authored preprints. Alman, Li, Pant, Pratt and Williams (2026) refute the hyperclique hypothesis of Lincoln, Vassilevska Williams and Williams (2018): "for any fixed $k$, there exists $\varepsilon_k > 0$ such that ... one can count the number of $k$-hypercliques in $H$ in $O(n^{k-\varepsilon_k})$ time", with Max-$k$-SAT in $2^{(1-\varepsilon)n}$ as a corollary (row K02). Vassilevska Williams and Zamir (2026) refute the $k$-Clique hypothesis: "$k$-Clique can be solved in $O(n^{(\omega-\delta)k/3})$ time" for all large $k$, "regardless of the value of the matrix multiplication constant", with a decomposition lemma distilled "with a publicly available AI model's assistance, out of the recent ETH refutation of OpenAI" (row K01). Chen, Mao and Zhang (2026) refute the Set Cover Conjecture of Cygan et al. (2016) for every fixed width (row S15); their Theorem 2.1, "Sparse 3-SAT [Ope26a, Ant26, SS26]", imports the two unreviewed ETH algorithms as a theorem, and their AI statement attributes the technical details to "GPT Astra Ultra". Two of the three therefore build on the October claims.

For the reader who asks what survives *either way*: the 3SUM and APSP hypotheses survive the ETH question either way, and they do not survive their own October. Within their classes the fates diverge as Section 3.4 describes. The reader who wants a hypothesis that no preprint of 2026 has claimed to refute has three: the CNF-SAT form of SETH, Orthogonal Vectors, and Hitting Set.

### 4.3 Nothing in the ledger is unconditional

None of the 39 bounds is a theorem. Each is an implication from a hypothesis, and we found no row in which an unconditional lower bound of the same strength exists; the best unconditional results are restricted-model bounds, such as the $\Omega(n \log n)$ algebraic decision tree bound for Fréchet distance (Buchin et al., 2017) and the linear decision tree bounds for 3SUM that Grønlund and Pettie (2014) broke. The one unconditional statement the claims produce is a circuit lower bound, by an argument that runs opposite to everything in the ledger. OpenAI (2026a, Corollary C.1) states $\mathrm{E}^{\mathrm{NP}} \not\subseteq \mathrm{SIZE}(O(n))$ and proves it in one line: "Williams proved that if ETH is false, then $\mathrm{E}^{\mathrm{NP}}$ does not have linear-size circuits [Wil13, Theorem 6.1]. Apply this implication". Anthropic (2026, Section 1) states the same consequence. If the claims hold, the only theorem that lost its hypothesis and became unconditional is a lower bound, and it was conditional on the *falsity* of ETH.

### 4.4 P versus NP is where it was

A refutation of ETH is consistent with $\mathrm{P} \neq \mathrm{NP}$, and both papers say so. Anthropic (2026, Section 1): "However, our result does not bear on the P vs NP question directly, nor does it yield any practical algorithms for NP-complete problems." OpenAI (2026a, Section 1): "Note that runtime bounds of the form $2^{o(n)}$ do not transfer under general polynomial-time reductions ($2^{n^{o(1)}}$ would be needed for this), so our result does not imply that general NP problems admit subexponential time algorithms." The reason is the gap between $2^{o(n)}$ and polynomial. A running time of $2^{n/\sqrt{\log n}}$ is exponential in every sense that matters for $\mathrm{P}$ versus $\mathrm{NP}$: it is not $2^{n^{o(1)}}$, let alone $n^{O(1)}$, and a polynomial-time reduction from an NP problem of size $N$ to 3-SAT produces $n = N^{c}$ variables, so the algorithm runs in $2^{N^c/\sqrt{\log N}}$ on the original problem. ETH was a hypothesis about the exponent; $\mathrm{P} \neq \mathrm{NP}$ is a hypothesis about polynomials. The two hypotheses the refutations leave intact, the CNF-SAT form of SETH and $\mathrm{P} \neq \mathrm{NP}$, bracket the refuted one from above and below.

### 4.5 What changes in practice

Nothing, until someone exhibits an algorithm with constants. Section 2.5 quoted the authors' own crossover points: $n > 10^{10\,000}$ for Anthropic's clause bound at density five, $n > 10^{10^8}$ for the bound in $n$ alone, and no constants at all in OpenAI's manuscript. Every lower bound in the ledger was, in use, a reason not to look for a faster algorithm and a licence to use heuristics; both uses are unchanged, since no faster algorithm exists for any instance that will ever be written down. The consequences of the ETH refutation, if it holds, are the ones the papers name: a circuit lower bound, an advance in the theory of algorithms, and a change in which hypotheses may be cited. Those are consequences for the literature, which is the subject of this ledger, and for no computation.

## 5. What does not follow, and how the ledger degrades

Three inferences are tempting and wrong, and a ledger of this kind exists to block them. It does not follow from the claims that any problem "became easy": the algorithms are asymptotic improvements over $2^n$ with crossover points beyond the number of atoms in the universe, by the authors' numbers. It does not follow that the conclusions of the ETH-based bounds are false: ten rows lose their support and nothing is known about them either way, and the field is at work re-anchoring them. The MIT Hardness Group (2026) prove that the Satisfiability Hypothesis of Stearns and Hunt, "For every constant $\varepsilon > 0$, CNF SAT on inputs of length $N$ cannot be solved in $O(2^{N^{1-\varepsilon}})$ time", is equivalent to Weak ETH and that a polynomial-time reduction with blowup exponent $b$ yields a $2^{\Omega(n^{1/b-\varepsilon})}$ bound under it; Szeider (2026) recovers 20 of 29 textbook bounds under $k \times k$ Clique; Molter (2026) surveys what $\mathrm{FPT} \neq \mathrm{W}[1]$ recovers. None of these makes a conclusion true; each supplies a weaker hypothesis under which the old implication, or a slightly weaker one, is again a theorem. And it does not follow that the SETH-based literature is vacuous: thirteen of its fifteen rows in this ledger never depended on the refuted form, and the two that did are identified.

If both claims fall, the ledger is a map of the landscape as it stood, with a discipline the landscape did not have. The column `hypothesis_used` is independent of any 2026 event: it records which of two inequivalent hypotheses each proof needs, a fact the papers often leave to a citation. The two-form reading of SETH, the double anchoring of Dominating Set, the equivalence-versus-reduction asymmetry between the APSP and 3SUM classes, and the barrier row would all be worth recording if no refutation had been claimed. The outcome columns would then read "unchanged" throughout, and the other-events column would still carry five hypotheses claimed refuted by other preprints, each with its own verification debt.

If the claims stand, the ledger says exactly what fell, row by row, as Table 1 counts. If one claim stands and the other falls, nothing in the ledger changes, since the two refute the same statement; only the layer label of Section 2.3 would.

The ledger also records the pattern that the zeroth article measured in the OpenAI corpus and called trust propagation. Two human-authored preprints of November and December 2026 cite the unreviewed ETH algorithms as theorems: Vassilevska Williams and Zamir (2026) import a decomposition lemma and give it "a simple self-contained proof", which contains the dependence; Chen, Mao and Zhang (2026) import the sparse 3-SAT theorem itself, so their refutation of the Set Cover Conjecture is conditional on the ETH claims in a way their title does not say. The Subset Sum row (S11) now rests on nothing: its stated hypothesis is refuted by the claims, and its alternative hypothesis is refuted by a paper that assumes the claims. A bound can lose two anchors to one unreviewed algorithm.

## 6. Limitations

The ledger is a snapshot of 13 December 2026. The working group examining OpenAI's proof has posted no verdict; the Anthropic development has, by its authors' statement, no human reader; the five other refutations of the autumn are preprints. We ran no Lean code and replayed no proof. Our reading of the formal statements is a reading of two files, `SubexponentialSAT.lean` and `MainResults.lean`, and of the catalogue and CI metadata around them.

Ten rows are [S]. We did not read Gajentaan and Overmars (1995), Chen, Huang, Kanj and Xia (2006), Cai and Juedes (2003), Vassilevska Williams and Williams (2018), Abboud, Grandoni and Vassilevska Williams (2015), Abboud, Vassilevska Williams and Wang (2016), Carmosino et al. (2016), Lincoln, Vassilevska Williams and Williams (2018), Curticapean (2018) or Chalermsook et al. (2020); their hypotheses are quoted from the survey of Vassilevska Williams (2018), from Lokshtanov, Marx and Saurabh (2011), from Marx (2010), from Pătraşcu and Williams (2010) or from OpenAI (2026a), as each row states. Their bibliographic data were verified against Crossref where a DOI exists, including those of Curticapean (2018) and Chalermsook et al. (2020), whose texts we did not read and which we cite as OpenAI (2026a) does; the page range of Lokshtanov, Marx and Saurabh (2011), which the bibliographic database that carries it would not serve to an automated client, was checked in the table of contents of the Bulletin issue; and the bibliographic data of Nešetřil and Poljak (1985) were checked against zbMATH and EuDML. Four rows carry an inference: the contradiction of the Vertex Cover bound (E06) rests on a textbook kernel we did not re-derive from a source; the route of the Closest String and Distortion bounds through $k \times k$ Clique (E09) is read from the survey's "using similar methods"; the Orthogonal Vectors route of the SETH-based dynamic bounds (S10) is inferred from the paper's introduction, since we did not read its Section 7; and the Gap-ETH consequence of Anthropic's algorithm (E15) is our one-line argument, which OpenAI states for its own. The "best unconditional algorithm" column cites sources we did not re-read in several rows and says so; it is a service column, and no claim of the article depends on it.

We did not search the comment thread of the working group's site beyond its posts, the Lean Zulip, or Hexagon. We did not attempt to determine the hypothesis used in the roughly 800 papers that Anthropic's literature search counted; our 39 rows are the canonical bounds of the surveys and the papers we could read. A ledger at the scale of the whole literature is the natural continuation, feasible with citation-context tools and a human reader at one or two papers per hour.

## Data availability

The ledger (`data/ledger.csv`), its readable copy (`data/ledger.md`), the column guide (`data/schema.md`) and the counts (`data/summary.csv`) are generated by `code/build_ledger.py`. The download script `code/fetch_sources.py` records every URL fetched, its HTTP status, size and SHA-256 digest in `downloads/MANIFEST.tsv`; the downloaded sources (the two manuscripts, the Lean statement files, the catalogue, the CI metadata, the arXiv and author copies of the primary sources, the Crossref records) were read as untrusted data, and no code from the analysed repositories was executed. All files will be released in the folder `07-fine-grained-ledger` of the public repository https://github.com/luisrodolfomx/najera-aimath.

## Declaration on the use of artificial intelligence

The author used Claude (Anthropic) as a research assistant for retrieving and extracting documents, drafting the ledger rows from the sources and drafting the text under the author's direction; the audit decisions, the classification of each row and the final text are the author's responsibility. No AI system is an author of this article. The article studies machine-generated mathematics and takes no position on the truth of the claimed theorems.

## References

Abboud, A., Backurs, A., & Vassilevska Williams, V. (2015). Tight hardness results for LCS and other sequence similarity measures. In 56th IEEE Symposium on Foundations of Computer Science (FOCS 2015) (pp. 59-78). IEEE. arXiv:1501.07053.

Abboud, A., Backurs, A., & Vassilevska Williams, V. (2018). If the current clique algorithms are optimal, so is Valiant's parser. SIAM Journal on Computing, 47(6), 2527-2555. Conference version FOCS 2015, pp. 98-117. arXiv:1504.01431.

Abboud, A., Bringmann, K., Hermelin, D., & Shabtay, D. (2022). SETH-based lower bounds for Subset Sum and Bicriteria Path. ACM Transactions on Algorithms, 18(1), Article 6. Conference version SODA 2019, pp. 41-57. arXiv:1704.04546.

Abboud, A., Grandoni, F., & Vassilevska Williams, V. (2015). Subcubic equivalences between graph centrality problems, APSP and diameter. In Proceedings of SODA 2015 (pp. 1681-1697). Journal version: ACM Transactions on Algorithms, 19(1), 2023.

Abboud, A., & Vassilevska Williams, V. (2014). Popular conjectures imply strong lower bounds for dynamic problems. In 55th IEEE Symposium on Foundations of Computer Science (FOCS 2014) (pp. 434-443). arXiv:1402.0054.

Abboud, A., Vassilevska Williams, V., & Wang, J. (2016). Approximation and fixed parameter subquadratic algorithms for radius and diameter in sparse graphs. In Proceedings of SODA 2016 (pp. 377-391).

Abboud, A., Williams, R., & Yu, H. (2015). More applications of the polynomial method to algorithm design. In Proceedings of SODA 2015 (pp. 218-230).

Alman, J., Li, B., Pant, N., Pratt, K., & Williams, R. (2026). Finding hypercliques faster than brute force. arXiv:2611.05082, 3 November 2026.

Alman, J., & Vassilevska Williams, V. (2026). Truly subquadratic 3SUM and truly subcubic APSP via triangles in sparse lopsided graphs. arXiv:2610.06783, 5 October 2026.

Alman, J., & Williams, R. (2015). Probabilistic polynomials and Hamming nearest neighbors. In 56th IEEE Symposium on Foundations of Computer Science (FOCS 2015) (pp. 136-150). arXiv:1507.05106.

Anthropic (2026). A 2^{o(n)} time algorithm for 3-SAT. Paper by Claude with Lean 4 development, folder `eth/` of the repository `anthropics/formal-math`, commit 16a5ce41304fcdaea4e0be7c132e1c361dc26da5 (27 October 2026); read at commit 6bb031d7ecd6f25331359cd20e5d4333f389da9b (2 December 2026). Also the folder `3sum-apsp/` (commit e1a4e65081, 6 October 2026) and the repository README and CI scripts. https://github.com/anthropics/formal-math (accessed 13 December 2026).

Backurs, A., & Indyk, P. (2015). Edit distance cannot be computed in strongly subquadratic time (unless SETH is false). In Proceedings of the 47th ACM Symposium on Theory of Computing (STOC 2015) (pp. 51-58).

Backurs, A., & Indyk, P. (2016). Which regular expression patterns are hard to match? In 57th IEEE Symposium on Foundations of Computer Science (FOCS 2016) (pp. 457-466). arXiv:1511.07070.

Backurs, A., & Indyk, P. (2018). Edit distance cannot be computed in strongly subquadratic time (unless SETH is false). SIAM Journal on Computing, 47(3), 1087-1097. arXiv:1412.0348.

Backurs, A., Roditty, L., Segal, G., Vassilevska Williams, V., & Wein, N. (2018). Towards tight approximation bounds for graph diameter and eccentricities. In Proceedings of the 50th ACM Symposium on Theory of Computing (STOC 2018) (pp. 267-280). arXiv:1808.08494.

Björklund, A. (2014). Determinant sums for undirected Hamiltonicity. SIAM Journal on Computing, 43(1), 280-299.

Bringmann, K. (2014). Why walking the dog takes time: Fréchet distance has no strongly subquadratic algorithms unless SETH fails. In 55th IEEE Symposium on Foundations of Computer Science (FOCS 2014) (pp. 661-670). arXiv:1404.1448.

Bringmann, K., & Künnemann, M. (2015). Quadratic conditional lower bounds for string problems and dynamic time warping. In 56th IEEE Symposium on Foundations of Computer Science (FOCS 2015) (pp. 79-97). arXiv:1502.01063.

Buchin, K., Buchin, M., Meulemans, W., & Mulzer, W. (2017). Four Soviets walk the dog: improved bounds for computing the Fréchet distance. Discrete & Computational Geometry, 58(1), 180-216. arXiv:1209.4403.

Cai, L., & Juedes, D. (2003). On the existence of subexponential parameterized algorithms. Journal of Computer and System Sciences, 67(4), 789-807.

Calabro, C., Impagliazzo, R., & Paturi, R. (2009). The complexity of satisfiability of small depth circuits. In Parameterized and Exact Computation (IWPEC 2009) (LNCS 5917, pp. 75-85). Springer.

Carmosino, M. L., Gao, J., Impagliazzo, R., Mihajlin, I., Paturi, R., & Schneider, S. (2016). Nondeterministic extensions of the Strong Exponential Time Hypothesis and consequences for non-reducibility. In Proceedings of the 2016 ACM Conference on Innovations in Theoretical Computer Science (ITCS 2016) (pp. 261-270).

Chalermsook, P., Cygan, M., Kortsarz, G., Laekhanukit, B., Manurangsi, P., Nanongkai, D., & Trevisan, L. (2020). From Gap-Exponential Time Hypothesis to Fixed Parameter Tractable inapproximability: Clique, Dominating Set, and more. SIAM Journal on Computing, 49(4), 772-810. Cited by OpenAI (2026a) as [CCK+20], Corollaries 5.3 and 5.6; text not read, bibliographic record verified through Crossref (doi:10.1137/18M1166869).

Chen, J., Huang, X., Kanj, I. A., & Xia, G. (2006). Strong computational lower bounds via parameterized complexity. Journal of Computer and System Sciences, 72(8), 1346-1367.

Chen, J., Kanj, I. A., & Xia, G. (2010). Improved upper bounds for vertex cover. Theoretical Computer Science, 411(40-42), 3736-3756.

Chen, L., Mao, Y., & Zhang, G. (2026). Refuting the Set Cover Conjecture via decision sparsification. arXiv:2612.05587, 3 December 2026.

cslib community (2026). doc(fine-grained): note that ETH- and SETH-conditional results are vacuous. Pull request #1822, merged 30 October 2026. https://github.com/cslib-community/complexitylib/pull/1822 (accessed 13 December 2026).

Curticapean, R. (2018). Block interpolation: a framework for tight exponential-time counting complexity. Information and Computation, 261, 265-280. Cited by OpenAI (2026a) as [Cur18]; text not read, bibliographic record verified through Crossref (doi:10.1016/j.ic.2018.02.008).

Cygan, M., Dell, H., Lokshtanov, D., Marx, D., Nederlof, J., Okamoto, Y., Paturi, R., Saurabh, S., & Wahlström, M. (2016). On problems as hard as CNF-SAT. ACM Transactions on Algorithms, 12(3), Article 41. arXiv:1112.2275.

Cygan, M., Fomin, F. V., Kowalik, Ł., Lokshtanov, D., Marx, D., Pilipczuk, M., Pilipczuk, M., & Saurabh, S. (2015). Parameterized Algorithms. Springer. Chapter 14, Lower bounds based on the Exponential-Time Hypothesis, pp. 467-521.

Dell, H., Husfeldt, T., Marx, D., Taslaman, N., & Wahlén, M. (2014). Exponential time complexity of the permanent and the Tutte polynomial. ACM Transactions on Algorithms, 10(4), Article 21.

Dias, F., & Lima, Y. (2026). Limits and constants of OpenAI's claimed ETH refutation. arXiv:2611.00517, 31 October 2026.

Eisenbrand, F., & Grandoni, F. (2004). On the complexity of fixed parameter clique and dominating set. Theoretical Computer Science, 326(1-3), 57-67.

ETH Discussion (2026). ETH refutation: examination and discussion. Post of 26 October 2026 by R. Paturi, with the posts "Links to other work" (29 October), "Lean replications" (30 October, F. Zane), "New results related to ETH" (1 November) and "OpenAI prompt that led to the ETH refutation" (12 November). https://ethdiscussion.blog/ (accessed 13 December 2026).

Fortnow, L. (2026). The exponential time refutation. Computational Complexity blog, 28 October 2026. https://blog.computationalcomplexity.org/2026/10/the-exponential-time-refutation.html (accessed 13 December 2026).

Gajentaan, A., & Overmars, M. H. (1995). On a class of O(n^2) problems in computational geometry. Computational Geometry, 5(3), 165-185.

Grønlund, A., & Pettie, S. (2014). Threesomes, degenerates, and love triangles. In 55th IEEE Symposium on Foundations of Computer Science (FOCS 2014) (pp. 621-630). Journal version: Journal of the ACM, 65(4), 2018. arXiv:1404.0799.

Horowitz, E., & Sahni, S. (1974). Computing partitions with applications to the knapsack problem. Journal of the ACM, 21(2), 277-292.

Impagliazzo, R., & Paturi, R. (2001). On the complexity of k-SAT. Journal of Computer and System Sciences, 62(2), 367-375.

Impagliazzo, R., Paturi, R., & Zane, F. (2001). Which problems have strongly exponential complexity? Journal of Computer and System Sciences, 63(4), 512-530.

Kopelowitz, T., Pettie, S., & Porat, E. (2016). Higher lower bounds from the 3SUM conjecture. In Proceedings of SODA 2016 (pp. 1272-1287). arXiv:1407.6756.

Lincoln, A., Vassilevska Williams, V., & Williams, R. (2018). Tight hardness for shortest cycles and paths in sparse graphs. In Proceedings of SODA 2018 (pp. 1236-1252).

Lokshtanov, D., Marx, D., & Saurabh, S. (2011). Lower bounds based on the Exponential Time Hypothesis. Bulletin of the EATCS, 105, 41-72. Page range confirmed in the table of contents of the issue (https://www.eatcs.org/images/bulletin/beatcs105.pdf); text read in the authors' copy at https://cs.ucsb.edu/~daniello/papers/surveyETH.pdf.

Lokshtanov, D., Marx, D., & Saurabh, S. (2018). Known algorithms on graphs of bounded treewidth are probably optimal. ACM Transactions on Algorithms, 14(2), Article 13. Conference version SODA 2011, pp. 777-789. arXiv:1007.5450.

Lokshtanov, D., Marx, D., & Saurabh, S. (2018b). Slightly superexponential parameterized problems. SIAM Journal on Computing, 47(3), 675-702.

Majdoddin, R. (2026). Lowered crossover points of Anthropic's subexponential 3-SAT algorithm. arXiv:2610.41622, 30 October 2026.

Marx, D. (2010). Can you beat treewidth? Theory of Computing, 6, 85-112.

Masek, W. J., & Paterson, M. S. (1980). A faster algorithm computing string edit distances. Journal of Computer and System Sciences, 20(1), 18-31.

MIT Hardness Group, Brunner, J., Demaine, E. D., Frei, F., Gomez, T., Hecher, M., Li, J., & Lynch, J. (2026). ETH is dead, long live SH. arXiv:2611.02650v2, 16 November 2026.

Molter, H. (2026). Running-time lower bounds under FPT ≠ W[1]. arXiv:2611.26080v2, 22 November 2026.

Nájera Ramírez, L. R. (2026a). Which GRH? A human-audited dependency ledger of conditional algorithms in computational number theory and complexity after the 2026 proofs. Preprint, 13 December 2026, Zenodo.

Nájera Ramírez, L. R. (2026b). Verification debt in machine-generated mathematics: provenance, release regimes and trust in the OpenAI and Anthropic corpora (October to December 2026). Preprint, 13 December 2026, Zenodo.

Nešetřil, J., & Poljak, S. (1985). On the complexity of the subgraph problem. Commentationes Mathematicae Universitatis Carolinae, 26(2), 415-419. Cited through Vassilevska Williams and Zamir (2026); bibliographic record verified through zbMATH (Zbl 0571.05050) and EuDML (eudml.org/doc/17394).

OpenAI (2026a). The Exponential Time Hypothesis is false. Preprint of 17 October 2026, revised 25 October 2026, family 378 of the repository `openai/math`, path preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf, added in commit 42907c9e999cc00d6abe7a50bfc1023250edd1b9 (26 October 2026); read at commit 0a7d702ba75db81ba09de7600adeefcd637588c1 (12 December 2026). https://github.com/openai/math (accessed 13 December 2026).

OpenAI (2026b). CONTENTS.md and history.md of the repository `openai/math` (accessed 13 December 2026).

OpenAI (2026c). lean/docs/378.md and lean/ComparatorChallenges/SubexponentialSAT.lean of the repository `openai/math` (accessed 13 December 2026).

OpenAI (2026d). lean/formalization.yaml, version v0.4, of the repository `openai/math` (accessed 13 December 2026).

Pătraşcu, M. (2010). Towards polynomial lower bounds for dynamic problems. In Proceedings of the 42nd ACM Symposium on Theory of Computing (STOC 2010) (pp. 603-610).

Pătraşcu, M., & Williams, R. (2010). On the possibility of faster SAT algorithms. In Proceedings of SODA 2010 (pp. 1065-1075).

Roditty, L., & Vassilevska Williams, V. (2013). Fast approximation algorithms for the diameter and radius of sparse graphs. In Proceedings of the 45th ACM Symposium on Theory of Computing (STOC 2013) (pp. 515-524).

Roditty, L., & Zwick, U. (2012). Replacement paths and k simple shortest paths in unweighted directed graphs. ACM Transactions on Algorithms, 8(4), Article 33.

Szeider, S. (2026). After ETH: the k×k Clique Hypothesis. Technical note, version 3, 9 November 2026. Zenodo. https://doi.org/10.5281/zenodo.24088151.

Vassilevska Williams, V. (2018). On some fine-grained questions in algorithms and complexity. In Proceedings of the International Congress of Mathematicians 2018 (pp. 3447-3487). World Scientific. Author's copy https://people.csail.mit.edu/virgi/eccentri.pdf.

Vassilevska Williams, V., & Williams, R. (2018). Subcubic equivalences between path, matrix, and triangle problems. Journal of the ACM, 65(5), Article 27.

Vassilevska Williams, V., & Zamir, O. (2026). The k-Clique hypothesis is dead, for good. arXiv:2611.09764, 6 November 2026.

Williams, R. (2005). A new algorithm for optimal 2-constraint satisfaction and its implications. Theoretical Computer Science, 348(2-3), 357-365.

Williams, R. (2018). Faster all-pairs shortest paths via circuit complexity. SIAM Journal on Computing, 47(5), 1965-1985. Conference version STOC 2014, pp. 664-673. arXiv:1312.6680.
