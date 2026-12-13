% From galactic to governance: the institutional response to Anthropic's quantum attack on post-quantum cryptography (November to December 2026)
% Luis Rodolfo Nájera Ramírez
% M.Sc. in Computer Science and Telecommunications; B.Eng. in Computer Systems (ESCOM, Instituto Politécnico Nacional). Doctoral candidate, Doctorado en Gestión e Innovación Tecnológica, Universidad Tecnológica Latinoamericana en Línea (UTEL), Mexico City; Chief Technology Officer, Sisvox Soft México, Mexico City. Corresponding author: www.luisrodolfo@gmail.com. ORCID: 0009-0008-7239-9969

Version 1.0, 13 December 2026. Preprint.

## Abstract

On 30 November 2026 Anthropic published four papers and a Lean 4 formalization describing quantum algorithms for module lattice problems, the mathematics behind the NIST post-quantum standards ML-KEM and ML-DSA. The lead paper calls its own algorithms "galactic". The Cryptography Incident Review Group estimated that even 2^1000 quantum operations would fall far below the cost of the attack against the smallest standardized parameter sets. Within six days the US National Security Agency told national security systems to "immediately accelerate" their post-quantum migration, nine technology companies endorsed that call, Cloudflare moved its target for a fully post-quantum network from 2029 to 2027, OpenAI and Anthropic brought their own migrations forward to the first half of 2027, and security vendors gained 10 to 16 percent in one trading day. This article asks how a result with no effect on any deployed parameter produced the fastest and most coordinated institutional response in the history of the post-quantum transition. Using a dated timeline of 53 events between 23 November and 13 December 2026 (29 verified at the primary source) and a response matrix for 28 actors, we separate two shocks: a public, machine-checked, asymptotic result (S1) and a set of undisclosed findings about cryptography in current use (S2), attributed to elliptic curves by press reports that no official has confirmed. Every actor that assessed S1 on its merits kept its timeline. Every actor that changed a timeline cited S2, the agencies, or "AI-accelerated research", and none cited the lattice papers. The response diverged from the technical content because it was calibrated to a classified object; the public object served as the only citable occasion. We compare the episode with the Rainbow, SIKE, Chen and HAWK precedents, read it through the lens of verification debt, and draw implications for standards bodies, national cyber centres and firms outside the frontier, including an anonymized inventory from one Mexican SME.

**Keywords:** post-quantum cryptography; lattice cryptography; ML-KEM; ML-DSA; cryptographic agility; science policy; responsible disclosure; AI-generated mathematics; verification debt.

## 1. Introduction

A galactic algorithm is asymptotically fast and too slow for any input anyone will ever use. On 30 November 2026 Anthropic added a folder named `lattices` to its public repository `anthropics/formal-math`. It holds four papers whose results, the README states, "were discovered by an internal research Claude model", and a Lean 4 formalization "written by AI models" (Anthropic, 2026a). The first paper is titled "Galactic quasi-polynomial quantum algorithms for integral and module lattices". The README adds one sentence of risk assessment: "The results are asymptotic, and the algorithms are not practical for the parameter sets of ML-KEM and ML-DSA" (Anthropic, 2026a). The Cryptography Incident Review Group (CIRG), twenty-one cryptographers who had received the papers on 16 November, published its assessment the same day: "the scale of the new attack is galactic", and "even (say) 2^1000 quantum operations would be far below its cost for the smallest parameter sets (ML-KEM-512 and ML-DSA-44), even under assumptions favorable to the attacker" (CIRG, 2026).

By the standards of the field, this is the profile of a result that changes nothing for deployed systems. The UK National Cyber Security Centre said so on 1 December: "it does not represent a threat to the standardised and deployed lattice-based post-quantum cryptography algorithms ML-KEM and ML-DSA", and "Our advice to organisations remains unchanged" (NCSC, 2026a). Cloudflare said so the same night: "This research is purely theoretical, and does not impact the security of deployed cryptosystems" (Aumasson et al., 2026a).

What followed did not fit that profile. On 2 December the National Security Agency advised owners and operators of National Security Systems to "immediately accelerate the transition to post-quantum cryptography" (NSA, 2026b, as reproduced by Ur Rehman, 2026). The same day the Office of the National Cyber Director, the NSA and CISA stated that American AI companies "have disclosed discoveries that impact the security of some cryptography currently in use" (ONCD, NSA and CISA, 2026). Nine technology companies endorsed the guidance in two sentences (Anthropic, 2026d). On 3 December Cloudflare announced it would be "fully post-quantum in 2027" in place of 2029 (Aumasson et al., 2026b), Germany's BSI said existing timelines might have to be "deutlich verkürzt" (BSI, 2026), and Cloudflare's shares rose 13 percent to a 52-week high (Arnold, 2026). On 5 December OpenAI and Anthropic said they had found "weaknesses in some of the cryptography that protects the internet" and were bringing their own migrations forward to "the first half of 2027" (Anthropic and OpenAI, 2026). On 8 December Anthropic prohibited the use of its models "to develop novel or improved methods to break widely used cryptography" (Anthropic, 2026e).

This article studies the gap between the technical content of the 30 November release and the institutional response of the following two weeks. The research question has two parts. How did signals intelligence agencies, national cyber centres, standards bodies, vendors, AI laboratories, academics and markets respond, and to what? And what does the distance between a galactic result and a non-galactic response reveal about cryptographic governance when the discoverer is an AI company, the proof is machine-checked, and part of the evidence is classified?

Our answer rests on a distinction that the public record blurred and that this article keeps strict. There were two shocks. The first (S1) is the public lattice result: theorems with Lean proofs, readable by anyone, assessed within hours by independent cryptographers, and harmless for every standardized parameter set. The second (S2) is a set of findings about cryptography in current use that no official has described. The NSA named no algorithm. The NCSC said the discovery is "new" and "valid" and arrived "through classified channels" (Martin, 2026). The two laboratories said the weaknesses "have always existed" and are "unrelated to Anthropic's recent papers on lattice cryptography" (Anthropic and OpenAI, 2026). Press reports citing anonymous sources point to elliptic curve cryptography (Park, 2026). This article takes no position on what S2 is. It records who cited which shock, and what each actor did.

The contribution is empirical and analytical. Empirically, we provide a dated, source-graded timeline of 53 events between 23 November and 13 December 2026, 29 of them read at the primary source (grade [V]) and 24 resting on secondary reports (grade [S]), and a matrix of 28 actors recording what each said about S1 and S2, whether a timeline changed, and what action it recommended. Analytically, we show that the institutional response was calibrated to S2 and attached to S1 because S1 was the only object anyone could cite in public. We compare the episode with the four precedents of the NIST process and read it through the concept of verification debt, which our companion paper applies to machine-generated mathematics (Nájera Ramírez, 2026) following Celik and Al-Hashimi (2026). The most thoroughly verified cryptanalytic result ever released was the one that did not matter for deployed systems; the one that moved institutions had no public verification at all.

The scope is governance and post-quantum cryptography. What S2 may imply for RSA and elliptic curve deployments belongs to a separate article and receives one paragraph here (Section 3.2).

## 2. Background

### 2.1 Lattice-based standards and the migration calendar

NIST approved its first three post-quantum standards on 13 August 2024: FIPS 203 (ML-KEM), FIPS 204 (ML-DSA) and FIPS 205 (SLH-DSA, hash-based) (NIST, 2026a). ML-KEM and ML-DSA rest on Module Learning With Errors and Module Short Integer Solution over Z_q[X]/(X^n + 1) with n = 256. Both raise their security level by increasing the module rank k while n stays fixed. The Lean parameter tables in Anthropic's formalization record this directly: ML-KEM-512, -768 and -1024 have rank 2, 3 and 4; ML-DSA-44, -65 and -87 have matrix dimensions (4,4), (6,5) and (8,7) (Anthropic, 2026c). In March 2025 NIST selected HQC, a code-based scheme, as a second key encapsulation mechanism "based on different math" (NIST, 2025, as quoted by Cloud Security Alliance, 2026b). NIST IR 8547, finalized on 27 October 2026, deprecates quantum-vulnerable public-key algorithms after 2030 and disallows them after 2035 (NIST, 2026b).

The migration calendar in force when the papers appeared had five anchors, none set in response to them. Executive Order 14412 of 22 June 2026 requires US agencies to move high value assets and high impact systems to post-quantum key establishment by 31 December 2030 and to post-quantum signatures by 31 December 2031, with National Security Systems excluded (White House, 2026). The NSA's CNSA 2.0 suite requires quantum-resistant algorithms in new national security acquisitions from 1 January 2027 (Otto, 2026). The NCSC asks for discovery and planning by 2028, highest-priority migrations by 2031 and completion by 2035 (NCSC, 2026c). ANSSI asks for sensitive systems by the end of 2030 (Souissi, 2026). Google set a 2029 target in March 2026 (Adkins and Schmieg, 2026); IBM states 2029 (IBM Research, 2026); Cloudflare had announced 2029 earlier in 2026 (Aumasson et al., 2026b).

