% Which GRH? A human-audited dependency ledger of conditional algorithms in computational number theory and complexity after the 2026 proofs
% Luis Rodolfo Nájera Ramírez
% M.Sc. in Computer Science and Telecommunications; B.Eng. in Computer Systems (ESCOM, Instituto Politécnico Nacional). Doctoral candidate, Doctorado en Gestión e Innovación Tecnológica, Universidad Tecnológica Latinoamericana en Línea (UTEL), Mexico City; Chief Technology Officer, Sisvox Soft México, Mexico City. Corresponding author: www.luisrodolfo@gmail.com. ORCID: 0009-0008-7239-9969

Version 1.0, 13 December 2026. Preprint.

## Abstract

On 20 November 2026 Levent Alpöge, with the model Claude, released a Lean proof of the Riemann hypothesis and of its extension to Dirichlet $L$-functions of every modulus; the Lean FRO and the Mathlib Initiative certified statement and proof of the Riemann hypothesis on the following day. On 12 December 2026 the repository `openai/math` added a Lean development that claims the extended Riemann hypothesis for every Dedekind zeta function and existential statements for finite-order Hecke and Artin $L$-functions, with review status "unchecked". Dozens of algorithms in computational number theory and complexity theory are stated "assuming GRH". Which of them is unconditional now depends on which $L$-functions each proof uses, and the word GRH does not say. We audit 42 results and 9 software routines against their primary sources where we could reach them, quote the hypothesis verbatim, identify the family of $L$-functions the proof needs (Dirichlet, Dedekind, Hecke, Artin, Kummer), assign one of four coverage codes (A certified, O claimed with Lean, X claimed without Lean, N none) and an epistemic grade to every row, and map each row to the Lean declaration that would discharge it. Sixteen rows are covered by the certified layer, all of them about rational primes and Dirichlet characters. Twenty-five rows, including every class group algorithm behind PARI/GP `bnfinit`, SageMath `proof=False` and Magma `Proof := "GRH"`, depend on the claimed layer only. We document seven misleading cases, among them the two separate uses of GRH inside `bnfinit` described by the PARI developers on 6 December 2026. We prove two lemmas: for a quadratic field, GRH for Dirichlet $L$-functions alone implies that the small prime ideals generate a subgroup of odd index of the class group, with an explicit bound conditional on a quoted theorem of Bach and Sorenson; and Proposition 3 of Adleman and Lenstra is a Chebotarev condition in a non-abelian Kummer field whenever the degree has an odd prime factor. We propose three software flags in place of the word GRH and compare the ledger with the catalogue `assuming-rh`, whose 715 entries are machine-classified.

**Keywords:** generalized Riemann hypothesis; Dirichlet L-functions; Hecke L-functions; class group computation; deterministic primality; formal verification; Lean; software documentation.

## 1. Introduction

On 6 December 2026 a user of the PARI/GP mailing list asked the developers a precise question (James K, 2026): "I am compiling a table of results stated "assuming GRH" and marking which would become unconditional if the recent Lean-verified proof of RH and of GRH for Dirichlet L-functions (Alpoge, November 2026, not yet refereed) stands. That proof does not cover Hecke L-functions." He asked whether `bnfinit` and `quadclassunit` depend on "the Riemann Hypothesis for the Hecke L-functions of the non-trivial characters of Cl_K", whether for a quadratic field Dirichlet GRH alone gives "a subgroup of odd index in Cl_K", and whether anything else in `bnfinit` depends on such a hypothesis. Bill Allombert answered the first question with "Yes" and added a second use of the hypothesis; Aurel Page refined it; the question about the odd index received no answer (Allombert, 2026; Page, 2026).

The question is general. Since 1952, computational number theory and complexity theory have accumulated results of the form "assuming GRH, algorithm $A$ is correct and runs in time $T$": Miller's primality test, Bach's explicit bounds, the subexponential class group algorithms of Hafner, McCurley and Buchmann, the deterministic factoring algorithms of Huang, Rónyai and Evdokimov, Koiran's placement of Hilbert's Nullstellensatz in the polynomial hierarchy, the derandomizations of Jeřábek and Wesolowski. Each paper wrote GRH, ERH or "generalized Riemann hypothesis". The letters do not name a family of $L$-functions. Miller's ERH is the hypothesis for the $L$-functions of Legendre and Jacobi symbols; Bach's is the hypothesis for all Hecke $L$-functions; Wikipedia's is the hypothesis for Dedekind zeta functions. The 2026 proofs cover some of these families and not others, with different degrees of assurance.

Two layers now exist. The certified layer is the archive of Alpöge with Claude (Alpöge, 2026): the theorems `riemannHypothesis` and `LFunction_eq_zero_re`, the second stated as `∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ), 0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2`. The Lean FRO and the Mathlib Initiative certified the Riemann hypothesis part on 21 November 2026 (Lean community, 2026); the Dirichlet part rests on independent replays and on a comparison against a statement written in 2025 by other people, and the catalogue of Section 7 records that it "has less checking behind it than the Riemann Hypothesis itself" (RiskAverseTech, 2026). The claimed layer is the development released by OpenAI on 12 December 2026 (OpenAI, 2026a): `OAI.NumberTheory.ERH.extended_riemann_hypothesis` for every number field, and the existential theorems `exists_heckeLFunction` and `exists_artinLFunction` for finite-order Hecke characters and Artin representations. The publisher's catalogue lists them as proved with review `status: unchecked`, `method: agent` (OpenAI, 2026b). No human has read the proofs.

The label matters for two audiences. A user of `bnfinit` or of Sage's `proof=False` wants to know whether the output is now a theorem or still a conjecture, and the documentation says "GRH" in both cases. An author who writes "under GRH" in December 2026, as Qin and Sun (2026) did ten days after the certification, is stating either a theorem or a conditional result, and the reader cannot tell which without reading the proof. The practical stakes are modest: integer primality in PARI/GP, FLINT and Sage is already unconditional through APRCL and ECPP, and `bnfcertify` exists. The epistemic stakes are larger: the class group algorithms used in cryptanalysis and in every number field computation depend on a layer that one laboratory claims and nobody has reviewed.

This article is an audit. We read the primary sources where we could reach them, quote the hypothesis as each source states it, determine which family of $L$-functions the proof uses, and record which Lean artefact would discharge it. The result is a ledger of 51 rows (42 theorems and algorithms, 9 software routines), released as a dataset with a schema. Section 2 gives the method. Section 3 summarizes the ledger. Section 4 collects seven misleading cases. Section 5 proves two lemmas: one answers the unanswered question of 6 December, the other places the deterministic irreducible-polynomial algorithms in the Kummer family. Section 6 proposes a relabel for PARI/GP, SageMath and Magma. Section 7 compares the ledger with the catalogue `assuming-rh`. Section 8 lists what we could not read.

## 2. Method

### 2.1 Sources and grades

Every row carries an epistemic grade, written in square brackets. [V]: we read the primary source (paper, documentation page, Lean file or mailing-list message). [S]: we read a secondary source that quotes or describes the primary one, and the row names it. [I]: the family of $L$-functions or the coverage code is our inference from the shape of the argument, because the source does not name the family. A row may carry two grades, one for the statement and one for the family. Of the 51 rows, 27 are [V] and 24 are [S]; nine rest on an inference about the family.

We tried to read every primary source online. The American Mathematical Society returned HTTP 403 for Bach (1990), Bach and Sorenson (1996), Hafner and McCurley (1989) and Schoenfeld (1976); Springer, SIAM and ScienceDirect blocked Evdokimov (1994), Hamdy and Möller (2000), Rónyai (1992) and Bürgisser (2000); the PDF files of Shoup (1990, 1992) on the author's site have no extractable text. For these we quote the secondary source and mark the row [S]. Section 8 lists them and states what each contributes to this version.

### 2.2 The hypothesis cell

