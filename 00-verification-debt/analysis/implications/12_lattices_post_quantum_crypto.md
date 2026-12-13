# Memo 12. The `lattices` project (anthropics/formal-math) and post-quantum cryptography: standards and migration

Evidence memo, 13 December 2026. Labels: claim in the PDFs (C), Lean-checked statement (L), interpretation (I). Items not verified at the primary source are marked [unverified].

## 1. Scope

Consequences of the four lattice papers added on 30 Nov 2026 to `github.com/anthropics/formal-math/tree/main/lattices` for ML-KEM (FIPS 203), ML-DSA (FIPS 204), SLH-DSA (FIPS 205), FN-DSA (Falcon) and for migration policy (NSM-10, CNSA 2.0, IR 8547, BSI, ANSSI, NCSC). I read the four PDFs (no code run), the READMEs, `docs/departures.md`, `PaperDefs/P01/Cases.lean`, the CIRG statement and the sources in section 8.

## 2. The claimed results and their verification status as of 13 Dec 2026

The PDFs carry the author line "Anthropic, November 2026". README: "The results were discovered by an internal research Claude model. The formalization was written by AI models."

(C) Paper 1, "Galactic quasi-polynomial quantum algorithms for integral and module lattices" (283 pp.): quantum algorithms with expected time quasi-polynomial in the Z-rank. For module lattices of rank k <= log^O(1) n over Z[x]/(x^n+1), n a power of two: SVP/SIVP/CVP within O(kn), random search Module-LWE with short secret and error for primes C d sigma^2 n <= q <= 2^n and all large n (Theorem 9.1), Module-SIS, NTRU rank-one submodules for keys of norm below sqrt q. Cyclotomic ideals: SVP/SIVP within n^O(1) (Theorem 26.3). Table 2 bounds steps by 2^(C log^2 m*) with m* = ceil((2n)^(C k^2) 2^(C k^4)): super-exponential in rank. "Galactic" is defined as "asymptotically fast but too slow for inputs of realistic size". Stated limitations: for ML-KEM-512 some sampling instances have Z-rank above 2^10400; for the ML-DSA sets the probability bound of Theorem C "exceeds 1"; "the keys of Falcon are not treated"; the algorithms "compute neither unit groups nor class groups" and "give no sub-exponential bound for LWE and SIS".