### 2.2 What an asymptotic improvement means, and what it does not

The Lean statement that the README offers as its entry point says what the main result claims. One quantum program solves search Module-LWE for every fixed rank, for all sufficiently large powers of two n, for moduli q between 11·rank·noise²·n and 2^n, for all but a 2^(−n/(240·rank)) fraction of matrices, in time 2^(c·rank^8·log₂(n)²) (Anthropic, 2026a). Three features decide its practical meaning. The bound is quasi-polynomial in n, the dimension the standards hold at 256. The exponent contains rank^8, and rank is what the standards raise to gain security. The constant c is unspecified; the project's list of departures says explicit values are "some very large" (Anthropic, 2026b). CIRG put it in words: "ML-KEM and ML-DSA reach higher security levels by increasing the number of components (the rank k) while keeping n=256 fixed" (CIRG, 2026). Cloudflare wrote that at deployed security levels the algorithm "isn't even really quasi-polynomial" and that "the actual complexity to attack ML-DSA would be of the order of 2^x, for values of x greater than a thousand, whereas the target security level is 2^128 for the smaller ML-DSA instance" (Aumasson et al., 2026a).

Two further facts belong here. The Lean statements that make the standards concrete hold only above thresholds the papers do not name: key recovery for ML-KEM-like families is stated for n ≥ 2^29 and message recovery for n ≥ 2^30 (Anthropic, 2026c; 2026b). And the exponent has already been audited. Komissarov (2026) traced the k^8 to "a coarse monomial inequality" applied before squaring, tightened the certified bound to k^4 in the degree term, and stated that the standardized parameter sets "lie orders of magnitude outside the applicable asymptotic regime". Tehrani, Buchanan and Lemoudden (2026) asked whether the algorithm could run on the toy LWE example in the paper itself and estimated "at least 3.29×10^14 logical qubits" for a rank-one instantiation. Kim (2026) extended it to subfields of smooth-degree cyclotomic fields. All three reached the IACR ePrint archive between 1 and 4 December.

What the improvement does mean is also on record. CIRG: "It is reasonable to expect that the attack will be improved in the near future" (CIRG, 2026). Aaronson: "deeply uncomfortable with any cryptosystem whose security rests only on constant factors" (Aaronson, 2026a). ANSSI's director general: the resistance assumption "a désormais du plomb dans l'aile pour certains réseaux euclidiens" (Rabatel, 2026). The result is a signal about a family with no effect on a parameter.

### 2.3 Precedents: Rainbow, SIKE, Chen and HAWK

**Table 1.** Four precedents and the 2026 episode.

| Episode | Attack published | Practical? | First official act | Interval | Timeline change |
|---|---|---|---|---|---|
| Rainbow (multivariate signature, NIST finalist) | Beullens, ePrint 2022/214, 25 Feb 2022; key recovery "after on average 53 hours (one weekend) of computation time on a standard laptop" | Yes (SL1) | NIST IR 8413, 5 Jul 2022: Rainbow not selected (project notes, [S]) | about 130 days | None |
| SIKE (isogeny KEM, 4th round) | Castryck and Decru, ePrint 2022/975, Jul 2022; "breaks SIKEp434 ... in about ten minutes on a single core" | Yes | NIST comments to press, Aug 2022; record in IR 8545, Mar 2025 (project notes, [S]) | weeks; years | None; HQC selected as backup in 2025 |
| Chen (unstructured LWE, quantum) | ePrint 2024/555, 10 Apr 2024; note of 18 Apr: "Step 9 of the algorithm contains a bug, which I don't know how to fix" | No (claim withdrawn) | None; FIPS 203 to 205 approved 13 Aug 2024 as planned | n/a | None |
| HAWK (lattice signature candidate) | pqc-forum post, 28 Jul 2026, attributed to Claude Mythos Preview | Yes | HAWK withdrawn 29 Jul 2026; NIST updated the process the same day | 1 day | None for ML-KEM or ML-DSA |
| Anthropic lattices (module lattices, quantum, asymptotic) | 30 Nov 2026, papers plus Lean proofs | No; "galactic" | CIRG same day; NCSC and Cloudflare within 24 h; NSA advisory 1 to 2 Dec | hours | Cloudflare 2029 to 2027; OpenAI and Anthropic to H1 2027; BSI conditional; NIST planning "more aggressive" deprecation |

Sources: Beullens (2022); Castryck and Decru (2022); Chen (2024); Montano (2026); Cloud Security Alliance (2026b); NIST (2026a); this article's timeline. The entries for NIST IR 8413-upd1 (July 2022) and IR 8545 (March 2025) are quoted from the project's reading notes on those two documents; the PDFs were not reopened for this article, and the two cells are graded [S].

The pattern before 2026 is simple. Practical breaks of candidates were absorbed inside the standardization process, on its own calendar, without emergency communication from any agency. A failed asymptotic claim produced no official reaction. HAWK compressed the first pattern to a day. The November 2026 episode is the first in which an asymptotic result with no effect on parameters coincided, within one week, with communications from a signals intelligence agency, four national cyber centres, the White House cyber office, nine vendors and two AI laboratories, and with timeline changes at firms. The precedents say the lattice papers alone would not have produced that. Section 3 explains what did.

## 3. The two shocks

### 3.1 S1: the public lattice result and its verification status

S1 is fully public: four PDFs, a Lean project, a list of departures between Lean statements and printed text, and an index from theorem numbers to Lean declarations (Anthropic, 2026a; 2026b). The commit that added the folder carries the author timestamp 2026-11-30T00:51 UTC; the public announcement came the evening of 30 November, US time, "Late on Monday" in the NCSC's words (NCSC, 2026a).

The claims are stated in the README and the Lean files. For module lattices of rank at most polylogarithmic in n over Z[X]/(X^n + 1), n a power of two, there are quantum algorithms, on a quantum word RAM, that approximate SVP, SIVP and CVP within O(kn), solve random search Module-LWE and Module-SIS, and recover NTRU rank-one submodules (Anthropic, 2026a; Quantum Computing Report, 2026). Papers 2 to 4 contain no attack; in CIRG's reading they "strengthen the theoretical foundation for cryptography based on unstructured lattices", and Anthropic reported "no improvement in classical (non-quantum) attacks on any mainstream lattice cryptosystems of either flavor" (CIRG, 2026).

The verification status deserves precise description. The README reports 132 main and 190 further statements checked by the Comparator tool, which "verifies that `Solution/` proves exactly the statements of `Challenge/`" from three standard axioms and "replays the proofs in Lean's kernel and in the independent kernel `nanoda`"; `sorry` appears only in the `Challenge/` statement files (Anthropic, 2026a). The README then states the limit of the guarantee: "That the statements say what the papers say is for the reader to judge; AI readers have compared them with the text" (Anthropic, 2026a). The departures file adds that where a paper cites a subroutine without giving it, "the programs use a method of ours", and that the thresholds n ≥ 2^29 and 2^30 are values "that the paper leaves unnamed" (Anthropic, 2026b). The root README records that the lattices project "is not submitted to Palomar for now", has no `formalization.yaml`, and is verified by continuous integration "only in a manual run" (Anthropic, 2026f). The proof is machine-checked; the correspondence between proof and paper was judged by AI readers; the registry the laboratory uses for its other projects has not received this one. Komissarov (2026) states the consequence: "Kernel verification guarantees that a formal proof establishes its stated theorem, but it makes neither a 540-page proof accessible to human readers nor the complexity bounds extracted along the proof automatically tight."

Independent assessment was fast and consistent: CIRG's 2^1000 figure on 30 November, reached with the help of AI models (CIRG, 2026); Cloudflare's "billions of logical quantum bits" on 1 December (Aumasson et al., 2026a); IBM Research's "significant advance in theoretical cryptanalysis" with no practical threat (IBM Research, 2026; Woollacott, 2026); NIST's "remains confident" on 3 December (Johnson, 2026). No actor in the record disputes that S1 leaves every standardized parameter set where it was.

### 3.2 S2: the undisclosed findings about cryptography in current use

S2 is not public; this article describes its public footprint. The NSA's press release of 2 December states that "Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use", that this "presents a significant threat to cryptographic systems protecting sensitive information", and that "Adversaries are already collecting encrypted information to decrypt once the capabilities become available" (NSA, 2026b, as reproduced by Ur Rehman, 2026). It names no company and no algorithm. The joint statement of the same day assesses "no immediate and widespread threat" (ONCD, NSA and CISA, 2026). Reuters "was not immediately able to reconcile the two statements" (Satter, 2026).

