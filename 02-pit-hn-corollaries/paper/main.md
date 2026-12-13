% Two consequences of the 2026 machine-generated proofs that nobody has written down: explicit deterministic polynomial identity testing from the quasi-polynomial permanent bound, and Hilbert's Nullstellensatz over C in AM without hypotheses
% Luis Rodolfo Nájera Ramírez
% M.Sc. in Computer Science and Telecommunications; B.Eng. in Computer Systems (ESCOM, Instituto Politécnico Nacional). Doctoral candidate, Doctorado en Gestión e Innovación Tecnológica, Universidad Tecnológica Latinoamericana en Línea (UTEL), Mexico City; Chief Technology Officer, Sisvox Soft México, Mexico City. Corresponding author: www.luisrodolfo@gmail.com. ORCID: 0009-0008-7239-9969

Version 1.0, 13 December 2026. Preprint.

## Abstract

Two machine-generated results of late 2026 discharge the hypotheses of two classical conditional theorems of complexity theory. Anthropic's Lean-checked bound of 23 November 2026 states that every arithmetic circuit for the $m \times m$ permanent over the reals has more than $m^{c(\log m)^{1/3}}$ gates for all large $m$. OpenAI's claimed proof of 11 December 2026 states the extended Riemann hypothesis for the Dedekind zeta function of every number field. We record what follows from each claim, with complete proofs of the transfer steps. Theorem 1, conditional on the permanent bound: identity testing for division-free arithmetic circuits of size $n$ over $\mathbb{Z}$, with polynomial degree and coefficient size, runs in deterministic time $2^{2^{O((\log n)^{3/4})}} = 2^{n^{o(1)}}$, by the Kabanets–Impagliazzo construction with a Nisan–Wigderson design. We state the construction and its root-finding lemma, prove the parameter lemma with every inequality, and prove that a hardness bound $2^{(\log N)^a}$ gives time $2^{2^{O((\log n)^{1/a})}}$. Theorem 2, conditional on the Dedekind claim: Hilbert's Nullstellensatz over $\mathbb{C}$ is in $\mathrm{coRP}^{\mathrm{NP}} \subseteq \Pi_2^p$ and in AM. We reproduce Koiran's 1996 argument as a chain of propositions, prove that the generalized Riemann hypothesis enters at exactly one point, an effective prime ideal theorem for $\zeta_K$ with $K = \mathbb{Q}[X]/(f)$, and prove that the Lean statement `extended_riemann_hypothesis` is the hypothesis of that theorem. The certified Dirichlet GRH of Alpöge and Claude does not reach that point. Neither statement had appeared as of 13 December 2026. Both inherit the status "kernel-checked, human review pending" of their inputs. Both are of theoretical interest only.

## 1. Introduction

On 23 November 2026 Anthropic published in its repository `formal-math` a paper titled "VP ≠ VNP over every field", with "Claude" as its only author (Anthropic, 2026a). Its Theorem 1.1 states that there is an absolute constant $c > 0$ and, for each characteristic $p$, a threshold $m_0$ such that over every field of characteristic $p$ and every $m \ge m_0$, every circuit for the Hamiltonian cycle polynomial $\mathrm{HC}_m$, and every circuit for $\mathrm{PERM}_m$ when $p \ne 2$, has more than $m^{c(\log m)^{1/3}}$ gates. Every numbered statement except one remark has a Lean proof from Mathlib. On 11 December 2026 the repository `openai/math` received a 145-page manuscript titled "The extended Riemann hypothesis for Dedekind zeta functions", announced on 12 December among twelve manuscripts that also claim the abc conjecture and Schanuel's conjecture (OpenAI, 2026a). It comes with a Lean development and a comparator statement.

Both results are inputs to classical conditional theorems. Kabanets and Impagliazzo (2003, 2004) proved that a superpolynomial lower bound for the permanent gives deterministic subexponential polynomial identity testing. Koiran (1996a) proved that Hilbert's Nullstellensatz over $\mathbb{C}$ lies in the polynomial hierarchy if the generalized Riemann hypothesis holds. The Anthropic paper names the first consequence and leaves it open; its Section 1.2 says: "Lower bounds for the permanent have consequences for the derandomization of polynomial identity testing [KI04], but we have not worked out what our bound gives there." The OpenAI manuscript draws no consequence for complexity theory.

As of 13 December 2026 nobody has written down either consequence. The author searched ECCC reports TR26-200 to TR26-373, the December listings of arXiv cs.CC, the December list of the Hexagon server (245 works) and the December posts of Fortnow (3, 6, 9 December), Aaronson (2, 4, 5, 13 December) and Kalai (9 December). None states an identity-testing bound derived from the permanent result or $\mathrm{HN}_{\mathbb{C}} \in \mathrm{AM}$ without hypotheses. Two works come close. Alderliefste (2026), in a Hexagon preprint labelled "Primarily AI-generated text" and without human review, derives $\mathrm{HN} \in \mathrm{AM}$ from a zero-free half-plane common to all Dedekind zeta functions, taken from the October preprints of Hu ($\mathrm{Re}\, s > 7/8$) and of Cureton and Thorner ($\mathrm{Re}\, s > 31/32$). Rojas and Zhu (2018) place complex dimension computation in $\mathrm{P}^{\mathrm{NP}^{\mathrm{NP}}}$ under hypotheses weaker than GRH, after Rojas (2003) had obtained AM under two such hypotheses. The catalogue `assuming-rh` (RiskAverseTech, 2026) still lists Koiran's theorem as "ERH-Dedekind, still-conditional".

Section 2 collects the classical tools with proofs or precise citations. Section 3 fixes the two trust layers (V) and (E). Section 4 proves Theorem 1 with the parameter computation written out and a general lemma for hardness $2^{(\log N)^a}$. Section 5 proves Theorem 2: Koiran's argument as a chain of propositions, the lemma that GRH enters at one point only, the lemma that the Lean statement discharges that point, and the consequences. Sections 6 to 8 record what is not new, the related work and a discussion. No new technique is claimed. In the words of Celik and Al-Hashimi (2026), the paper transfers verification debt; it does not pay it.

Conventions. $\log$ is $\log_2$. "Classical" marks a statement with a human-refereed proof in the literature; "(V)" and "(E)" mark the two 2026 claims of Section 3; "[S]" marks a fact taken from a secondary source. Where a detail could not be checked against the primary source, the text says so in prose at the point of use and Section 8 lists the sources not read. Where a quotation from a PDF had its mathematical symbols dropped by text extraction, the symbols are restored from the surrounding text.

## 2. Preliminaries

**2.1 Arithmetic circuits.** Let $R$ be a commutative ring. An arithmetic circuit over $R$ in the variables $x_1, \ldots, x_N$ is a finite list of polynomials in $R[x_1, \ldots, x_N]$ in which every entry is a variable, a constant from $R$, or the sum or product of two earlier entries. The entries are the gates; the circuit computes each polynomial in the list. This is the model of Anthropic (2026a), Section 1.3: "The size of the circuit is the length of the list, so that variables and constants are counted as gates." It is also the Lean predicate `Computes` of Section 3. We call the length of the list the gate count. Kabanets and Impagliazzo (2003), Section 2.2, use a richer model: gates labelled $+, -, \times, \div$, multiplication by constants, and "The size of a circuit is determined by the number of its gates together with the sizes of all constants used by the circuit." We call this quantity the KI-size. A circuit is division-free if it has no $\div$ gate. The coefficient size of a polynomial over $\mathbb{Z}$ or $\mathbb{Q}$ is the maximum bit length of a numerator or denominator of a coefficient.

**Lemma 1 (degree bound; classical).** A division-free circuit of KI-size $s$ computes a polynomial of total degree at most $2^s$.

This is Lemma 6 of Kabanets and Impagliazzo (2003). The bound is attained by repeated squaring, so intermediate gates of a circuit computing a low-degree polynomial may have exponential degree and, over $\mathbb{Z}$, values with exponentially many bits; Lemma 7 evaluates modulo a large integer for this reason.

**Lemma 2 (division elimination; classical).** Let $F$ be an infinite field and let a circuit of KI-size $s$ over $F$, with division gates, compute a polynomial $f$ of degree $d$. Then $f$ has a division-free circuit over $F$ of KI-size polynomial in $s$ and $d$.

This is Strassen's theorem (Strassen, 1973; Bürgisser, Clausen and Shokrollahi, 1997, Chapter 7). Kabanets and Impagliazzo (2003), Theorem 14, state it over $\mathbb{Q}$: given the circuit and a point where it is defined, "one can construct, in time $\mathrm{poly}(s, d, |a|)$, a new circuit" computing $f$ whose "only divisions" are "by constants", and division by a nonzero constant is multiplication by a constant. No exponent is stated; we carry it inside the symbolic constant $k$ of Section 4.

**Lemma 3 (from KI-size to gate count; classical).** A division-free circuit of KI-size $s$ over $\mathbb{Q}$ in $N$ variables computing $p$ gives a list in the sense of Section 2.1 of length at most $2s + N + 1$ over $\mathbb{R}$ that contains $p$.

*Proof.* List the $N$ variables, then the constant $-1$. Replace a gate $a + b$ or $a \times b$ by one entry, a gate $a - b$ by the entries $(-1) \cdot b$ and $a + ((-1) \cdot b)$, and a gate $\lambda \cdot a$ with constant $\lambda$ by the entries $\lambda$ and $\lambda \cdot a$. A rational constant is a real constant and $\mathbb{Q}[x] \to \mathbb{R}[x]$ is injective, so the list computes $p$ in $\mathbb{R}[x_1, \ldots, x_N]$. $\square$

**2.2 The permanent.** For $m \ge 1$ let $\mathrm{Per}_m = \sum_{\sigma \in S_m} \prod_{i=1}^m x_{i, \sigma(i)} \in \mathbb{Z}[x_{ij}]$. It has $N = m^2$ variables, is multilinear, has total degree $m$, and all its coefficients are $1$.

**Lemma 4 (Ryser's formula; classical).** $\mathrm{Per}_m(A) = (-1)^m \sum_{T \subseteq \{1, \ldots, m\}} (-1)^{|T|} \prod_{i=1}^m \sum_{j \in T} a_{ij}$ for every $m \times m$ matrix $A$ over a commutative ring, and the right side is computed with at most $2^m(m^2 + m)$ ring operations. If the entries are integers of absolute value at most $D$, every intermediate integer has at most $m(1 + \log(mD))$ bits.

The formula is Ryser (1963), Chapter 2; each of the $2^m$ sets $T$ needs $m$ row sums of at most $m$ terms and one product of $m$ factors, each row sum is at most $mD$ and each product at most $(mD)^m$.

**2.3 Polynomial identity testing.** The arithmetic circuit identity testing problem, ACIT in Kabanets and Impagliazzo (2003), Section 2.3, is: given an arithmetic circuit $C$ computing $f \in R[x_1, \ldots, x_n]$, decide whether $f \equiv 0$ as a polynomial.

**Lemma 5 (Schwartz–Zippel; classical).** Let $R$ be an integral domain, $S \subseteq R$ finite, and $f \in R[x_1, \ldots, x_n]$ nonzero of total degree at most $d$. Then $f$ has at most $d|S|^{n-1}$ zeros in $S^n$. Hence $\Pr_{a \in S^n}[f(a) = 0] \le d/|S|$, and if $|S| > d$ then $f$ does not vanish on $S^n$.

*Proof.* Induction on $n$; the case $n = 1$ is the root bound over an integral domain. For $n > 1$ write $f = \sum_{i \le e} f_i(x_1, \ldots, x_{n-1}) x_n^i$ with $f_e \ne 0$, $\deg f_e \le d - e$. Zeros $(a', a_n)$ with $f_e(a') = 0$ number at most $(d - e)|S|^{n-2} \cdot |S|$ by induction; for each of the other $a'$, $f(a', x_n)$ is nonzero of degree $e$ and has at most $e$ roots. The total is at most $d|S|^{n-1}$. $\square$

Evaluating at a uniform point of $S^n$ with $|S| = 2d$ gives the coRP test of Lemma 7 of Kabanets and Impagliazzo (2003), attributed to Schwartz (1980), Zippel (1979) and DeMillo and Lipton (1978).

**Lemma 6 (grid test; classical).** Let $f \in \mathbb{Z}[x_1, \ldots, x_n]$ be computed by a division-free circuit of KI-size $s$ and have total degree at most $d$ and coefficient size at most $a$. Then $f \equiv 0$ if and only if $f$ vanishes on $\{0, 1, \ldots, d\}^n$, and this is decided in $(d+1)^n \cdot \mathrm{poly}(s, n, d, a)$ bit operations, which is $2^{O(n \log n)}$ for $d, a \le \mathrm{poly}(n)$.

*Proof.* The equivalence is Lemma 5 with $|S| = d + 1$; each evaluation costs $\mathrm{poly}(s, n, d, a)$ by Lemma 7. $\square$