The column `hypothesis_quoted` contains the words of the source inside quotation marks. We do not paraphrase. When a paper writes only "GRH" or "ERH" and defines it elsewhere, we quote the definition and its location. When it does not define it, the cell says so and the family column carries [I]. This rule produced the central finding of the audit: the same letters name five different objects across the ledger.

### 2.3 Families

The family column names the smallest set of $L$-functions whose Riemann hypothesis the proof uses, as far as we could determine: Riemann zeta (RH only); Dirichlet (characters of $(\mathbb{Z}/m\mathbb{Z})^*$, any modulus); Dedekind abelian (zeta functions of fields abelian over $\mathbb{Q}$, which factor into Dirichlet $L$-functions); Dedekind general; Hecke finite order (in particular class group and ray class characters); Artin; and Kummer, the Dedekind zeta functions of fields $\mathbb{Q}(\zeta_n, a^{1/n})$ and their relatives, which are the fields of Hooley's theorem and, by Lemma 2, of Adleman and Lenstra's Proposition 3. Kummer fields are a case of Dedekind general; we keep the label because three rows have this shape and because these are the fields where the word "ERH" hides the most.

### 2.4 Four coverage codes

Each row receives one code for the statement as the source states it.

| Code | Name | Meaning on 13 December 2026 |
|---|---|---|
| A | certified | RH or GRH for Dirichlet $L$-functions. Discharged by `riemannHypothesis` or `LFunction_eq_zero_re` of Alpöge with Claude. |
| O | claimed with Lean | ERH for a Dedekind zeta function, or GRH for finite-order Hecke or Artin $L$-functions. Only the OpenAI declarations of 12 December 2026 exist; review unchecked. |
| X | claimed without Lean | A manuscript of `openai/math` claims the result or its analytic input; no Lean development exists. |
| N | none | No artefact covers the hypothesis, or the family could not be determined. |

A fifth marker, U, is not a coverage code: it labels software routines that use no Riemann-type hypothesis, so that the reader sees which parts of a library are already unconditional. Where a theorem is stated for a general field and reduces to Dirichlet $L$-functions in a special case, the code is that of the general statement and the special case is in the notes; where the special case is a separate theorem of the same paper, it has its own row.

### 2.5 How we read the claimed layer

The OpenAI declarations have three features that decide whether a code O row could become a theorem by citing them.

First, the Dedekind statement is direct. The comparator file defines `IsDedekindZeta K Z` as `DifferentiableOn ℂ Z {1}ᶜ ∧ ∀ s : ℂ, 1 < s.re → Z s = NumberField.dedekindZeta K s` and `ExtendedRiemannHypothesis K` as `∀ Z : ℂ → ℂ, IsDedekindZeta K Z → ∀ s : ℂ, 0 < s.re → s.re < 1 → Z s = 0 → s.re = 1 / 2`; the theorem `extended_riemann_hypothesis (K : Type*) [Field K] [NumberField K]` asserts it for every number field (OpenAI, 2026a). A continuation holomorphic away from $s = 1$ is unique, so the predicate says what the informal theorem says. Rows whose hypothesis is RH for $\zeta_K$ of a given field (Lagarias and Odlyzko, Koiran, Hooley) map to this declaration without translation.

Second, the Hecke and Artin statements are existential. The theorem `exists_heckeLFunction` states, for every number field `K` and every `χ : HeckeCharacter K`, that there exist Euler denominators `D` with `HasHeckeEulerFactors χ D` such that for every finite set `S` of primes there exists `L` with `IsLFunction D S L`, holomorphic in the open critical strip and `RegularOffCriticalLine L`, that is, `∀ s : ℂ, 0 < s.re → s.re < 1 → s.re ≠ 1 / 2 → AnalyticAt ℂ L s ∧ L s ≠ 0`. The structure `HeckeCharacter` requires `finite_order`. The denominators are pinned by `HasHeckeEulerFactors` and `IsLFunction` requires the Euler product on `1 < s.re`, so the `L` asserted to exist is the Hecke $L$-function with the factors in `S` removed; the existential form is tight as far as we can see, and a reader must still unfold it. Class group and ray class characters have finite order, so Hecke rows map to this declaration. Characters of infinite order are outside its scope. The row for de Boer, Pellet-Mary and Wesolowski (2026), whose hypothesis the catalogue reads as GRH for "all Hecke characters" of $K$, records that gap; we read their abstract only, their Section 2.2 was not read, so whether their proof needs characters of finite order only or all Hecke characters was not checked.

Third, `exists_artinLFunction` asserts `RegularOffCriticalLine L` without the holomorphy clause, so a pole on the critical line is not excluded and Artin's holomorphy conjecture is not claimed. Every Artin $L$-function in the ledger is induced from an abelian extension and is a Hecke $L$-function, so the gap does not affect the codes; a reader who maps "GRH for Artin $L$-functions" to this declaration must know it.

To pass from these statements to an explicit bound of Bach's kind one needs the explicit formula, which rests on the functional equation, the Hadamard product and the zero count; the 2026 declarations state none of these, and all are classical theorems. The fidelity question is whether the object whose zeros the declaration controls is the object the classical theorems describe. For the Dedekind statement the answer is yes by uniqueness; for the Hecke statement it is yes after unfolding `HasHeckeEulerFactors`, and nobody has written that unfolding. The proofs of `exists_heckeLFunction` and `exists_artinLFunction` live in the module `Main.lean` of the OpenAI development; the catalogue `formalization.yaml` v0.4 lists both theorems as proved, and we did not read that module. Our reading of the claimed layer is a reading of its statements.

## 3. The ledger

The full ledger is `data/ledger.csv` (51 rows, 11 columns), with `data/ledger.md` as a readable copy and `data/schema.md` as the column guide. Table 1 gives the counts by coverage code and Table 2 by code and family.

**Table 1.** Rows by coverage code.

| Code | Theorems and algorithms (42) | Software routines (9) | Total |
|---|---|---|---|
| A certified | 16 | 0 | 16 |
| O claimed with Lean | 20 | 5 | 25 |
| X claimed without Lean | 2 | 0 | 2 |
| N none or not determined | 4 | 0 | 4 |
| U no hypothesis used | 0 | 4 | 4 |

**Table 2.** Rows by coverage code and family of $L$-functions.

| Family | A | O | X | N | U |
|---|---|---|---|---|---|
| Riemann zeta (RH) | 7 | 0 | 0 | 0 | 0 |
| Dirichlet | 9 | 0 | 0 | 0 | 0 |
| Hecke finite order | 0 | 15 | 2 | 0 | 0 |
| Dedekind general | 0 | 7 | 0 | 0 | 0 |
| Kummer | 0 | 3 | 0 | 0 | 0 |
| Not determined | 0 | 0 | 0 | 4 | 0 |
| None (unconditional routine) | 0 | 0 | 0 | 0 | 4 |

The partition is sharp. Every row covered by the certified layer concerns rational primes or Dirichlet characters: Miller's test with Bach's constant, Ankeny's bound, the explicit bounds of Lamzouri, Li and Soundararajan and of Bach and Sorenson for primes in progressions, Shoup's Theorem 1.3, Jeřábek's derandomized reductions, Wesolowski's Theorem 1.3 over $\mathbb{Z}$, Qin and Sun's test, and the seven explicit prime-distribution bounds under RH. Every row that passes through a class group, through an effective Chebotarev theorem for a non-abelian field, or through a Kummer field is code O. No row is covered by one layer for one field and by the other for another, except through the special cases recorded in the notes (abelian extensions of $\mathbb{Q}$ in Lagarias and Odlyzko and in Bach and Sorenson, and the residue step of `bnfinit`).

The 42 theorem and algorithm rows (L01 to L42) are listed with statement, quotation, family, code, grade, Lean artefact, software, catalogue slug and notes in `data/ledger.csv` and `data/ledger.md`. Rows L01 to L30 are the results of the original audit; L31 to L37 the explicit prime-distribution bounds under RH; L38 to L40 the two OpenAI families; L41 and L42 the two weakenings of Koiran's hypothesis.

