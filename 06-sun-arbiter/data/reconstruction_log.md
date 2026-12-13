# Reconstruction log: Sun's 2048-term certificate for ⟨32,32,32⟩

Date: 13 December 2026. Source: Zhi-Wei Sun, "Tensor degenerations for matrix multiplication", arXiv:2610.13971v1 [math.GM], stamped "14 Sep 2026" by arXiv, 67 pages. Text extracted locally with `pdftotext` (raw and `-layout` modes); matrices and tables were read from the layout mode. Time box for this log: two hours of reconstruction after a complete reading of the paper. Stop rule: stop at the first step that cannot be filled without guessing, and record the gap.

Notation. Sun writes S ⊴ T when T admits a one-parameter Laurent degeneration whose leading coefficient is S. The claim under test is Theorem 1.3(a): M_32 ⊴ D_16 ⊠ S_2048 with S_2048 = 14 C_3 ⊕ 6 C_2 ⊕ 7 W ⊕ 5 D_4, hence border rank of M_32 at most 16 × 128 = 2048. A full certificate is three Laurent matrices A(t), B(t), C(t) of size 1024 × 2048 (target side 32² = 1024, source side 16 × 128 = 2048) with (A ⊗ B ⊗ C)(D_16 ⊠ S_2048) = t^h M_32 + O(t^{h+1}).

Status codes. **[S+V]** specified in the paper and verified by machine here. **[S]** specified, not verified (time). **[P]** partially specified: a formula exists but a label convention or a map is left to the reader. **[U]** unspecified: described in words, no formula.

## Step 0. What the paper says a reconstruction needs

Section 13.4 ("Independent reconstruction recipe"): "An independent implementation needs no parameter search. Instantiate the source realizations used in Lemma 2.6, then use the packet and source-resolved tables of Appendix A to form the three side maps." Appendix A.11 ("Literal assembly of the three side maps") lists five operations and formula (1.9), Φ_S(t) = ⊕_{h,c} R_{S,h} ∘ F^{den}_{S,h,c} ∘ F^{comp}_{S,h,c} ∘ Ψ_{S,h,c}(t), each factor defined by reference to prose sections. Appendix A is written for the 1024 route; the 32 route is Sections 4 to 8 with the audit table of Appendix B.2.

## Step 1. Target coordinates and the orbit relabeling (Section 4) [S+V]

- I_32 = H_4 × F_2, |I_32| = 32. Orbit labels u = (q, ε, a) ∈ Ω_32 = H_4 × F_2 × F_2 (64 labels per side). Defect map Δ_32(u, v, w) = (q+r+s, b+a+ε, ζ+ε+δ, c+a+ε+δ), formula (4.1).
- Lemma 4.1: zero fibre has 2048 elements, 1954 with no zero label, 31 + 31 + 31 one-bar classes, 1 cubic. **Verified** (`sun_structure_checks.py`, S2): 2048, 1954, 31, 31, 31, 1.
- Proposition 4.1: with X_{h,u} = x_{(h,a),(h+q,a+ε)} and the cyclic analogues, the 16 × 2048 row translates are the 32³ monomials of M_32, once each. **Verified** (S3): 32768 monomials, 32768 distinct.
- What this step gives: a bijection between the monomials of M_32 and pairs (row h, zero-fibre class). It does not involve the source yet.

## Step 2. The source S_2048 and the packet table (Section 5, Appendix A.3) [S+V]

