# E. Tensor geometry in the openai/math preprints: what the method is and where it could transfer

Assessment date: 2026-12-13. Basis: introductions, outlines and contents pages of six openai/math manuscripts (Euclidean geometry, 24 Nov; Arithmetic tensor geometry, Adelic comparison, Schanuel, ERH, dated 9 or 11 Dec; Sunflowers, 24 Nov), the Lean scope document for family 379, the two human expositions, and the commentary in Section 7. I did not read the proof parts (Parts II and III of the Euclidean paper, about 70 pages; Parts III and IV of the arithmetic paper; Sections 3 to 20 of ERH); statements about proofs report what the papers say they do. I found no independent human verification of any of these results.

## 1. What the method asserts

**Classical background.** Fix a field k and a finite set J of parties; a tensor has one finite-dimensional space per party, and a restriction applies one linear map at each party. A spectral point (Strassen 1988) is a function F from tensors to nonnegative reals with F(0)=0, F(1)=1, monotone under restriction, multiplicative under tensor product, additive under direct sum; flattening rank across a cut, Strassen's support functionals and the Christandl–Vrana–Zuiddam quantum functionals (over C) are the known examples. Strassen's theorem: T is asymptotically a restriction of S exactly when F(T) ≤ F(S) for all spectral points. The paper calls H(T) = log2 F(T) the price.

**Euclidean structure (24 Nov, Theorem 1.1).** Place the indices of a tensor at points of a real Hilbert space. A spectral space assigns a price H(T; x) to every tensor and placement such that (i) the binary wire e0⊗e0 + e1⊗e1 at u and v costs |u − v|; (ii) on each finite set S of positive diameter, prices equal W(S) log2 F_S(T) for one spectral point F_S on S; (iii) enlarging S leaves prices unchanged. The theorem asserts existence over every field and every Hilbert space, and that a q-valued label shared among the points of S is forced to cost W(S) log2 q, where W(S) = 2 E max_{s∈S} <g, s> (g Gaussian) is the mean width of the convex hull, normalised so a segment costs its length; a triangle costs half its perimeter (Theorem 5.3). Every complete geodesic spectral space is CAT(0) (Theorem 4.3). The deep statement is Theorem 1.2, existence of spectral flats in every finite dimension over every field, proved by contradiction through compression of tensor networks with "tagged permutation gates" and a closing diagonal argument on a universal computation, with Williams's algorithms-to-lower-bounds method cited as precedent.

What the geometry buys: moving an index of dimension q_i by distance d changes the price by at most d log2 q_i, so a network with wires of dimension q_e along edges e has price at most Σ_e |e| log2 q_e, and a sum of m alternatives costs at most the largest plus W(S) log2 m. A lower bound is an inequality between the exact price of a shared label and the wire budget of any network producing it. The 9/4 bound is said to come from a tripod with three equal arms; the sunflower bound from placing r groups so that the width of their union exceeds the sum of separate widths by δ, so merging r independent labels into one costs at least δ log2 N.

**"Tensor value."** In the human expositions this is a fractional, symmetrised Coppersmith–Winograd value that Doğan, Lysikov, Sakabe and Walter use in place of spectral points to re-derive the upper bound ω ≤ 9/4 (OpenAI, 2 Oct); Li formulates the same technique as an "untwisting lemma for semidirect sums". Both treat the upper bound only. The Euclidean prices are the lower-bound tool and have no human exposition yet.

**Arithmetic version (Dec 9/11).** The planar prices over C are made stable under two errors. If Y is a product of shared labels of weighted length w(Y) and Y^n = Z_n + G_n + L_n, with Z_n a sum of 2^{o(n)} restrictions of wire products having o(q_n) dyadic fractional bits, G_n ≡ 0 mod 2^{q_n} entrywise and L_n small in relative Frobenius norm, then some wire product has weighted length at least n·w(Y) − o(n). Sharing n bits at the vertices of a unit equilateral triangle needs 3n/2 − o(n) bits of wire capacity; the little Coppersmith–Winograd tensor shows cut ranks miss this. Part IV pushes the bound through a field trace: approximations to Y at one embedding, combined with "polynomial certificates" of smaller spectral bound at other archimedean or finite places, are excluded once precision exceeds a height-type threshold (Theorems 16.4, 16.7). The Adelic comparison paper turns this into a product formula: a global functional H and, for each ε, distributions of local functionals P_v at every place of a totally imaginary field with P_v(T) ≤ H(T) + ε log F_v(T) and Σ_v n_v E P_v(T) ≥ H(T), so the total gap is at most ε times the logarithmic height. This is the height-like estimate, a product formula for tensors of any order. The Schanuel paper writes z = ∫_1^{e^z} du/u and imports from the (unread) "Monodromy and algebraic relations among periods" an arithmetic orbit estimate (a rational basis of controlled height for Galois translates) and a "fixed line test" excluding polynomial relations among path integrals.