(C) Papers 2 to 4 contain no attack; they strengthen unstructured LWE/SIS: search SVP reduces to SIS/SIVP and, quantumly, to LWE and GapSVP (Paper 2); a converse of the dual attack (Paper 3); GapSVP within O~(n) reduces classically to decision LWE in dimension kn with exponential modulus (Paper 4; Remark 7.17 conditional on Bost's question).

(L) The README reports 132 main and 190 further statements checked by Comparator (independent kernel `nanoda`), `sorry` only in `Challenge/`, three standard axioms, and theorems that "assume no conjecture and no published theorem". `ModuleLWETheorem` (`Cases.lean`): one program solves search Module-LWE, for every rank, all large powers of two n and q in [11 rank noise^2 n, 2^n], for all but a 2^(-n/(240 rank)) fraction of matrices, in time 2^(c rank^8 log2^2 n). The ML-KEM-like and ML-DSA-like statements hold only for n >= 2^29 and 2^30, thresholds which, per `departures.md`, "the paper does not name"; time counts steps of a quantum word RAM; some subroutines were supplied by the formalizers; constants are "sometimes with very large values".

Provenance (root README): no `formalization.yaml`, "not submitted to Palomar for now", CI "only in a manual run". Folder README: "That the statements say what the papers say is for the reader to judge; AI readers have compared them with the text." No third-party rebuild or peer review found [unverified: absence of evidence].

## 3. Known conditional results that depended on them

- Ideal-SVP line (EHKS, Biasse-Song, CDPR, CDW). Paper 1 describes it as reaching factor exp(O~(sqrt n)) "under number-theoretic hypotheses [CDPR16, BS16, CDW21]". From background knowledge these are GRH and, in CDW, a heuristic on the plus-part h+ of cyclotomic class numbers [unverified at eprint, HTTP 403].
- [dBPTW26, Theorem 1], cited in Paper 1: worst-case to average-case self-reduction for SIVP on fixed-rank module lattices "under the extended Riemann hypothesis" [not opened].
- Chen (ePrint 2024/555): "Step 9 of the algorithm contains a bug, which I don't know how to fix". Paper 1 does not repair Chen and leaves unstructured LWE untouched.
- OpenAI ERH claim (`openai/math`, family 384, `lean/docs/384.md`; two kernel replays of 2,008 modules per secondary reports; "whether they say what the papers claim is a separate question"). (I) Paper 1 assumes no conjecture, so the ERH claim does not change its status. If the Lean ERH matches the classical statement for Dedekind zeta and Hecke L-functions, it would remove GRH from Biasse-Song/CDW and from [dBPTW26]; the h+ heuristic would remain.

## 4. What becomes unconditional and what does not

(L, if statements match the papers) Quantum solvability in time 2^(polylog n) of the listed module problems at fixed or polylog rank for all large power-of-two n; the reductions of Papers 2 to 4. (I) Theorem 26.3(b) gives polynomial factors for cyclotomic ideals with no number-theoretic hypotheses, superseding the conditional exp(O~(sqrt n)) line in factor.

Not implied: anything about n = 256. The standards raise security by rank k at fixed n, and k sits in the exponent (k^8 in Lean, k^4 in Table 2). CIRG (30 Nov): for ML-KEM-512 and ML-DSA-44 "even (say) 2^1000 quantum operations would be far below its cost"; no classical improvement. Peikert (X, 30 Nov): "much worse than exponential in the module rank k"; cost against the standards "(ultra-)galactic" [via dev.to]. Untouched: unstructured LWE, codes, hash-based signatures. FN-DSA: Paper 1 excludes Falcon keys and CIRG did not assess it; FIPS 206 reportedly still unpublished [unverified].

(I) 128-bit security stays intact because the exponent itself is unfavourable at n = 256; Debris-Alazard (Aaronson comments): at fixed n and growing k the algorithm is super-exponential, so "quasi-polynomial with a large constant" misdescribes the standards' regime. The dissent concerns future improvement: Aaronson is "deeply uncomfortable with any cryptosystem whose security rests only on constant factors"; Stephens-Davidowitz: "the paper is AI slop, and we have not understood it adequately yet"; CIRG: "It is reasonable to expect that the attack will be improved in the near future".

## 5. Novelty check

Since 30 Nov: CIRG statement (continue migration, highest level, hybrids on different mathematics, agility, diversify standards, labs share failed attempts); Peikert's thread; Aaronson's posts; Fortune (1 Dec): Anthropic "lower our long-term confidence in structured lattices", Micciancio "people should not panic or delay upgrading their systems"; NCSC CTO Whitehouse (1 Dec, via ITPro): "does not represent a threat to the standardised and deployed ... ML-KEM and ML-DSA" [not on ncsc.gov.uk]; NSA advisory PP-26-4956 (2 Dec: "immediately accelerate", CNSA 2.0 ML-KEM-1024/ML-DSA-87, hybrids per RFC 10024, no lattice scheme named as affected) [via postquantum.com]; eight-company statement (Amazon to Oracle, incl. Anthropic and OpenAI); BSI release of 3 Dec (read directly): no immediate large-scale threat, timelines may need shortening "erheblich"; NIST CSRC: no item after 27 Oct; ANSSI, ETSI: nothing found. Practitioner analyses: postquantum.com; Cloud Security Alliance note "Eroding Lattice Confidence" (2 Dec: cross-family hybrids, SLH-DSA for roots, same concern for FN-DSA). Precedent: HAWK withdrawn 29 Jul 2026 after an AI-assisted attack.

Gap: no audit mapping the Lean-checked regimes (n >= 2^29, q ranges, rank exponent) onto FIPS 203/204 and FN-DSA; no study of how agencies and firms changed decisions after release (Cloudflare reportedly moved its target to 2027); no governance analysis of "galactic", AI-authored, machine-checked but unregistered results; no treatment of the ERH/CDW interaction.

## 6. Candidate publishable contributions

1. "From galactic to governance: institutional responses to AI-discovered asymptotic attacks on post-quantum standards (Nov-Dec 2026)". Comparative event study of NIST, NSA, BSI, NCSC, CIRG, the eight-company statement and vendor timelines; documents plus interviews. Venue: Technology Analysis & Strategic Management, or Journal of Cybersecurity. Feasibility: high, 1-2 months. Best fit.
2. "Statement-to-standard audit of machine-checked cryptanalysis": read `Cases.lean` and `departures.md` against FIPS 203/204 parameters and attempt the documented build and Comparator run. Venue: ePrint note plus CACM Viewpoint. Feasibility: medium, 2-3 months; needs Lean literacy.
3. "Crypto-agility as a real option under asymptotic uncertainty": decision model for hybrid composition, parameter level and a hash-based hedge. Venue: Computers & Security. Feasibility: medium-high, 2-3 months.

## 7. Risks and caveats

- Trust base: AI-written statements and definitions, equivalence to the papers judged by "AI readers", no independent rebuild found. A formal check proves the Lean statement, not the English one.
- The rank dependence is the open question; CIRG and Peikert expect improvement, and CIRG's cost estimate used AI assistance.
- Peikert, NSA, NCSC and Bernstein (keep the ECC partner in hybrids) reached me through secondary outlets. The separate 5 Dec OpenAI-Anthropic statement on "new weaknesses" in deployed cryptography (speculated to concern elliptic curves) bears on hybrids: a classical partner does not hedge a quantum attack on module lattices (CSA).
- ERH statement matching is unresolved; one outlet reports 5 `sorry` warnings in challenge files [unverified]. Luo (arXiv 2605.17412), an unreviewed claim of a polynomial-time quantum break of ML-KEM-1024, should not be cited as evidence.

## 8. Sources

Opened: github.com/anthropics/formal-math (root README; lattices/README; lattices/papers, four PDFs read locally; raw lattices/docs/departures.md, lattices/PaperDefs/P01/Cases.lean, lattices/docs/INDEX.md); cirg.org and cirg.org/statements/1/; github.com/openai/math and raw lean/docs/384.md; scottaaronson.blog/?p=10405, ?p=10430, ?p=10454; fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/; postquantum.com/post-quantum/anthropic-lattice-attack-ml-kem/ and /security-pqc/nsa-post-quantum-advisory/; labs.cloudsecurityalliance.org/research/csa-research-note-lattice-confidence-crypto-agility-20261202/; bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html; csrc.nist.gov/Projects/post-quantum-cryptography/news; csrc.nist.gov/pubs/ir/8547/final; quantumcomputingreport.com/anthropic-publishes-ai-discovered-quasi-polynomial-quantum-algorithm-for-structured-lattices/; qtransitionlabs.com/news/2026-11-30-anthropic-galactic-quantum-algorithms-lattices/; quantumresearch.center/news/articles/anthropic-lattice-quantum-algorithms/; dev.to/alanwest/is-ml-kem-broken-...; dev.to/axrisi/ml-kem-and-anthropics-lattice-attack-...; en.wikipedia.org/wiki/ML-KEM; 4m4.it/posts/withdrawal-of-hawk/; arxiv.org/abs/2605.17412, /2610.36731, /1503.03107; aiweekly.co, letsdatascience.com (ERH verification reports); news.ycombinator.com/item?id=50691466 and ?id=50707834.

Seen in search results only: x.com/ChrisPeikert/status/2127543051232907656; x.com/AnthropicAI/status/2127538548119339339; itpro.com (NCSC); eprint.iacr.org/2024/555, 2016/885, 2019/234 (HTTP 403); nsa.gov press release 4662430 (HTTP 403); blog.cr.yp.to/20260630-risk.html; gizmodo.com (eight-company statement).