- 32 packets labelled 0..31, label p = κ(s) xor 3λ with κ basis images (2, 5, 8, 16), character χ = A_λ s with the printed 4 × 4 binary matrices A_0, A_1. Types: 22 C_3 and 10 C_2 before puncturing.
- Mask rule: at layer 0 retain {C_1} for χ ∈ {6, 7, 10, 11}, nothing otherwise; at layer 1 retain {A_1, B_1, B_2, C_1, P, Q, R} for χ ∈ {6, 10}, {A_1, A_2, B_1, C_1, P, Q, R} for χ ∈ {7, 11}, {A_1, A_3, B_1, B_2, C_1, P, Q, R} otherwise.
- **Verified** (S1): the regenerated table agrees with the printed one in all 32 rows. Counts: 22 × 12 + 10 × 9 = 354 packet-support pairs in total (the paper's "354 packet-support identities"), 128 retained with coefficient 1/128, 226 omitted.
- Punctures {2, 5, 10, 13, 15, 16, 29} (three C_3, four C_2) become seven W; the five active packets {3, 14, 20, 22, 28} (C_3) become five D_4 (Section 7). Remaining: 14 C_3, 6 C_2. Source cost 14 × 5 + 6 × 4 + 7 × 2 + 5 × 4 = 128. Consistent.
- Scalar restrictions (A.4): x_0 = 1/128, y_0 = z_0 = 1, satellites in {0, 1} by the rule on G_i, x_∞ = (1/128) 1{R ∈ R_p}, y_∞ = 1{Q ∈ R_p}, z_∞ = 1{P ∈ R_p}. These are scalar substitutions. They define the "dense coefficient" T_{(λ,χ),p}, a number per (packet, support). They do not define a linear map from source coordinates to target coordinates.

## Step 3. The dense compiler identity, Proposition 5.1 [S+V]

- F_{λ,m}(r) = (1/128) Σ_{χ : m retained at (λ, χ)} (−1)^{⟨χ,r⟩}; B_0 = (9, 4, 8, 6), B_1 = (8, 6, 4, 9) as basis images; θ(m) = (3, 0, 0, 5, 9, 0, 6, 9, 0, 10, 12, 15) on (A_1, A_2, A_3, B_1, B_2, B_3, C_1, C_2, C_3, P, Q, R).
- Claimed: Σ_λ Σ_m (−1)^{⟨θ(m),β⟩} F_{λ,m}(r + B_λ β) = 1{(B_0+B_1)β = 0} · 1{r = B_0 β} for all r, β ∈ H_4.
- **Verified** (S5): 256 of 256 pairs agree under the literal reading. ker(B_0 + B_1) = {0, 15}, B_0(15) = 3, as stated after (5.2).
- What this step gives: a selection rule on pairs (r, β) of H_4. The paper says it yields "the 1954-class punctured zero-defect tensor" T_dense. The passage from the selection rule to a tensor requires knowing which source coordinate carries which (λ, m, χ) record and which target orbit label each selected (r, β) addresses. Neither is written as a map.

## Step 4. The local modules (Section 6)

### 4.1 Puncture and role table (6.1) [S]
Roles: five-empty {0, 18, 21, 26, 31}; tangent pairs (16,6), (15,25), (2,19), (29,12), (5,11), (10,17), (13,9); singular active {3, 14, 20, 22, 28}; exceptional {1, 4, 7, 8, 23, 24, 27, 30}. Every label once. Consistent with Step 2.

### 4.2 Tangent pairs (6.2) [P]
The W map is explicit: x_0 → X_0, x_∞ → X_0 + X_1 + X_2 + X_3, y_0 → Y_0, y_∞ → Y_1 + Y_2, z_0 → Z_0, z_∞ → Z_1. Expanding gives seven of the eight monomials of T_ar (6.2); the missing one is X_1 Y_1 Z_0, as the text says. The companion C_3 is described only in words: "one corner of the companion C3 supplies the missing monomial, the barred center is put in Laurent degree -2, and the three satellite colors on the other two sides are put in degree one." No formula for the companion map. Not reconstructed.

### 4.3 Singular active compilers (6.3) [P]
Literal map of one C_3: x_0 → t² X_E, y_0 → t⁻¹ Y_1, z_0 → t⁻¹ Z_0, x_1 → t³ X_1, y_1 → t⁻¹ Ȳ, z_1 → t⁻¹ Z_E, x_2 → X_2, y_2 → t Y_2, z_2 → 0, x_3 → X_3, y_3 → t Y_3, z_3 → t Z_1, x_∞ → t² X_1, y_∞ → 0, z_∞ → 0. **Expanded by machine**: no monomial has negative degree (the text: "All negative coefficients cancel"; in fact none occurs). Degree-zero output in raw coordinates: X_E Ȳ Z_E + X_1 Y_1 Z_0 + X_2 Y_2 Z_0 + X_3 Y_3 Z_0 + X_3 Y_1 Z_1. The text then says "On the three raw X-coordinates apply A" with a 3 × 3 matrix read as [[1,1,1],[1,1,0],[1,0,0]] and claims output T_ar + X_E Ȳ Z_E. Under the reading raw X_i ← Σ_k A_{ik} X'_k together with the relabeling (Y_1, Y_2, Y_3) → (Y_0, Y_1, Y_2) and (X'_1, X'_2, X'_3) → (X_0, X_1, X_23), the output is Z_0[(X_0+X_1+X_23)Y_0 + (X_0+X_1)Y_1 + X_0 Y_2] + Z_1 X_0 Y_0 + X_E Ȳ Z_E, which is T_ar with X_2 and X_3 merged into X_23 = X_2 + X_3 (the identification made in Section 7.1) plus the endpoint. Consistent, with two interpretive choices that the text does not state (direction of A, alignment of the Y labels).

