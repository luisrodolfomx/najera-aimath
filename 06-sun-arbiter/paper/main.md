% A finite arbiter for a border-rank dispute: can Sun's certificate for ⟨32,32,32⟩ be reconstructed and checked?
% Luis Rodolfo Nájera Ramírez
% M.Sc. in Computer Science and Telecommunications; B.Eng. in Computer Systems (ESCOM, Instituto Politécnico Nacional). Doctoral candidate, Doctorado en Gestión e Innovación Tecnológica, Universidad Tecnológica Latinoamericana en Línea (UTEL), Mexico City; Chief Technology Officer, Sisvox Soft México, Mexico City. Corresponding author: www.luisrodolfo@gmail.com. ORCID: 0009-0008-7239-9969

Version 1.0, 13 December 2026. Preprint.

## Abstract

Two 2026 preprints make incompatible statements about the border rank of the 32 × 32 matrix multiplication tensor. Zhi-Wei Sun (arXiv:2610.13971v1) claims an explicit degeneration with 2048 terms. OpenAI's manuscript "The matrix multiplication exponent is nine fourths" (24 November 2026) proves, on paper, that the geometric border rank of ⟨n,n,n⟩ is at least n^{9/4}, which is 2436 at n = 32. At most one is right. Computation can decide one side only: a border-rank upper bound is a polynomial identity that a laptop checks in seconds; a lower bound of this kind is not checkable at n = 32 by any known method. We release a generic verifier for Laurent-polynomial border-rank certificates over a prime field or over Q, with an exact mode and a Schwartz-Zippel mode, tested on Strassen, Bini-Capovani-Lotti-Romani, Schönhage and Coppersmith-Winograd certificates. We then try to reconstruct Sun's certificate from his own "reconstruction protocol". Every finite statement written as a formula passes: the packet table, Proposition 5.1, the five-empty module, the rank-four lemmas, the Weyl identities. The three side maps that constitute the certificate are never written, and the reconstruction stops at Section 8. One structural fact sharpens the gap: the "zero-fibre tensor" used as the local leading tensor is isomorphic to sixteen disjoint copies of ⟨2,2,2⟩ and has an explicit rank-112 decomposition, so the claim rests on an unwritten finer tensor whose border rank would have to be exactly 128. The outcome is the "not reconstructible" scenario. We discuss the verification debt on both sides and include a letter to the author.

**Keywords:** border rank; matrix multiplication; tensor degeneration; Schwartz-Zippel; verification debt; AI-assisted mathematics.

## 1. The dispute

### 1.1 Sun's claim

Zhi-Wei Sun's preprint "Tensor degenerations for matrix multiplication" carries the arXiv stamp "arXiv:2610.13971v1 [math.GM] 14 Sep 2026". Its abstract announces, for every field K and every integer n ≥ 5, the bound R̲_K(M_{2^n}) ≤ 2^{2n+1} on the border rank of the 2^n × 2^n matrix multiplication tensor, and concludes that the exponent ω(K) equals 2. The abstract also describes the paper as self-contained for verification: "The implementation disclosure and appendices in this paper give fixed source maps, interpolation data, terminal incidence ledgers, and deterministic check counts for independent reconstruction."

The smallest case stated with a construction is Theorem 1.3(a): M_32 is a degeneration of D_16 ⊠ (14 C_3 ⊕ 6 C_2 ⊕ 7 W ⊕ 5 D_4), where D_r is the diagonal tensor, C_q the big Coppersmith-Winograd tensor, W the corner tensor, and ⊠ the Kronecker product. The source has border rank at most 16 × (14 × 5 + 6 × 4 + 7 × 2 + 5 × 4) = 2048. Remark 1.3 calls this "the primary corrected construction". Theorem 1.3 requires characteristic different from 2; for characteristic 2, Lemma 10.6 asserts a certificate "which may be written with diagonal rank-one sources as" M_32 ⊴ D_{2^{11}}, border rank at most 2048 again.