**Lemma 7 (evaluation modulo a power of two; classical).** Let $C$ be a division-free circuit of KI-size $s$ over $\mathbb{Z}$ computing $f$ in $n$ variables of total degree at most $d$ and coefficient size at most $a$, and let $v \in \mathbb{Z}^n$ have entries of at most $B$ bits. Then whether $f(v) = 0$ is decided in $\mathrm{poly}(s, n, d, a, B)$ bit operations.

*Proof.* $f$ has at most $\binom{n+d}{n} \le (n+d)^n$ monomials, so $|f(v)| \le (n+d)^n 2^{a + Bd}$ has at most $B' := n\log(n+d) + a + Bd + 1$ bits. Reduction modulo $M = 2^{B'+1}$ is a ring homomorphism, so evaluating every gate modulo $M$ gives $f(v) \bmod M$ in $s$ operations on $(B'+1)$-bit integers, and since $|f(v)| < M/2$, this residue is $0$ if and only if $f(v) = 0$. $\square$

Kabanets and Impagliazzo use the same device in the proof of their Corollary 12, "by doing all operations modulo a sufficiently large number".

**2.4 Nisan–Wigderson designs.** A family $S_1, \ldots, S_n \subseteq \{1, \ldots, l\}$ is an $(N, \rho)$-design of size $n$ over $l$ if $|S_i| = N$ for every $i$ and $|S_i \cap S_j| \le \rho$ for $i \ne j$ (Nisan and Wigderson, 1994, Section 2).

**Lemma 8 (explicit designs from polynomials over a finite field; classical).** Let $n, N \ge 2$. There is an $(N, \log n)$-design of size $n$ over some $l \le 4N^2$, computable in time polynomial in $n$ and $N$.

*Proof.* By Bertrand's postulate there is a prime $q$ with $N \le q \le 2N$, found by trial division. Identify $\{1, \ldots, q^2\}$ with $\mathbb{F}_q \times \mathbb{F}_q$, fix $A \subseteq \mathbb{F}_q$ with $|A| = N$, let $t = \lceil \log n / \log q \rceil$, so $q^t \ge n$, and choose $n$ distinct polynomials $g_1, \ldots, g_n \in \mathbb{F}_q[z]$ of degree less than $t$. Put $S_i = \{(a, g_i(a)) : a \in A\}$. Then $|S_i| = N$, and for $i \ne j$, $|S_i \cap S_j| = |\{a \in A : (g_i - g_j)(a) = 0\}| \le t - 1 \le \log n / \log q \le \log n$. Writing the sets takes $O(nN)$ polynomial evaluations over $\mathbb{F}_q$. $\square$

Kabanets and Impagliazzo cite a different parameter setting of Nisan and Wigderson.

**Lemma 9 (Lemma 10 of Kabanets and Impagliazzo 2003, attributed to Nisan and Wigderson 1994; classical).** "For every $m, n \in \mathbb{N}$, $n < 2^m$, there exists a family of sets $S_1, \ldots, S_n \subseteq \{1, \ldots, l\}$ such that 1. $l \in O(m^2 / \log n)$, 2. for all $1 \le i \le n$, $|S_i| = m$, and 3. for all $1 \le i < j \le n$, $|S_i \cap S_j| \le \log n$. Such a family can be constructed deterministically in time $\mathrm{poly}(n, 2^l)$."

In Lemma 9 the set size is called $m$; in this paper the set size is $N$ and $m$ is the matrix dimension, so $N = m^2$. The greedy construction behind Lemma 9 enumerates the $2^l$ subsets of $\{1, \ldots, l\}$. Lemma 8 has a universe larger by a factor $O(\log n)$ and a polynomial construction time; Section 4 shows that Theorem 1 holds with either lemma.

**2.5 Kaltofen's factoring theorem.** Kabanets and Impagliazzo (2003), Section 5.1, state the factoring result they use as follows.

**Theorem A (Theorem 27 of Kabanets and Impagliazzo 2003, from Kaltofen 1989; classical).** "There is a probabilistic polynomial-time algorithm that, given an arithmetic circuit of size $s$ computing a polynomial $f \in \mathbb{F}[x_1, \ldots, x_n]$ of total degree at most $d$, with probability at least $3/4$ outputs the numbers $e_i \ge 1$ and irreducible polynomials $h_i \in \mathbb{F}[x_1, \ldots, x_n]$, $1 \le i \le r$, given by arithmetic circuits of size $\mathrm{poly}(s, d, \log|\mathbb{F}|)$ such that $f = \prod_{i=1}^r h_i^{e_i}$." When the characteristic $q$ of $\mathbb{F}$ divides $e_i = q^{k_i} e_i'$, the algorithm returns $e_i'$ and a circuit for $h_i^{q^{k_i}}$. "For $\mathbb{F} = \mathbb{Q}$, the sizes of produced arithmetic circuits are $\mathrm{poly}(s, d, a)$, where $a$ is the maximum size of a coefficient of $f$."

Only the existence of the output circuits is used below. They may contain division gates, which Lemma 2 removes.

**Lemma 10 (Gauss; Lemma 28 of Kabanets and Impagliazzo 2003; classical).** Let $F$ be a field, $g \in F[x_1, \ldots, x_N, y]$ and $p \in F[x_1, \ldots, x_N]$ with $g(x, p(x)) \equiv 0$. Then $y - p(x)$ is an irreducible factor of $g$ in $F[x_1, \ldots, x_N, y]$.

*Proof.* Division by the monic polynomial $y - p(x)$ in $F[x][y]$ leaves a remainder $r \in F[x]$ with $r = g(x, p(x)) = 0$. The factor is irreducible because it has degree one in $y$ and content $1$. $\square$

**Corollary B (root finding; Corollary 29 of Kabanets and Impagliazzo 2003 for $F = \mathbb{Q}$; classical).** Let $g \in \mathbb{Q}[x_1, \ldots, x_N, y]$ be nonzero of total degree at most $D$ and coefficient size at most $a$, computed by a circuit of KI-size $s_g$, and let $p \in \mathbb{Q}[x_1, \ldots, x_N]$ satisfy $g(x, p(x)) \equiv 0$. Then $p$ has a circuit of KI-size $\mathrm{poly}(s_g, D, a)$.

*Proof.* By Lemma 10 and Theorem A some output $h_i$ equals $\lambda(y - p(x))$ with $\lambda \in \mathbb{Q}^*$ and has a circuit of KI-size $\mathrm{poly}(s_g, D, a)$; then $p(x) = -\lambda^{-1} h_i(x, 0)$, two more gates. $\square$

Kabanets and Impagliazzo prove this in the STOC text for $\mathbb{Q}$ only: "For the case of $\mathbb{F} = \mathbb{Q}$, this follows immediately from Lemma 28 and Theorem 27."

**2.6 Complexity classes.** We follow Arora and Barak (2009). $L \in \mathrm{RP}$ if a polynomial-time probabilistic machine accepts every $x \in L$ with probability at least $2/3$ and accepts no $x \notin L$; $L \in \mathrm{coRP}$ if every $x \in L$ is accepted with probability $1$ and every $x \notin L$ with probability at most $1/3$. $L \in \mathrm{AM}$ (Babai, 1985; Babai and Moran, 1988) if there are a polynomial-time predicate $R$ and a polynomial $q$ with $\Pr_r[\exists y\, R(x, r, y)] \ge 2/3$ for $x \in L$ and $\le 1/3$ for $x \notin L$, where $r, y \in \{0,1\}^{q(|x|)}$; the class is unchanged with completeness $1$ (Fürer, Goldreich, Mansour, Sipser and Zachos, 1989). $\Sigma_2^p$ and $\Pi_2^p$ form the second level of the polynomial hierarchy.

**Lemma 11 (inclusions; classical).** $\mathrm{NP} \subseteq \mathrm{AM} \subseteq \mathrm{coRP}^{\mathrm{NP}} \subseteq \Pi_2^p$.

*Proof.* The first inclusion takes $R$ independent of $r$. For the second, take a protocol with completeness $1$; the machine draws $r$ and asks the NP oracle whether $\exists y\, R(x, r, y)$, accepting every $x \in L$ and every $x \notin L$ with probability at most $1/3$. For the third, $x \in L$ if and only if every $r$ leads to acceptance, and acceptance of a fixed $(x, r)$ is a $\mathrm{P}^{\mathrm{NP}}$ predicate, so $L \in \forall \cdot \mathrm{P}^{\mathrm{NP}} = \Pi_2^p$ (Arora and Barak, 2009, Chapter 5). $\mathrm{AM} \subseteq \Pi_2^p$ directly is Babai and Moran (1988). $\square$

Koiran (1996a) writes $\mathrm{RP}^{\mathrm{NP}}$ and describes RP as the class where "the algorithm always gives a correct answer for a positive instance of the problem, and for negative instances the probability of mistake is bounded by some constant". In the convention of Arora and Barak that class is coRP, and the algorithm of his Theorem 2 accepts every satisfiable system and an unsatisfiable one with probability at most $1/2$. So his result places $\mathrm{HN}_{\mathbb{C}}$ in $\mathrm{coRP}^{\mathrm{NP}}$ in our notation, and his "$\mathrm{RP}^{\mathrm{NP}} \subseteq \Pi_2$" is the last inclusion of Lemma 11.

Three classical theorems are used in Section 5.3. Boppana, Håstad and Zachos (1987): if $\mathrm{coNP} \subseteq \mathrm{AM}$ then $\mathrm{PH} = \Sigma_2^p$. Miltersen and Vinodchandran (2005): if some language in $\mathrm{NE} \cap \mathrm{coNE}$ requires nondeterministic circuits of size $2^{\Omega(n)}$, then $\mathrm{AM} = \mathrm{NP}$. Goldwasser and Sipser (1986): the set lower bound protocol, used in Proposition 9.

## 3. Trust layers

**Layer (V): the permanent bound.** The file `Statement.lean` of `formal-math/vp-vnp` imports Mathlib and nothing else. It defines circuits as lists,

`def Computes {R : Type u} {V : Type} [CommSemiring R] (f : MvPolynomial V R) (s : ℕ) : Prop := ∃ l : ℕ → MvPolynomial V R, (∀ k < s, (∃ v : V, l k = X v) ∨ (∃ a : R, l k = C a) ∨ (∃ i < k, ∃ j < k, l k = l i + l j) ∨ (∃ i < k, ∃ j < k, l k = l i * l j)) ∧ ∃ k < s, l k = f`

the permanent as `perm F m := ∑ σ : Equiv.Perm (Fin m), ∏ i, X (σ i, i)`, the bound

`def Beyond (c : ℝ) (m s : ℕ) : Prop := (m : ℝ) ^ (c * Real.logb 2 m ^ (1 / 3 : ℝ)) < s`

and the main theorem

`def MainTheorem : Prop := ∃ c : ℝ, 0 < c ∧ ∀ p : ℕ, ∃ m₀ : ℕ, ∀ (F : Type u) [Field F] [CharP F p], ∀ m ≥ m₀, ∀ s : ℕ, (Computes (hc F m) s → Beyond c m s) ∧ (p ≠ 2 → Computes (perm F m) s → Beyond c m s)`

The file `Challenge.lean` restates the theorems of `Solution.lean` with `sorry` in place of proofs, for the comparator tool; among them

`theorem permanent_over_real : ∃ c : ℝ, 0 < c ∧ ∃ m₀ : ℕ, ∀ m ≥ m₀, ∀ s : ℕ, Computes (perm ℝ m) s → Beyond c m s`

which Appendix Q of the paper identifies with its Theorem L.1. `Computes f s` says that some list of at most $s$ gates contains $f$; it is monotone in $s$, since a shorter list can be padded with copies of a variable. `Beyond c m s` says $m^{c(\log m)^{1/3}} < s$. So `permanent_over_real` says: there are $c > 0$ and $m_0$ such that for every $m \ge m_0$, every list over $\mathbb{R}$ that contains $\mathrm{Per}_m$ has more than $m^{c(\log m)^{1/3}}$ entries. Three quantifier facts matter. The constant $c$ is existential and the same for all $m$. In `MainTheorem` the threshold $m_0$ comes after the characteristic $p$ and depends on it; `permanent_over_real` fixes $p = 0$ and the field $\mathbb{R}$. The gate count includes variables and constants and ignores the size of constants, so a bound on the gate count is weaker than a bound on the KI-size; Lemma 3 passes from one to the other in the right direction.

The paper explains why $m_0$ has no value. Section 2.1: "The proof consists of two cases, the contracting case and the flat case, according to which of two technical hypotheses (described next) holds." Theorem 2.2 states that "Over every field $k$ at least one of the two hypotheses of Definition 2.1 holds", and the paper adds: "We do not know which of the two hypotheses holds, even over $\mathbb{R}$, nor do we show that the two are mutually exclusive." Section 2.2: "The flat case gives the bound $2^{(\log m)^{4/3}}$ of Theorem 1.1 with an explicit constant (thm_flat_rate), and the contracting case gives the stronger bound $2^{(\log m)^2/\log\log m}$ (thm_contracting). In the contracting case the constants, among them $m_0$, depend on the integer" of the contracting hypothesis, "for which the proof gives no value, and this is why Theorem 1.1 comes with no value for $m_0$." The remarks after Theorem L.2 repeat: "The constant $m_0$ in our theorems is not effective, and we do not claim that the exponent $1/3$ is optimal."

Section 3 of the paper states: "The development uses Lean 4.33.1 and Mathlib at commit 0df444a360e, contains no sorry outside Challenge.lean, which states the theorems for checking, and uses no axioms other than propext, Classical.choice and Quot.sound." Appendix Q adds that it "uses no native_decide and declares no axioms", that "Comparator accepted them against Challenge.lean, rechecking the proofs with Lean's kernel and with the independently written checker nanoda", and that "Whether the statements say what is meant was judged only by AI readers. No human mathematician has checked the development, the statement file or the proofs." Operationally, "kernel-checked, human review pending" means: (i) the proof terms type-check in the Lean 4.33.1 kernel and in nanoda against Mathlib commit 0df444a360eaa60ab8c11dca51a86af692955474; (ii) the axioms used are the three standard ones; (iii) the only `sorry` declarations are the restatements in `Challenge.lean`, which nothing imports; (iv) the match between `Statement.lean` and the informal Theorem 1.1 has been judged by AI readers only; (v) no human has read the proofs. Items (i) to (iii) are mechanical and reproducible; (iv) and (v) are the pending review. Theorem 1 uses `permanent_over_real` and the definitions `Computes`, `perm` and `Beyond` as printed, so only the fidelity of those three definitions and the kernel check are on its path.

**Layer (E): ERH for Dedekind zeta functions.** The scope note `lean/docs/384.md` of `openai/math` reads: "For every number field $K$, every zero of the analytic continuation of $\zeta_K(s)$ in $0 < \mathrm{Re}(s) < 1$ has real part $1/2$. Lean also proves the classical Riemann hypothesis and the generalized Riemann hypothesis for primitive Dirichlet characters." The comparator statement in `lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean` carries the header "Copyright 2026 The Formal Conjectures Authors" and the line "This file was modified", so its text descends from the `formal-conjectures` repository with changes. It is direct:

`def IsDedekindZeta (K : Type*) [Field K] [NumberField K] (Z : ℂ → ℂ) : Prop := DifferentiableOn ℂ Z {1}ᶜ ∧ ∀ s : ℂ, 1 < s.re → Z s = NumberField.dedekindZeta K s`

`def ExtendedRiemannHypothesis (K : Type*) [Field K] [NumberField K] : Prop := ∀ Z : ℂ → ℂ, IsDedekindZeta K Z → ∀ s : ℂ, 0 < s.re → s.re < 1 → Z s = 0 → s.re = 1 / 2`

`theorem extended_riemann_hypothesis (K : Type*) [Field K] [NumberField K] : ExtendedRiemannHypothesis K`

The docstring of `IsDedekindZeta` says why it quantifies over continuations: "Mathlib's `NumberField.dedekindZeta` is only the Dirichlet series. Outside $\mathrm{Re}\, s > 1$ it takes the junk value $0$, so we quantify over continuations instead." Lemma 16 in Section 5 proves that such a $Z$ is unique on $\mathbb{C} \setminus \{1\}$ and that the predicate is the hypothesis of the Lagarias–Odlyzko theorem.

The comparator mechanism: the catalogue `lean/formalization.yaml`, version `v0.4`, lists under `status: main_results` the entry `declaration: OAI.NumberTheory.ERH.extended_riemann_hypothesis` with `comparator_config: ComparatorChallenges/ExtendedRiemannHypothesis.json` and `file: OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean`, next to the entries for `riemannHypothesis`, `generalized_riemann_hypothesis`, `exists_heckeLFunction` and `exists_artinLFunction`. The comparator checks that the proved declaration has the type of the `sorry` statement in the challenge file, which imports Mathlib only. The catalogue's global blocks read `status: scope: "Partial progress."`, `automation: methods: - method: agent` and `review: status: unchecked` (OpenAI, 2026c). Sutherland's independent replay of the development, reported as 1,081 modules [S], passed the comparator check and the kernel replays; his page states that statement fidelity "is a separate question, not settled by these checks" (Sutherland, 2026) [S]. The claim has one day of public exposure. Status: claimed, kernel-checked, unreviewed. The same development states Hecke and Artin $L$-functions existentially (`exists_heckeLFunction`, `exists_artinLFunction`: after omitting some finite set of Euler factors, an $L$-function exists that is regular off the critical line). Theorem 2 uses the direct Dedekind statement only.

**What the certified layer does not cover.** The Riemann hypothesis and the GRH for Dirichlet $L$-functions proved by Alpöge with Claude on 20 November 2026 carry a certificate of statement and proof from the Lean FRO and the Mathlib Initiative (Lean community, 2026; Rubinstein, 2026). That layer does not reach Koiran's theorem. Koiran's estimate concerns $\zeta_K$ for $K = \mathbb{Q}[X]/(f)$, where $f$ is an irreducible integer polynomial whose degree can be exponential in the input size (Proposition 3 below). Such a $K$ is in general not abelian over $\mathbb{Q}$, so $\zeta_K$ does not factor into Dirichlet $L$-functions, and the Dirichlet GRH says nothing about its zeros. Theorem 2 rests on (E) alone.

## 4. Theorem 1: explicit deterministic identity testing

**Theorem 1 (explicit deterministic identity testing; conditional on (V)).** Fix integers $k_1, k_2 \ge 1$. Let $\mathcal{C}_n$ be the set of division-free arithmetic circuits over $\mathbb{Z}$ of KI-size at most $n$ that compute a polynomial $f$ in at most $n$ variables of total degree at most $n^{k_1}$ and coefficient size at most $n^{k_2}$. Assume `permanent_over_real`, with constants $c > 0$ and $m_0$. Then there are a constant $A$, depending only on $k_1, k_2$ and $c$, a threshold $n_0$, depending also on $m_0$, and a deterministic algorithm that, given $n \ge n_0$ and $C \in \mathcal{C}_n$, decides whether $f \equiv 0$ in at most $2^{2^{A(\log n)^{3/4}}}$ bit operations. Since $(\log n)^{3/4} = o(\log n)$, this bound is $2^{n^{o(1)}}$.

The proof is the construction of Theorem 31 of Kabanets and Impagliazzo (2003) with the permanent as hard family. Theorem 31 reads: "Let $p = \{p_m\}_{m \ge 0}$ be a family of exponential-time computable multilinear non-zero polynomials $p_m \in \mathbb{Z}[x_1, \ldots, x_m]$ such that the maximum coefficient size of $p_m$ is in $\mathrm{poly}(m)$. Suppose that the arithmetic circuit complexity of $p$ over $\mathbb{Q}$ is $s_p(m)$ for some function $s_p : \mathbb{N} \to \mathbb{N}$. Let $C$ be a $\mathrm{poly}(n)$-size division-free arithmetic circuit over $\mathbb{Z}$ computing an $n$-variate polynomial $f_n \in \mathbb{Z}[y_1, \ldots, y_n]$ of total degree $d_f(n) \in \mathrm{poly}(n)$ and maximum coefficient size in $\mathrm{poly}(n)$. Then, for all sufficiently large $n$, testing whether $f_n \equiv 0$ can be done deterministically in time 1. $2^{n^\epsilon}$ for any $\epsilon > 0$, if $s_p(m) \in m^{\omega(1)}$; 2. $2^{\mathrm{polylog}(n)}$, if $s_p(m) \in 2^{m^{\Omega(1)}}$." The STOC 2003 version is the one read; the journal version of 2004 (Kabanets and Impagliazzo, 2004) is cited by its bibliographic data and its theorem numbering was not checked. Our contribution is the middle regime, $s_p$ quasi-polynomial, with the parameters written out.

**Lemma 12 (Lemma 30 of Kabanets and Impagliazzo 2003, with the design as a parameter; classical).** Let $f \in \mathbb{Q}[y_1, \ldots, y_n]$ be nonzero of total degree $d_f$, computed by a circuit of KI-size $s$, with coefficient size at most $a$. Let $p \in \mathbb{Z}[x_1, \ldots, x_N]$ be nonzero and multilinear of total degree $d_p$ with coefficient size at most $a$. Let $S_1, \ldots, S_n$ be an $(N, \log n)$-design over $l$, let $S \subseteq \mathbb{Z}$ have $|S| > d_f d_p$ and elements of at most $b$ bits, and for $\alpha \in S^l$ let $\mathrm{NW}_p(\alpha) = (p(\alpha|_{S_1}), \ldots, p(\alpha|_{S_n}))$, where $\alpha|_{S_i}$ is the $N$-tuple of coordinates of $\alpha$ indexed by $S_i$. If $f(\mathrm{NW}_p(\alpha)) = 0$ for every $\alpha \in S^l$, then $p$ has a division-free circuit over $\mathbb{Q}$ of KI-size $\mathrm{poly}(N, n, d_f, d_p, s, a, b)$.

Kabanets and Impagliazzo state the lemma with the design of Lemma 9 and conclude, "For the case $\mathbb{F} = \mathbb{Q}$", with a circuit of "size $\mathrm{poly}(m, n, d_f, d_p, s, a, M)$, where $a$ is the maximum size of a coefficient in $f$ and $p$" and $M \le n$ for multilinear $p$. Their proof uses only the three design properties; we add the bit size $b$ of $S$, which they leave implicit, and apply Lemma 2 at the end. They give no exponent.

*Proof.* Part I, the hybrid argument. For $0 \le i \le n$ let $g_i(x_1, \ldots, x_l, y_{i+1}, \ldots, y_n)$ be $f$ with $y_j$ replaced by $p(x|_{S_j})$ for $j \le i$. Then $g_0 = f \ne 0$, and $g_n(x) = f(\mathrm{NW}_p(x))$ has total degree at most $D := d_f d_p$ and vanishes on $S^l$ with $|S| > D$, so $g_n \equiv 0$ by Lemma 5. Let $i$ be the least index with $g_i \ne 0$ and $g_{i+1} \equiv 0$. View $g_i$ as a polynomial in the variables $y_{i+2}, \ldots, y_n$ and $x_j$, $j \notin S_{i+1}$, with coefficients in $\mathbb{Q}[x_{S_{i+1}}, y_{i+1}]$; it is nonzero of degree at most $D < |S|$, so by Lemma 5 some values in $S$ for these variables leave a nonzero polynomial $g(x_{S_{i+1}}, y_{i+1})$. The same substitution in $g_{i+1} \equiv 0$ gives $g(x_{S_{i+1}}, p(x_{S_{i+1}})) \equiv 0$. Rename $x_{S_{i+1}}$ as $x_1, \ldots, x_N$ and $y_{i+1}$ as $y$: $p$ is a $y$-root of the nonzero polynomial $g$.

The circuit for $g$: take the circuit of $f$; feed $y$ into input $i+1$, constants from $S$ into inputs $i+2, \ldots, n$, and into each input $j \le i$ a circuit for $p_j := p(x|_{S_j})$ with the variables outside $S_{i+1}$ fixed to their values in $S$. Each $p_j$ depends on the at most $\log n$ variables indexed by $S_j \cap S_{i+1}$ and is multilinear, so it has at most $2^{\log n} = n$ monomials, whose coefficients are values of $p$ at points with coordinates in $S \cup \{0, 1\}$, integers of at most $a + d_p(b + \log N) + N$ bits. So $p_j$ has a circuit of KI-size $O(n(\log n + a + d_p(b + \log N) + N))$, and $g$ has a circuit of KI-size $s + n \cdot \mathrm{poly}(n, N, d_p, a, b)$, degree at most $D$, and coefficient size polynomial in the same parameters, since each monomial of $f$ is expanded through at most $d_f$ factors with at most $n$ terms each.

Part II, factoring. By Corollary B, $p$ has a circuit over $\mathbb{Q}$, possibly with divisions, of KI-size polynomial in the KI-size of the circuit for $g$, in $D$ and in the coefficient size of $g$, hence $\mathrm{poly}(N, n, d_f, d_p, s, a, b)$. By Lemma 2, since $\deg p = d_p$, a division-free circuit of KI-size polynomial in that quantity and $d_p$ exists. $\square$

**The symbolic constant $k$.** Fix $k_1, k_2$. Apply Lemma 12 with $p = \mathrm{Per}_m$, $N = m^2$, $d_p = m$, $a \le \max(1, n^{k_2})$, $d_f \le n^{k_1}$, $s \le n$, and $S = \{0, 1, \ldots, D\}$, so $b \le (k_1 + 1)\log n + 1$ when $m \le n$. When also $N \le n$, every argument of the polynomial in Lemma 12 is at most $n^{k_1 + k_2 + 1}$, so the output circuit has KI-size at most $n^{k'}$ for a constant $k'$ determined by $k_1, k_2$ and the unstated exponents of Lemma 12 and Lemma 2. By Lemma 3 the corresponding list over $\mathbb{R}$ has at most $2n^{k'} + N + 1 \le n^{k'+2}$ entries for $n \ge 2$. We set $k := k' + 2$; it is an absolute constant once $k_1, k_2$ are fixed, and it is not explicit because Kabanets and Impagliazzo and Strassen give no exponents.

**Lemma 13 (parameters; conditional on (V) for item (ii)).** Fix $k_1, k_2$ and the resulting $k$; let $c > 0$ and $m_0$ be the constants of `permanent_over_real`. For $n \ge 2$ define $\mu(n) := \lceil ((k/c)\log n)^{3/4} \rceil$, $m := 2^{\mu(n)}$, $N := m^2$, $d_p := m$, $D := d_f d_p$ with $d_f \le n^{k_1}$, and $S := \{0, 1, \ldots, D\}$. There is $n_0$, depending on $k_1, k_2, c, m_0$, such that for every $n \ge n_0$:

(i) $m^{c(\log m)^{1/3}} \ge n^k$;
(ii) $m \ge m_0$;
(iii) $N \le n$, hence $m \le n$;
(iv) $n < 2^N$;
(v) $|S| = D + 1 > d_f d_p$, and every element of $S$ has at most $(k_1 + 1)\log n + 1$ bits;
(vi) with the design of Lemma 9, $l \le C_0 N^2/\log n$ for the constant $C_0$ of that lemma and $|S|^l \le 2^{(k_1 + 2)C_0 m^4}$; with the design of Lemma 8, $l \le 4N^2$ and $|S|^l \le 2^{8(k_1 + 1)m^4 \log n}$;
(vii) $m^4 \le 16 \cdot 2^{4(k/c)^{3/4}(\log n)^{3/4}}$ and $m^4 \log n \le 2^{(4(k/c)^{3/4} + 1)(\log n)^{3/4}}$.

*Proof.* (i) $\log m = \mu \ge ((k/c)\log n)^{3/4}$, so $(\log m)^{4/3} \ge (k/c)\log n$ and $m^{c(\log m)^{1/3}} = 2^{c(\log m)^{4/3}} \ge 2^{k\log n} = n^k$.

(ii) $m \ge m_0$ as soon as $\mu \ge \log m_0$, which holds when $(k/c)\log n \ge (\log m_0)^{4/3}$, that is, for $n \ge 2^{(c/k)(\log m_0)^{4/3}}$.

(iii) $N = 2^{2\mu} \le 2^{2((k/c)\log n)^{3/4} + 2} \le 2^{\log n} = n$ as soon as $(\log n)^{1/4} \ge 2(k/c)^{3/4} + 2(\log n)^{-3/4}$, which holds for all large $n$. Then $m = \sqrt{N} \le n$.

(iv) $2^N > n$ if and only if $N > \log n$, and $N \ge 2^{2((k/c)\log n)^{3/4}} > \log n$ as soon as $2(k/c)^{3/4}(\log n)^{3/4} > \log\log n$, which holds for all large $n$.

(v) $|S| = D + 1 > D = d_f d_p$; by (iii), $D \le n^{k_1 + 1}$, so each element of $S$ has at most $\log(n^{k_1+1} + 1) \le (k_1 + 1)\log n + 1$ bits.

(vi) $\log|S| \le (k_1 + 1)\log n + 1 \le (k_1 + 2)\log n$ for $n \ge 2$. With Lemma 9, $|S|^l = 2^{l\log|S|} \le 2^{C_0 (N^2/\log n)(k_1 + 2)\log n} = 2^{(k_1 + 2)C_0 m^4}$. With Lemma 8, $|S|^l \le 2^{4N^2(k_1 + 2)\log n} \le 2^{8(k_1+1)m^4\log n}$ for $k_1 \ge 1$.

(vii) $m^4 = 2^{4\mu} \le 2^{4((k/c)\log n)^{3/4} + 4} = 16 \cdot 2^{4(k/c)^{3/4}(\log n)^{3/4}}$. Since $\log(16\log n) = 4 + \log\log n \le (\log n)^{3/4}$ for all large $n$, $m^4\log n \le 2^{4(k/c)^{3/4}(\log n)^{3/4} + (\log n)^{3/4}}$.

Take $n_0$ as the largest threshold in (ii), (iii), (iv) and (vii). $\square$

**Proof of Theorem 1.** Let $n \ge n_0$ and $C \in \mathcal{C}_n$ compute $f$; add dummy variables so that $f$ has exactly $n$ variables. Set $m, N, D, S$ as in Lemma 13 and $p := \mathrm{Per}_m$.

Algorithm. (1) Construct an $(N, \log n)$-design $S_1, \ldots, S_n$ over $l$ by Lemma 8 or by Lemma 9; Lemma 13 (iii) and (iv) give the hypotheses $N \ge 2$ and $n < 2^N$. (2) For every $\alpha \in S^l$: compute the $n$ integers $v_i = \mathrm{Per}_m(\alpha|_{S_i})$ by Lemma 4, arranging the $N = m^2$ coordinates of $\alpha|_{S_i}$ as an $m \times m$ matrix in a fixed order; then decide whether $f(v_1, \ldots, v_n) = 0$ by Lemma 7. (3) Output "zero" if every value in step (2) is zero, "nonzero" otherwise.

Correctness. If $f \equiv 0$ the output is "zero". Suppose $f \ne 0$ and every evaluation is $0$. The hypotheses of Lemma 12 hold: $f$ is nonzero with $d_f \le n^{k_1}$, $s \le n$ and coefficient size at most $n^{k_2}$; $\mathrm{Per}_m$ is nonzero, multilinear, of degree $m$, with coefficients $1$; $|S| > d_f d_p$ by Lemma 13 (v); the sets form an $(N, \log n)$-design. So $\mathrm{Per}_m$ has a division-free circuit over $\mathbb{Q}$ of KI-size at most $n^{k'}$, and by Lemma 3 a list over $\mathbb{R}$ with $s^* \le n^k$ entries that contains `perm ℝ m`, that is, `Computes (perm ℝ m) s*` holds. By Lemma 13 (ii), $m \ge m_0$, so `permanent_over_real` gives `Beyond c m s*`, that is, $m^{c(\log m)^{1/3}} < s^* \le n^k$, against Lemma 13 (i). Hence some evaluation is nonzero and the output is "nonzero".

Time. Step (1) costs $\mathrm{poly}(n, N)$ with Lemma 8, or $\mathrm{poly}(n, 2^l) = 2^{O(N^2/\log n)}$ with Lemma 9. In step (2) the matrix entries are at most $D \le n^{k_1 + 1}$, so by Lemma 4 the $n$ permanents cost $2^m \cdot \mathrm{poly}(n)$ bit operations and the $v_i$ have $O(m\log n) = O(n\log n)$ bits, so Lemma 7 costs $\mathrm{poly}(n)$. Step (2) costs $|S|^l \cdot 2^m \cdot \mathrm{poly}(n)$. By Lemma 13 (vi), with Lemma 9 this is at most $2^{(k_1+2)C_0 m^4 + m + O(\log n)} \le 2^{C_1 m^4}$ for a constant $C_1$ and all large $n$, because $m^4 \ge \log n$ by (iv); by (vii), $2^{C_1 m^4} \le 2^{16C_1 \cdot 2^{4(k/c)^{3/4}(\log n)^{3/4}}} \le 2^{2^{(4(k/c)^{3/4} + 1)(\log n)^{3/4}}}$ once $(\log n)^{3/4} \ge \log(16C_1)$. With Lemma 8 the exponent is $O(m^4\log n)$ and (vii) gives the same form. The total is at most $2^{2^{A(\log n)^{3/4}}}$ with $A := 4(k/c)^{3/4} + 2$ for $n \ge n_0$, after enlarging $n_0$ to absorb lower-order terms. Finally $2^{A(\log n)^{3/4}} = n^{A(\log n)^{-1/4}} = n^{o(1)}$. $\square$

**Lemma 14 (general hardness exponent; classical as a transfer, conditional on the hardness assumed).** Fix $k_1, k_2$ and a real $a > 1$. Let $\{p_N\}$ be a family with $p_N \in \mathbb{Z}[x_1, \ldots, x_N]$ nonzero and multilinear, of coefficient size $N^{O(1)}$, evaluable at integer points of $B$ bits in time $2^{N^{O(1)}}\mathrm{poly}(B)$, such that for some $c > 0$ and $N_0$ every division-free circuit over $\mathbb{Q}$ for $p_N$ has gate count more than $2^{c(\log N)^a}$ for all $N \ge N_0$. Then identity testing for $\mathcal{C}_n$ runs in deterministic time $2^{2^{O((\log n)^{1/a})}}$, where the $O$ depends on $k_1, k_2, c, a$ and the exponents in the evaluation time.

*Proof.* Let $k$ be the constant of Lemma 12, Lemma 2 and Lemma 3 for this family, with $d_p \le N$. Put $\nu(n) := \lceil ((k/c)\log n)^{1/a} \rceil$ and $N := 2^{\nu}$. Then $2^{c(\log N)^a} = 2^{c\nu^a} \ge n^k$, the analogue of Lemma 13 (i), and $N \ge N_0$ for all large $n$. $N \le n$ if and only if $\nu \le \log n$, and $\nu \le ((k/c)\log n)^{1/a} + 1 \le \log n$ for all large $n$ because $1/a < 1$. $2^N > n$ if and only if $N > \log n$, and $N \ge 2^{((k/c)\log n)^{1/a}} > \log n$ for all large $n$ because $((k/c)\log n)^{1/a}$ grows faster than $\log\log n$. Run the algorithm of Theorem 1 with $p_N$ in place of $\mathrm{Per}_m$, $D = d_f d_p \le n^{k_1+1}$ and $S = \{0, \ldots, D\}$; correctness is the same argument with the assumed bound in place of `permanent_over_real`. The time is $|S|^l$, at most $2^{O(N^2)}$ with Lemma 9 and $2^{O(N^2\log n)}$ with Lemma 8, times an evaluation cost $2^{N^{O(1)}}\mathrm{poly}(n)$; with $N = 2^{\nu}$ every factor is $2^{2^{O(\nu)}} = 2^{2^{O((\log n)^{1/a})}}$. $\square$

For the permanent, $N = m^2$ and $2^{c(\log m)^{4/3}} = 2^{c2^{-4/3}(\log N)^{4/3}}$, so $a = 4/3$ and Lemma 14 returns the exponent $3/4$ of Theorem 1. In regime (2) of Theorem 31, hardness $2^{N^\delta}$, the same computation with $N = \lceil ((k/c)\log n)^{1/\delta} \rceil$ gives $|S|^l = 2^{O(N^2)} = 2^{\mathrm{polylog}(n)}$; in regime (1), the choice $N = n^{\epsilon'}$ for small $\epsilon'$ gives $2^{n^\epsilon}$ for every $\epsilon > 0$. Lemma 14 interpolates between the two. OpenAI's bound $\exp(c(\log N)^2/(\log\log N)^2)$ for the permanent (OpenAI, 2026d), which is unformalized, would give $\nu = \Theta((\log n)^{1/2}\log\log n)$ and time $2^{2^{O((\log n)^{1/2}\log\log n)}}$; it has no Lean proof, so we do not state it as a theorem.

**Status of the constants.** $A = 4(k/c)^{3/4} + 2$ depends on $c$, existential in `permanent_over_real`, and on $k$, which collects unstated exponents of Kabanets and Impagliazzo (Lemma 12), of Strassen (Lemma 2) and the class parameters $k_1, k_2$. The threshold $n_0$ depends in addition on $m_0$, for which the Anthropic paper gives no value, through Lemma 13 (ii). The result is asymptotic with no explicit constant, as Theorem 31 is. The Lean development certifies the lower bound only; the transfer, Lemma 12 and Theorem A, is classical and informal, and nobody has formalized it.

**Placement.** Regime (1) of Theorem 31 gives $2^{n^\epsilon}$ for every $\epsilon$; regime (2) gives $2^{\mathrm{polylog}(n)} = 2^{2^{O(\log\log n)}}$. Quasi-polynomial hardness lies between the two hypotheses, and $2^{2^{O((\log n)^{3/4})}}$ lies between the two conclusions: it is $2^{n^{o(1)}}$, so it eventually beats every fixed $2^{n^\epsilon}$, and it is far above $2^{\mathrm{polylog}(n)}$. Kabanets and Impagliazzo note in Section 5.3 that even $2^{\Omega(m)}$ hardness gives only quasi-polynomial time by this method, because "each variable assumes values from some set of size $\mathrm{poly}(n)$, and we need to enumerate all $O(\log n)$-tuples of field elements of bit-size $O(\log n)$ each." Theorem 1 improves on the grid test of Lemma 6, of time $2^{O(n\log n)}$, only when $A(\log n)^{3/4}$ is below $\log n + \log\log n$, roughly when $(\log n)^{1/4} > A$, and $A$ has no value. The exponent is galactic. To the author's knowledge, no deterministic $2^{n^{o(1)}}$ identity test for general polynomial-degree circuits had been stated whose only hypothesis is a kernel-checked claim. The search behind this statement is the one described in Section 1; the hardness-randomness literature after 2019 (Guo, Kumar, Saptharishi and Solomon, 2022; Andrews, 2020) was not searched for an explicit statement from quasi-polynomial hardness, and Section 8 records this limit.

**Rational constants.** Theorem 1 is stated over $\mathbb{Z}$ because Lemma 7 is. It extends to circuits over $\mathbb{Q}$ whose constants have numerators and denominators of at most $n^{k_2}$ bits. Let $W \le 2^{n^{k_2+1}}$ be the product of the denominators of the constants. Every intermediate value at an integer point lies in $\mathbb{Z}[1/W]$, and $f(v) = u/w$ where $w$ divides the least common multiple of the coefficient denominators of $f$; each is at most $2^{n^{k_2}}$ and composed of primes dividing $W$, of which there are at most $\log W$, so $w \le 2^{n^{k_2}\log W}$ and $u$ has polynomially many bits. With $M := W \cdot 2^{B'} + 1$ for $2^{B'} > 2|u|$, $\gcd(M, W) = 1$, reduction $\mathbb{Z}[1/W] \to \mathbb{Z}/M$ is a ring homomorphism, and the circuit evaluated modulo $M$ returns $uw^{-1} \bmod M$, which is $0$ if and only if $u = 0$. The rest of the proof is unchanged.

**Finite fields.** Kabanets and Impagliazzo write: "A version of Theorem 31 for the case of finite fields also holds", without proof in the STOC text. Two steps above are specific to characteristic zero. Corollary B is proved there for $\mathbb{Q}$ only: over a field of characteristic $q$, Theorem A may return a circuit for $(y - p(x))^{q^k} = y^{q^k} - p(x)^{q^k}$, and a $q^k$-th root of $p^{q^k}$ must still be extracted as a circuit. Lemma 12 needs $|S| > d_f d_p$, so over a small field one passes to an extension and the hitting set lives there. Layer (V) supplies the permanent bound in every characteristic $p \ne 2$, with $m_0$ depending on $p$. Andrews (2020) is cited as the known route for low characteristic, which addresses the root-extraction step; its parameters were not re-derived here and its statement was not checked against his text. We do not state a finite-field version.

## 5. Theorem 2: Hilbert's Nullstellensatz over $\mathbb{C}$

**The problem.** An instance of $\mathrm{HN}_{\mathbb{C}}$ is a system $S$ of polynomials $f_1, \ldots, f_s \in \mathbb{Z}[X_1, \ldots, X_n]$, each given in sparse representation as a list of monomials with nonzero integer coefficients and binary exponents; the size $|S|$ is the total bit length. The question is whether $f_1 = \cdots = f_s = 0$ has a solution in $\mathbb{C}^n$. Following Koiran (1996a), Section 1.1, $d$ bounds the degrees, $L$ the coefficient bit sizes, and $\delta$ denotes his total degree of the system, a quantity of polynomial bit size; he notes that degrees at most $2$ and coefficients in $\{-2, \ldots, 2\}$ can be assumed "without loss of generality". $R_S$ is the set of primes $p$ such that $S$ has a solution in $\mathbb{F}_p$, $\pi_S(x) = |R_S \cap \{1, \ldots, x\}|$, and $\pi(x)$ counts the primes up to $x$. Koiran recalls: "It is a folklore result that HN is NP-hard."

**Theorem 2 (conditional on (E)).** (a) $\mathrm{HN}_{\mathbb{C}} \in \mathrm{coRP}^{\mathrm{NP}} \subseteq \Pi_2^p$. (b) $\mathrm{HN}_{\mathbb{C}} \in \mathrm{AM}$.

Part (a) is Theorem 2 of Koiran (1996a) with its hypothesis discharged: "Hilbert's Nullstellensatz is in $\mathrm{RP}^{\mathrm{NP}}$ (and therefore in $\Pi_2$)", read as $\mathrm{coRP}^{\mathrm{NP}}$ by Section 2.6. Part (b) is the statement of the revised version, DIMACS Technical Report 96-27 (Koiran, 1996b), whose abstract reads "In fact, this problem is in AM, the ``Arthur-Merlin'' class" and recalls $\mathrm{NP} \subseteq \mathrm{AM} \subseteq \mathrm{RP}^{\mathrm{NP}} \subseteq \Pi_2$. The journal version does not state AM. Both versions assume GRH.

**5.1 Koiran's chain.** Koiran's method, from his introduction: "The basic idea is to study the satisfiability of (1) in $\mathbb{Z}/p\mathbb{Z}$. If the system is satisfiable modulo $p$ for ``many'' primes $p$ then it is satisfiable in $\mathbb{C}$; otherwise it is not satisfiable." Section 4 opens: "One can take care easily of unsatisfiable systems with the effective Hilbert Nullstellensatz. The case of satisfiable systems is more involved and requires the Generalized Riemann Hypothesis."

**Proposition 1 (unsatisfiable systems; Koiran's Theorem 5; classical).** If $S$ has no solution in $\mathbb{C}$ then $R_S$ is finite and $|R_S| \le d^{O(n)} s(\log s + L)$.

*Proof (Koiran, Section 4.1).* By the Nullstellensatz there are $a \in \mathbb{Z} \setminus \{0\}$ and $g_i \in \mathbb{Z}[X]$ with $a = \sum g_i f_i$; the degree bounds of Kollár (1988) and the size bound $d^{O(n)}s(\log s + L)$ for $a$ of Krick and Pardo (1994) apply. If $p \nmid a$ the identity modulo $p$ shows that $S$ has no solution in $\mathbb{F}_p$, so $R_S$ lies in the at most $\log a$ prime divisors of $a$. $\square$

**Proposition 2 (short algebraic solutions; Koiran's Theorem 7; classical).** There are absolute constants $c_1, c_2$ such that if $S$ has a solution in $\mathbb{C}^n$ then it has one in which each coordinate is a root of a polynomial in $\mathbb{Z}[X]$ of degree at most $2^{(n\log\delta)^{c_1}}$ with coefficients of bit size at most $L \cdot 2^{(n\log\delta)^{c_2}}$.

The proof (Koiran, Section 4.2) projects the solution set to each axis with the quantifier elimination bounds of Fichtas, Galligo and Morgenstern (1990) and reduces to the zero-dimensional case by induction on $n$.

**Proposition 3 (primitive element; Koiran's Theorem 4; classical).** Let $x_1, \ldots, x_n$ be algebraic numbers, each a root of a polynomial in $\mathbb{Z}[X]$ of degree at most $d'$ with coefficients of size at most $L'$. There are a primitive element $r$ of $\mathbb{Q}(x_1, \ldots, x_n)$, root of an irreducible $B \in \mathbb{Z}[X]$ of degree at most $d'^n$ with coefficients of size at most $L' \cdot d'^{\,n^{O(1)}}$, integers $a_i$ with $\log a_i \le L' \cdot d'^{\,n^{O(1)}}$, and $Q_i \in \mathbb{Z}[X]$ with $x_i = Q_i(r)/a_i$.

The proof iterates the resultant construction of Canny (1988) and Loos (1982) and bounds the irreducible factor with Mignotte (1982). With Proposition 2, $\deg B \le 2^{n(n\log\delta)^{c_1}}$: the field $K = \mathbb{Q}(r) = \mathbb{Q}[X]/(B)$ has degree exponential in $|S|$, and its Galois closure is in general not abelian over $\mathbb{Q}$.

**Proposition 4 (solutions modulo $p$ from roots of $B$; Koiran's Lemma 3; classical).** With $r, B, Q_i$ as in Proposition 3 and $a = \prod a_i$, if $B$ has a root in $\mathbb{F}_p$ and $p \nmid a$, then $S$ has a solution in $\mathbb{F}_p$.

*Proof (Koiran).* $g_i(X) = a^{d_i} f_i(Q_1(X)/a, \ldots, Q_n(X)/a) \in \mathbb{Z}[X]$ vanishes at $r$, so $B \mid g_i$ in $\mathbb{Q}[X]$ and, $B$ being primitive, in $\mathbb{Z}[X]$ by Gauss's lemma. Reducing $g_i = BA_i$ modulo $p$, a root $x_0$ of $B$ in $\mathbb{F}_p$ gives the solution $(Q_1(x_0)/a, \ldots, Q_n(x_0)/a)$. $\square$

**Proposition 5 (primes with roots; Koiran's Theorem 9; conditional on the Riemann hypothesis for $\zeta_K$, $K = \mathbb{Q}[X]/(f)$).** Let $f \in \mathbb{Z}[X]$ be monic and irreducible of degree $\nu$ with discriminant $\Delta$, let $W(p)$ be the number of roots of $f$ in $\mathbb{F}_p$, and let $S_f(x) = \sum'_{p \le x}(1 - W(p))$, the sum over primes $p \le x$ not dividing $\Delta$. Then $|S_f(x)| = O(x^{1/2}\log(|\Delta| x^{\nu}))$ for $x \ge 2$, with an absolute implied constant.

Koiran states: "Theorem 9. $|S(x)| = O(x^{1/2}\log(\Delta x^n))$. This result relies on GRH through an effective version of the Chebotarev density theorem (Lagarias and Odlyzko, 1977) (in fact, only the effective prime ideal theorem is used)." He attributes it to Adleman and Odlyzko (1983, proof of Lemma 3) and Weinberger (1984). Lemma 15 gives the proof and identifies the hypothesis; the monic assumption is discussed there.

**Proposition 6 (density of primes with a root; Koiran's Corollary 1; same hypothesis as Proposition 5).** Let $\pi_f(x)$ be the number of primes $p \le x$ such that $f$ has a root in $\mathbb{F}_p$. There is an absolute constant $c$ with $\pi_f(x) \ge \frac{1}{\nu}\left[\pi(x) - \log|\Delta| - c\,x^{1/2}\log(|\Delta|x^{\nu})\right]$.

*Proof (Koiran).* For $p \nmid \Delta$, $f$ modulo $p$ is nonzero of degree $\nu$, so $W(p) \le \nu\, r_f(p)$ with $r_f(p) \in \{0, 1\}$ the indicator of a root. Hence $\pi_f(x) \ge \frac{1}{\nu}\sum'_{p \le x} W(p) = \frac{1}{\nu}[\sum'_{p \le x} 1 - S_f(x)]$, and $\sum'_{p \le x} 1 \ge \pi(x) - \log|\Delta|$ because $\Delta$ has at most $\log|\Delta|$ prime factors. $\square$

**Proposition 7 (the density gap; Koiran's Theorem 8 and Theorem 1; conditional through Proposition 5 only).** There are absolute constants $c_1, c_2, c_3$ such that, with $A := d^{c_1 n}s(\log s + L)$ and $x_0 := L \cdot 2^{c_2(n\log\delta)^{c_3}}$: if $S$ is unsatisfiable over $\mathbb{C}$ then $\pi_S(x_0) \le A$; if $S$ is satisfiable then $\pi_S(x_0) \ge B := 8A(\log A + 3)$. Here $\log x_0$ is polynomial in $|S|$.

*Proof (Koiran, Sections 2 and 4.2).* The unsatisfiable case is Proposition 1. For the satisfiable case, Propositions 2 and 3 give $B$ of degree $D_S \le L \cdot 2^{(n\log\delta)^{c_4}}$ whose discriminant has bit size polynomial in $\deg B$ and its coefficient size; Propositions 4 and 6 applied to $B$ give $\pi_S(x) \ge \pi_B(x) - \log a \ge \pi(x)/D_S - E_S\,x^{1/2}\log(xD'_S)$ with $D'_S$ of polynomial bit size and $E_S \le c_6 n$; this is Koiran's Theorem 8, whose second term reads "$c_6 n x^{1/2}\log(\cdot)$" with the argument of the logarithm garbled in our copy. Since $\pi(x) \sim x/\ln x$, taking $c_2, c_3$ large makes $\pi(x_0)/D_S$ exceed the subtracted terms and $B$. $\square$

**Proposition 8 (the $\mathrm{coRP}^{\mathrm{NP}}$ protocol; Koiran's Theorem 2; classical given Proposition 7).** If Proposition 7 holds then $\mathrm{HN}_{\mathbb{C}} \in \mathrm{coRP}^{\mathrm{NP}} \subseteq \Pi_2^p$.

*Proof (Koiran, Section 2).* Let $E = R_S \cap \{1, \ldots, x_0\}$, encoded with $k = O(\log x_0)$ bits per element. Membership in $E$ is in NP: a primality certificate (Pratt, 1975) and a solution of $S$ in $\mathbb{F}_p$. Sipser's hashing lemma (Sipser, 1983) gives, for linear hash functions $h_1, \ldots, h_m : \{0,1\}^k \to \{0,1\}^m$, a predicate $\mathrm{Hash}(E, m)$ that holds for some tuple if $|E| \le 2^{m-2}$ and for no tuple if $|E| \ge m2^m$; its negation, "for every tuple there are $x, x_1, \ldots, x_m \in E$ with $h_i(x) = h_i(x_i)$ and $x \ne x_i$ for all $i$", is a $\Pi_2^p$ predicate once the NP membership tests are merged into the existential block. Choose $m$ with $A \le 2^{m-2} < 2A$; then $m \le \log A + 3$ and $m2^m \le B$. By Proposition 7, $S$ is satisfiable if and only if $\neg\mathrm{Hash}(E, m)$, so $\mathrm{HN}_{\mathbb{C}} \in \Pi_2^p$. For the randomized version, draw the tuple at random and ask the NP oracle for a collision. If $S$ is satisfiable, $|E| \ge B \ge m2^m$ and every tuple has a collision, so the machine accepts. If $S$ is unsatisfiable, $|E| \le A \le 2^{m-2}$ and Sipser's lemma bounds the collision probability by $1/2$. This is $\mathrm{coRP}^{\mathrm{NP}}$; Lemma 11 gives $\Pi_2^p$. $\square$

**Proposition 9 (the AM protocol; Goldwasser and Sipser 1986; classical given Proposition 7).** If Proposition 7 holds then $\mathrm{HN}_{\mathbb{C}} \in \mathrm{AM}$.

*Proof.* The set lower bound protocol (Goldwasser and Sipser, 1986; Babai and Moran, 1988; Arora and Barak, 2009, Chapter 8) is a two-message public-coin protocol for "$|E| \ge K$ versus $|E| \le K/2$", for any $E \subseteq \{0,1\}^k$ with NP membership and any $K$ in binary: Arthur sends a random pairwise independent hash function $h : \{0,1\}^k \to \{0,1\}^{m'}$ with $2^{m'}$ of the order of $K$ and a random target $y$; Merlin answers with $x$ and a certificate that $x \in E$; Arthur accepts if the certificate is valid and $h(x) = y$. Amplification separates the two acceptance probabilities to $2/3$ and $1/3$. Apply it to $E = R_S \cap \{1, \ldots, x_0\}$ and $K = B$: by Proposition 7, $|E| \ge B$ for satisfiable systems and $|E| \le A \le B/24$ for unsatisfiable ones. $\square$

We read the DIMACS report's abstract only; Proposition 9 is a reconstruction of its claim from Proposition 7 and the standard protocol.

**5.2 Where the hypothesis enters.**

**Lemma 15 (GRH enters only in Proposition 5; classical).** (a) Propositions 1 to 4 and 6 to 9 hold without any Riemann hypothesis; in Koiran's chain the generalized Riemann hypothesis is used in Proposition 5 and nowhere else. (b) Proposition 5 for a monic irreducible $f$ follows from the effective prime ideal theorem for $K = \mathbb{Q}[X]/(f)$, Theorem C below, under the Riemann hypothesis for $\zeta_K$ and for $\zeta_{\mathbb{Q}}$.

**Theorem C (effective prime ideal theorem; Lagarias and Odlyzko 1977; classical, conditional on its hypothesis).** Let $K$ be a number field of degree $\nu$ and discriminant $d_K$, let $\pi_K(x)$ be the number of prime ideals of $O_K$ of norm at most $x$, and let $\mathrm{Li}(x) = \int_2^x dt/\ln t$. If every zero of $\zeta_K$ in $0 < \mathrm{Re}\,s < 1$ has real part $1/2$, then there is an absolute constant $c_1$ such that $|\pi_K(x) - \mathrm{Li}(x)| \le c_1 x^{1/2}\log(|d_K|x^{\nu})$ for all $x \ge 2$.

This is the case of a trivial extension, $L = K$ and $C = G = \{1\}$, of the effective Chebotarev theorem under GRH of Lagarias and Odlyzko (1977), whose error term for a Galois extension $L/K$ is $c_1(|C|/|G|)x^{1/2}\log(|d_L|x^{n_L}) + c_2\log|d_L|$ under the hypothesis that $\zeta_L$ has no zero in the critical strip off the line $\mathrm{Re}\,s = 1/2$; the term $c_2\log|d_L|$ is at most $c_2 x^{1/2}\log(|d_L|x^{n_L})$ and is absorbed in $c_1$. The statement of the effective prime ideal theorem is taken from Serre (1981, Section 2.4, Théorème 4) and from Koiran's description; the 1977 paper was not consulted, so its theorem number and the exact wording of its hypothesis are not cited here.

*Proof of Lemma 15.* (a) The proofs of Propositions 1 to 4 rest on Kollár, Krick and Pardo, Fichtas, Galligo and Morgenstern, Canny, Loos and Mignotte, none conditional. Proposition 6 uses Proposition 5 and the count of prime factors of $\Delta$; Proposition 7 uses Propositions 1 to 4 and 6 and the prime number theorem; Propositions 8 and 9 use Proposition 7, Pratt's certificates, Sipser's lemma and the Goldwasser–Sipser protocol. Koiran marks the hypothesis at exactly one place, the sentence after Theorem 9, and his introduction points there: "We need a certain result on the roots of univariate polynomials which is established in Section 5. Its proof requires the Generalized Riemann Hypothesis (GRH)."

(b) Let $f$ be monic and irreducible of degree $\nu$, $\theta$ a root, $K = \mathbb{Q}(\theta)$, so $[K:\mathbb{Q}] = \nu$, $\mathbb{Z}[\theta] \subseteq O_K$ and $\Delta = [O_K : \mathbb{Z}[\theta]]^2 d_K$ (Neukirch, 1999, Chapter I, Section 2); in particular $|d_K| \le |\Delta|$. Let $p \nmid \Delta$. Then $p$ does not divide the index, and the Dedekind–Kummer theorem (Neukirch, 1999, Chapter I, Section 8; Marcus, 1977, Chapter 3, Theorem 27) says that if $f \equiv \prod_j \bar g_j^{e_j}$ modulo $p$ with the $\bar g_j$ distinct and irreducible over $\mathbb{F}_p$, then $pO_K = \prod_j P_j^{e_j}$ with distinct primes $P_j$ of norm $p^{\deg\bar g_j}$. Since $p \nmid \Delta$, $f$ modulo $p$ is separable, every $e_j = 1$, and the primes above $p$ of residue degree one correspond to the linear factors of $f$ modulo $p$, that is, to the roots of $f$ in $\mathbb{F}_p$. So $W(p) = W_1(p)$, the number of degree-one primes above $p$, for every $p \nmid \Delta$.

Split $\pi_K(x) = \sum_{p \le x} W_1(p) + \pi_K^{\ge 2}(x)$, where $\pi_K^{\ge 2}(x)$ counts primes of residue degree at least $2$ and norm at most $x$; such a prime lies above a rational $p \le x^{1/2}$, and at most $\nu$ primes lie above any $p$, so $\pi_K^{\ge 2}(x) \le \nu\,\pi(x^{1/2}) \le \nu x^{1/2}$. Next, $\sum'_{p \le x} W(p) = \sum_{p \le x} W_1(p) - \sum_{p \le x,\,p \mid \Delta} W_1(p)$, the subtracted sum lying between $0$ and $\nu\log|\Delta|$, and $\sum'_{p \le x} 1$ lies between $\pi(x) - \log|\Delta|$ and $\pi(x)$. Therefore

$S_f(x) = [\pi(x) - \pi_K(x)] + \pi_K^{\ge 2}(x) + \sum_{p \le x,\,p \mid \Delta} W_1(p) - \#\{p \le x : p \mid \Delta\}$,

and $|S_f(x)| \le |\pi(x) - \mathrm{Li}(x)| + |\pi_K(x) - \mathrm{Li}(x)| + \nu x^{1/2} + \nu\log|\Delta| + \log|\Delta|$. Theorem C with $K = \mathbb{Q}$ gives $|\pi(x) - \mathrm{Li}(x)| \le c_1 x^{1/2}\log x$, and with $K$ it gives $|\pi_K(x) - \mathrm{Li}(x)| \le c_1 x^{1/2}\log(|d_K|x^{\nu}) \le c_1 x^{1/2}\log(|\Delta|x^{\nu})$. For $x \ge 2$, $\nu \le \log(x^{\nu})$ and $\log|\Delta| \le x^{1/2}\log(|\Delta|x^{\nu})$, so every term is at most a constant times $x^{1/2}\log(|\Delta|x^{\nu})$. $\square$

Two remarks. The hypothesis for $\zeta_{\mathbb{Q}}$ is included in "for every number field", and is anyway implied by the hypothesis for $\zeta_K$ because $\zeta_K/\zeta_{\mathbb{Q}}$ is entire by the Aramata–Brauer theorem. Koiran's Theorem 4 does not say that $B$ is monic: if $f$ has leading coefficient $a_f > 1$, apply (b) to $f^*(X) = a_f^{\nu-1}f(X/a_f)$, which is monic, defines the same field, has discriminant $a_f^{(\nu-1)(\nu-2)}\Delta$, and for $p \nmid a_f$ has the same number of roots in $\mathbb{F}_p$ as $f$; the at most $\log a_f$ primes dividing $a_f$ and not $\Delta$ change $S_f$ by at most $\nu$ each, so Proposition 5 holds with $|\Delta|$ replaced by $|a_f\Delta|$ and an additive $\nu\log a_f$, both of polynomial bit size and absorbed in Proposition 7 by the choice of $c_2, c_3$, which Koiran leaves implicit.

**Lemma 16 (the Lean statement is the hypothesis of Theorem C; statement fidelity of (E)).** Let $K$ be a number field. (a) If $Z_1, Z_2 : \mathbb{C} \to \mathbb{C}$ both satisfy `IsDedekindZeta K`, then $Z_1 = Z_2$ on $\mathbb{C} \setminus \{1\}$. (b) The classical $\zeta_K$, continued to $\mathbb{C} \setminus \{1\}$, satisfies `IsDedekindZeta K`, provided `NumberField.dedekindZeta K s` is the series $\sum_{\mathfrak{a}} N(\mathfrak{a})^{-s}$ for $\mathrm{Re}\,s > 1$, as the comparator file's docstring asserts. (c) Consequently `ExtendedRiemannHypothesis K` holds if and only if every zero of $\zeta_K$ with $0 < \mathrm{Re}\,s < 1$ has real part $1/2$, the hypothesis of Theorem C for $K$.

*Proof.* (a) $h = Z_1 - Z_2$ is complex-differentiable on $U = \mathbb{C} \setminus \{1\}$, an open set that is connected because any two of its points are joined by a path avoiding $1$, and $h$ vanishes on the nonempty open set $\{\mathrm{Re}\,s > 1\} \subseteq U$. By the identity theorem, a holomorphic function on a connected open set that vanishes on a nonempty open subset vanishes identically, so $h = 0$ on $U$. (b) Hecke (1917) proved that $\zeta_K$ extends to a meromorphic function on $\mathbb{C}$ whose only pole is a simple pole at $s = 1$ (Neukirch, 1999, Chapter VII, Section 5); its restriction to $U$ is holomorphic and agrees with the series on $\mathrm{Re}\,s > 1$. (c) By (a) and (b) the only $Z$ with `IsDedekindZeta K Z` is $\zeta_K$ on $U$, which contains the open strip, so the predicate says that every zero of $\zeta_K$ in the strip lies on the line. The value at $s = 1$ plays no role. $\square$

Part (b) matters: a statement "for every $Z$ with property $P$, ..." is vacuous when no $Z$ has $P$, and Hecke's theorem rules this out independently of the Lean development. The identification of Mathlib's `NumberField.dedekindZeta` with the Dedekind series is a definition a human review of (E) must confirm; we take the docstring at its word and mark the dependence.

**Proof of Theorem 2.** Assume (E): `extended_riemann_hypothesis K` for every `K : Type*` with `[Field K] [NumberField K]`. Every finite extension of $\mathbb{Q}$, in particular $\mathbb{Q}[X]/(B)$ for every irreducible $B$ produced by Proposition 3, and $\mathbb{Q}$ itself, is a number field in Mathlib's sense. By Lemma 16 (c) the hypothesis of Theorem C holds for every such $K$. By Lemma 15 (b) and the remark on leading coefficients, Proposition 5 holds for every irreducible $B$ with no hypothesis, and by Lemma 15 (a) nothing else in the chain was conditional. Propositions 6 and 7 follow; Proposition 8 gives (a) and Proposition 9 gives (b). $\square$

Nothing else in Koiran's argument changes. Alderliefste (2026) needs a zero-free half-plane with explicit dependence on $K$; (E) gives the full hypothesis, so Theorem C is used as written.

**5.3 Consequences.**

**Corollary 1 (conditional on (E)).** (a) $\mathrm{HN}_{\mathbb{C}} \in \Pi_2^p \subseteq \mathrm{PH}$. (b) $\mathrm{HN}_{\mathbb{C}}$ is not coNP-hard under polynomial-time many-one reductions unless $\mathrm{PH} = \Sigma_2^p$. (c) $\mathrm{HN}_{\mathbb{C}}$ is an NP-hard problem in AM.

*Proof.* (a) is Theorem 2 (a). (b) AM is closed under polynomial-time many-one reductions, so coNP-hardness and Theorem 2 (b) give $\mathrm{coNP} \subseteq \mathrm{AM}$, and Boppana, Håstad and Zachos (1987) give $\mathrm{PH} = \Sigma_2^p$. (c) is the folklore reduction recalled by Koiran. $\square$

The bounds known without hypotheses were PSPACE in 1996 and, since February 2026, the counting hierarchy (Andrews, Garg and Schost, 2026). Since $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{PP}}$ (Toda, 1991) and $\mathrm{P}^{\mathrm{PP}}$ lies in the counting hierarchy, Corollary 1 (a) is a smaller class than the best unconditional bound.

**Corollary 2 (conditional on (E) and on the hypothesis of Miltersen and Vinodchandran 2005).** If some language in $\mathrm{NE} \cap \mathrm{coNE}$ requires nondeterministic circuits of size $2^{\Omega(n)}$, then $\mathrm{HN}_{\mathbb{C}} \in \mathrm{NP}$.

*Proof.* Under that hypothesis $\mathrm{AM} = \mathrm{NP}$ (Miltersen and Vinodchandran, 2005); apply Theorem 2 (b). $\square$

**Corollary 3 (Bürgisser's theorem; conditional on (E); reading of the source stated).** Bürgisser (2000) proved that if $\mathrm{VP}_{\mathbb{C}} = \mathrm{VNP}_{\mathbb{C}}$ then the nonuniform versions of NC and PH coincide and PH collapses to its second level, assuming in characteristic zero a generalized Riemann hypothesis; Anthropic's paper reads it as the Dedekind one: "if $\mathrm{NP} \not\subseteq \mathrm{P}/\mathrm{poly}$, then $\mathrm{VP} \ne \mathrm{VNP}$ over $\mathbb{C}$, provided that the Riemann hypothesis for Dedekind zeta functions holds [Bür00b]". GRH enters through the same prime-density estimate, to replace complex constants by residues modulo a prime of polynomial bit length. Under (E) the implication is unconditional; under (V) its antecedent is false, so it holds vacuously, and its contrapositive now has a known conclusion. The TCS text of Bürgisser (2000) is cited through its DMTCS companion of 1999, through a review and through Anthropic's citation; the TCS text was paywalled, and its theorem number and the wording of its hypothesis were not checked against it. Koiran and Perifel (2011) is cited as the journal version of arXiv 0710.0360; they prove $\mathrm{VP}_{nb} = \mathrm{VNP}_{nb} \Leftrightarrow \mathrm{VP} = \mathrm{VNP}$ under a GRH in characteristic zero, and which Riemann hypothesis their proof uses was not checked, so the next sentence is conditional. If that GRH is the Dedekind one, as in Bürgisser, then under (E) and (V) the permanent has no polynomial-size circuits over $\mathbb{C}$ even with unbounded intermediate degrees.

## 6. What is not new

Three other consequences discussed in December 2026 are already written, or already refuted. Strongly polynomial solution of discounted Markov decision processes with real data, and of multichain average-reward processes through Blackwell-optimal policies, is stated in OpenAI's linear programming preprint (Theorem 11 and Section 9.2), which cites Ye (2011), Hansen, Miltersen and Zwick, and Post and Ye as the bounds it surpasses (OpenAI, 2026e). The refutation of Strassen's asymptotic rank conjecture for tight tensors is stated in OpenAI's matrix multiplication preprint, Section 2.4 (OpenAI, 2026f). An observation in the author's working notes, that the new counting algorithms would give no $2^{o(v)}$ algorithm for Hamiltonian cycle, was refuted on 3 December by Koana, Kumabe and Nederlof (2026), who also refute the Set Cover Conjecture, and independently by Ajaykrishnan, Lokshtanov, Saurabh and Xue (2026). The equality of the exponents of matrix multiplication, inversion and determinant is textbook material (Bürgisser, Clausen and Shokrollahi, 1997, Chapter 16); substituting $\omega = 9/4$ into it is no new theorem.

Nor is anything in Sections 2 or 5.1 new: Lemmas 1 to 12, Theorem A, Corollary B and Propositions 1 to 9 restate published results. The contributions of this paper are Lemmas 13 and 14, the audit of Lemma 15, the fidelity analysis of Lemma 16, and the trust layer on each statement.

## 7. Related work

**Derandomization of identity testing.** Kabanets and Impagliazzo (2003, 2004) established the two-way connection between identity testing and arithmetic lower bounds; Theorem 1 uses their Theorem 31 direction. Agrawal (2005) proposed obtaining lower bounds from explicit pseudorandom generators for identity testing and conjectured a specific generator. Dvir, Shpilka and Yehudayoff (2009) gave hardness-randomness tradeoffs for bounded-depth circuits, where the factoring step is replaced by a depth-preserving argument; Chou, Kumar and Solomon (2018) weakened the hardness needed for bounded depth. Guo, Kumar, Saptharishi and Solomon (2022) showed that a hard polynomial in a constant number of variables gives polynomial-time identity testing, a different regime from the one here. Andrews (2020) treated low characteristic. Unconditional deterministic tests exist for restricted models, among them depth-three circuits with bounded top fan-in (Kayal and Saraf, 2009) and read-once oblivious algebraic branching programs (Forbes and Shpilka, 2013); the surveys of Saxena (2009, 2014) and Shpilka and Yehudayoff (2010) cover the field to their dates. For general polynomial-degree circuits no unconditional deterministic test faster than Lemma 6 is known to the author, and by the other direction of Kabanets and Impagliazzo one would imply circuit lower bounds. Theorem 1 is such a test, with a kernel-checked lower bound as its hypothesis.

**GRH in complexity theory.** Koiran (1996a, 1996b) placed $\mathrm{HN}_{\mathbb{C}}$ in $\mathrm{coRP}^{\mathrm{NP}}$ and AM under GRH; Koiran (1997) placed the dimension of complex algebraic sets in AM under the same hypothesis. Bürgisser (1999, 2000) used the same prime-density estimate to connect Valiant's and Cook's hypotheses. Rojas (2003) replaced GRH by two weaker hypotheses on Dedekind zeta functions and obtained AM; Rojas and Zhu (2018) obtained $\mathrm{P}^{\mathrm{NP}^{\mathrm{NP}}}$ for dimension computation under weaker hypotheses. Alderliefste (2026) derived $\mathrm{HN} \in \mathrm{AM}$ from a uniform zero-free half-plane. Andrews, Garg and Schost (2026) gave the counting hierarchy bound without hypotheses. The ledger `assuming-rh` (RiskAverseTech, 2026) classifies 715 conditional results by the family of $L$-functions their hypothesis concerns; its entries are machine-classified and none is marked human-checked [S].

**The 2026 releases.** Anthropic (2026a, 2026b) published the Lean development for the permanent bound; OpenAI (2026d) published an unformalized stronger bound; OpenAI (2026a, 2026b, 2026c) published the Dedekind claim with its comparator statement and catalogue; Alpöge with Claude (2026) proved RH and the Dirichlet GRH, certified by the Lean FRO and the Mathlib Initiative (Lean community, 2026; Rubinstein, 2026); Sutherland (2026) replayed the OpenAI development. Chukhin, Gajulapalli, Golovnev and Mihajlin (2026) proved, in the other direction of Kabanets and Impagliazzo, that low-degree identity testing implies either Boolean lower bounds for NE or a constant-free algebraic separation. That report, ECCC TR26-313, is cited by its number; its text was not read and its title is not reproduced here.

## 8. Discussion

**Why record galactic results.** Theorem 1 beats the grid test only when $(\log n)^{1/4}$ exceeds a constant with no value, and Theorem 2 changes the class of a problem whose known algorithms are already impractical. Both are worth recording. The hypotheses of two classical conditional theorems have been discharged by kernel-checked objects while the literature still lists the theorems as conditional; a reader of Koiran or of Kabanets and Impagliazzo in 2027 should find the discharge written down with its exact dependence. Theorem 31 of Kabanets and Impagliazzo is usually quoted in its two extreme regimes, and the quasi-polynomial regime that the permanent bound provides had not been computed; Lemma 14 fixes the general rule. And the audit of Lemmas 15 and 16 is the work the 2026 situation demands: before saying that a Lean theorem discharges a hypothesis one has to find the hypothesis in the proof and match it, quantifier by quantifier, with the formal statement.

**A route closes.** The other direction of Kabanets and Impagliazzo says that nondeterministic subexponential identity testing implies that NEXP has no polynomial-size Boolean circuits or that the permanent has no polynomial-size arithmetic circuits. Under (V) the second disjunct is true, so that implication, and every disjunction of the same shape such as the one of Chukhin, Gajulapalli, Golovnev and Mihajlin (2026), resolves on the algebraic side and says nothing about Boolean circuits. Derandomizing identity testing is no longer a known path to Boolean lower bounds. This is an observation, not a theorem.

**Verification debt.** Theorem 1 is as trustworthy as `permanent_over_real` and Lemmas 2 and 12; Theorem 2 is as trustworthy as `extended_riemann_hypothesis`, Koiran's chain and Theorem C. The classical parts have been refereed; the 2026 parts have been kernel-checked and not refereed. In the framework of Celik and Al-Hashimi (2026), the debt sits with the two developments, and this paper transfers it to two new statements without reducing it. A human review of (V) would have to check that `Computes` is the intended circuit model (a list model with unweighted constants, Section 2.1), that `perm` and `Beyond` are the permanent and the stated bound, that the quantifier order of `permanent_over_real` is that of Theorem L.1, and that the build with Lean 4.33.1 and the named Mathlib commit reproduces with the three standard axioms only. A human review of (E) would have to check that `NumberField.dedekindZeta` is the Dedekind series (Lemma 16 (b)), that `IsDedekindZeta` and `ExtendedRiemannHypothesis` say what Lemma 16 proves they say, that the modules declare no further axioms, and that Sutherland's kernel replay reproduces. The informal texts, 60 pages of appendices and a 145-page manuscript, explain the proofs; the kernel does not read them. Neither review has been done.

**Risks.** If (V) fails under human review, through an error or a mismatch between `Statement.lean` and the informal theorem, Theorem 1 reverts to its classical conditional form. If (E) fails, Theorem 2 reverts to Koiran's form, conditional on GRH, or to Alderliefste's form, conditional on a zero-free half-plane that rests on unrefereed October preprints. The comparator file quoted in Section 3 is short and direct, which lowers the fidelity risk of (E); the remaining risk lies in the unreviewed modules, and OpenAI withdrew three manuscripts in October for a sign error. For (V), fidelity was judged by AI readers only. The novelty is fragile: six "after ETH" papers appeared in ten days in November, and an explicit identity-testing bound can appear from other authors within weeks. The author intends to post this paper on ECCC first. Sources not read: the journal version of Kabanets and Impagliazzo (2004), the TCS text of Bürgisser (2000), the 1977 paper of Lagarias and Odlyzko, the body of the DIMACS report, the preprints of Hu and of Cureton and Thorner, and the report of Chukhin, Gajulapalli, Golovnev and Mihajlin; each is cited by its bibliographic data and through the secondary sources named at its point of use. Sources cited for a result whose statement was not checked against their text: Andrews (2020) and Koiran and Perifel (2011). The search for prior statements of Theorems 1 and 2 covered the venues listed in Section 1; the hardness-randomness literature after 2019 was not searched for an explicit bound from quasi-polynomial hardness.

## 9. Data, code and AI declaration

Sources read on 13 December 2026: `Statement.lean`, `Challenge.lean` and `paper.pdf` in `anthropics/formal-math/vp-vnp`; `lean/docs/384.md`, `lean/formalization.yaml` (v0.4) and the comparator files `ExtendedRiemannHypothesis.lean` and `HeckeArtin.lean` in `openai/math`; the STOC 2003 extended abstract of Kabanets and Impagliazzo (copy at cs.montana.edu); Koiran's 1996 article (copy at cs.uwaterloo.ca); the DIMACS TR 96-27 abstract page; and the Hexagon abstract page of Alderliefste (2026). PDF text was extracted with `pdftotext`; where the extraction dropped mathematical symbols inside a quotation, the symbols were restored from the surrounding text and the quotation says so. The parameter computations of Lemmas 13 and 14 are reproducible by hand from the stated lemmas; no code was written.

Data and code availability. This paper, in English and in Spanish, is in the public repository https://github.com/luisrodolfomx/najera-aimath, folder `02-pit-hn-corollaries`, and is linked from the academic page https://luisrodolfo.com/investigacion.html.

The author used Claude (Anthropic) to search the literature, extract and compare texts, and draft this paper. The author checked the quotations against the sources listed above and is responsible for every statement.

## References

Adleman, L. M., & Odlyzko, A. M. (1983). Irreducibility testing and factorization of polynomials. Mathematics of Computation, 41, 699-709.

Agrawal, M. (2005). Proving lower bounds via pseudo-random generators. In Proceedings of FSTTCS 2005, Lecture Notes in Computer Science 3821 (pp. 92-105). Springer.

Ajaykrishnan, E. S., Lokshtanov, D., Saurabh, S., & Xue, J. (2026). After ETH: directed Hamiltonicity in subexponential time. arXiv:2612.06420, 3 December 2026.

Alderliefste, F. (2026). Hilbert's Nullstellensatz is in AM from a zero-free half-plane of Dedekind zeta functions, after Koiran. Hexagon, hexagon:2611.01018, v1 25 November 2026, v2 2 December 2026. Labelled "Primarily AI-generated text". https://hexagonmath.org/2611.01018v2 (accessed 13 December 2026).

Alpöge, L., with Claude (2026). Lean archives of the proofs of the Riemann hypothesis and of the generalized Riemann hypothesis for Dirichlet L-functions, 20 and 25 November 2026, and forty-one statement-only files, 7 December 2026. As described in Rubinstein (2026) and Lean community (2026).

Andrews, R. (2020). Algebraic hardness versus randomness in low characteristic. In Proceedings of the 35th Computational Complexity Conference (CCC 2020), LIPIcs 169, 37:1-37:32.

Andrews, R., Garg, A., & Schost, É. (2026). Hilbert's Nullstellensatz is in the counting hierarchy. arXiv:2602.17904, 20 February 2026.

Anthropic (2026a). VP ≠ VNP over every field. Paper by "Claude", repository `anthropics/formal-math`, folder `vp-vnp`, 23 November 2026. https://github.com/anthropics/formal-math/tree/main/vp-vnp (accessed 13 December 2026).

Anthropic (2026b). formal-math: machine-checked Lean 4 formalizations published by Anthropic. GitHub repository, commit 6bb031d7, 2 December 2026. https://github.com/anthropics/formal-math (accessed 13 December 2026).

Arora, S., & Barak, B. (2009). Computational Complexity: A Modern Approach. Cambridge University Press.

Babai, L. (1985). Trading group theory for randomness. In Proceedings of the 17th ACM Symposium on Theory of Computing (STOC 1985), 421-429.

Babai, L., & Moran, S. (1988). Arthur-Merlin games: a randomized proof system, and a hierarchy of complexity classes. Journal of Computer and System Sciences, 36(2), 254-276.

Boppana, R. B., Håstad, J., & Zachos, S. (1987). Does co-NP have short interactive proofs? Information Processing Letters, 25(2), 127-132.

Bürgisser, P. (1999). On the structure of Valiant's complexity classes. Discrete Mathematics and Theoretical Computer Science, 3(3), 73-94. DOI 10.46298/dmtcs.260.

Bürgisser, P. (2000). Cook's versus Valiant's hypothesis. Theoretical Computer Science, 235(1), 71-88.

Bürgisser, P., Clausen, M., & Shokrollahi, M. A. (1997). Algebraic Complexity Theory. Grundlehren der mathematischen Wissenschaften 315. Springer.

Canny, J. (1988). Some algebraic and geometric computations in PSPACE. In Proceedings of the 20th ACM Symposium on Theory of Computing (STOC 1988), 460-467.

Celik, A., & Al-Hashimi, B. M. (2026). Managing verification debt: a framework for responsible human–AI research partnerships. arXiv:2611.29434, 22 November 2026.

Chou, C.-N., Kumar, M., & Solomon, N. (2018). Hardness vs randomness for bounded depth arithmetic circuits. In Proceedings of the 33rd Computational Complexity Conference (CCC 2018), LIPIcs 102, 13:1-13:17.

Chukhin, N., Gajulapalli, K., Golovnev, A., & Mihajlin, I. (2026). ECCC Technical Report TR26-313, November 2026. Cited by report number; the report was not read and its title is not reproduced.

DeMillo, R. A., & Lipton, R. J. (1978). A probabilistic remark on algebraic program testing. Information Processing Letters, 7(4), 193-195.

Dvir, Z., Shpilka, A., & Yehudayoff, A. (2009). Hardness-randomness tradeoffs for bounded depth arithmetic circuits. SIAM Journal on Computing, 39(4), 1279-1293.

Fichtas, N., Galligo, A., & Morgenstern, J. (1990). Precise sequential and parallel complexity bounds for quantifier elimination over algebraically closed fields. Journal of Pure and Applied Algebra, 67, 1-14.

Forbes, M. A., & Shpilka, A. (2013). Quasipolynomial-time identity testing of non-commutative and read-once oblivious algebraic branching programs. In Proceedings of the 54th IEEE Symposium on Foundations of Computer Science (FOCS 2013), 243-252.

Fürer, M., Goldreich, O., Mansour, Y., Sipser, M., & Zachos, S. (1989). On completeness and soundness in interactive proof systems. In S. Micali (Ed.), Randomness and Computation, Advances in Computing Research 5 (pp. 429-442). JAI Press.

Goldwasser, S., & Sipser, M. (1986). Private coins versus public coins in interactive proof systems. In Proceedings of the 18th ACM Symposium on Theory of Computing (STOC 1986), 59-68.

Guo, Z., Kumar, M., Saptharishi, R., & Solomon, N. (2022). Derandomization from algebraic hardness. SIAM Journal on Computing, 51(2). Conference version: Derandomization from algebraic hardness: treading the borders, FOCS 2019.

Hecke, E. (1917). Über die Zetafunktion beliebiger algebraischer Zahlkörper. Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse, 1917, 77-89.

Kabanets, V., & Impagliazzo, R. (2003). Derandomizing polynomial identity tests means proving circuit lower bounds. In Proceedings of the 35th ACM Symposium on Theory of Computing (STOC 2003), 355-364. Also ECCC TR02-055.

Kabanets, V., & Impagliazzo, R. (2004). Derandomizing polynomial identity tests means proving circuit lower bounds. Computational Complexity, 13(1-2), 1-46.

Kaltofen, E. (1989). Factorization of polynomials given by straight-line programs. In S. Micali (Ed.), Randomness and Computation, Advances in Computing Research 5 (pp. 375-412). JAI Press.

Kayal, N., & Saraf, S. (2009). Blackbox polynomial identity testing for depth 3 circuits. In Proceedings of the 50th IEEE Symposium on Foundations of Computer Science (FOCS 2009), 198-207.

Koana, T., Kumabe, S., & Nederlof, J. (2026). Subexponential-time algorithms for k-Set Cover and Hamiltonicity via containers. arXiv:2612.05927, v1 3 December 2026, v2 4 December 2026.

Koiran, P. (1996a). Hilbert's Nullstellensatz is in the polynomial hierarchy. Journal of Complexity, 12, 273-286.

Koiran, P. (1996b). Hilbert's Nullstellensatz is in the polynomial hierarchy. DIMACS Technical Report 96-27 (revised version of NeuroCOLT TR 96-44). https://archive.dimacs.rutgers.edu/TechnicalReports/abstracts/1996/96-27.html (accessed 13 December 2026).

Koiran, P. (1997). Randomized and deterministic algorithms for the dimension of algebraic varieties. In Proceedings of the 38th IEEE Symposium on Foundations of Computer Science (FOCS 1997), 36-45.

Koiran, P., & Perifel, S. (2011). Interpolation in Valiant's theory. Computational Complexity, 20(1), 1-20. Journal version of arXiv:0710.0360 (2007).

Kollár, J. (1988). Sharp effective Nullstellensatz. Journal of the American Mathematical Society, 1, 963-975.

Krick, T., & Pardo, L. M. (1994). Une approche informatique pour l'approximation diophantienne. Comptes Rendus de l'Académie des Sciences, Paris, Série I, 318(5), 407-412.

Lagarias, J. C., & Odlyzko, A. M. (1977). Effective versions of the Chebotarev density theorem. In A. Fröhlich (Ed.), Algebraic Number Fields (pp. 409-464). Academic Press.

Lean community (2026). The Riemann hypothesis: statement of the Lean FRO and the Mathlib Initiative, 21 November 2026. https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ (accessed 13 December 2026).

Loos, R. (1982). Computing in algebraic extensions. In B. Buchberger, G. E. Collins, & R. Loos (Eds.), Computer Algebra: Symbolic and Algebraic Computation (pp. 173-187). Springer.

Marcus, D. A. (1977). Number Fields. Springer.

Mignotte, M. (1982). Some useful bounds. In B. Buchberger, G. E. Collins, & R. Loos (Eds.), Computer Algebra: Symbolic and Algebraic Computation (pp. 259-263). Springer.

Miltersen, P. B., & Vinodchandran, N. V. (2005). Derandomizing Arthur–Merlin games using hitting sets. Computational Complexity, 14(3), 256-279.

Neukirch, J. (1999). Algebraic Number Theory. Grundlehren der mathematischen Wissenschaften 322. Springer.

Nisan, N., & Wigderson, A. (1994). Hardness vs. randomness. Journal of Computer and System Sciences, 49, 149-167.

OpenAI (2026a). The extended Riemann hypothesis for Dedekind zeta functions. `openai/math`, preprint of 11 December 2026, 145 pages, folder `The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026` (accessed 13 December 2026).

OpenAI (2026b). Lean scope note 384 and comparator statement for the extended Riemann hypothesis. `openai/math`, files `lean/docs/384.md` and `lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean` (accessed 13 December 2026).

OpenAI (2026c). formalization.yaml: catalog of papers with a formalized main result (version v0.4). `openai/math`, lean/formalization.yaml (accessed 13 December 2026).

OpenAI (2026d). Circuit lower bounds for Hamiltonian cycle and the permanent. `openai/math`, preprint of 24 November 2026 (accessed 13 December 2026).

OpenAI (2026e). Strongly polynomial linear programming. `openai/math`, preprint of 24 November 2026 (accessed 13 December 2026).

OpenAI (2026f). The matrix multiplication exponent is nine fourths. `openai/math`, preprint of 24 November 2026 (accessed 13 December 2026).

Pratt, V. (1975). Every prime has a succinct certificate. SIAM Journal on Computing, 4(3), 214-220.

RiskAverseTech (2026). assuming-rh: a catalogue of results conditional on Riemann hypotheses. GitHub repository, created 21 November 2026. https://github.com/RiskAverseTech/assuming-rh (accessed 13 December 2026).

Rojas, J. M. (2003). Dedekind zeta functions and the complexity of Hilbert's Nullstellensatz. arXiv:math/0301111.

Rojas, J. M., & Zhu, Y. (2018). Dedekind zeta zeroes and faster complex dimension computation. In Proceedings of ISSAC 2018. arXiv:1803.04104.

Rubinstein, M. O. (2026). Alpöge/Claude proof of the Generalized Riemann Hypothesis: outlines, guides and checks. University of Waterloo. https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/ (accessed 13 December 2026).

Ryser, H. J. (1963). Combinatorial Mathematics. Carus Mathematical Monographs 14. Mathematical Association of America.

Saxena, N. (2009). Progress on polynomial identity testing. Bulletin of the EATCS, 99, 49-79.

Saxena, N. (2014). Progress on polynomial identity testing - II. In M. Agrawal & V. Arvind (Eds.), Perspectives in Computational Complexity, Progress in Computer Science and Applied Logic 26 (pp. 131-146). Birkhäuser.

Schwartz, J. T. (1980). Fast probabilistic algorithms for verification of polynomial identities. Journal of the ACM, 27(4), 701-717.

Serre, J.-P. (1981). Quelques applications du théorème de densité de Chebotarev. Publications Mathématiques de l'IHÉS, 54, 323-401.

Shpilka, A., & Yehudayoff, A. (2010). Arithmetic circuits: a survey of recent results and open questions. Foundations and Trends in Theoretical Computer Science, 5(3-4), 207-388.

Sipser, M. (1983). A complexity theoretic approach to randomness. In Proceedings of the 15th ACM Symposium on Theory of Computing (STOC 1983), 330-335.

Stockmeyer, L. (1985). On approximation algorithms for #P. SIAM Journal on Computing, 14(4), 849-861.

Strassen, V. (1973). Vermeidung von Divisionen. Journal für die reine und angewandte Mathematik, 264, 184-202.

Sutherland, A. V. (2026). Independent checks of the Lean libraries for the extended Riemann hypothesis, the abc conjecture and Schanuel's conjecture (openai/math, December 2026). https://math.mit.edu/~drew/erh/ (accessed 13 December 2026).

Toda, S. (1991). PP is as hard as the polynomial-time hierarchy. SIAM Journal on Computing, 20(5), 865-877.

Weinberger, P. J. (1984). Finding the number of factors of a polynomial. Journal of Algorithms, 5, 180-186.

Zippel, R. (1979). Probabilistic algorithms for sparse polynomials. In Proceedings of EUROSAM '79, Lecture Notes in Computer Science 72 (pp. 216-226). Springer.