### 4.4 Exceptional character blocks (6.4, Appendix C.2) [P]
Endpoint matrices E_L, E_R are printed in Appendix C.2 (garbled by text extraction; not transcribed in the time box). The matrices K, D_L, D_R "are the dense maps defined by the packet restrictions in Appendix A.3", so they are determined only through Step 3's unspecified passage from scalar records to maps. Not reconstructed.

### 4.5 Five-empty C_3 module (6.5, Lemma 6.2, Appendix A.7) [S+V]
Matrices J_10, B (7 × 10), D (7 × 10), c (10) transcribed from the layout text. Identities (6.5) c J c^T = 1, B J D^T = I_7, B J c^T = 0, D J c^T = 0 and the zero sums of the last five columns: **verified** (S7). The literal Laurent maps of the five packets (x_0^{(j)} → t⁻² X̄ + t Σ_a B_{a,j} P_a, and so on, with the single t⁴ Z̄ component on packet 1) were encoded as a degeneration certificate of 5 C_3 (25 source coordinates per side) to the tensor (6.6) with 54 monomials. **Verified**: no negative coefficient, degree-zero output equals (6.6) exactly, over Q and modulo 311 (`sun_lemma_6_2.json`). Composed with five copies of the C_3 certificate (Lemma 2.2) through s = t^{11}, it gives a 25-term single-parameter certificate with h = 22 for the tensor (6.6): **verified** (`sun_lemma_6_2_composed.json`). So this module does what the paper says: five C_3 (border rank 25) degenerate to a tensor with endpoint profile (16, 15, 22) plus the cubic.

### 4.6 Endpoint ledger (6.6, Appendix B.2) [P]
Profile (16, 15, 22) + (6, 6, 9) + (7, 7, 0) + (2, 3, 0) = (31, 31, 31) adds up. B.2 allocates label ranges per sector ("X: shared 1:15, active 16, 17, tangent 18:23, exceptional 24:30, five-C3 regular 31", and analogues). This fixes how many labels each module takes. It does not say which module coordinate (X_E of which packet, P_a for which a, X^sh_i for which i) receives which orbit label u = (q, ε, 0) ∈ Ω_32. The claim "the complete degree-zero local output is T_dense + T_comp (6.8)" therefore cannot be checked coordinate by coordinate.

## Step 5. Rank-four compression (Section 7) [S+V for the lemma, P for the normalization]
- Lemma 7.1: R_t = (−t x_1 + x_2)(−t⁻¹ y_1) z_0 + x_2 (t⁻¹ y_1 + y_2)(z_0 + t z_1) + x_3 y_3 z_0 + x_4 y_4 (z_0 + z_2) = A_can + t x_2 y_2 z_1. **Verified** (`sun_lemma_7_1.json`): four terms, h = 0.
- Lemma 9.1 (used in the 1024 route, same device): **verified** (`sun_lemma_9_1.json`).
- The "invertible change on the Z-space" and the slices M_0, M_1, M_2 of (7.1) are printed; the slice M_0 is garbled in extraction and was not transcribed. [P]

## Step 6. Globalization (Section 8): the stop point [U]

Finite data **verified** (S6): the row maps U_X = (2, 4, 8, 3), U_Y = (4, 8, 3, 6), U_Z = (7, 14, 15, 13) and all seven nonempty partial sums have rank 4 over F_2; the Weyl relations (8.4), (8.5), (8.6) hold (16 × 16 signed permutation matrices); the orthogonality (8.2) holds for M = U_X.

The side maps are described as follows (Section 8, first paragraph): "On each side define one fixed linear map as the direct sum of the dense-character map and the completion-orbit map, and compose this map directly with the source-level Laurent maps". Neither the "dense-character map" nor the "completion-orbit map" is given as a matrix or as a formula on named coordinates. The proof of Theorem 8.1 says "Formula (8.2) performs the row and absolute-character selection" and that equations (8.3) to (8.6) "together with the central Mat2 factor, identify the sixteen translates with all 16 × 2048 = 32768 matrix-unit cycles." The "central Mat2 factor" and the "physical-incidence decoder" are named, not defined.