**ERH.** Stepanov bounds points on a curve by a nonzero function vanishing to order r at each point with pole degree D: rN ≤ D. The integer analogue (n ≠ 0 divisible by p^r for all p ≤ M) with a Vandermonde determinant whose columns are rebased at each prime via Y^j → Y^s (Y^p − Y)^k yields Mertens's bound. Beating it needs multiplicity m at primes in (x, qx] while log H stays near m log q. The paper replaces the determinant by a tensor with one index per auxiliary function; nonvanishing becomes the rank increase from residues mod q^m to exact values; multiplicity comes from an m-th power at the auxiliary prime q (b^m ≡ b mod q, a "shadow of Frobenius"); and the plane matters because two summands w, z at one point can be combined into w + z by one local map, while at separate points no local map can. If RH fails, short logarithmic intervals carry an excess of Σ (log p)/p over log q which, multiplied by m, forces the per-output increase c_0 A to vanish.

## 2. Why one tool reaches both complexity and number theory

1. **A monotone, additive measurement.** Local linear maps (circuits) and Galois conjugates, traces and congruences (arithmetic) cannot increase a price. Prices add under tensor product, which is the multiplicity step: a per-copy bound survives n-th powers with o(n) error, as "f is an r-th power" does in Bombieri's Stepanov and the n-th power does in Croot–Lev–Pach and Ellenberg–Gijswijt.

2. **An exact value on the diagonal.** Slice rank of a diagonal tensor equals the number of nonzero diagonal entries; that single exact computation drives Tao's reformulation of the cap-set bound. Here the exact value is the mean-width formula, and the new element is that it depends on placement, so the same label at different positions is priced differently. That difference counts the detour through a third vertex (matrix multiplication), the width excess of r groups (sunflowers) and the cost of an extra digit (ERH).

3. **Degree or product-formula bookkeeping.** Degree of zeros equals degree of poles on curves; log|n| equals the sum of local valuations; the adelic comparison balances prices across places. Dvir's finite-field Kakeya is the degenerate case (a nonzero polynomial of degree < q cannot vanish on F_q^n). Guth–Katz's polynomial partitioning is the most distant relative: it trades a vanishing polynomial against a count, with the geometry in the ambient space rather than in the space of invariants.

The unity is therefore structural. Stepanov-type counting needs an object forced to be nonzero, with multiplicity wherever one counts, and with bounded total size; placed tensors supply all three with one invariant that lives over any field (circuits) or over a number field with all its places (arithmetic). Whether the arithmetic branch actually closes I could not settle.

## 3. Transfer assessment: P vs NP and Boolean circuits

Claims in complexity: VP ≠ VNP with a border lower bound exp(Ω((log n)^{5/4})); strict hierarchy VF ⊊ VBP ⊊ VP ⊊ VNP; exact-gate bounds N^C for every C for Hamiltonian cycle and the permanent (outside characteristic 2); ω = 9/4; exponent 1/2 for finite Fourier transforms; and, under Weak ETH, Ω(n √log n) for integer multiplication on tapes. Both labs separately claim ETH is false.

Barriers. Natural proofs (Razborov–Rudich) concern constructive, large properties of Boolean functions. Prices are asymptotic spectral quantities with no known efficient computation, and the closing step is a diagonal argument against a universal computation, the non-natural step that gave Williams NEXP ⊄ ACC0. Algebrization (Aaronson–Wigderson) is the sharper worry: the proofs rely on exact linear structure over a field, as algebrizing arguments do, and Aaronson wrote on 24 Nov that he does not yet understand how they evade natural proofs and algebraic relativization. The introductions do not settle this.