Three observations on the software rows. PARI/GP `bnfinit` appears twice (S01, S02), because its two uses of GRH have different families (Section 4.2). SageMath `proof=False` and Magma `Proof := "GRH"` inherit the Hecke family from the class group bound. The four U rows (`bnfcertify`, `isprime`, `ffinit`, FLINT `fmpz_is_prime`) show that integer primality and irreducible polynomial construction in the main libraries never carried the hypothesis: the implemented variants differ from the analysed algorithms.

## 4. Misleading cases

### 4.1 Abelian fields and class groups: the trap

The first expectation of every reader, including the authors of the catalogue of Section 7 and of the repository `grh-flags` (FibonacciAi, 2026), is that a quadratic or abelian field is covered: its Dedekind zeta function factors into Dirichlet $L$-functions, which the certified layer controls. The expectation is wrong for class groups. Bach's Theorem 4 and every algorithm built on it (Hafner and McCurley, Buchmann, Biasse and Song, CSI-FiSh, `bnfinit`, `quadclassunit`) need the Riemann hypothesis for the $L$-functions of the non-trivial characters of $\mathrm{Cl}(K)$. These are Hecke $L$-functions of $K$; over $\mathbb{Q}$ they are Artin $L$-functions of the Hilbert class field, and for a quadratic $K$ and a character of order above 2 they are two-dimensional dihedral Artin $L$-functions. The factorization of $\zeta_K$ says nothing about them. `grh-flags` marks $\mathbb{Q}(\sqrt{229})$ as "cleared"; the catalogue first expected the quadratic case to be unlocked, reclassified Bach's bound and Hafner and McCurley to its Hecke code, and calls the mistake "the trap". Allombert confirmed the Hecke dependence on 6 December 2026. The only characters of $\mathrm{Cl}(K)$ that the certified layer controls are the genus characters, and Section 5 proves what they give.

### 4.2 Two uses of GRH inside `bnfinit`

The PARI/GP documentation describes one use: "We want S(B1) to generate Cl(K) and hope that S(B2) can be proven to generate Cl(K)", with $B_i = c_i (\log|d_K|)^2$, and "the algorithm increases them until one can prove under GRH that S(B2) generates Cl(K)" (PARI Group, 2026). Allombert added the second: "there is another use of the GRH: to compute the residue of the Dedekind zeta function with the required accuracy with the right number of Euler Factor" (Allombert, 2026). Page separated the two by family: "Note that this computation only assumes RH for the Dedekind zeta function. Therefore, this part of the computation is now unconditionally valid for every number field that is abelian over Q" (Page, 2026). The ledger therefore has two rows. Step 1 (generators) is Hecke, code O for every field. Step 2 (residue) is Dedekind, code O in general and code A for fields abelian over $\mathbb{Q}$. The sentence "conditional on the GRH" is true and hides a split that matters: for an abelian field one condition is now a theorem and the other a claim. The manual does not mention the residue step.

### 4.3 "ERH" is not the name of a family

Miller (1976) defines ERH in his appendix: "(ERH). The zeros of [L(s, χ)] in the critical strip lie on the line" $\mathrm{Re}\, s = 1/2$, for $\chi$ the Legendre and Jacobi symbols and one further character. That is Dirichlet. Bach (1990), according to the catalogue's reading of his Section 3, defines ERH for all Hecke $L$-functions. Wesolowski (2018) writes "The ERH implies that all Hecke L-functions are zero-free in the half-plane Re(s) > 1/2". De Boer, Pellet-Mary and Wesolowski (2026) write "assuming the Extended Riemann Hypothesis (ERH)" and mean Hecke. Wikipedia reserves "extended" for Dedekind zeta functions. Buchmann and Shoup (1996) put "the Extended Riemann Hypothesis" in their title and we could not read the text. The same letters name Dirichlet, Hecke and Dedekind hypotheses in papers that cite one another. The only reliable method is to read the proof and see which $L$-function appears in the explicit formula. Jeřábek (2016) is the model: "Let GRH_q denote the special case of GRH for quadratic characters", and his derandomization uses only that.

### 4.4 Kummer fields in disguise

Hooley (1967) states his hypothesis openly: Artin's conjecture follows "if the Riemann Hypothesis holds for the number fields Q(ζ_k, g^{1/k}) with k squarefree" (quoted in Moree, 2012). These fields are non-abelian over $\mathbb{Q}$ for $k \geq 3$. The same fields appear, undeclared, in the deterministic construction of irreducible polynomials. Proposition 3 of Adleman and Lenstra (1986) asserts, "Assuming extended Riemann hypothesis", that there is a prime $q \equiv 1 \pmod n$ with $q < c\, n^4 (\log np)^2$ such that "p is inert in the (unique) subfield K ⊂ Q(ζ_q) with [K:Q] = n". The statement mentions only cyclotomic fields. Lemma 2 shows that "p is inert in K" is equivalent to "$p$ is not an $\ell$-th power modulo $q$ for every prime $\ell \mid n$", a Chebotarev condition on $q$ in the Kummer field $\mathbb{Q}(\zeta_n, p^{1/\ell} : \ell \mid n)$, which is non-abelian whenever $n$ has an odd prime factor. The shape of the bound, $n^4 (\log np)^2$, is that of $(\log|d_L|)^2$ for a field of degree at most $n^2$, as the effective theorems of Lagarias and Odlyzko (1977) give; we did not read the proof of Proposition 3 and record the family as an inference [I]. Shoup (1990) inherits the hypothesis. PARI/GP's `ffinit` uses "a fast variant of Adleman and Lenstra's algorithm" and documents no hypothesis, so the software is unaffected; the theorems are not.

### 4.5 Koiran: $\mathrm{RP}^{\mathrm{NP}}$ in print, AM in the report

Koiran's published theorem reads: "if the Generalized Riemann Hypothesis is true, [HN] is in the second level of the polynomial hierarchy (in fact, this problem is in RP^NP)" (Koiran, 1996a). The class AM appears in the abstract of the revised report (Koiran, 1996b), and secondary sources cite "HN in AM under GRH" as if it were the journal statement. The hypothesis enters at one point, Theorem 9: "This result relies on GRH through an effective version of the Chebotarev density theorem (Lagarias and Odlyzko, 1977) (in fact, only the effective prime ideal theorem is used)". The field is $\mathbb{Q}[X]/(f)$ with $f$ of degree up to exponential in the input and non-abelian Galois closure in general; the family is Dedekind general and the code is O. Rojas and Zhu (2018) derive a weaker conclusion, $\mathrm{P}^{\mathrm{NP}^{\mathrm{NP}}}$ for the dimension problem, from a zero-free region, and a machine-generated note (Alderliefste, 2026) derives HN in AM from a zero-free half-plane common to all Dedekind zeta functions; both are implied by the OpenAI claim and neither is covered by the certified layer. Bürgisser (2000) and Koiran and Perifel (2011) inherit the same tool, as far as we could tell: which GRH the proof of Koiran and Perifel uses was not checked, and the ledger codes that row by inheritance from Koiran [I]. Under Anthropic's separation of VP and VNP (Anthropic, 2026) the antecedent of Bürgisser's theorem is false and the theorem holds vacuously.

### 4.6 Removing the hypothesis changes certainty and leaves the running time unchanged

Qin and Sun (2026) posted a deterministic primality test "Under the generalized Riemann hypothesis for Dirichlet L-functions (GRH)" on 10 December 2026, twenty days after the certified proof, without citing Alpöge. Nothing in their analysis changes if the hypothesis is discharged: algorithm, correctness proof and running time are the same, and the correctness statement becomes a theorem. The same holds for every code A row. The 2026 proofs removed a conjecture from the hypotheses of these statements; they made no algorithm faster, and the main libraries never used the conditional algorithms.

### 4.7 Family 142: removing GRH on an unformalized analytic input