The NCSC confirmed on 3 December that there is a second object: the discovery was "related to other algorithms in use", "not in the same ballpark" as the Anthropic paper, "new" and "valid", and learned from the US partner "through classified channels" (Martin, 2026). The two laboratories confirmed on 5 December that they are the source: "researchers at Anthropic and OpenAI separately found weaknesses in some of the cryptography that protects the internet. The weaknesses are in the underlying mathematics and have always existed. These findings do not affect NIST's post-quantum standards and they aren't an immediate threat to the public" (Anthropic and OpenAI, 2026). The weaknesses are "unrelated to Anthropic's recent papers on lattice cryptography", and the laboratories "are not publishing our methods or exact discovery timelines" (Anthropic and OpenAI, 2026).

Everything beyond that is inference or anonymous sourcing. The NSA advisory's inventory checklist flags "elliptic curves other than P-384 or P-521 for ECDH or ECDSA", EdDSA, DSA, deprecated Diffie-Hellman groups and pairing-based cryptography, and does not list RSA (postquantum.com, 2026; CSO Online, 2026). Schneier read the list as implying "a break to elliptic curve systems", one that "significantly weakens the current parameters", and noted "They are not calling out RSA" (Schneier, 2026a). Valsorda drew the same inference and suggested a classical attack (CSO Online, 2026). Cloudflare's chief executive wrote "Assume anything that uses RSA or Elliptic Curve cryptography" and, in a later deleted post, "There are things worse than that" (Ha, 2026). The New York Times reported on 7 December, citing people familiar with the matter, that the weakness concerns elliptic curve cryptography, that Anthropic found it in October and OpenAI replicated it in November, that its severity "could not be determined", and that one source said it "only affects a weaker version of the standard" (Park, 2026). On 6 December the Ethereum Foundation said the curve BN254 "should now be treated as insecure, including against classical, non-quantum attackers", giving no cause (Blockhead, 2026). BleepingComputer reported on 5 December that Chrome will stop trusting certificate authority keys on P-256 from 15 March 2027 (Abrams, 2026); the Chrome announcement itself was not opened, so the date and scope of that measure rest on the report and are graded [S]. The classical consequences of S2, if the attribution is right, belong to another article. Here S2 is a documented hypothesis with an official existence proof and no official content.

### 3.3 How the two shocks were joined in public

The record shows the two shocks read as one from the first day. Fortune's headline of 1 December: "Elon Musk helped spread a rumor that an AI lab had cracked online banking's encryption. Then Anthropic warned about the locks meant to replace it" (Lichtenberg, 2026). Security stocks rose on 30 November, before the papers appeared, on an RSA rumor Musk amplified with "I've heard this from a few people" (Lichtenberg, 2026). The BSI's release of 3 December cites in one breath "Veröffentlichungen von KI-Unternehmen sowie US-amerikanischen Sicherheitsbehörden" (BSI, 2026). Network World: "The NSA did not say whether its warning relates to Anthropic's November 30 release" (CSO Online, 2026). Cloudflare published two posts: the first, on 1 December, is about S1 and names Anthropic in its first line; the second, on 3 December, announces the new timeline, cites "yesterday's joint statement" and "AI-accelerated research", and does not mention Anthropic or the lattice papers (Aumasson et al., 2026a; 2026b).

**Table 2.** The two shocks compared.

| Attribute | S1: public lattice result | S2: undisclosed findings |
|---|---|---|
| Object | Four papers and a Lean project, 30 Nov 2026 | Unknown; "weaknesses in some of the cryptography that protects the internet" |
| Target | Module-LWE, Module-SIS, NTRU over power-of-two cyclotomics; ML-KEM and ML-DSA asymptotically | "Some cryptography currently in use"; elliptic curves per inference and anonymous sources |
| Attacker model | Quantum; "galactic" | Not stated; classical per one anonymous source |
| Public verification | Lean kernel plus independent kernel; three ePrint audits within four days | None |
| Who assessed it | CIRG, NCSC, Cloudflare, IBM, NIST, ANSSI, ASD, academics | NSA; NCSC (classified channels); the two labs; no independent party |
| Effect on standardized parameters | None | Unknown |
| Who changed a timeline citing it | Nobody | NSA (urgency), Cloudflare, OpenAI and Anthropic, Ethereum Foundation, BSI (conditional) |

Sources: timeline rows 10 to 49; Section 4.

## 4. Institutional responses

The file `data/responses_matrix.csv` records, for 28 actors, the first response date, the positions on S1 and S2, the timeline before and after, the recommended action, whether Anthropic or an algorithm is named, and the evidence grade. The grades are the same in both data files and in this text: [V] marks content the author read at the primary source (page, PDF or repository file), and absences the author checked directly on 13 December 2026; [S] marks content that rests on a secondary report, a search-engine summary or the project's earlier reading notes, with the reason recorded in the file. Table 3 compresses the matrix; the subsections add what the table cannot hold.

**Table 3.** Response matrix, compressed. [V] read at the primary source; [S] secondary.

| Actor | Type | First response | On S1 | On S2 | Timeline change | Grade |
|---|---|---|---|---|---|---|
| CIRG | review group | 30 Nov | galactic; 2^1000 | silent | none | [V] |
| NSA | SIGINT agency | 1 to 2 Dec | silent | "significant threat"; "immediately accelerate" | urgency, no new dates | [S] |
| ONCD, NSA, CISA | executive | 2 Dec | silent | "not immediate and widespread" | "further accelerated", no dates | [V] |
| NCSC | cyber centre | 1, 2, 3 Dec | no threat; advice unchanged | new, valid, classified | none; "urgent action" within 2031 | [V]/[S] |
| BSI | cyber centre | 3 Dec | no immediate threat (joint text) | same text | conditional shortening | [V] |
| ANSSI | cyber centre | 1 and 4 Dec | galactic; "plomb dans l'aile" | silent | none (2030) | [S] |
| Canadian Cyber Centre | cyber centre | by 5 Dec | not named | not named | none (2031, 2035) | [V] |
| ASD | cyber centre | Dec | no threat to deployed standards | not retrieved | none | [S] |
| NIST | standards body | 3 Dec (to press) | "remains confident" | silent | planning "more aggressive" deprecation | [S] |
| IETF | standards body | none | none | none | none | absence [V] |
| Cloudflare | CDN vendor | 1, 2, 3 Dec | purely theoretical | "briefed on something"; cites agencies | 2029 to 2027 | [V]/[S] |
| Nine firms | vendors and labs | 2 Dec | silent | support US guidance | none stated | [V] |
| Google | vendor | 2 and 4 Dec | silent | signatory; Chrome P-256 distrust (per BleepingComputer) | 2029 unchanged | [V]/[S] |
| IBM | vendor | 1 Dec | significant, not practical | supports NSA call | 2029 unchanged | [V]/[S] |
| Anthropic (release) | AI lab | 30 Nov | not practical; lowers long-term confidence | n/a | n/a | [V] |
| Anthropic and OpenAI | AI labs | 5 Dec | "unrelated" | always existed; not immediate | several years out to H1 2027 | [V] |
| Anthropic (policy) | AI lab | 8 Dec | n/a | bars novel cryptanalysis via Claude | n/a | [V] |
| Ethereum Foundation | blockchain | 6 and 8 Dec | silent | BN254 insecure; "war mode" | top priority, no date | [S] |
| Cloud Security Alliance | industry body | 1 and 2 Dec | asymptotic erosion; do not pause | predates 5 Dec | n/a | [V] |
| ePrint authors (3) | academia | 1 to 4 Dec | audit, feasibility, extension | silent | n/a | [V] |
| Aaronson | academia | 30 Nov, 5 Dec | major, not imminent | "bombshell results" | n/a | [V] |
| Schneier | academia | 3 and 9 Dec | slower than existing attacks | "real and important"; 256-bit curves | n/a | [V] |
| Goldwasser | academia | 4 Dec | no classical improvement | disclosure caution is distinct from research slowdown | n/a | [V] |
| Bernstein, Green | academia | none | none | none | n/a | absence [V] |
| ITIF | think tank | 7 Dec | silent | opposes research restrictions | n/a | [V] |
| Markets | markets | 30 Nov, 3 Dec | vendors up on rumor | vendors up 10 to 16%; bitcoin down | n/a | [S] |
| Latin American authorities | regulators | none found | none | none | none | absence [V] |
| Latin American industry bodies | associations | 7 and 9 Dec | silent | national strategy; inventories | n/a | [S] |

### 4.1 Signals intelligence and the executive branch