Section 13.4 of the paper is titled "Independent reconstruction recipe" and begins: "An independent implementation needs no parameter search. Instantiate the source realizations used in Lemma 2.6, then use the packet and source-resolved tables of Appendix A to form the three side maps." The acknowledgement states: "This research was done with the aid of AI under the author's guidance. In particular, all the tables and numerical data were produced by AI."

### 1.2 OpenAI's claim

OpenAI's manuscript, "OpenAI · November 24, 2026 edition" according to its README, states in Corollary 1.2: "For every n ≥ 2 and every field F, the geometric border rank of T_n is at least n^{9/4}, and the asymptotic rank of T_n over F equals n^{9/4}. Every formal arithmetic circuit over F for this product has at least ⌈n^{9/4}/2⌉ nonscalar multiplication or division gates." Geometric border rank is defined there as membership in the Zariski closure, over the algebraic closure, of the tensors computed with a given number of products. This is the border rank that Sun uses. At n = 32 the bound reads R̲(M_32) ≥ ⌈32^{9/4}⌉ = ⌈2435.496⌉ = 2436.

The manuscript names the conflict. After the proof of Corollary 1.2 it says: "At finite sizes, Corollary 1.2 also conflicts with the dyadic border-rank estimate proposed in the first version of Sun's preprint. At n = 2^8 the proposed upper bound is 2^{17} and our lower bound is 2^{18}." The bibliography cites arXiv:2610.13971v1 without comment.

The Lean status is narrower than the paper. The README says: "The Lean development proves the square exponent 9/4 for division-free circuits computing formal polynomial identities over every field." The scope document lean/docs/107.md repeats that the model "counts additions, subtractions, and multiplications in division-free programs". Neither document mentions a formalization of the finite constant ⌈n^{9/4}/2⌉, of border rank, or of division gates. The Lean scope of the OpenAI exponent result is described here from README.md and lean/docs/107.md; the Lean proof modules were not read. The border-rank bound at n = 32 is a paper-only statement.

### 1.3 Why both cannot hold

Sun's Theorem 1.3(a) gives R̲(M_32) ≤ 2048 over every field of characteristic not 2, including C. OpenAI's Corollary 1.2 gives R̲(M_32) ≥ 2436 over every field. The proven record is below both: Landsberg and Ottaviani proved R̲(M_n) ≥ 2n² − n, which is 2016 at n = 32 (arXiv:1112.6007), and Landsberg and Michałek proved R̲(M_n) ≥ 2n² − ⌈log_2 n⌉ − 1, which is 2042 (arXiv:1608.07486). Sun's 2048 sits six above it, OpenAI's 2436 sits 394 above it, and nothing published before 2026 contradicts either claim. The two lower-bound constants, 2016 for Landsberg and Ottaviani and 2042 for Landsberg and Michałek at n = 32, are quoted from the abstracts of the cited papers; their proofs were not re-read for this article.

## 2. Why computation can decide one side only

A border-rank upper bound is a finite object. If Sun's three side maps A(t), B(t), C(t) were available, the statement (A(t) ⊗ B(t) ⊗ C(t)) S = t^h M_32 + O(t^{h+1}) would be an identity between Laurent polynomials with 1024³ coefficients, each a finite sum. It can be checked coefficient by coefficient, or contracted with random vectors over a finite field and checked as a univariate identity. The cost is a few million field operations per random trial. A failure produces a witness: a degree and an index triple where the two sides differ. Eight passes over a field of 311 elements leave an error probability below (3/311)^8 ≈ 7 × 10^{-17} if the certificate were false. The check requires no understanding of the construction. It requires the construction.