One manuscript of the OpenAI corpus does the opposite. "Deterministic Polynomial Factorization over Prime Fields" (OpenAI, 2026c, family 142, 4 October 2026) claims an unconditional deterministic algorithm that factors every $f \in \mathbb{F}_p[x]$ in $O(((n+1)\log_2 p)^{10^{12}})$ bit operations, a problem open since Berlekamp. It removes the hypothesis by citing a theorem of a companion manuscript (family 029): "For every cyclotomic number field K containing the twelfth roots of unity, and every finite-order Hecke character χ of K, the Hecke L-function L_K(s, χ) has no zero in Re s > 1 − δ, δ = 10^{-6}". Neither manuscript has a Lean development; family 142 rests on five unformalized ancestors, has no descendants in the corpus, and two human preprints cite it as unverified (Imran, 2026; Spaenlehauer, 2026). The manuscript itself observes that "GRH for finite-order Hecke L-functions places their nontrivial zeros on Re s = 1/2, and therefore implies the strip used above. Thus the reduction yields deterministic polynomial-time factorization under GRH independently of the companion's proof of Theorem 11.1". The ledger gives it two rows: the unconditional claim is code X, the reduction under Hecke GRH is code O. It is the only algorithm in the ledger that removes the hypothesis entirely, and it does so on a zero-free strip that nobody has checked.

## 5. Two lemmas

### 5.1 Genus characters and the odd part of the class group

The question of 6 December was: for a quadratic field, does GRH for Dirichlet $L$-functions alone imply that the prime ideals of small norm generate a subgroup of odd index in the class group? We separate the algebraic content, which we prove, from the analytic input, which we quote.

Let $K$ be a quadratic field of discriminant $\Delta$, $\mathrm{Cl}(K)$ its (wide) class group, and for $B \geq 2$ let $H_B \subseteq \mathrm{Cl}(K)$ be the subgroup generated by the classes of the prime ideals of norm at most $B$. For a fundamental discriminant $d$ let $\chi_d = (d/\cdot)$ be the Kronecker symbol, a primitive quadratic Dirichlet character of modulus $|d|$.

We recall the facts of genus theory that we use; they are standard, and we cite them by book, without theorem numbers (Hasse, 1951; Cox, 1989, Sections 3 and 6; Lemmermeyer, 2000, Chapter 2). The factorizations $\Delta = d_1 d_2$ into two fundamental discriminants correspond to the subsets of the set of prime discriminants dividing $\Delta$; $d_1$ and $d_2$ are coprime. To each factorization corresponds a genus character $\chi_{d_1, d_2}$ on ideals, defined by $\chi_{d_1,d_2}(\mathfrak{a}) = \chi_{d_1}(N\mathfrak{a})$ when $\gcd(N\mathfrak{a}, d_1) = 1$ and by $\chi_{d_2}(N\mathfrak{a})$ when $\gcd(N\mathfrak{a}, d_2) = 1$; the two agree where both are defined because $\chi_{d_1}\chi_{d_2} = \chi_\Delta$ is 1 on norms of ideals coprime to $\Delta$. The character is trivial on principal ideals $(\alpha)$ with $N\alpha > 0$. When $\Delta < 0$ every norm is positive and $\chi_{d_1,d_2}$ is a character of $\mathrm{Cl}(K)$. When $\Delta > 0$ it is a character of the narrow class group, and it descends to $\mathrm{Cl}(K)$ exactly when $\chi_{d_1}(-1) = \chi_{d_2}(-1) = 1$, that is, when $d_1, d_2 > 0$. The characters of $\mathrm{Cl}(K)$ of order dividing 2 are exactly these genus characters, the trivial factorization giving the trivial character. The count agrees with the classical 2-rank: $t - 1$ when $\Delta < 0$ or every prime discriminant dividing $\Delta$ is positive, and $t - 2$ otherwise, $t$ being the number of prime divisors of $\Delta$.

On prime ideals the character takes the following values. If $p$ splits in $K$, $p = \mathfrak{p}\mathfrak{p}'$ with $N\mathfrak{p} = p$, then $\chi_\Delta(p) = 1$, so $\chi_{d_1}(p) = \chi_{d_2}(p)$ and $\chi_{d_1,d_2}(\mathfrak{p}) = \chi_{d_1}(p)$. If $p$ is inert, $\mathfrak{p} = (p)$ is principal of positive norm and $\chi_{d_1,d_2}(\mathfrak{p}) = 1$. If $p$ ramifies and $p \mid d_1$, then $\chi_{d_1,d_2}(\mathfrak{p}) = \chi_{d_2}(p)$, and symmetrically.

**Lemma 1.** Let $K$, $\Delta$, $B$ and $H_B$ be as above. Then $[\mathrm{Cl}(K) : H_B]$ is odd if and only if, for every factorization $\Delta = d_1 d_2$ into fundamental discriminants with $d_1, d_2 \neq 1$ (and $d_1, d_2 > 0$ when $\Delta > 0$), there is a prime $p \leq B$ with $\chi_{d_1}(p) \neq 1$ and $\chi_{d_2}(p) \neq 1$.

*Proof.* Write $G = \mathrm{Cl}(K)$ and $H = H_B$. First, $[G:H]$ is odd if and only if $H G^2 = G$: squaring is surjective on the finite abelian group $G/H$ exactly when $G/H$ has no element of order 2, that is, when $|G/H|$ is odd, and exactly when $H G^2 = G$. Second, $H G^2 = G$ if and only if the image of $H$ in the $\mathbb{F}_2$-vector space $G/G^2$ is the whole space, which holds if and only if no non-trivial character of $G/G^2$ vanishes on that image, by duality for finite abelian groups. The non-trivial characters of $G/G^2$ are the non-trivial characters of $G$ of order 2, which by genus theory are the $\chi_{d_1,d_2}$ for the factorizations listed in the statement. Third, since $H$ is generated by the classes of the prime ideals of norm at most $B$ and each $\chi_{d_1,d_2}$ is a homomorphism, $\chi_{d_1,d_2}$ is non-trivial on $H$ if and only if some prime ideal $\mathfrak{p}$ with $N\mathfrak{p} \leq B$ has $\chi_{d_1,d_2}(\mathfrak{p}) \neq 1$. By the table of values above, an inert prime never contributes; a split prime $p \leq B$ contributes exactly when $\chi_{d_1}(p) = \chi_{d_2}(p) = -1$; a ramified prime $p \leq B$ with $p \mid d_1$ contributes exactly when $\chi_{d_2}(p) = -1$, and then $\chi_{d_1}(p) = 0$. In every contributing case $\chi_{d_1}(p) \neq 1$ and $\chi_{d_2}(p) \neq 1$. Conversely, if $p \leq B$ has $\chi_{d_1}(p) \neq 1$ and $\chi_{d_2}(p) \neq 1$, then $p$ is not inert (an inert prime has $\chi_{d_1}(p)\chi_{d_2}(p) = \chi_\Delta(p) = -1$, so one of the two values is 1), and $p$ is a contributing split or ramified prime. The three steps together give the statement. $\square$

Lemma 1 is pure algebra and uses no hypothesis on zeros. Its hypothesis side is a condition on rational primes and two Dirichlet characters, which is where the certified layer enters.

**Proposition 2 (analytic step, conditional on a quoted theorem).** Assume the Riemann hypothesis for $\zeta$ and for all Dirichlet $L$-functions. Let $d_1, d_2 \neq 1$ be coprime fundamental discriminants and $\Delta = d_1 d_2$. Then there is a prime $p$ with $\chi_{d_1}(p) = \chi_{d_2}(p) = -1$ and $p \leq (8 \ln|\Delta| + 15)^2$.

The constants are those of Theorem 5.1 of Bach and Sorenson (1996) as quoted from the catalogue `assuming-rh` and from memory of the published statement. The original was not consulted, so the proposition is stated with that caveat, and Section 8 records it.