The NSA produced two documents. The Cybersecurity Advisory "Immediate Actions to Push Toward Post-Quantum", PP-26-4956, sits on a Department of Defense server under a path dated 1 December and lists six actions: inventory; TLS 1.3 with approved profiles; post-quantum certificate authorities and roots of trust; replacement of certificates, PKI and code signing; software and firmware upgrades; triage of non-upgradable systems with live detection of weak cryptography (postquantum.com, 2026). The press release of 2 December carries the urgency quoted in Section 3.2. Neither names Anthropic, the papers, or an affected algorithm; both returned HTTP 403 to the author and are graded [S]. The joint statement of the ONCD, NSA and CISA, graded [V], records the disclosures, assesses "no immediate and widespread threat", says the administration "has further accelerated" the effort begun with Executive Order 14412, and sets no date (ONCD, NSA and CISA, 2026). Read against the two-shock distinction, the two documents are consistent: the advisory speaks to operators who must act under uncertainty, the joint statement to the public about present exposure. Neither speaks about S1. The CNSA 2.0 procurement gate of 1 January 2027 was thirty days away (Otto, 2026), which gave "immediately" an existing deadline to attach to.

### 4.2 National cyber centres

The NCSC is the only agency whose record separates the shocks explicitly and in sequence. On 1 December it assessed S1: "significant theoretical work" that "does not represent a threat"; advice "unchanged"; focus on 2031 (NCSC, 2026a). On 2 December its chief executive answered the NSA: the US advisory "discusses a threat to certain forms of cryptographic systems currently in use" and "reflects the importance of our advice" to work to the NCSC timelines, "with a particular focus on completing the highest priority actions by 1st January 2031"; organisations should adopt the NCSC's PQC profiles for TLS and take "a measured approach" (NCSC, 2026b). On 3 December its chief technology officer told journalists the second discovery was "not in the same ballpark", that "there is no immediate threat", and that the deadlines were never optional (Martin, 2026). No date changed.

The BSI issued one release that does not separate the shocks: "keine unmittelbare und großflächige Gefährdung" of the cryptography in standard use, with the warning that if AI models make further essential advances, timelines set for the quantum threat "deutlich verkürzt werden müssen"; its president said a final assessment of the risk and its timing "ist derzeit kaum möglich" (BSI, 2026). It names no company and no algorithm. ANSSI addressed S1 only: an attack "de complexité galactique" with "aucun impact concret" (Rabatel, 2026); no "menace opérationnelle immédiate"; 2030 kept; qualification requirements to include the quantum threat from 2027 and 2028; hybridation, highest parameters, diversity and crypto-agility (Souissi, 2026). The ANSSI website refused automated access; the avis is graded [S]. The Canadian Centre for Cyber Security's guidance, last modified 5 December, names neither Anthropic nor any algorithm, keeps 2031 and 2035, and asks organisations to accelerate "where risks warrant it" (Canadian Centre for Cyber Security, 2026). The Australian Signals Directorate's blog states that the research does not threaten deployed lattice-based standards; its site refused automated access, so the date and wording come from a search-engine summary and the entry is graded [S] (ASD, 2026). An Australian expert reaction of 4 December shows the two-shock reading: the Anthropic results "do not currently compromise our post-quantum cryptographic standards", and "Yesterday's warnings are a different matter" (Costello, quoted by Science Media Centre Australia, 2026).

### 4.3 Standards bodies

NIST made no public post. Its CSRC news page for the post-quantum project, reviewed by NIST on 10 December, lists nothing after IR 8547 (NIST, 2026a). Its only words in the window went to a journalist on 3 December: NIST "remains confident" and is planning "a more aggressive depreciation timeline" for quantum-vulnerable algorithms because AI is "providing ever more capable analytic tools" (Johnson, 2026). This is the Rainbow and SIKE pattern: the standards body speaks through the press and acts on its own calendar. The one novelty is that the planned change concerns the retirement of the old algorithms, a response to S2, and leaves the new ones untouched, as S1 did. No IETF statement was found; the IETF's role was indirect, through RFC 10024 (postquantum.com, 2026).

### 4.4 Vendors

Cloudflare spoke three times and changed its date. Its 1 December post is a technical assessment of S1 by four cryptographers (Aumasson et al., 2026a). Its chief executive wrote on 2 December that the company had been "briefed on something" that was "a big deal" and that the papers and the briefing were "two completely separate things" (postquantum.com, 2026). Its 3 December post gives the reason for 2027: "AI-accelerated research has given us a second reason, and a reason to move faster. Our own analysis of the risk over recent months, and yesterday's joint statement ... have led us to bring the date forward" (Aumasson et al., 2026b). It also explains a change of doctrine: authentication had been allowed to follow encryption because "Breaking it in the future doesn't expose conversations that have already happened"; "AI-accelerated research changed that" (Aumasson et al., 2026b). Milestones: post-quantum Merkle Tree Certificates in Q1 2027, post-quantum TLS and SSH authentication by Q2 2027, a vendor mandate by end 2027. The nine-company statement is two sentences, supports the US guidance, asks for migration "as soon as possible", and sets no date (Anthropic, 2026d); the Anthropic page lists nine signatories; CyberScoop, Reuters and The Quantum Insider list eight, without Meta (Otto, 2026; Satter, 2026; timeline row 27); the discrepancy is unresolved. Google's 2029 target stands unchanged on its page (Adkins and Schmieg, 2026); IBM restated 2029 (IBM Research, 2026).

### 4.5 AI laboratories

Anthropic's position on S1 is in the README and in the sentences the press quoted: "For real-world key sizes, the method is still dramatically slower than the methods that already exist"; the results "lower our long-term confidence in structured lattices" (Lichtenberg, 2026). CIRG records that Anthropic shared the papers with several members on 16 November (CIRG, 2026); Peikert describes "a big cache of papers" arriving around an MIT workshop in mid-November (Genkina, 2026). On 5 December the two laboratories issued the S2 statement of Section 3.2 and moved their own migrations "from several years out to the first half of 2027" (Anthropic and OpenAI, 2026). On 8 December Anthropic barred the use of Claude "to develop novel or improved methods to break widely used cryptography, or to solve the mathematical problems its security relies on" (Anthropic, 2026e). The Christian Science Monitor reported on 10 December that "At least three leading AI labs have temporarily halted one small corner of their research", cryptography, "reportedly at the behest of the United States government", and that Reuters had reported the NSA was considering security clearances for cryptography researchers (Christian Science Monitor, 2026).

### 4.6 Academia

The academic response to S1 had three layers: CIRG's assessment within hours; three ePrint preprints between 1 and 9 December (Komissarov, 2026; Tehrani, Buchanan and Lemoudden, 2026; Kim, 2026); and blogs. Aaronson called S1 "a major development in cryptanalysis, but not an imminent danger to current encryption" and wrote on 5 December that the laboratories "really were sitting on bombshell results" (Aaronson, 2026a; 2026b). Schneier wrote on 3 December: "I don't think the panicked statements are warranted, but this seems real and important. The NSA does not make these sorts of statements lightly" (Schneier, 2026a). Goldwasser drew the line the laboratories later quoted: "we must distinguish between exercising caution in the disclosure of scientific discoveries and slowing down scientific discovery itself" (Goldwasser, 2026). Two prominent critics of lattice standards were silent: Bernstein's blog index, versioned 7 November 2026, shows no post after 14 August, and Green's last lattice post concerns HAWK (Bernstein, 2026; Green, 2026).

### 4.7 Industry bodies, blockchains and markets

The Cloud Security Alliance published two notes, on 1 and 2 December, marked AI-assisted and not formally reviewed: "ML-KEM and ML-DSA remain safe to deploy, and migration should not pause"; "long-term confidence in structured lattices has declined"; prefer the higher parameter sets, use SLH-DSA for long-lived roots, adopt hybrids across mathematical families, and be able to replace a standardized algorithm "within a single budget cycle" (Cloud Security Alliance, 2026a; 2026b). The Ethereum Foundation declared BN254 insecure on 6 December and "Cryptographic War Mode" on 8 December (Blockhead, 2026; Ethereum Foundation, 2026).

Markets moved twice. On 30 November, before the papers, Palo Alto Networks closed up 10.1 percent, Cloudflare 11.8 percent and Anthropic 15.86 percent, with confounders Fortune names (Lichtenberg, 2026). On 3 December Cloudflare rose 13 percent to a 52-week high, CrowdStrike 14, Zscaler 11, Palo Alto Networks 16 and Fortinet 10 percent (Arnold, 2026); Arqit and SEALSQ were up about 40 percent in premarket trading (Benzinga, 2026); bitcoin fell below 50,000 dollars (Blockhead, 2026). No exchange data were pulled; the figures are press reports graded [S].