A border-rank lower bound of the kind OpenAI states is not a finite object at n = 32. The certifiable methods are flattenings and their Koszul refinements; they give about 2n² for matrix multiplication, which is why 2042 is the record, and barrier results show that rank-type methods cannot exceed a constant multiple of n² (Efremenko, Garg, Oliveira and Wigderson; Gałązka). The barrier is cited here from the abstract of Efremenko, Garg, Oliveira and Wigderson, which states that rank methods cannot prove tensor-rank lower bounds above 8N for 3-tensors of side N, hence above 8n² for ⟨n,n,n⟩, and which does not name matrix multiplication; Gałązka's barrier for flattening-type methods is cited as reported in the later lower-bound literature. Neither constant was rederived for this article, and the argument uses only the qualitative statement. Border apolarity has been applied to M_3 only. OpenAI's own proof goes through tensor powers, asymptotic rank and a volume bound for list-distinctness networks, with no finite-n certificate as a by-product. Refuting the bound from scratch would mean finding a 2435-term border-rank decomposition of M_32 by optimization in about 6 × 10^6 parameters, in a field where the border rank of M_3 is still open.

The arbiter is therefore asymmetric. A reconstructed and verified certificate from Sun would refute OpenAI's Corollary 1.2 and, through it, the main theorem. A failed certificate, or an unreconstructible one, says nothing about OpenAI's bound. It only removes the single known conflict.

## 3. The verifier

### 3.1 Certificate format

The verifier reads a JSON document with a prime p or "Q" as the field, the dimensions (a, b, c), the target order h, the target tensor, and either r triples (u_i, v_i, w_i) of sparse Laurent vectors ("terms" form) or a source tensor with three Laurent matrices ("degeneration" form). A Laurent polynomial is a list of [exponent, coefficient] pairs with integer or rational coefficients. Tensors are built from sparse lists, ⟨n,m,p⟩ = Σ e_{ij} ⊗ e_{jk} ⊗ e_{ki}, diagonal tensors, W, the big Coppersmith-Winograd tensors C_q, Kronecker products and direct sums. The module docstring documents the format.

In degeneration form every monomial of the source becomes one rank-one Laurent term, so both forms run on one engine. A function `compose` substitutes a border-rank certificate of the source into a degeneration through s = t^N, the device of Sun's Section 13.1 and Lemma 10.2, and returns a single-parameter certificate with as many terms as the border-rank budget of the source.

### 3.2 Algorithm and error bound

Exact mode accumulates, for each target index (i, j, k), the Laurent polynomial Σ_i u_i[i](t) v_i[j](t) w_i[k](t) truncated above degree h, over F_p or over Q with exact fractions, and requires every coefficient below h to vanish and the coefficient at h to equal the target entry. On failure it reports the smallest degree and the first index where the sides differ, with expected and obtained values. The partial product u v is truncated at h minus the smallest exponent in w, so negative exponents in the third factor are handled; a first version truncated at h and failed on a correct certificate, which the test suite caught.

Schwartz-Zippel mode draws x, y, z uniformly over F_p, computes P(t) = Σ_i ⟨u_i(t), x⟩ ⟨v_i(t), y⟩ ⟨w_i(t), z⟩ truncated above h, and compares its coefficients with 0 below h and with T(x, y, z) at h. Each coefficient of the difference is a trilinear form of degree 3, so a nonzero one vanishes at a uniform point with probability at most 3/p, and a false certificate passes m trials with probability at most (3/p)^m. Rational certificates are reduced modulo 2^{61} − 1 for this mode.

### 3.3 Tests

Table 1 lists the test suite. All certificates were written from the published formulas and pass in both modes over Q and modulo 311, Sun's reference field; two deliberately broken ones fail with the expected witness. Timings are pure Python 3.14 on a laptop.

**Table 1.** Verifier tests (`data/test_results.md`).