*Proof sketch.* Let $L = \mathbb{Q}(\sqrt{d_1}, \sqrt{d_2})$. Since $d_1$ and $d_2$ are coprime fundamental discriminants, $L$ is biquadratic with Galois group $\{\pm 1\}^2$ and quadratic subfields of discriminants $d_1$, $d_2$ and $\Delta$. Its Dedekind zeta function is $\zeta(s) L(s, \chi_{d_1}) L(s, \chi_{d_2}) L(s, \chi_\Delta)$, so the Riemann hypothesis for $\zeta_L$ follows from the assumed hypotheses, and by the conductor-discriminant formula $|d_L| = |d_1| \cdot |d_2| \cdot |\Delta| = \Delta^2$. The element $\sigma \in \mathrm{Gal}(L/\mathbb{Q})$ that negates both $\sqrt{d_1}$ and $\sqrt{d_2}$ is its own conjugacy class, and a prime $p$ unramified in $L$ has Frobenius $\sigma$ exactly when $\chi_{d_1}(p) = \chi_{d_2}(p) = -1$. Theorem 5.1 of Bach and Sorenson (1996), as the catalogue describes it and as we recall it, gives under the Riemann hypothesis for $\zeta_L$ a prime $p$ unramified in $L$ with Frobenius in any prescribed conjugacy class and $p \leq (4 \log|d_L| + 2.5\, n_L + 5)^2$. With $n_L = 4$ and $\log|d_L| = 2 \ln|\Delta|$ this is $(8 \ln|\Delta| + 15)^2$. $\square$

**Corollary 3.** Under the certified layer (code A), for every quadratic field $K$ of discriminant $\Delta$ the prime ideals of norm at most $(8 \ln|\Delta| + 15)^2$ generate a subgroup of odd index in $\mathrm{Cl}(K)$. In particular they generate $\mathrm{Cl}(K)$ when the class number is a power of 2. The corollary inherits the caveat of Proposition 2 on the quoted theorem of Bach and Sorenson.

Three remarks. First, the answer to the question of 6 December is yes, with an explicit bound; the argument combines genus theory with a theorem of 1996, we found no written statement of it, and the catalogue's note on Bach's entry, "Only the genus characters reduce to Dirichlet L-functions, which controls the class group modulo squares and nothing more", states the conclusion without proof or bound. Second, the constant is not the natural one. If the proof of Bach's Theorem 4 runs character by character, restricting it to the genus characters gives $12 \ln^2|\Delta|$ (or $6 \ln^2|\Delta|$ for quadratic fields) under Dirichlet GRH alone; we could not check this, because Bach (1990), Theorems 2, 3 and 4, reached us only through the secondary sources listed in the ledger rows. The memo behind this article conjectured $2 \ln^2|\Delta|$ from Bach's Theorem 2; that theorem controls one character at a time and does not place a prime in the coset where two characters are both $-1$, so the conjectured constant does not follow from it. Third, "odd index" is empty when the class number is odd: for $\mathbb{Q}(\sqrt{-23})$, with class number 3, every subgroup has odd index. The lemma concerns the 2-part of the class group and nothing more.

### 5.2 The Kummer reading of Adleman and Lenstra's Proposition 3

**Lemma 2.** Let $n \geq 2$, let $p$ be a prime, let $q \neq p$ be a prime with $q \equiv 1 \pmod n$, and let $K_q$ be the unique subfield of $\mathbb{Q}(\zeta_q)$ of degree $n$ over $\mathbb{Q}$. The following are equivalent.

(i) $p$ is inert in $K_q$.

(ii) The class of $p$ generates the cyclic group $(\mathbb{Z}/q\mathbb{Z})^* / ((\mathbb{Z}/q\mathbb{Z})^*)^n$.

(iii) For every prime $\ell \mid n$, $p^{(q-1)/\ell} \not\equiv 1 \pmod q$.

(iv) $q$ splits completely in $\mathbb{Q}(\zeta_n)$ and splits completely in none of the fields $\mathbb{Q}(\zeta_\ell, p^{1/\ell})$, $\ell \mid n$ prime.

Consequently the set of primes $q$ admissible in Proposition 3 of Adleman and Lenstra (1986) is the set of primes whose Frobenius in $L_{n,p} = \mathbb{Q}(\zeta_n, p^{1/\ell} : \ell \mid n)$ lies in a fixed union of conjugacy classes. The field $L_{n,p}$ is abelian over $\mathbb{Q}$ if and only if $n$ is a power of 2.

*Proof.* (i) iff (ii). The Galois group of $\mathbb{Q}(\zeta_q)/\mathbb{Q}$ is $(\mathbb{Z}/q\mathbb{Z})^*$, cyclic of order $q - 1$, and the Frobenius of $p$ is the class of $p$. Since $n \mid q - 1$, the unique subgroup of index $n$ is the subgroup of $n$-th powers, and $K_q$ is its fixed field, so $\mathrm{Gal}(K_q/\mathbb{Q}) = (\mathbb{Z}/q\mathbb{Z})^*/((\mathbb{Z}/q\mathbb{Z})^*)^n$ is cyclic of order $n$ and the Frobenius of $p$ in it is the class of $p$. The prime $p \neq q$ is unramified in $K_q$, and its residue degree is the order of its Frobenius. So $p$ is inert, that is, has residue degree $n$, exactly when its class generates.

(ii) iff (iii). In a cyclic group $C$ of order $n$ an element generates if and only if it lies in no maximal subgroup, and the maximal subgroups are the $C^\ell$ for the primes $\ell \mid n$. Here $C^\ell$ is the image of $((\mathbb{Z}/q\mathbb{Z})^*)^\ell$, since $n$-th powers are $\ell$-th powers. The class of $p$ lies in $((\mathbb{Z}/q\mathbb{Z})^*)^\ell$ exactly when $p^{(q-1)/\ell} \equiv 1 \pmod q$, by Euler's criterion for $\ell$-th powers in a cyclic group of order $q - 1$ with $\ell \mid q - 1$.