## 5. Analysis

### 5.1 Who cited what, and who moved

The matrix supports one clean cross-tabulation (Table 4). Actors that assessed S1 on its merits kept their timelines: CIRG, NCSC, Cloudflare on 1 December, IBM, NIST, ANSSI, ASD, the Canadian centre, the ePrint authors. Actors that changed a timeline or raised urgency cite S2, the agencies, or "AI-accelerated research": the NSA, the joint statement, Cloudflare on 3 December, OpenAI and Anthropic on 5 December, the Ethereum Foundation, the BSI's conditional shortening. None of the timeline changes cites the lattice papers. The laboratories say their decision concerns weaknesses "unrelated" to those papers (Anthropic and OpenAI, 2026); Cloudflare's chief executive says the briefing and the papers are "two completely separate things" (postquantum.com, 2026).

**Table 4.** Shock cited and timeline change, by actor.

| | Cited S1 only | Cited S2 or the agencies | Cited both, separately |
|---|---|---|---|
| Kept timeline | CIRG, ANSSI, ASD, IBM, NIST (confidence), Cloudflare 1 Dec, ePrint authors, Goldwasser | Canadian centre, NCSC 2 Dec | NCSC (1, 2, 3 Dec) |
| Changed or raised urgency | none | NSA, ONCD/NSA/CISA, Cloudflare 3 Dec, OpenAI and Anthropic, Ethereum Foundation, nine firms (no date), Chrome P-256 measure (secondary report) | BSI (conditional); NIST (planned deprecation) |

Source: `data/responses_matrix.csv`.

This is the article's central finding. The institutional response of 1 to 5 December was calibrated to S2, an object that agencies could confirm and could not describe, and it attached itself to S1 because S1 was the only object anyone could cite in public. A galactic algorithm received a non-galactic response because it was the visible part of an event whose decisive part was classified. The divergence between technical content and institutional response is the footprint of that classification.

### 5.2 Uncertainty, reputations and the inverted sign

Three mechanisms shaped the public form of that footprint. The first is uncertainty about S2. The NSA said "significant threat"; the joint statement "not immediate and widespread"; the NCSC "new", "valid", "no immediate threat"; the laboratories "have always existed". Under that uncertainty the rational message for an operator is to inventory and accelerate, which every agency said, and the rational message for a vendor that has already migrated is to say so loudly, which Cloudflare did.

The second is reputational. The release came hours after Anthropic's chief executive published a proposal to regulate frontier laboratories, eleven days after the company's stock-market debut, and after a week in which rumours had moved security stocks (Lichtenberg, 2026). Critics read the embargo as a scare campaign; Recht wrote that "there was absolutely no need to embargo these results" (quoted by Lichtenberg, 2026). CIRG welcomed "responsible disclosure of the results" (CIRG, 2026). Aaronson concluded that what fails is letting a result become "an open secret in a whole research community for weeks" (Aaronson, 2026a).