| certificate | tensor | terms | h | exact | SZ | witness on failure |
|---|---|---|---|---|---|---|
| Strassen 1969 | ⟨2,2,2⟩ | 7 | 0 | pass, 0.3 ms | pass | |
| W = x_∞ y_0 z_0 + x_0 y_∞ z_0 + x_0 y_0 z_∞ | 2 × 2 × 2 | 2 | 1 | pass | pass | |
| Bini, Capovani, Lotti, Romani 1979 | 2 × 2 product without z_22 | 5 | 1 | pass, 0.5 ms | pass | |
| Schönhage 1981 | ⟨3,1,3⟩ ⊕ ⟨1,4,1⟩ (rank 13) | 10 | 2 | pass, 0.5 ms | pass | |
| Coppersmith-Winograd C_3 (Sun Lemma 2.2) | 5 × 5 × 5 | 5 | 2 | pass, 1.1 ms | pass | |
| Coppersmith-Winograd C_2 (Sun Lemma 2.4) | 4 × 4 × 4 | 4 | 2 | pass, 0.4 ms | pass | |
| Sun Lemma 7.1, A_can | 4 × 4 × 3 | 4 | 0 | pass | pass | |
| Sun Lemma 9.1, active lift | 4 × 4 × 4 | 4 | 0 | pass | pass | |
| Sun Lemma 6.2, five-empty module (degeneration of 5 C_3) | 23 × 24 × 17 | 57 monomials | 0 | pass, 1.2 ms | pass | |
| same, composed with five C_3 certificates, s = t^{11} | 23 × 24 × 17 | 25 | 22 | pass, 9.9 ms | pass | |
| zero-fibre tensor of Sun Section 4 as Walsh ⊗ Strassen | 64 × 64 × 64 | 112 | 0 | pass, 22.5 s | pass | |
| Strassen with one sign flipped | ⟨2,2,2⟩ | 7 | 0 | fail | fail | degree 0, index (1,2,0): expected 1, got −1 |
| C_3 with a wrong scalar | 5 × 5 × 5 | 5 | 2 | fail | fail | degree 0, index (0,0,0): expected 0, got 1 |

The Bini, Capovani, Lotti and Romani products (p_1 = (x_12 + ε x_22) y_21, p_2 = x_11 (y_11 + ε y_12), p_3 = x_12 (y_11 + y_21 + ε y_22), p_4 = (x_11 + x_12 + ε x_21) y_11, p_5 = (x_12 + ε x_21)(y_11 + ε y_22)) and Schönhage's ten products were transcribed from Bläser's survey, Sections 6 and 7. Both passed at first attempt.

## 4. The reconstruction attempt

The full log, with status codes for every step, is `data/reconstruction_log.md`. We summarize it.

### 4.1 What was specified and passed

The target side is fully specified. Section 4 relabels the 1024 coordinates of each side of M_32 by a row h ∈ F_2^4 and an orbit label u = (q, ε, a) ∈ F_2^4 × F_2 × F_2, and defines a linear "defect" map whose zero fibre has 2048 elements. We verified Lemma 4.1 (2048 = 1954 + 31 + 31 + 31 + 1) and Proposition 4.1 (the 16 × 2048 row translates are the 32³ monomials of M_32, once each).

The source side is fully specified. Section 5 lists 32 packets, each a C_3 or C_2, with a layer, a state, a character and a mask of retained supports. We regenerated the table from the stated rules and it agrees with the printed one in all 32 rows. The "354 packet-support identities" are 22 × 12 + 10 × 9 coefficient conditions, 128 of them retained with coefficient 1/128.

Proposition 5.1, the Walsh selection identity (5.1), passes under its literal reading at all 256 pairs (r, β). Section 8's finite data pass: the three row maps and all seven nonempty partial sums have rank 4 over F_2, and the Weyl relations (8.4) to (8.6) and the orthogonality (8.2) hold. The five-empty module of Section 6.5, given by explicit matrices and Laurent maps of five copies of C_3, degenerates with no negative coefficient to exactly the tensor (6.6) of Lemma 6.2, over Q and modulo 311. Lemma 7.1 and Lemma 9.1, the two rank-four devices, pass.

