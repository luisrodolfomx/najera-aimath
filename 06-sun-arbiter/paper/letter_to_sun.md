# Letter to Professor Zhi-Wei Sun (to be sent by the author)

To: zwsun@nju.edu.cn
Subject: Request for the explicit side maps of Theorem 1.3(a) in arXiv:2610.13971

Dear Professor Sun,

I am writing about your preprint "Tensor degenerations for matrix multiplication" (arXiv:2610.13971v1). I am preparing a short note on the finite-size conflict between your Theorem 1.3(a), which gives border rank at most 2048 for the 32 × 32 matrix multiplication tensor, and the lower bound of 2436 at n = 32 that follows from Corollary 1.2 of OpenAI's manuscript "The matrix multiplication exponent is nine fourths" (24 November 2026). That manuscript names your preprint as the one finite-size statement in conflict with its bound.

A border-rank upper bound is a polynomial identity and can be checked by machine. I have written a small verifier for Laurent-polynomial degenerations over a prime field or over the rationals, with an exact mode and a randomized Schwartz-Zippel mode. I have used it on the explicit parts of your paper, and I want to tell you first what passed. The packet table of Section 5 regenerates from κ, A_0, A_1 and the mask rule exactly as printed. Proposition 5.1 holds at all 256 pairs (r, β) under the literal reading of formula (5.1). The five-empty module of Section 6.5 degenerates to exactly the tensor (6.6), with no negative coefficient, both over Q and modulo 311. Lemma 7.1 and Lemma 9.1 hold. The row maps of Section 8 and all their nonempty partial sums have rank four, and the Weyl identities (8.4) to (8.6) hold.

What I could not do is write down the three side maps A(t), B(t), C(t) of size 1024 × 2048 for Theorem 1.3(a). Section 8 defines them as "the direct sum of the dense-character map and the completion-orbit map" composed with the source-level Laurent maps, and the proof of Theorem 8.1 refers to the "central Mat2 factor" and the "physical-incidence decoder". I did not find a formula or a matrix for these maps, and the endpoint ledger of Appendix B.2 gives label counts per sector without the assignment of module coordinates to orbit labels. Without them I cannot form the certificate, and I would prefer to verify your construction than to describe it as unverifiable.

I would therefore be grateful for any of the following, in whatever form is easiest for you:

1. The three side maps of Theorem 1.3(a) for M_32, as sparse matrices with Laurent-polynomial entries (any text format is fine: CSV, JSON, Mathematica, Python, Maple), or the code that generates them.
2. Alternatively, the code or data behind the reference realization over F_311 described in Section 13 for M_1024, including the 133-evaluation schedule. My verifier can read either size.
3. A short clarification of the coordinate spaces on which the "source-resolved" maps of Section 8 act before the physical identification, and of the border rank of the local tensor on those coordinates. I ask because the zero-fibre tensor of Section 4 (the 2048-term tensor T_dense + T_comp of (6.8)) is isomorphic to sixteen disjoint copies of ⟨2,2,2⟩ and has rank 112, so the Section 8 maps cannot be degree-zero maps acting on it alone; I understand from your text that they act on a finer object, and I would like to represent that object correctly.

If you send any of these, I will run the verifier and send you the result, pass or fail with the first differing coefficient, before I circulate anything. If the certificate verifies, my note will say so and will state the consequence for the OpenAI bound. If you prefer to be a co-author of the verification report, or to publish the data yourself first, I will follow your preference.

The note, the verifier and the certificates are public, so you can read them before
deciding whether to reply:

- Note: https://doi.org/10.5281/zenodo.25165928
- Verifier, certificates and test results: https://github.com/luisrodolfomx/najera-aimath
- ORCID: https://orcid.org/0009-0008-7239-9969

I attach the verifier and the test suite so that you can see the certificate format and run it independently. Thank you for your time.

With respect,

Luis Rodolfo Nájera Ramírez
M.Sc. in Computer Science and Telecommunications; doctoral candidate, Universidad Tecnológica Latinoamericana en Línea (UTEL), Mexico City; Chief Technology Officer, Sisvox Soft México
www.luisrodolfo@gmail.com

Attachments: border_rank_verifier.py, run_tests.py, data/certificates/ (14 files), data/test_results.md