The third is the market, where the sign is inverted relative to the baseline literature. Event studies of vulnerability disclosure find that the announcement costs the affected vendor a fraction of a percent of market value (Telang and Wattal, 2007, cited from the project's notes). In December 2026 the vendors rose, by 10 to 16 percent in a day, and the smallest pure-play post-quantum vendors rose most. The episode was priced as a demand shock for migration services; the entity whose cryptography was in question, the internet at large, has no share price. Confounders are real and named: a pending all-stock acquisition linking CrowdStrike and Zscaler, a revenue announcement, an index inclusion (Arnold, 2026; Lichtenberg, 2026). An event study with sector controls is outside this article's scope. The direction of the move and its concentration in firms that had migrated or sell migration support the reading that the market responded to S2 as a regulatory demand shock and to S1 not at all.

### 5.3 Migration already planned: cheap acceleration and real acceleration

For the agencies, "accelerate" cost little. Executive Order 14412 had set 2030 and 2031 in June; CNSA 2.0 had set 1 January 2027; the NCSC had set 2028, 2031 and 2035; ANSSI 2030. No agency moved a date. The NSA's "immediately" attached to a gate thirty days away; the NCSC's "urgent action" attached to its own 2031; the BSI's shortening is conditional on future AI advances; NIST's planned change concerns the old algorithms.

For the firms the acceleration was real and costly. Cloudflare moved a company-wide programme two years and committed to a new kind of certificate within a quarter (Aumasson et al., 2026b). The laboratories moved their migrations from "several years out" to six months (Anthropic and OpenAI, 2026). Teece's (1986) argument that the value of an innovation is captured by the owner of the complementary assets fits the record. Cloudflare, with 73 percent of human traffic post-quantum encrypted and a certificate project already piloted with Chrome, converted the alert into a product promise and a stock move within 48 hours (Aumasson et al., 2026a; 2026b; Arnold, 2026). Firms without that asset signed a two-sentence statement. The episode sorted actors by their existing crypto-agility, in the NIST sense of the ability to replace algorithms without disrupting running systems (NIST CSWP 39, cited by Cloud Security Alliance, 2026b), and the sorting was visible in prices within a day.

### 5.4 What "harvest now, decrypt later" adds

The threat model that justifies migrating before any attack exists is that an adversary records traffic now and decrypts it when the capability arrives. Executive Order 14412 states it in its first section; the NSA states it in the present tense: "Adversaries are already collecting encrypted information" (White House, 2026; Ur Rehman, 2026). In the usual formulation, attributed to Mosca, an organisation must migrate if the time its data must stay secret plus the time its migration takes exceeds the time until the capability arrives (Mosca, 2018, cited from the project's notes). That literature assumes the third term shrinks because quantum hardware improves. In December 2026 the third term shrank, in the agencies' beliefs, because of algorithmic discovery, by actors outside government, using AI, about a classical system, under classification. The Cloud Security Alliance draws the practical consequence: a key-establishment choice made in 2026 for data needing ten to twenty years of confidentiality "must survive two decades of cryptanalysis that may be AI-accelerated" (Cloud Security Alliance, 2026b). Cloudflare drew a second: under fast and unpredictable discovery, the time to replace all authentication across the internet becomes the binding constraint, "so we're hitting the gas on post-quantum authentication" (Aumasson et al., 2026b). A preprint of 1 December generalises the point: parameters are "calibrated against the best known attacks while the rate at which better attacks are found is no longer constant" (Mohammadi Ruzbahani, Yazdinejad and Karimipour, 2026).

### 5.5 AI-generated proofs, trust and verification debt

The episode inverts the expected relation between verification and influence. S1 is, by any historical standard, the most thoroughly verified cryptanalytic result ever released on its first day: 322 statements checked by a kernel and an independent kernel from three axioms, a published list of departures, an index from theorem numbers to Lean declarations, three independent audits within a week. Its limits are also stated by its authors: statement fidelity was judged by "AI readers", the project is not in the Palomar registry, continuous integration runs manually (Anthropic, 2026a; 2026f). Komissarov's audit shows what kernel checking buys and what it does not: the theorem is true as stated, and its stated bound was loose by k^4 in the exponent (Komissarov, 2026). CIRG's own cost estimate "used AI models" (CIRG, 2026). Some commenters on Aaronson's post dismissed the paper's practical relevance in strong terms; the thread was not re-read for this article and no individual commenter is quoted (Aaronson, 2026a, comments).

Celik and Al-Hashimi (2026) proposed the term verification debt for the gap that opens when AI produces research faster than humans can check it; our companion paper measures it on the machine-generated mathematics corpora of autumn 2026 and defines a result's exposure as the number of unverified results on which it transitively rests (Nájera Ramírez, 2026). Applied here, S1 carries little proof debt and a measurable statement-fidelity debt, and it influenced no decision. S2 carries total public verification debt: no statement, no proof, no independent check, and every timeline change rests on it. Its exposure is the set of actions that depend on it: the NSA's urgency, Cloudflare's 2027, the laboratories' 2027, the Ethereum Foundation's war mode, NIST's planned deprecation change, a day of price moves. The institutions acted on the unverifiable object, on the authority of the agency that holds it and the laboratories that found it. This is a rational response to classified information. It is also institutional verification debt: decisions taken now on a claim whose verification is deferred, possibly indefinitely, and whose correctness the public will learn only if the claim is published or exploited. The NCSC's formula, "that discovery is new, and that discovery is valid", is the public face of that debt: an attestation in place of a proof (Martin, 2026).

## 6. Implications

### 6.1 For agencies and standards bodies

Four implications follow. First, separate the channels. The NCSC's sequence shows that an agency can assess a public result on its merits, respond to a partner's classified warning on the same timelines, and then say that the two are different objects. The BSI's single release, which cites both and names neither, produced a conditional shortening that readers could attach to either. Where the shocks are joined, the public result absorbs blame it does not deserve and the classified one escapes scrutiny it does.

Second, name the object or say that it cannot be named. The NSA's inventory list, by excluding P-384 and P-521 and listing EdDSA and pairing-based cryptography, told experts what to infer and the public nothing; the inference then circulated as fact (Schneier, 2026a; CSO Online, 2026; Park, 2026). A sentence such as "the affected algorithms cannot yet be named; treat all non-CNSA 2.0 public-key algorithms as exposed" carries the same operational content with less room for rumour.

Third, institutionalise independent review. CIRG assessed S1 within hours and was cited by ANSSI, the Cloud Security Alliance, Goldwasser and the press. A durable version would need a charter, a disclosure rule for prior access (it received the papers two weeks before the public, and press reports say a laboratory engineer announced its formation; Lichtenberg, 2026), and a channel to assess classified findings under agreement, since it had nothing to assess for S2.

Fourth, treat diversity of mathematical foundations as the standards response to S1, because it is the only one S1 supports. CIRG asked NIST "and other bodies" to "prioritize standardizing additional public-key cryptosystems based on diverse designs, even at some cost in efficiency" (CIRG, 2026). HQC is expected as a standard in 2027; FN-DSA, the forthcoming NTRU-based signature, is in the same ring family and was not assessed by CIRG (Cloud Security Alliance, 2026b). On research governance, Anthropic's usage policy of 8 December and the reported halt of cryptography research at three laboratories are restrictions on discovery that Goldwasser and the ITIF argue will not stop adversaries (Goldwasser, 2026; Castro, 2026); the laboratories endorse Goldwasser's distinction and withhold their methods in the same statement (Anthropic and OpenAI, 2026).

### 6.2 For firms outside the frontier

For a firm that does not design cryptography, December 2026 reduces to four actions that every agency in the matrix recommends: inventory cryptographic dependencies; prefer the highest security level each application supports; use hybrids that combine different mathematical families where long-lived confidentiality matters; build the ability to replace an algorithm by configuration. These actions are the same whether the cause is S1, S2 or neither, which makes them robust to the uncertainty this article documents.

The Latin American record is thin. The author found no statement in the window from a national cybersecurity authority in Mexico, Brazil, Colombia, Chile or Argentina; the check was made by web searches on 13 December 2026, and the agencies' own sites were not consulted directly, so the absence is recorded with that limit. Two industry bodies spoke: Mexico's Asociación de Internet MX asked for a national post-quantum strategy, reported on 9 December (Pérez Navarro, 2026), and Colombia's Cintel published ten recommendations and said the country is not preparing at the needed pace (Defelipe, 2026). Canada's and Australia's centres responded within days. The gap is one of institutional capacity, and it will outlast the episode.

### 6.3 One Mexican SME, anonymized

We report an inventory run on 8 December 2026 at a Mexican SME in the communications software sector whose infrastructure the author can observe; the firm is not named. The fleet has 45 hosts reachable by SSH, 42 TLS endpoints and one OpenVPN concentrator. Table 5 gives the result before and after one evening of configuration changes.

**Table 5.** Post-quantum key exchange in one Mexican SME, 8 December 2026.

| Surface | Before (morning) | After configuration only (evening) | Blocked without OS migration | Observation |
|---|---|---|---|---|
| SSH key exchange (45 hosts) | 10 hosts negotiating ML-KEM-768 or sntrup761 hybrids | 24 hosts | 21 hosts (operating-system releases whose OpenSSH predates hybrid key exchange) | Fourteen hosts had the algorithms installed and disabled by distribution crypto policies; a drop-in file fixed each |
| TLS 1.3 key exchange (42 endpoints) | 5 endpoints offering X25519MLKEM768 | 7 endpoints | 35 endpoints (TLS stacks that predate the hybrid group, one appliance limited to TLS 1.2, one managed runtime) | On two OpenSSL 3.5 hosts the blocker was a curve list written by the certificate-renewal tool, which a package update can rewrite |
| OpenVPN (one concentrator, about 10,400 recent handshakes) | about 20 percent X25519MLKEM768; 76 percent X25519; 4 percent secp256r1 | unchanged (client-side) | Depends on client OpenSSL version | Server supports the hybrid; adoption is set by the client fleet |
| Monitoring agent (Python paramiko) | no PQ key exchange | unchanged | Library limitation | The firm's own security tooling is its least agile dependency |

Source: author's inventory, read-only commands on each host, 8 December 2026; raw outputs retained.

Three lessons generalise. The inventory took one working day and no procurement; it is the step every agency asked for first and that most SMEs have not taken. Half of the SSH gap closed with configuration, because the algorithms were installed and disabled by default; this is the cheap part of crypto-agility, invisible until someone looks. The rest is operating-system lifecycle: 21 of 45 hosts cannot negotiate a post-quantum key exchange until rebuilt, and the firm's monitoring library cannot either. The Cloud Security Alliance's point that agility "is often constrained by its least flexible key management dependency" applies, with the dependency here being the oldest appliance and the firm's own tooling (Cloud Security Alliance, 2026b). For a firm of this size S1 changes nothing and S2 changes nothing; the actions are the same. What the episode changed is the salience of the inventory, a governance effect, and no cryptographic one.

## 7. Limitations

The in-window timeline rests on 29 primary and 24 secondary sources. The NSA advisory and press release, the ANSSI avis and the ASD blog refused automated access and are graded [S]; the NYT report and the market figures are secondary by nature. Events are still unfolding: NIST's planned change, the content of S2, the reported research restrictions and the laboratories' migrations will look different in six months. S2 cannot be verified by anyone outside a small circle; the central finding takes the agencies' and laboratories' statements about its existence at face value while taking no position on its content. Two conflicts of position should be stated: the author is chief technology officer of the firm inventoried in Section 6.3, whose business depends on cryptography it does not design, and the author's doctoral project studies the provenance of AI-generated mathematics, which gives him an interest in the framing of Section 5.5. No interviews were conducted. Dates follow the actor's local calendar where the source gives one and UTC where a timestamp was read from metadata; the commit timestamp of 00:51 UTC on 30 November precedes the public announcement by most of a day. The signatory count of the 2 December statement is unresolved: nine per Anthropic's page, eight per three news outlets. The Cloud Security Alliance notes are marked by their publisher as AI-assisted and not formally reviewed. Several items rest on secondary reports or on the project's earlier reading notes and are stated with that status where they appear: the NIST IR 8413 and IR 8545 entries in Table 1, the Chrome P-256 date, the ASD blog, the CSO Online publication day, the Mosca and Telang and Wattal citations, and the comment-thread remark in Section 5.5. None of them carries a finding of this article on its own.

## Data availability

The timeline (`timeline.csv`, 59 rows including six context rows, each with source URL and evidence grade) and the response matrix (`responses_matrix.csv`, 28 actors) accompany this article in the public repository https://github.com/luisrodolfomx/najera-aimath, folder `04-pqc-governance`, and are linked from the author's research page, https://luisrodolfo.com/investigacion.html. Downloaded copies of every page read were retained by the author on 13 December 2026 and can be supplied on request; pages that refused automated access are listed as such in both files.

## Declaration on the use of artificial intelligence

The author used an AI assistant (Claude) to retrieve and convert web pages to text, to extract passages by keyword from the retrieved texts, to prepare first versions of the data files and the prose, and to check the prose against the style rules stated by the author. Every quotation attributed to a primary source was read by the assistant in the retrieved copy of that source; the author takes responsibility for selection, attribution and analysis. The evidence grades in the data files distinguish what was read at the primary source from what rests on secondary reports.

## References

Aaronson, S. (2026a). Now it can be told. Shtetl-Optimized, 30 November 2026, updated 1 December 2026. https://scottaaronson.blog/?p=10405 (accessed 13 December 2026).

Aaronson, S. (2026b). BQP lives another day! Shtetl-Optimized, 5 December 2026. https://scottaaronson.blog/?p=10454 (accessed 13 December 2026).

Abrams, L. (2026). Anthropic, OpenAI confirm flaws in cryptography securing the internet. BleepingComputer, 5 December 2026. https://www.bleepingcomputer.com/news/security/anthropic-openai-confirm-flaws-in-cryptography-securing-the-internet/ (accessed 13 December 2026).

Adkins, H., & Schmieg, S. (2026). Quantum frontiers may be closer than they appear. Google blog, 25 March 2026, updated 4 December 2026. https://blog.google/innovation-and-ai/technology/safety-security/cryptography-migration-timeline/ (accessed 13 December 2026).

ANSSI (2026). Avis de l'ANSSI sur les avancées permises par l'IA et leur impact sur la cryptographie. 4 December 2026. https://cyber.gouv.fr/actualites/avis-de-lanssi-sur-avancees-permises-par-lia-et-leur-impact-sur-la-cryptographie/ (page refused automated access on 13 December 2026; content read via Souissi, 2026, and Rabatel, 2026).

Anthropic (2026a). Four papers on lattices: a Lean 4 formalization. File `lattices/README.md`, repository anthropics/formal-math, commit 44431b0b, 30 November 2026. https://github.com/anthropics/formal-math/tree/main/lattices (accessed 13 December 2026).

Anthropic (2026b). Where the Lean statements differ from the papers. File `lattices/docs/departures.md`, repository anthropics/formal-math. https://github.com/anthropics/formal-math/blob/main/lattices/docs/departures.md (accessed 13 December 2026).

Anthropic (2026c). Cases.lean: eight results on paper 1. File `lattices/PaperDefs/P01/Cases.lean`, repository anthropics/formal-math. https://github.com/anthropics/formal-math/blob/main/lattices/PaperDefs/P01/Cases.lean (accessed 13 December 2026).

Anthropic (2026d). Joint statement on transition to post-quantum cryptography (Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI, Oracle). 2 December 2026, page modified 3 December 2026. https://www.anthropic.com/news/joint-statement-post-quantum-cryptography (accessed 13 December 2026).

Anthropic (2026e). Updates to our Usage Policy and cyber safeguards for cryptanalysis. Claude changelog, 8 December 2026. https://claude.com/changelog/cyber-safeguards-cryptanalysis (accessed 13 December 2026).

Anthropic (2026f). formal-math: machine-checked Lean 4 formalizations published by Anthropic. Root README, repository anthropics/formal-math. https://github.com/anthropics/formal-math (accessed 13 December 2026).

Anthropic, & OpenAI (2026). Joint statement from Anthropic and OpenAI on recent advances in cryptography. 5 December 2026. https://www.anthropic.com/news/joint-statement-cryptography (accessed 13 December 2026).

Arnold, C. (2026). Cloudflare soars 13% as NSA urges post-quantum shift: CEO warns "this is no longer a drill". TIKR, 3 December 2026. https://www.tikr.com/blog/cloudflare-soars-13-as-nsa-urges-post-quantum-shift-ceo-warns-this-is-no-longer-a-drill (accessed 13 December 2026).

ASD (2026). AI and the future of cryptography. Australian Signals Directorate blog, December 2026. https://www.cyber.gov.au/blog/ai-and-the-future-of-cryptography (page refused automated access on 13 December 2026; date and wording from a search-engine summary).

Aumasson, J. P., Galicer, M., Patton, C., & Westerbaan, B. (2026a). Post-quantum cryptography is still safe. Cloudflare blog, 1 December 2026 (01:04 UTC), updated 3 December 2026. https://blog.cloudflare.com/pq-is-still-safe/ (accessed 13 December 2026).

Aumasson, J. P., Galicer, M., Goldberg, S., & Graham-Cumming, J. (2026b). Project Quantum Leap: Cloudflare will be fully post-quantum in 2027. Cloudflare blog, 3 December 2026 (12:13 UTC). https://blog.cloudflare.com/project-quantum-leap/ (accessed 13 December 2026).

Benzinga (2026). Arqit, SEALSQ surge: here's how their quantum security differs. 3 December 2026, syndicated by Webull. https://www.webull.com/news/16030062409507840 (accessed 13 December 2026).

Bernstein, D. J. (2026). The cr.yp.to blog, index page, version 2026.11.07. https://blog.cr.yp.to/index.html (accessed 13 December 2026).

Beullens, W. (2022). Breaking Rainbow takes a weekend on a laptop. IACR Cryptology ePrint Archive, Paper 2022/214, received 25 February 2022. https://eprint.iacr.org/2022/214 (accessed 13 December 2026).

Blockhead (2026). Ethereum Foundation calls BN254 curve insecure. 7 December 2026. https://www.blockhead.co/2026/12/07/ethereum-foundation-calls-bn254-curve-insecure/ (accessed 13 December 2026).

BSI (2026). BSI rät zu zügigem und konsequentem Umstieg auf quantensichere Kryptografie. Pressemitteilung, Bonn, 3 December 2026. https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html (accessed 13 December 2026).

Canadian Centre for Cyber Security (2026). Advances in artificial intelligence reinforce need to prepare for future cryptographic threats. Guidance, date modified 5 December 2026. https://www.cyber.gc.ca/en/guidance/advances-artificial-intelligence-reinforce-need-prepare-future-cryptographic-threats (accessed 13 December 2026).

Castro, D. (2026). The government should not restrict AI encryption research. ITIF, 7 December 2026. https://itif.org/publications/2026/12/07/the-government-should-not-restrict-ai-encryption-research/ (accessed 13 December 2026).

Castryck, W., & Decru, T. (2022). An efficient key recovery attack on SIDH. IACR Cryptology ePrint Archive, Paper 2022/975; published in EUROCRYPT 2023. https://eprint.iacr.org/2022/975 (accessed 13 December 2026).

Celik, A., & Al-Hashimi, B. M. (2026). Managing verification debt: a framework for responsible human-AI research partnerships. arXiv:2611.29434, 22 November 2026.

Chen, Y. (2024). Quantum algorithms for lattice problems. IACR Cryptology ePrint Archive, Paper 2024/555, 10 April 2024, with the author's note of 18 April 2024. https://eprint.iacr.org/2024/555 (accessed 13 December 2026).

Christian Science Monitor (2026). AI is testing the limits of encryption and government oversight. 10 December 2026. https://www.csmonitor.com/Business/2026/1210/ai-encryption-data-government-oversight (accessed 13 December 2026).

CIRG (2026). Initial assessment of Anthropic's findings on lattice cryptography. Cryptography Incident Review Group, 30 November 2026. https://cirg.org/statements/1/ (accessed 13 December 2026).

Cloud Security Alliance (2026a). Structured-lattice monoculture: AI-found quantum attacks and PQC migration. CSA AI Safety Initiative research note, 1 December 2026 (marked AI-assisted, not formally reviewed). https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/12/CSA_research_note_structured_lattice_monoculture_pqc_20261201-csa-styled.pdf (accessed 13 December 2026).

Cloud Security Alliance (2026b). Eroding lattice confidence: the case for crypto-agility. CSA AI Safety Initiative research note, 2 December 2026 (marked AI-assisted, not formally reviewed). https://labs.cloudsecurityalliance.org/research/csa-research-note-lattice-confidence-crypto-agility-20261202/ (accessed 13 December 2026).

CSO Online (2026). NSA urges immediate post-quantum shift after AI labs report cryptography breakthroughs. CSO Online and Network World, December 2026 (day of publication not recorded when the page was read). https://www.csoonline.com/article/4256210/nsa-urges-immediate-post-quantum-shift-after-ai-labs-report-cryptography-breakthroughs.html (accessed 13 December 2026).

Defelipe, S. (2026). Criptografía poscuántica es la tarea urgente de empresas y Gobierno. Impacto TIC, 7 December 2026. https://impactotic.co/ciber-seguridad/criptografia-poscuantica-colombia-cintel-recomendaciones/ (accessed 13 December 2026).

Ethereum Foundation (2026). A security warning about the BN254 curve (6 December 2026) and PQAI #2: Cryptographic War Mode (8 December 2026). Ethereum Foundation blog index. https://blog.ethereum.org/ (index accessed 13 December 2026; posts read via Blockhead, 2026).

Genkina, D. (2026). Secret AI discoveries prompt cryptographers to sound the alarm (interview with Chris Peikert). IEEE Spectrum, 8 December 2026. https://spectrum.ieee.org/rsa-cryptography-ai-nsa (accessed 13 December 2026).

Goldwasser, S. (2026). In the age of AI and quantum computing, we need more cryptography, not less. Fortune, 4 December 2026. https://fortune.com/2026/12/04/ai-quantum-computing-cryptography-goldwasser-anthropic-lattice/ (accessed 13 December 2026).

Green, M. (2026). A Few Thoughts on Cryptographic Engineering, blog index. https://blog.cryptographyengineering.com/ (accessed 13 December 2026).

Ha, A. (2026). OpenAI and Anthropic say newfound cryptography vulnerabilities "aren't an immediate threat". TechCrunch, 5 December 2026. https://techcrunch.com/2026/12/05/openai-and-anthropic-say-newfound-cryptography-vulnerabilities-arent-an-immediate-threat/ (accessed 13 December 2026).

IBM Research (2026). What Anthropic's new research means for the security of post-quantum cryptography. 1 December 2026. https://research.ibm.com/blog/anthropic-pqc-security (accessed 13 December 2026).

Johnson, D. B. (2026). NIST mulls more "aggressive" timeline on PQC migration as Google phases out older forms of encryption. CyberScoop, 4 December 2026. https://cyberscoop.com/nist-post-quantum-encryption-standards-deprecation-timeline/ (accessed 13 December 2026).

Kim, J. (2026). Quasi-polynomial quantum attack on RLWE over subfields of smooth-degree cyclotomic fields. IACR Cryptology ePrint Archive, Paper 2026/3208, received 4 December 2026. https://eprint.iacr.org/2026/3208 (accessed 13 December 2026).

Komissarov, A. (2026). An intuitive guide, formal complexity audit, and rank^4 upper-bound compression for galactic quantum module-lattice algorithms. IACR Cryptology ePrint Archive, Paper 2026/3153, received 1 December 2026. https://eprint.iacr.org/2026/3153 (accessed 13 December 2026).

Lichtenberg, N. (2026). Elon Musk helped spread a rumor that an AI lab had cracked online banking's encryption. Then Anthropic warned about the locks meant to replace it. Fortune, 1 December 2026. https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/ (accessed 13 December 2026).

Martin, A. (2026). UK cyber agency confirms new encryption threat, separate from Anthropic research. The Record, 3 December 2026. https://therecord.media/uk-cryptography-cyber-encryption (accessed 13 December 2026).

Mohammadi Ruzbahani, A., Yazdinejad, A., & Karimipour, H. (2026). Post-AI cryptography: is cryptographic security ready for AI-driven cryptanalysis? arXiv:2612.00760, 1 December 2026.

Montano, A. (2026). The withdrawal of HAWK. Random Bits of Knowledge, 8 August 2026. https://4m4.it/posts/withdrawal-of-hawk/ (accessed 13 December 2026).

Mosca, M. (2018). Cybersecurity in an era with quantum computers: will we be ready? IEEE Security & Privacy, 16(5), 38-41 (cited from the project's notes; not reopened for this article).

Nájera Ramírez, L. R. (2026). Verification debt in machine-generated mathematics: provenance, release regimes and trust in the OpenAI and Anthropic corpora (October to December 2026). Working paper, December 2026.

NCSC (2026a). NCSC statement on recent post-quantum cryptography research (Ollie Whitehouse). 1 December 2026. https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research (accessed 13 December 2026).

NCSC (2026b). NCSC advises urgent action on migration to post-quantum cryptography (Richard Horne). 2 December 2026. https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography (accessed 13 December 2026).

NCSC (2026c). Timelines for migration to post-quantum cryptography. Guidance, 20 March 2025, PDF dated August 2026. https://www.ncsc.gov.uk/guidance/pqc-migration-timelines (accessed 13 December 2026).

NIST (2025). NIST selects HQC as fifth algorithm for post-quantum encryption. 11 March 2025 (cited via Cloud Security Alliance, 2026b, and the CSRC news page).

NIST (2026a). Post-Quantum Cryptography: news and updates. Computer Security Resource Center, page reviewed 10 December 2026. https://csrc.nist.gov/Projects/post-quantum-cryptography/news (accessed 13 December 2026).

NIST (2026b). NIST IR 8547: Transition to post-quantum cryptography standards. 27 October 2026 (cited via the CSRC news page and Cloud Security Alliance, 2026b).

NSA (2026a). Immediate actions to push toward post-quantum. Cybersecurity Advisory PP-26-4956, 1 December 2026. https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_PQC_ACCELERATE.PDF (HTTP 403 on 13 December 2026; content read via postquantum.com, 2026, and CSO Online, 2026).

NSA (2026b). NSA advises immediate transition to post-quantum cryptography to protect National Security Systems. Press release, 2 December 2026. https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/ (HTTP 403 on 13 December 2026; text reproduced by Ur Rehman, 2026, and Schneier, 2026a).

ONCD, NSA, & CISA (2026). Joint statement on recent advances in cryptographic and cybersecurity capabilities. 2 December 2026. https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf (accessed 13 December 2026).

Otto, G. (2026). NSA urges faster move to quantum-resistant encryption. CyberScoop, 2 December 2026, updated 3 December 2026. https://cyberscoop.com/nsa-post-quantum-cryptography-advisory/ (accessed 13 December 2026).

Park, D. (2026). Anthropic, OpenAI discover "serious" weakness in elliptic-curve cryptography: NYT. The Block, 8 December 2026. https://www.theblock.co/news/web3/2026-12-08-anthropic-openai-weakness-elliptic-curve-cryptography-nyt-451185 (accessed 13 December 2026).

Pérez Navarro, E. E. (2026). ¿Qué es la criptografía poscuántica y por qué la Asociación de Internet MX está pidiendo que se implemente en México? La Crónica de Hoy, 9 December 2026. https://www.cronica.com.mx/tecnologia/2026/12/09/que-es-la-criptografia-poscuantica-y-por-que-la-asociacion-de-internet-mx-esta-pidiendo-que-se-implemente-en-mexico/ (accessed 13 December 2026).

postquantum.com (2026). NSA post-quantum advisory: what it says and what the statements leave out. December 2026. https://postquantum.com/security-pqc/nsa-post-quantum-advisory/ (accessed 13 December 2026).

Quantum Computing Report (2026). Anthropic publishes AI-discovered quasi-polynomial quantum algorithm for structured lattices. 30 November 2026. https://quantumcomputingreport.com/anthropic-publishes-ai-discovered-quasi-polynomial-quantum-algorithm-for-structured-lattices/ (accessed 13 December 2026).

Rabatel, C. (2026). Cryptographie post-quantique : l'attaque "galactique" d'Anthropic égratigne les réseaux structurés. Solutions Numériques, 1 December 2026. https://www.solutions-numeriques.com/?p=251932 (accessed 13 December 2026).

Satter, R. (2026). NSA says recent discoveries by AI firms pose "significant threat" to encryption. Reuters, 2 December 2026, syndicated by The Star (Malaysia), 3 December 2026. https://www.thestar.com.my/tech/tech-news/2026/12/03/nsa-says-recent-discoveries-by-ai-firms-pose-039significant-threat039-to-encryption (accessed 13 December 2026).

Schneier, B. (2026a). NSA urging transition to post-quantum cryptography. Schneier on Security, 3 December 2026. https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html (accessed 13 December 2026).

Schneier, B. (2026b). AI's cryptography breakthroughs present a danger and an opportunity. The Guardian, reposted at Schneier on Security, 9 December 2026. https://www.schneier.com/blog/archives/2026/12/ais-cryptography-breakthroughs-present-a-danger-and-an-opportunity.html (accessed 13 December 2026).

Science Media Centre Australia (2026). Expert reaction: new security agency warnings on AI-enabled threats to encryption. Scimex, 4 December 2026. https://www.scimex.org/newsfeed/expert-reaction-new-security-agency-warnings-on-ai-enabledthreats-to-encryption-and-post-quantum-cryptography (accessed 13 December 2026).

Souissi, M. A. (2026). IA et cryptographie : l'ANSSI appelle à accélérer la transition post-quantique. Le Monde Informatique, 4 December 2026. https://www.lemondeinformatique.fr/cybersecurite-conformite/ia-et-cryptographie-l-anssi-maintient-le-cap-sur-2030 (accessed 13 December 2026).

Teece, D. J. (1986). Profiting from technological innovation: implications for integration, collaboration, licensing and public policy. Research Policy, 15(6), 285-305.

Tehrani, M. G., Buchanan, W. J., & Lemoudden, M. (2026). On the computational feasibility of quasi-polynomial quantum algorithms for integral and module lattices: a reproducibility and resource analysis. IACR Cryptology ePrint Archive, Paper 2026/3212, received 4 December 2026. https://eprint.iacr.org/2026/3212 (accessed 13 December 2026).

Telang, R., & Wattal, S. (2007). An empirical analysis of the impact of software vulnerability announcements on firm stock price. IEEE Transactions on Software Engineering, 33(8), 544-557 (cited from the project's notes; not reopened for this article).

Ur Rehman, M. (2026). NSA urges National Security Systems to accelerate post-quantum cryptography migration (reproduces the NSA press release). The Quantum Insider, 2 December 2026. https://thequantuminsider.com/2026/12/02/nsa-faster-post-quantum-cryptography-migration/ (accessed 13 December 2026).

White House (2026). Executive Order 14412: Securing the Nation Against Advanced Cryptographic Attacks. 22 June 2026. https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/ (accessed 13 December 2026).

Woollacott, E. (2026). Anthropic research does not threaten post-quantum cryptography, says NCSC. ITPro, 2 December 2026. https://www.itpro.com/cybersecurity/encryption/anthropic-research-does-not-threaten-post-quantum-cryptography-says-ncsc (accessed 13 December 2026).