### 4.2 Where it stopped

The certificate is three Laurent matrices of size 1024 × 2048. To write them one needs, for each source coordinate (row, packet, colour), a Laurent vector in the 1024 target coordinates. The paper supplies local Laurent maps into module-local coordinates for some modules (Sections 6.3, 6.5, 7), scalar records and a selection identity (Sections 5 and A.4), label counts per sector (Appendix B.2) and the Walsh and Weyl identities (Section 8). It does not supply the linear map from module-local coordinates to target coordinates. Section 8 says: "On each side define one fixed linear map as the direct sum of the dense-character map and the completion-orbit map, and compose this map directly with the source-level Laurent maps". The two maps are named, not defined. The proof of Theorem 8.1 says that "Formula (8.2) performs the row and absolute-character selection" and that equations (8.3) to (8.6), "together with the central Mat2 factor, identify the sixteen translates with all 16 × 2048 = 32768 matrix-unit cycles." The "central Mat2 factor" and the "physical-incidence decoder" appear nowhere as formulas.

Filling this would require three families of choices: the assignment of the 1954 dense classes to module records through the Walsh selection, the assignment of the 93 one-bar labels to module endpoint coordinates, and the composition of the row and Weyl maps on each side. The text gives counts and existence statements, and no rule to pick among the candidates. By the stop rule, which ends the reconstruction at the first step that cannot be filled without guessing, the reconstruction ends here. The tangent companions of 6.2 and the exceptional blocks of 6.4 are described in words or depend on the same missing passage; the singular active compiler of 6.3 is a literal map whose expansion matches the stated output under two interpretive choices that the text leaves open.

### 4.3 A structural fact about the local leading tensor

The paper states its local leading tensor explicitly: "the complete degree-zero local output is T_dense + T_comp (6.8), with no negative coefficient and no off-defect completion term" (Section 6.6), and "the terminal local support is the full 2048-element zero fibre and contains no off-defect class" (proof of Theorem 8.1). Call this 64 × 64 × 64 tensor with 2048 monomials T_fib.

We computed that T_fib equals, after a permutation of coordinates on each side, G_4 ⊠ ⟨2,2,2⟩, where G_4 = Σ_{q,r ∈ F_2^4} x_q ⊗ y_r ⊗ z_{q+r} is the multiplication tensor of the group algebra of F_2^4. The reason is elementary: the defect equations split into q + r + s = 0 on F_2^4 and three equations on (F_2²)³ whose eight solutions, written with i = a, j = a + ε, k = a + ε + δ, are the monomials x_{ij} y_{jk} z_{ki} of 2 × 2 matrix multiplication. Where 2 is invertible the Walsh transform turns G_4 into D_16, so T_fib is isomorphic to sixteen disjoint copies of ⟨2,2,2⟩ and Strassen gives it rank at most 16 × 7 = 112. We wrote the 112-term decomposition as a certificate and verified it exactly over Q and modulo 311.

Three consequences follow. First, the paper's local statement, that T_fib is a degeneration of a source of border rank 128, is true and weak; an exact rank-112 decomposition exists, so no evidence for the construction's novelty lives at the local level. Second, if the Section 8 maps were fixed linear maps of Laurent degree zero applied to the sixteen row copies of T_fib, as the phrase "one fixed linear map" suggests and as Theorem 3.1 says for the 64 case ("all added quotient maps have Laurent degree zero"), then M_32 would be a degeneration of D_16 ⊠ T_fib with border rank at most 16 × 112 = 1792, below the Landsberg and Ottaviani bound 2016 over C. That reading is impossible. Third, the paper anticipates the objection: before the leading coefficient is taken "the dense target coordinates, completion endpoint coordinates, packet characters, row coordinates, and absolute-character coordinates are distinct direct-sum coordinates on each tensor factor", and "No character-resolved packet is first collapsed to a scalar one-row ledger and no quotient is taken before this composition." Under this reading the relevant local object is a tensor T* on a finer coordinate system, with T_fib as its image under what the paper calls physical identification. If Theorem 1.3(a) holds, T* has border rank exactly 128: at most 128 as a leading coefficient of the source, at least 2042/16 > 127 by Landsberg and Michałek. The paper never writes T*: no dimension of the finer spaces, no list of monomials, no side map. The audit counts of Section 12 and Appendix B.2 (2048 classes, 354 identities, profile (31, 31, 31), the 32³ bijection) concern T_fib, which has rank 112, and do not constrain T*.