**Exact gap.** To write A(t), B(t), C(t) one needs, for every source coordinate (row h ∈ H_4, packet p, colour i ∈ {0, 1, 2, 3, ∞}), a Laurent vector in the 1024 target coordinates x_{(h,a),(h',a')}. The paper supplies: (i) local Laurent maps for some modules into module-local coordinates (Steps 4.3, 4.5, 5), (ii) scalar records and a selection identity (Steps 2, 3), (iii) label counts (Step 4.6), (iv) Walsh and Weyl identities (Step 6). It does not supply the linear map from module-local coordinates to target coordinates, for either the dense or the completion sector. Filling it would require choosing (a) the assignment of the 1954 dense classes to module records through the Walsh selection, (b) the assignment of 93 one-bar labels to module endpoint coordinates, (c) the form of the "central Mat2 factor" and of the row/Weyl composition on each side. Each choice has many candidates and the text gives no rule to decide among them. Per the stop rule, the reconstruction stops here.

## Step 7. A structural consequence (what the local claim does and does not say) [S+V]

The paper states the local leading tensor as the full zero fibre: "Hence the complete degree-zero local output is T_dense + T_comp (6.8), with no negative coefficient and no off-defect completion term" (Section 6.6) and "the terminal local support is the full 2048-element zero fibre and contains no off-defect class" (proof of Theorem 8.1). Call this 64 × 64 × 64 tensor with 2048 monomials T_fib.

**Computed** (S4): T_fib = G_4 ⊠ ⟨2,2,2⟩ after a permutation of coordinates on each side, where G_4 = Σ_{q,r ∈ F_2^4} x_q ⊗ y_r ⊗ z_{q+r} is the group-algebra tensor of F_2^4. Proof by machine: the 2048 monomials coincide. Reason: Δ_32 = 0 separates into q + r + s = 0 on H_4 and a three-equation system on (F_2²)³ whose eight solutions, written with i = a, j = a + ε, k = a + ε + δ, are exactly x_{ij} y_{jk} z_{ki}. Over any field in which 2 is invertible, the Walsh transform turns G_4 into D_16. So T_fib ≅ D_16 ⊠ ⟨2,2,2⟩, sixteen disjoint copies of 2 × 2 matrix multiplication. An explicit 112-term rank decomposition (Walsh ⊗ Strassen) was written and **verified** exactly over Q and modulo 311 (`zero_fibre_tensor_rank_112.json`, 22.5 s in pure Python).

Consequences.
1. The local statement "T_fib is a degeneration of a source of border rank 128" is true and weak: 112 suffice, and that is an exact rank, no approximation needed. No evidence for the novelty of the construction lives at the local level.
2. If the Section 8 maps were fixed linear maps of Laurent degree zero acting on the 16 row copies of T_fib, as the words "one fixed linear map" and (Theorem 3.1) "all added quotient maps have Laurent degree zero" suggest, then M_32 ⊴ D_16 ⊠ T_fib and the border rank of M_32 would be at most 16 × 112 = 1792. Over C this is below 2n² − n = 2016 (Landsberg and Ottaviani) and 2n² − ⌈log_2 n⌉ − 1 = 2042 (Landsberg and Michałek). So that reading is impossible.
3. The paper anticipates this and insists that the maps act on a finer coordinate system: "the dense target coordinates, completion endpoint coordinates, packet characters, row coordinates, and absolute-character coordinates are distinct direct-sum coordinates on each tensor factor" and "No character-resolved packet is first collapsed to a scalar one-row ledger and no quotient is taken before this composition." Under this reading the relevant local object is a tensor T* on those finer coordinates, with T_fib as its image under "physical identification". If Theorem 1.3(a) is true, T* has border rank exactly 128: at most 128 as a leading coefficient of the source, at least 2042/16 > 127 by Landsberg and Michałek. T* is never written down: no coordinate count, no monomial list, no side map. All audit counts in Section 12 and Appendix B.2 (2048 classes, 354 identities, profile (31, 31, 31), the 32³ bijection) concern T_fib and the index bookkeeping, and T_fib has rank 112. They do not constrain T*.

This is the precise form of the gap: the object whose border rank carries the claim is not in the paper.

## Time accounting
Reading the paper and the OpenAI sources: about 75 minutes. Transcription, encoding and machine checks of Steps 1 to 7: about 50 minutes. Stop rule reached at Step 6 before the two-hour limit.

## Files produced
- `code/border_rank_verifier.py`, `code/run_tests.py`, `code/sun_structure_checks.py`
- `data/certificates/*.json` (14 certificates; two are deliberate negative controls)
- `data/test_results.md`, `data/test_results.json`, `data/structure_checks.md`