The decisive obstacle is the model. Restriction is linear at each site; a Boolean gate is nonlinear. The Lean statements cover formal polynomial identities only. Over F_2 the permanent and determinant coincide as functions, so a bound for the polynomial says nothing about the Boolean function, and "the price of a Boolean function" is undefined since distinct polynomials define the same function. The one Boolean machine model touched, tapes, is priced through bits crossing a cut, under a hypothesis. Every earlier algebraic technique (Strassen's degree bound, Baur–Strassen, multilinear formulas, GCT) stopped at arithmetic circuits for this reason.

Verdict: the plausible Boolean transfer is to wire- or capacity-bounded models (tapes, VLSI area-time, number-in-hand multiparty communication, network coding), where a price is a communication measure and the compression theorems make sense. No route to P vs NP is visible in the text.

## 4. Transfer assessment: other open problems

Navier–Stokes and Yang–Mills: unrelated. Regularity theory and constructive QFT have no restriction semiring, no shared-label object and no product formula; only the convex-geometry vocabulary overlaps.

Ranked by proximity of mechanism and existence of a tensor formulation:

1. **Asymptotic SLOCC and entanglement transformation rates** (GHZ ↔ W, multipartite). Euclidean prices are new spectral points over C with geometric meaning; the arithmetic paper's appendices already evaluate them on abelian code tensors and scored exterior powers.
2. **Asymptotic rank and subrank of concrete tensors.** Tomar reads 9/4 as refuting Strassen's asymptotic rank conjecture. Cycle and graph tensors (arXiv:2611.36285, 2611.37796), the "edge of the spectrum" (Alman–Li–Pratt) and the cap-set, W and little CW tensors are targets.
3. **Shannon capacity of C_7** via the asymptotic spectrum of graphs. Tomar already bounds the complement of C_7 with Euclidean prices; C_7 itself (3.2578 ≤ Θ ≤ 3.3177) is the classical open case.
4. **Sunflowers with linear base b_r = O(r)**, left open in the paper. Consistency check: Alon–Shpilka–Umans showed strong sunflower bounds contradict the Coppersmith–Winograd conjecture ω = 2, and one tool now claims both. Erdős–Szemerédi's version was settled by Naslund–Sawin via slice rank.
5. **Codes on graphs and network coding capacity.** Forney's normal realisations and a Gaussian cut formula for abelian codes are already cited; wire capacity is what prices measure.
6. **Multiparty communication complexity.** Prices integrate log-rank over cuts; a number-in-hand analogue is plausible. The two-party log-rank conjecture is Boolean: lower priority.
7. **Additive combinatorics with a tensor formulation** (Erdős–Ginzburg–Ziv constants, sum-free sets in Z_4^n). Corners in F_q^n lack a slice-rank formulation.
8. **Arithmetic neighbours of family 382**: Kontsevich–Zagier periods, Grothendieck period conjecture beyond 1-motives, GRH for automorphic L-functions beyond Artin and finite-order Hecke, Lehmer. Highest stakes; beyond what a CS doctoral researcher can check in months.
9. **Kakeya in R^n, n ≥ 4; Erdős–Szemerédi sum-product**: no restriction structure; low.

## 5. Expert commentary since 24 Nov 2026

- **Zuiddam**: co-author of arXiv:2610.30054 (21 Oct), exposition of the upper bound plus an "operational barrier" (the degeneration ingredients cannot improve 9/4), and of Vrana–Zuiddam arXiv:2611.34664 (Nov), path-connectedness of the complex asymptotic spectrum, concurrent work. No statement on the Euclidean paper found.
- **Walter**: co-author of arXiv:2611.09716 (6 Nov), upper bound only. **Christandl, Vrana, Bläser, Ikenmeyer, Wigderson**: nothing found on 13 Dec; the paper cites the Wigderson–Zuiddam survey.
- **Tao**: "toxic waste / maybe treated waste" dates from a 16 Oct NYT interview about the October release; nothing on tensor geometry found.
- **Aaronson** (24 and 27 Nov): techniques "look similar", "compression or shortening followed by diagonalization"; does not understand how they evade natural proofs and algebraic relativization; "HOLY SHIT" on 9/4 with matching lower bound; P ≠ NP confidence 96%.
- **Fortnow** (24 Nov, 3 Dec): VP ≠ VNP "doesn't give us a technique to handle the full power of computation". **Gasarch** (29 Nov): "2.25 is pretty enough that it could be optimal".
- **Scientific American, 1 Dec**: Townsend "very shocked"; Kothari "even more insane to me is that we can prove it"; Williams "really mind-blowing". **12 Dec**: Harris "Time will undoubtedly tell whether or not this is the kind of theory anyone will want to study"; Loeffler "It really doesn't seem to use any of the methods of contemporary number theory at all"; Pasten on Schanuel: "the proof by OpenAI is very short".
- **Verification state** (akmaier 30 Nov; Lean doc 379): lower bound "checked only by its authors"; Lean covers ω = 9/4 for division-free programs and the finite-dimensional mean-width theorem under CAT(0) plus joint convexity; unformalised: the Hilbert-space extension, the ⌈n^{9/4}/2⌉ constant, the explicit sunflower base. Human follow-ups using the tool: Zhou (arXiv:2611.38525, cited back by the Dec 9 paper) and Tomar (Hexagon 2612.00226, Lean modulo named hypotheses from the preprints).

## 6. Research programme and publishable pieces

For a doctoral researcher with strong CS background, 1 to 3 months each:

1. **"Spectral prices and mean width: an exposition of Part I"** (Sections 2 to 5 of the Euclidean paper, about 25 self-contained pages). Venue: arXiv cs.CC/math.MG, then Bulletin of the EATCS or SIGACT News. 1 to 2 months.
2. **Formalise the two-error rank bound** (Theorem 2.1, arithmetic paper): one page of minors, divisibility and singular values, absent from Lean. Venue: Mathlib PR plus CPP/ITP short paper. 1 to 2 months.
3. **Independent Comparator run** of MatrixExponent.lean and the family 379 library, documenting axioms and formal-versus-prose gaps (division, explicit constants). Venue: section of a provenance paper. 2 to 4 weeks.
4. **Toy application**: Euclidean prices for GHZ, W, little CW and small cycle tensors against quantum functionals and known SLOCC rates; attempt C_7 via Tomar's route. Venue: arXiv quant-ph/math.CO. 2 to 3 months; outcome uncertain.
5. **Barrier note**: what a price-based argument can say about Boolean functions, e.g. invariance of prices under operations that simulate Boolean gates. Venue: ITCS/CCC. 3 months, high risk.
6. **Scientometric tracking**: citation and dependency graph of the method (openai/math, arXiv, Hexagon, Lemmata, Lean hypothesis names); time from release to first exposition, barrier result and Lean coverage. Venue: Quantitative Science Studies or arXiv cs.DL. 1 month; fits the provenance paper.

## 7. Sources

- https://raw.githubusercontent.com/openai/math/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf
- https://raw.githubusercontent.com/openai/math/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf
- https://raw.githubusercontent.com/openai/math/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf
- https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf
- https://raw.githubusercontent.com/openai/math/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf
- https://raw.githubusercontent.com/openai/math/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/paper.pdf
- https://raw.githubusercontent.com/openai/math/main/CONTENTS.md ; https://raw.githubusercontent.com/openai/math/main/lean/docs/379.md ; https://github.com/openai/math ; https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/README.md
- https://arxiv.org/abs/2611.09716 ; https://arxiv.org/abs/2611.04175 ; https://arxiv.org/abs/2610.30054 ; https://arxiv.org/abs/2611.38525 ; seen in results only: arXiv:2611.34664, 2611.36285, 2611.37796, 2610.18914, 2610.28627
- https://hexagonmath.org/2612.00226v1
- https://www.scientificamerican.com/article/math-war-erupts-as-openai-undercuts-anthropic-proof-claims/ ; https://www.scientificamerican.com/article/openais-new-math-breakthrough-might-yield-better-ai-someday/
- https://akmaier.substack.com/p/matrix-multiplication-has-an-exponent ; https://aiweekly.co/alerts/terence-tao-goes-on-a-war-footing-over-openai-math-dump
- https://scottaaronson.blog/?p=10362 ; https://blog.computationalcomplexity.org/