This is the exact form of the gap: the object whose border rank carries the claim is not in the paper.

## 5. Outcome and interpretation

The feasibility analysis that preceded this study, which is part of this article's repository folder, listed three scenarios. Sun correct: a verified 2048-term certificate refutes OpenAI's Corollary 1.2 and the exponent theorem behind it. Sun wrong: a reconstructed certificate fails a polynomial identity and the conflict dissolves. Not reconstructible: the paper's own protocol does not determine the certificate. We ended in the third scenario, with more structure than the analysis anticipated.

On Sun's side the verification debt is now located. It is not in the finite tables or in the local modules whose maps are written; those pass. It is in the passage from module-local coordinates to the 1024 target coordinates, which the paper describes and does not define, and in the identity of the finer tensor T* whose border rank would have to be exactly 128. The acknowledgement that "all the tables and numerical data were produced by AI" fits what we found: the parts a machine can emit as a table are present and correct, and the part that requires an explicit global map is present as prose. A referee reading the prose has no way to check it. A machine reading the paper has nothing to run.

On OpenAI's side the debt is of a different kind. The border-rank bound at n = 32 is a paper corollary of a theorem whose Lean formalization, as described in the project's README and in lean/docs/107.md, covers a different model (division-free circuits, no finite constant; the Lean proof modules themselves were not read for this article), and no human review of the lower-bound proof had been published at the time of writing. Our result leaves this debt untouched. It removes the one explicit finite-size challenge to the bound, in the weak sense that the challenge cannot be executed from its published form. It does not confirm the bound. The number 2436 remains a statement that no finite computation can test and that a single explicit 2435-term certificate, from anyone, would refute.

For the broader question of this project, the episode is a clean case of asymmetric checkability. A claim that can be written as a finite certificate carries a duty to publish the certificate in a form a verifier can read; counts and ledgers about the certificate are not the certificate. A claim that cannot be so written carries a duty to publish the proof in a form reviewers can follow and to say which parts are machine-checked. In December 2026 both duties were partly unmet on this one question, and a laptop could resolve exactly one of them.

## 6. Request to the author

The author is sending Professor Sun the request reproduced in the repository as `paper/letter_to_sun.md`. It asks for the three side maps of Theorem 1.3(a) in any machine-readable form, or for the code behind the 133-evaluation reference realization over F_311 of Section 13; it asks which coordinate spaces the "source-resolved" maps of Section 8 act on and what the border rank of the finer local tensor is; and it offers to run the verifier on whatever is sent and to share the result before publication. If a certificate arrives, Section 4 will be replaced by its verification result, pass or fail with the first failing coefficient.

## 7. Reproducibility, data and code availability

All material is public in the folder `06-sun-arbiter` of the repository https://github.com/luisrodolfomx/najera-aimath: the verifier, the fourteen certificates, the reconstruction log and the structure checks. The same material is linked from https://luisrodolfo.com/investigacion.html. Paths below are relative to that folder. `code/border_rank_verifier.py` is a single pure-Python module with a command-line interface: `python border_rank_verifier.py verify cert.json --mode both --trials 8` and `python border_rank_verifier.py compose top.json source.json out.json`. `code/run_tests.py` regenerates the fourteen certificates in `data/certificates/` and the table `data/test_results.md`. `code/sun_structure_checks.py` regenerates `data/structure_checks.md` and the 112-term certificate. Python 3.14 was used; numpy and sympy are not required. Sun's PDF was fetched from arXiv and read as data; the OpenAI sources are the files intro.tex, consequences.tex, history.tex, main.tex and README.md of the manuscript directory in github.com/openai/math and lean/docs/107.md, snapshot of 13 December 2026. The Bini and Schönhage products were transcribed from Bläser's survey.