(iii) iff (iv). The condition $q \equiv 1 \pmod n$ is the condition that $q$ splits completely in $\mathbb{Q}(\zeta_n)$, and it implies $\zeta_\ell \in \mathbb{F}_q$ for every $\ell \mid n$. For such $q$, with $q \nmid \ell p$, the polynomial $x^\ell - p$ has a root in $\mathbb{F}_q$ if and only if $p^{(q-1)/\ell} \equiv 1 \pmod q$, and when it has one root it splits into $\ell$ distinct linear factors because $\zeta_\ell \in \mathbb{F}_q$. The discriminant of $x^\ell - p$ is $\pm \ell^\ell p^{\ell - 1}$, so $q$ is unramified in $\mathbb{Q}(\zeta_\ell, p^{1/\ell})$, and $q$ splits completely there if and only if $x^\ell - p$ splits completely modulo $q$ (Dedekind's criterion applied over $\mathbb{Q}(\zeta_\ell)$, where $q$ already splits completely). So (iii) holds exactly when $q$ splits completely in no $\mathbb{Q}(\zeta_\ell, p^{1/\ell})$.

The Chebotarev form. Let $L = L_{n,p}$ and $N = \mathrm{Gal}(L/\mathbb{Q}(\zeta_n))$, an abelian normal subgroup. For $q$ unramified in $L$, condition (iv) says that the Frobenius of $q$ lies in $N$ and acts non-trivially on each $p^{1/\ell}$. Conjugation by $\mathrm{Gal}(L/\mathbb{Q})$ preserves $N$ and preserves non-triviality of the action on each $p^{1/\ell}$, because the restriction $N \to \mathrm{Gal}(\mathbb{Q}(\zeta_n, p^{1/\ell})/\mathbb{Q}(\zeta_n))$ is equivariant and its target has prime order. So the admissible set is a union of conjugacy classes.

Abelian or not. If $n$ is a power of 2, $L = \mathbb{Q}(\zeta_n, \sqrt{p})$ is a compositum of abelian extensions and is abelian. If an odd prime $\ell$ divides $n$, then $L$ contains $M = \mathbb{Q}(\zeta_\ell, p^{1/\ell})$. The field $\mathbb{Q}(p^{1/\ell})$ has degree $\ell$ over $\mathbb{Q}$ by Eisenstein's criterion and $\mathbb{Q}(\zeta_\ell)$ has degree $\ell - 1$; the degrees are coprime, so $[M:\mathbb{Q}] = \ell(\ell - 1)$. The subfield $\mathbb{Q}(p^{1/\ell})$ of $M$ is not Galois over $\mathbb{Q}$, since it is real and $x^\ell - p$ has non-real roots. An abelian extension has only Galois subextensions, so $M$ is not abelian over $\mathbb{Q}$, and neither is $L$, because $\mathrm{Gal}(M/\mathbb{Q})$ is a quotient of $\mathrm{Gal}(L/\mathbb{Q})$ and quotients of abelian groups are abelian. $\square$

The consequence for the ledger: any proof of Proposition 3 that counts admissible $q$ through an effective Chebotarev theorem for $L_{n,p}$ (Lagarias and Odlyzko, 1977; Lagarias, Montgomery and Odlyzko, 1979) assumes the Riemann hypothesis for $\zeta_{L_{n,p}}$, which factors into Dirichlet $L$-functions only when $n$ is a power of 2. For every other $n$ the hypothesis is for a Kummer field, as in Hooley's theorem, and the certified layer does not reach it. The rows for Adleman and Lenstra and for Shoup (1990) are therefore code O with family Kummer, with the note that for $n = 2^k$ the family is Dirichlet. Whether Adleman and Lenstra's proof uses $L_{n,p}$ or another field we did not verify: the field used in the proof is inferred from the shape of their bound, and the ledger records it as an inference [I].

## 6. What maintainers should do

The documentation of PARI/GP, SageMath and Magma uses one word, GRH, for two hypotheses with different status. We propose three flags, with names that say which family and which layer:

| Flag | Family | Layer on 13 December 2026 | Where it applies |
|---|---|---|---|
| `RH-Dirichlet-certified` | $\zeta$ and Dirichlet $L$-functions | certified (Alpöge with Claude; Lean FRO and Mathlib Initiative statement) | residue of $\zeta_K$ for $K$ abelian over $\mathbb{Q}$; genus part of quadratic class groups (Corollary 3); Miller-type bounds if a library ever used them |
| `ERH-Dedekind-claimed` | Dedekind zeta functions of general fields | OpenAI declaration, review unchecked | residue of $\zeta_K$ for non-abelian $K$; effective Chebotarev inputs |
| `GRH-Hecke-claimed` | finite-order Hecke $L$-functions, in particular class group characters | OpenAI declaration, review unchecked, existential form | generation of $\mathrm{Cl}(K)$ by small primes in `bnfinit`, `quadclassunit`, `proof=False`, `Proof := "GRH"`, `BachBound` |

Concretely. The `bnfinit` entry of PARI/GP could say that the output is conditional on two hypotheses, name them with the flags, and state that `bnfcertify` removes both; the `quadclassunit` entry could add that under `RH-Dirichlet-certified` the computed group surjects onto $\mathrm{Cl}(K)/\mathrm{Cl}(K)^2$ (Corollary 3), so that a wrong output can only err in the odd part. Sage's boolean `proof` could accept the strings above, with `proof=False` kept as an alias of `GRH-Hecke-claimed`. Magma's `Proof := "GRH"` could become `Proof := "GRH-Hecke-claimed"` with the old spelling kept. None of this changes code paths; it changes what a user reads.

The developers' recorded positions argue against doing anything now. Allombert: "Also note that new case of the RH are proven each days, so it does not really make sense to document closely the current situation" (Allombert, 2026). Page: "I also agree that it does not make much sense to examine this closely before we know how much the current GRH proof can be generalised" (Page, 2026). Allombert also noted that "using only the prime ideals of norm < T for the factor basis is insufficient to find relations in a lot of case", so that a "quasi-Riemann"-type result "would probably be sufficient for practical purpose". We take the point about timing. We still think the flags are worth having: the alternative is a single word that was accurate in 1990 and now covers a theorem, a claim and a conjecture at once, and a flag whose value changes is cheaper to maintain than a sentence whose meaning changes.

## 7. Comparison with `assuming-rh`

A catalogue of this kind already exists. `RiskAverseTech/assuming-rh`, created on 21 November 2026 and maintained by "Jaz", describes itself as "An open map of which theorems proved assuming the Riemann Hypothesis the announced proof would settle, and which need more" (RiskAverseTech, 2026). On 13 December 2026 it had 715 entries: 336 `unlocked`, 33 `partial`, 326 `still-conditional`, 18 `proved-otherwise`. It has seven hypothesis codes (RH, GRH-Dirichlet, ERH-Dedekind, GRH-Hecke, GRH-Artin, GRH-automorphic, PLUS-EXTRA) and three review states; its index says that "708 of 715 entries are AI-classified and not yet checked by a human expert", the other seven being `lean-verified`; none is `human-checked`. Its proof-status file, last updated 25 November 2026, states: "Nothing is claimed for Dedekind zeta functions, Hecke, Artin or automorphic L-functions". Its software page already says what Section 4.1 says about `bnfinit`, `quadclassunit`, `proof=False` and `Proof := "GRH"`, and calls its classification of these ingredients "the single point on this site most worth an expert's check".

What it has that we do not: breadth (715 entries against 51), a finer taxonomy on the automorphic side, a status for results proved by other means, and seven Lean-verified implications built from `grh-miller` and `cramer-rh`. What we have that it does not: a human reading of the primary sources where reachable, with the hypothesis quoted and graded; the claimed layer of 12 December 2026, absent from its proof-status file, with the fidelity analysis of Section 2.5; the mapping from each row to a Lean declaration; the two lemmas; and the positions of the maintainers. Twenty-eight of our rows correspond to 22 of its entries. We agree with its codes on all of them except the factoring entry, which it codes GRH-Dirichlet together with GRH-Hecke and we code "not determined". On Schoenfeld's entry we repeat its own caveat: the Lean proof uses `native_decide` (24 calls per the repository README, 23 per the catalogue; we did not count them), so the entry is `unlocked` and not `lean-verified`. Its note on Bach's entry states the conclusion of our Lemma 1 without proof or bound.

We propose coordination, and the repository holds a message to the maintainer (`letters/to_assuming_rh_maintainer.md`) that offers three things: our audited rows in its YAML format, so that its entries can move to `human-checked`; a new status between `still-conditional` and `unlocked` for hypotheses covered by the claimed layer; and a joint relabel proposal to the three software projects. We cite the catalogue at a fixed version and link our rows to its entries by slug.

## 8. Limitations

The ledger is a snapshot of 13 December 2026. The claimed layer had one day of public exposure when we wrote; OpenAI withdrew three manuscripts in October 2026 for a sign error, and if the Dedekind, Hecke or Artin development falls, the column O empties and its rows return to N. The certified layer carries a distinction the reader should keep: the joint statement of the Lean FRO and the Mathlib Initiative names the Riemann hypothesis, and the Dirichlet part, on which every code A row of family Dirichlet depends, rests on replays and comparisons with less checking.

Twenty-four of the 51 rows are graded [S]; the ledger marks each. Fourteen primary sources of the original audit were read only through secondary citations, because no open copy was reachable: Ankeny (1952); Bach (1990); Bach and Sorenson (1996); Shoup (1990); Shoup (1992); Buchmann and Shoup (1996); Huang (1985, 1991); Rónyai (1989, 1992); Evdokimov (1994); Hafner and McCurley (1989); Buchmann (1990); Hamdy and Möller (2000); Lagarias and Odlyzko (1977); Hooley (1967). This version rests, for these sources, on the secondary readings named in the ledger rows, and the following facts carry that limitation, in order of weight. Bach (1990): the definition of ERH in its Section 3 and the statements and proofs of Theorems 2, 3 and 4 were read through the secondary sources listed in the ledger rows (Jeřábek, 2016; Grenié and Molteni, 2018; Wesolowski, 2018; the catalogue), so the character-by-character question of Section 5.1 stays open. Bach and Sorenson (1996): Theorem 5.1 and its constants are quoted from the catalogue and from memory of the published statement, and Proposition 2 and Corollary 3 depend on them. Hafner and McCurley (1989): Theorem 2 is quoted as the catalogue quotes it from Schoof. Schoenfeld (1976): the constants and thresholds agree across the five secondary sources named in the row, and the Lean replay of the bounds uses `native_decide` 24 times per the repository README and 23 per the catalogue. Shoup (1990, 1992): the PDF files have no extractable text, so the rows follow the catalogue's reading of which part of each paper is conditional. Evdokimov (1994), Rónyai (1992), Hamdy and Möller (2000) and Huang (1991): blocked by their publishers, read through the citations named in the rows. Two further sources carry a limitation of the same kind. Adleman and Lenstra (1986): the statement of Proposition 3 was read in the Leiden preprint, its proof was not analysed, and the field it uses is inferred, as the ledger records. Koiran and Perifel (2011): not read, and which GRH its proof uses was not checked.

Nine rows carry an inference [I] about the family: Adleman and Lenstra and Shoup (1990) (Kummer, by Lemma 2 and inheritance), Bürgisser and Koiran and Perifel (Dedekind, by inheritance from Koiran), Hamdy and Möller (Hecke, by inheritance from Hafner and McCurley), and the four rows coded N where we refused to infer. The genus-theory facts of Section 5.1 are standard and are cited by book, without theorem numbers. Proposition 2 and Corollary 3 depend on a theorem we could not read, and their statements say so. In the ledger, the notes column flags each fact taken from a secondary source or from memory that was not checked against a primary source, as the schema describes; this article states each of those facts with the same caveat in prose.

We did not search Mathstodon, the Lean Zulip outside its public archive, or pari-dev beyond November and December 2026. We did not read the current Magma handbook, which refused the connection; our Magma quotations come from version 2.19.8. We ran no Lean code and checked no axioms ourselves; the axiom statements in the ledger are quoted from READMEs and from the catalogue. Of the OpenAI development we read the comparator files that state `extended_riemann_hypothesis`, `exists_heckeLFunction` and `exists_artinLFunction`; the proofs of the last two live in its module `Main.lean`, which `formalization.yaml` v0.4 lists as proved and which we did not read.

## Data availability

The ledger (`data/ledger.csv`), its readable copy (`data/ledger.md`), the column guide (`data/schema.md`), the counts (`data/coverage_summary.csv`), the generating script (`data/build_ledger.py`) and the letter to the maintainer of `assuming-rh` (`letters/`) are in the folder `05-which-grh-ledger` of the public repository https://github.com/luisrodolfomx/najera-aimath, and are linked from https://luisrodolfo.com/investigacion.html. The sources downloaded during the audit (the pari-users thread of 6 December 2026, 41 catalogue entries with the listing and proof-status file, the OpenAI comparator files and formalization catalogue v0.4, and Alpöge's `Statements.lean` and `Main.lean`) were read in a sandbox and are cited with access dates. No code from the analysed repositories was executed.

## Declaration on the use of artificial intelligence

The author used Claude (Anthropic) as a research assistant for retrieving and extracting documents, drafting the ledger rows from the author's memos and drafting the text under the author's direction; the audit decisions, the lemmas and their proofs, and the final text are the author's responsibility. No AI system is an author of this article. The article studies machine-generated mathematics and takes no position on the truth of the claimed theorems.

## References

Adleman, L. M., & Lenstra, H. W. (1986). Finding irreducible polynomials over finite fields. In Proceedings of the 18th ACM Symposium on Theory of Computing (pp. 350-355). ACM.

Alderliefste (2026). [Hilbert's Nullstellensatz in AM from a zero-free half-plane for Dedekind zeta functions]. Hexagon, hexagon:2611.01018v2, 25 November 2026 (v2, 2 December 2026). Labelled "Primarily AI-generated text".

Allombert, B. (2026). Re: Does GRH for Dirichlet L-functions alone make bnfinit / quadclassunit unconditional? pari-users mailing list, 6 December 2026, msg00003. https://pari.math.u-bordeaux.fr/archives/pari-users-2612/msg00003.html (accessed 13 December 2026).

Alpöge, L., with Claude (2026). A proof of the Riemann hypothesis and of the generalized Riemann hypothesis for Dirichlet L-functions, in Lean 4. Community copy: https://github.com/leanprover-community/riemann-hypothesis (original release 20 November 2026; condensed version 25 November 2026; accessed 13 December 2026).

amrehan (2026). grh-miller: Lean 4 formalization of Bach's bound and the deterministic Miller test under GRH for Dirichlet L-functions. GitHub repository, commit e3e573a104d3. https://github.com/amrehan/grh-miller (accessed 13 December 2026).

Ankeny, N. C. (1952). The least quadratic non residue. Annals of Mathematics, 55, 65-72.

Anthropic (2026). VP is not VNP. Paper by Claude with Lean development, formal-math repository, 23 November 2026. https://github.com/anthropics/formal-math (accessed 13 December 2026).

Arias de Reyna, J., & Toulisse, J. (2013). The n-th prime asymptotically. Journal de Théorie des Nombres de Bordeaux, 25, 521-555. arXiv:1203.5413.

Bach, E. (1990). Explicit bounds for primality testing and related problems. Mathematics of Computation, 55, 355-380.

Bach, E., & Sorenson, J. (1996). Explicit bounds for primes in residue classes. Mathematics of Computation, 65, 1717-1735.

Belabas, K., Diaz y Diaz, F., & Friedman, E. (2008). Small generators of the ideal class group. Mathematics of Computation, 77, 1185-1197.

Beullens, W., Kleinjung, T., & Vercauteren, F. (2019). CSI-FiSh: efficient isogeny based signatures through class group computations. In Advances in Cryptology, ASIACRYPT 2019 (LNCS 11921, pp. 227-247). Springer.

Biasse, J.-F., & Song, F. (2016). Efficient quantum algorithms for computing class groups and solving the principal ideal problem in arbitrary degree number fields. In Proceedings of SODA 2016. Revised version arXiv:2510.02280v2 (2025).

Buchmann, J. (1990). A subexponential algorithm for the determination of class groups and regulators of algebraic number fields. In Séminaire de Théorie des Nombres, Paris 1988-89 (Progress in Mathematics 91, pp. 27-41). Birkhäuser.

Buchmann, J., & Shoup, V. (1996). Constructing nonresidues in finite fields and the Extended Riemann Hypothesis. Mathematics of Computation, 65, 1311-1326.

Bürgisser, P. (1999). On the structure of Valiant's complexity classes. Discrete Mathematics and Theoretical Computer Science, 3, 73-94.

Bürgisser, P. (2000). Cook's versus Valiant's hypothesis. Theoretical Computer Science, 235, 71-88.

Carneiro, E., Milinovich, M. B., & Soundararajan, K. (2019). Fourier optimization and prime gaps. Commentarii Mathematici Helvetici, 94, 533-568. arXiv:1708.04122.

Chamberland, M., & Straub, A. (2026). Weakening the Legendre conjecture. arXiv:2602.22502, 26 February 2026.

Cox, D. A. (1989). Primes of the form x² + ny²: Fermat, class field theory, and complex multiplication. Wiley.

Cramér, H. (1920). Some theorems concerning prime numbers. Arkiv för Matematik, Astronomi och Fysik, 15(5), 1-32.

de Boer, K., Pellet-Mary, A., & Wesolowski, B. (2026). Rigorous methods for computational number theory. arXiv:2512.01588v2.

Dudek, A. W. (2015). On the Riemann hypothesis and the difference between primes. International Journal of Number Theory, 11, 771-778. arXiv:1402.6417.

Dudek, A. W., Grenié, L., & Molteni, G. (2016). Primes in explicit short intervals on RH. International Journal of Number Theory, 12, 1391-1407.

Elsenhans, A.-S., & Voight, J. (2025). [Computing class groups: proof levels and the GRH]. arXiv:2510.05501.

Evdokimov, S. A. (1989). Factorization of a solvable polynomial over finite fields and the generalized Riemann hypothesis. Zapiski Nauchnykh Seminarov LOMI, 176, 104-117.

Evdokimov, S. A. (1994). Factorization of polynomials over finite fields in subexponential time under GRH. In Algorithmic Number Theory, ANTS I (LNCS 877, pp. 209-219). Springer.

FibonacciAi (2026). grh-flags: a per-field checker of GRH coverage. GitHub repository, 28 November 2026 (accessed 13 December 2026).

Grenié, L., & Molteni, G. (2018). Explicit bounds for generators of the class group. Mathematics of Computation, 87, 2483-2511.

Hafner, J. L., & McCurley, K. S. (1989). A rigorous subexponential algorithm for computation of class groups. Journal of the American Mathematical Society, 2, 837-850.

Hamdy, S., & Möller, B. (2000). Security of cryptosystems based on class groups of imaginary quadratic orders. In Advances in Cryptology, ASIACRYPT 2000 (LNCS 1976, pp. 234-247). Springer.

Hasse, H. (1951). Zur Geschlechtertheorie in quadratischen Zahlkörpern. Journal of the Mathematical Society of Japan, 3, 45-51.

Hooley, C. (1967). On Artin's conjecture. Journal für die reine und angewandte Mathematik, 225, 209-220.

Hoshi, A., & Iida (2026). [Certified class group computations with bnfcertify]. arXiv:2603.18802.

Huang, M.-D. (1991). Generalized Riemann hypothesis and factoring polynomials over finite fields. Journal of Algorithms, 12, 464-481.

Imran (2026). Exact quantum splitting and the structure of finite algebras. arXiv:2608.30340v2, 16 October 2026.

Ivanyos, G., Karpinski, M., Rónyai, L., & Saxena, N. (2012). Trading GRH for algebra: algorithms for factoring polynomials and related structures. Mathematics of Computation, 81, 493-531.

James K (2026). Does GRH for Dirichlet L-functions alone make bnfinit / quadclassunit unconditional? pari-users mailing list, 6 December 2026, msg00002 and msg00004. https://pari.math.u-bordeaux.fr/archives/pari-users-2612/msg00002.html (accessed 13 December 2026).

Jeřábek, E. (2016). Integer factoring and modular square roots. Journal of Computer and System Sciences, 82, 380-394. arXiv:1207.5220.

Koiran, P. (1996a). Hilbert's Nullstellensatz is in the polynomial hierarchy. Journal of Complexity, 12, 273-286.

Koiran, P. (1996b). Hilbert's Nullstellensatz is in the polynomial hierarchy. DIMACS Technical Report 96-27 (revised version, states membership in AM).

Koiran, P., & Perifel, S. (2011). Interpolation in Valiant's theory. Computational Complexity, 20, 1-20.

Lagarias, J. C., & Odlyzko, A. M. (1977). Effective versions of the Chebotarev density theorem. In Algebraic Number Fields (Durham 1975) (pp. 409-464). Academic Press.

Lagarias, J. C., Montgomery, H. L., & Odlyzko, A. M. (1979). A bound for the least prime ideal in the Chebotarev density theorem. Inventiones Mathematicae, 54, 271-296.

Lamzouri, Y., Li, X., & Soundararajan, K. (2015). Conditional bounds for the least quadratic non-residue and related problems. Mathematics of Computation, 84, 2391-2412. Corrigendum: 86 (2017), 2551-2554. arXiv:1309.3595v3.

Lean community (2026). Lean verification of the Riemann Hypothesis: joint statement by the Lean and Mathlib communities, endorsed by the Lean FRO and the Mathlib Initiative. 21 November 2026. https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ (accessed 13 December 2026).

Lemmermeyer, F. (2000). Reciprocity laws: from Euler to Eisenstein. Springer.

Miller, G. L. (1976). Riemann's hypothesis and tests for primality. Journal of Computer and System Sciences, 13, 300-317.

Moree, P. (2012). Artin's primitive root conjecture: a survey. Integers, 12(6), 1305-1416. arXiv:math/0412262.

OpenAI (2026a). The extended Riemann hypothesis for Dedekind zeta functions, with Hecke and Artin L-functions. openai/math repository, 12 December 2026; comparator files lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean and HeckeArtin.lean. https://github.com/openai/math (accessed 13 December 2026).

OpenAI (2026b). formalization.yaml, version v0.4. openai/math repository (accessed 13 December 2026).

OpenAI (2026c). Deterministic polynomial factorization over prime fields. openai/math preprint, family 142, 4 October 2026; and Primitive roots for every admissible integer base, family 029, 4 October 2026.

Page, A. (2026). Re: Does GRH for Dirichlet L-functions alone make bnfinit / quadclassunit unconditional? pari-users mailing list, 6 December 2026, msg00005. https://pari.math.u-bordeaux.fr/archives/pari-users-2612/msg00005.html (accessed 13 December 2026).

PARI Group (2026). PARI/GP user's guide: General number fields (bnfinit, bnfcertify); Arithmetic functions (quadclassunit, isprime, ispseudoprime, ffinit). https://pari.math.u-bordeaux.fr/dochtml/html/ (accessed 13 December 2026).

Qin, Y., & Sun, Z. (2026). [A deterministic primality test in almost cubic time under GRH for Dirichlet L-functions]. arXiv:2612.17054, 10 December 2026.

RiskAverseTech (2026). assuming-rh: an open map of which theorems proved assuming the Riemann Hypothesis the announced proof would settle. GitHub repository and site, maintained by Jaz; data/meta/proof-status.yaml last updated 25 November 2026. https://github.com/RiskAverseTech/assuming-rh and https://riskaversetech.github.io/assuming-rh/ (accessed 13 December 2026).

Rojas, J. M., & Zhu, Y. (2018). Dedekind zeta zeroes and faster complex dimension computation. Preprint.

Rónyai, L. (1992). Galois groups and factoring polynomials over finite fields. SIAM Journal on Discrete Mathematics, 5, 345-365.

Rubinstein, M. (2026). Independent checks of the Alpöge-Claude GRH archive and of the OpenAI ERH development. https://www.math.uwaterloo.ca/~mrubinst/ (accessed 13 December 2026).

SageMath developers (2026). Sage reference manual: number fields, class_group, unit_group, hilbert_symbol_negative_at_S. https://doc.sagemath.org/ (accessed 13 December 2026).

Schoenfeld, L. (1976). Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II. Mathematics of Computation, 30, 337-360.

senamakel (2026a). cramer-rh: Cramér's prime-gap and mean-square theorems under RH in Lean. GitHub repository, commit c465db4c64dc (accessed 13 December 2026).

senamakel (2026b). schoenfeld-rh: Schoenfeld's bounds from RH in Lean. GitHub repository (accessed 13 December 2026).

Shoup, V. (1990). New algorithms for finding irreducible polynomials over finite fields. Mathematics of Computation, 54, 435-447.

Shoup, V. (1992). Searching for primitive roots in finite fields. Mathematics of Computation, 58, 369-380.

Spaenlehauer, P.-J. (2026). Deterministic root-finding over finite fields with elliptic curves. arXiv:2610.32508, 23 October 2026.

Sutherland, A. V. (2026). Independent replays of the Alpöge-Claude GRH archive and of the OpenAI ERH development. https://math.mit.edu/~drew/grh and https://math.mit.edu/~drew/erh (accessed 13 December 2026).

Wesolowski, B. (2018). Generating subgroups of ray class groups with small prime ideals. In ANTS XIII, Open Book Series 2 (2019), 461-478. arXiv:1807.01561.

Wikipedia contributors (2026). Generalized Riemann hypothesis; Artin's conjecture on primitive roots. Wikipedia (accessed 13 December 2026).