Limits. We did not transcribe the exceptional endpoint matrices of Appendix C.2 or the slice matrix M_0 of Section 7.1, both garbled by text extraction and off the critical path. We did not attempt the 64 × 64 or 1024 × 1024 routes or search for a 2435-term certificate. The lower bounds in Section 4.3 are quoted from their arXiv abstracts; the 2016 bound is used only over C.

## AI declaration

This note, the code and the checks were produced by the author with the assistance of an AI model (Claude, Anthropic) operating as a coding and reading assistant under the author's direction. The model extracted and read Sun's preprint and the OpenAI sources, wrote the verifier and the test suite, transcribed the matrices from the layout text, formulated and verified the structural observation of Section 4.3, and wrote the first version of this text. Every numerical statement in the note was produced by running the code in `code/`; every quotation from Sun or OpenAI was copied from the extracted text and can be located by section number. Where a source was read only in part (the Lean scope documents, the abstracts of the lower-bound and barrier papers), the text says so at the point of use. The author takes responsibility for the content.

## References

Bini, D., Capovani, M., Lotti, G. and Romani, F. (1979). O(n^{2.7799}) complexity for n × n approximate matrix multiplication. Information Processing Letters 8(5), 234-235.

Bini, D. (1980). Relations between exact and approximate bilinear algorithms. Applications. Calcolo 17, 87-97.

Bläser, M. (2013). Fast matrix multiplication. Theory of Computing, Graduate Surveys 5, 1-60. https://theoryofcomputing.org/articles/gs005/

Buczyńska, W. and Buczyński, J. (2021). Apolarity, border rank, and multigraded Hilbert scheme. Duke Mathematical Journal 170(16). arXiv:1910.01944.

Conner, A., Harper, A. and Landsberg, J. M. (2019). New lower bounds for matrix multiplication and det_3. arXiv:1911.07981.

Efremenko, K., Garg, A., Oliveira, R. and Wigderson, A. (2018). Barriers for rank methods in arithmetic complexity. ITCS 2018. arXiv:1710.09502.

Landsberg, J. M. (2006). The border rank of the multiplication of 2 × 2 matrices is seven. Journal of the American Mathematical Society 19(2), 447-459. arXiv:math/0407224.

Landsberg, J. M. and Ottaviani, G. (2015). New lower bounds for the border rank of matrix multiplication. Theory of Computing 11, 285-298. arXiv:1112.6007.

Landsberg, J. M. and Michałek, M. (2018). A 2n² − log_2(n) − 1 lower bound for the border rank of matrix multiplication. International Mathematics Research Notices 2018(15), 4722-4733. arXiv:1608.07486.

Lickteig, T. (1984). A note on border rank. Information Processing Letters 18(3), 173-178.

OpenAI (2026). The matrix multiplication exponent is nine fourths. OpenAI Math Release preprint, 24 November 2026. https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026

OpenAI (2026). Exact square and rectangular matrix multiplication exponents over every field. Lean formalization scope, lean/docs/107.md, same repository.

Schönhage, A. (1981). Partial and total matrix multiplication. SIAM Journal on Computing 10(3), 434-455.

Strassen, V. (1969). Gaussian elimination is not optimal. Numerische Mathematik 13, 354-356.

Sun, Z.-W. (2026). Tensor degenerations for matrix multiplication. arXiv:2610.13971v1 [math.GM]. https://arxiv.org/abs/2610.13971
