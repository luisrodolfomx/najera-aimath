# -*- coding: utf-8 -*-
"""Build data/ledger.csv, data/ledger.md and data/summary.csv for article 7
("A ledger of fine-grained complexity hypotheses after the 2026 claims").

One row per conditional lower bound (or family of bounds proved together).
Run from anywhere:  python code/build_ledger.py
Outputs are written to ../data/ relative to this file.

Column order (see data/schema.md):
id; problem; bound; hypothesis_stated; hypothesis_used; hyp_class; source;
grade; best_unconditional; if_refutation_stands; if_refutation_falls;
other_2026_events; notes
"""
import csv
import io
import os
from collections import Counter, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), "data")

COLS = ["id", "problem", "bound", "hypothesis_stated", "hypothesis_used",
        "hyp_class", "source", "grade", "best_unconditional",
        "if_refutation_stands", "if_refutation_falls", "other_2026_events",
        "notes"]

# Outcome vocabulary (column if_refutation_stands)
FC = "FALLS, CONCLUSION CONTRADICTED: the hypothesis is refuted and the claimed algorithms also give the excluded running time"
FO = "FALLS, CONCLUSION OPEN: the hypothesis is refuted; the bound loses its support and nothing is known either way"
RE = "SURVIVES RE-ANCHORED: the hypothesis named in the statement (k-SAT SETH) is refuted; the proof uses the CNF-SAT or Orthogonal Vectors hypothesis, which the claims leave open; no line of the proof changes"
SU = "SURVIVES: the hypothesis as the source states it is the unbounded-width CNF-SAT hypothesis or OV, which the claims leave open"
NA = "NOT APPLICABLE: the hypothesis is not known to be implied by ETH or SETH; the ETH claims change nothing"
UNCH = "unchanged: conditional on its hypothesis, as before October 2026"

LMS = "Lokshtanov, Marx, Saurabh, Lower bounds based on the Exponential Time Hypothesis, Bull. EATCS 105 (2011)"
ETH_LMS = ('LMS 2011, Section 2: "Exponential Time Hypothesis (ETH) [39]: There is a positive real s such that '
           '3-CNF-Sat with parameter n cannot be solved in time 2^{sn}(n+m)^{O(1)}."')

R = []


def row(*vals):
    assert len(vals) == len(COLS), (vals[0], len(vals))
    R.append(OrderedDict(zip(COLS, vals)))


# ---------------------------------------------------------------------------
# Part E. Bounds whose stated hypothesis is ETH (or #ETH, Gap-ETH)
# ---------------------------------------------------------------------------
row("E01", "3-Coloring on n-vertex graphs",
    "No 2^{o(n)} time algorithm",
    'LMS 2011, Theorem 3.2: "Assuming ETH, there is no 2^{o(n)} time algorithm for 3-Coloring." ' + ETH_LMS,
    "ETH, through the Sparsification Lemma (IPZ 2001, Corollary 1) and the strong reduction 3-SAT to 3-Colorability (IPZ 2001, Theorem 4)",
    "ETH", LMS + " [survey PDF read]; IPZ 2001, J. Comput. System Sci. 63, Theorem 4 [PDF read]",
    "[V]",
    "O*(2^n) trivially; branching algorithms with base below 2 exist (constant not fixed in this version)",
    FC + ": OpenAI 2026, Corollary 1.3 counts proper q-colorings in 2^{o(v)} time; Anthropic 2026, Corollary 7 decides k-Coloring in O(2^{delta n}) for every delta > 0",
    UNCH, "none",
    "The conclusion of the theorem is false if either claim holds. This is the strongest form of fall in the ledger.")

row("E02", "Independent Set, Vertex Cover, Clique on n-vertex graphs",
    "No 2^{o(n)} time algorithm",
    'LMS 2011, Theorem 3.3: "Assuming ETH, there is no 2^{o(n)} time algorithm for Dominating Set, Independent Set, Vertex Cover or Hamiltonian Path." '
    'IPZ 2001, Theorem 5: "The following problems are Size-Constrained SNP Complete under SERF reductions: k-SAT for k >= 3, k-Colorability, Independent Set, Vertex Cover, Clique, and k-Set Cover for k >= 2."',
    "ETH, through sparsification and SERF reductions",
    "ETH", LMS + "; IPZ 2001, Theorem 5 [both PDFs read]",
    "[V]",
    "O*(2^n) trivially; branching algorithms with base below 2 exist (constant not fixed in this version)",
    FC + ": Anthropic 2026, Corollary 7 (Independent Set, Clique, Vertex Cover in O(2^{delta n}) for every delta > 0, by the SERF reductions of IPZ 2001, Theorems 3 to 5); OpenAI 2026, Corollary 1.3 (number of independent sets in 2^{o(v)})",
    UNCH, "none",
    "SERF-completeness for SNP (IPZ 2001) is exactly the mechanism that transfers the subexponential algorithm back to these problems.")

row("E03", "Dominating Set on n-vertex graphs",
    "No 2^{o(n)} time algorithm",
    'LMS 2011, Theorem 3.3 (quoted in E02)',
    "ETH", "ETH", LMS + " [PDF read]", "[V]",
    "O*(2^n) trivially; exact algorithms with base below 2 exist (Fomin, Kratsch, Woeginger 2004 and later; not re-read here)",
    FC + ": Anthropic 2026, Corollary 7 gives O(2^{delta n}) for every delta > 0 and remarks that Dominating Set needs an argument of its own (Set Splitting type reduction), the other problems following from prior work",
    UNCH, "none",
    "Dominating Set is not on the IPZ list of Size-Constrained SNP-complete problems; Anthropic 2026 supplies the missing reduction.")

row("E04", "Hamiltonian Path on n-vertex graphs",
    "No 2^{o(n)} time algorithm",
    'LMS 2011, Theorem 3.3 (quoted in E02)',
    "ETH", "ETH", LMS + " [PDF read]", "[V]",
    "O*(2^n) dynamic programming (Bellman; Held and Karp); O(1.657^n) randomized for undirected Hamiltonicity (Bjorklund, SIAM J. Comput. 43 (2014)) [Crossref metadata; paper not re-read]",
    FO + ". The reductions from Hamiltonian Path to 3-SAT square the number of variables, so the 2^{o(n)} SAT algorithms give nothing here (Fortnow 2026: \"It gives nothing new for Subset Sum or Traveling Salesman\")",
    UNCH, "none",
    "Re-anchoring: under the Satisfiability Hypothesis (SH) of Stearns and Hunt, equivalent to Weak ETH (MIT Hardness Group 2026, Theorem 2.4 [abstract read]), a linear-size reduction yields a 2^{Omega(n^{1-epsilon})} bound for every epsilon > 0 [S].")

row("E05", "Planar Hamiltonian Cycle; Planar Vertex Cover; Planar Dominating Set (n vertices)",
    "No 2^{o(sqrt n)} time algorithm",
    'LMS 2011, Theorem 3.5: "Assuming ETH, there is no 2^{o(sqrt n)} time algorithm for Planar Hamiltonian Cycle." and the sentence that follows: "One can prove similar lower bounds for Planar Vertex Cover, Planar Dominating Set and various other problems on planar graphs".',
    "ETH, through a reduction with quadratic blowup", "ETH", LMS + " [PDF read]", "[V]",
    "2^{O(sqrt n)} by planar separators or treewidth (LMS 2011 note that \"many of these results are tight\")",
    FO + ". The quadratic blowup runs the wrong way for transferring the SAT algorithms",
    UNCH, "none",
    "Under SH, a reduction with blowup exponent b = 2 gives a bound of the form 2^{Omega(n^{1/2 - epsilon})} (MIT Hardness Group 2026, framework of Theorem 3.1) [S, abstract]; the exponent 1/2 is kept up to epsilon.")

row("E06", "Vertex Cover parameterized by solution size k",
    "No 2^{o(k)} n^{O(1)} time algorithm",
    'LMS 2011, Theorem 4.1 ([9] = Cai and Juedes): "Assuming ETH, there is no 2^{o(k)} n^{O(1)} time algorithm for Vertex Cover."',
    "ETH", "ETH",
    "Cai, Juedes, On the existence of subexponential parameterized algorithms, J. Comput. System Sci. 67 (2003) 789-807 [Crossref metadata; not read]; statement quoted from LMS 2011 [PDF read]",
    "[S] statement via LMS 2011; [I] for the outcome",
    "O(1.2738^k + kn) (Chen, Kanj, Xia, Theoret. Comput. Sci. 411 (2010)) [Crossref metadata; not re-read]",
    FC + " [I]: a 2k-vertex kernel (Nemhauser and Trotter, standard) followed by the 2^{o(n)} Vertex Cover algorithm of Anthropic 2026, Corollary 7 runs in 2^{o(k)} n^{O(1)}",
    UNCH, "none",
    "The contradiction of the conclusion is our inference from a textbook kernel and Corollary 7; neither 2026 paper states it. Cai and Juedes are reported to prove an equivalence (Vertex Cover in 2^{o(k)} poly iff ETH fails) [S, memo; not checked].")

row("E07", "Feedback Vertex Set and Longest Path (parameter k); Planar Vertex Cover (parameter k)",
    "No 2^{o(k)} n^{O(1)} algorithm (FVS, Longest Path); no 2^{o(sqrt k)} n^{O(1)} algorithm (Planar Vertex Cover)",
    'LMS 2011, Theorem 4.2 ([9]): "Assuming ETH, there is no 2^{o(k)} n^{O(1)} time algorithm for Feedback Vertex Set or Longest Path." Theorem 4.3 ([9]): "Assuming ETH, there is no 2^{o(sqrt k)} n^{O(1)} time algorithm for Planar Vertex Cover."',
    "ETH", "ETH", LMS + " [PDF read]; Cai and Juedes 2003 [Crossref metadata]",
    "[V] statements in LMS 2011; [S] for the original proofs",
    "2^{O(k)} n^{O(1)} for FVS and Longest Path; 2^{O(sqrt k)} n^{O(1)} for Planar Vertex Cover (standard; LMS 2011 call these bounds tight)",
    FO + ". No linear kernel is available to repeat the argument of E06",
    UNCH, "none", "")

row("E08", "k x k Clique (k-partite graph with k vertices per part)",
    "No 2^{o(k log k)} time algorithm",
    'LMS 2011, Theorem 4.4 ([45] = LMS, Slightly superexponential parameterized problems): "Assuming ETH, there is no 2^{o(k log k)} time algorithm for k x k Clique."',
    "ETH (proof: 3-Coloring on n vertices reduces to k x k Clique with k = O(n / log n))", "ETH",
    LMS + " [PDF read]; Lokshtanov, Marx, Saurabh, Slightly Superexponential Parameterized Problems, SIAM J. Comput. 47 (2018) 675-702 [Crossref metadata]",
    "[V]",
    "k^k n^{O(1)} = 2^{k log k} n^{O(1)} by exhaustive search",
    "FALLS as stated; RE-PROPOSED AS A BASE HYPOTHESIS: Szeider (Zenodo 24088151, v3, 9 Nov 2026) proposes the k x k Clique Hypothesis, \"k x k Clique has no algorithm with running time 2^{o(k log k)}\", notes that ETH implies it, and recovers 20 of the 29 bounds of the ETH chapter of Cygan et al. (2015) verbatim with it [V, Zenodo record]",
    UNCH, "Szeider v3 records the refutation of the k-Clique Hypothesis (VW and Zamir) and argues the k x k form stands, since the new algorithm saves only a constant factor in the exponent",
    "The 2^{o(k log k)} question is the pivot of the parameterized re-anchoring.")

row("E09", "Closest String (parameter d, alphabet Sigma); Distortion (parameter d)",
    "No 2^{o(d log d)} |I|^{O(1)} or 2^{o(d log |Sigma|)} |I|^{O(1)} algorithm (Closest String); no 2^{o(d log d)} n^{O(1)} algorithm (Distortion)",
    'LMS 2011, Theorem 4.5 ([45]): "Assuming ETH, there is no 2^{o(d log d)} |I|^{O(1)} or 2^{o(d log |Sigma|)} |I|^{O(1)} time algorithm for Closest String." Theorem 4.6 ([45]): "Assuming ETH, there is no 2^{o(d log d)} n^{O(1)} time algorithm for Distortion."',
    "ETH, through k x k Clique (LMS 2011 derive 4.4 from 3-Coloring and 4.5, 4.6 \"using similar methods\") [I]", "ETH",
    LMS + " [PDF read]; LMS, SIAM J. Comput. 47 (2018) [Crossref metadata]",
    "[V] statements; [I] for the route through k x k Clique",
    "2^{O(d log d)} |I|^{O(1)} and 2^{O(d log |Sigma|)} |I|^{O(1)} (LMS 2011 call the bounds tight)",
    FO + "; re-anchorable to the k x k Clique Hypothesis of Szeider if the reductions pass through k x k Clique with the parameter preserved [I]",
    UNCH, "none", "")

row("E10", "k-Clique (and Independent Set, Multicolored Clique) parameterized by k",
    "No f(k) n^{o(k)} time algorithm",
    'LMS 2011, Theorem 5.1 ([12, 14] = Chen et al.): "Assuming ETH, there is no f(k) n^{o(k)} time algorithm for Clique or Independent Set." Marx 2010, Theorem 1.5 ([9, 10]): "There is no f(k) n^{o(k)}-time algorithm for k-Clique, unless ETH fails."',
    "ETH", "ETH",
    "Chen, Huang, Kanj, Xia, Strong computational lower bounds via parameterized complexity, J. Comput. System Sci. 72 (2006) 1346-1367 [Crossref metadata; not read]; statements quoted from LMS 2011 and Marx 2010 [PDFs read]",
    "[S] original; [V] statements in the two surveys",
    "O(n^{omega k / 3}) (Nesetril and Poljak 1985, as cited by VW and Zamir 2026); VW and Zamir 2026 claim n^{(omega/3 - c) k} for all large k [arXiv 2611.09764 read]",
    FO + ". A 2^{o(n)} algorithm for 3-SAT gives no n^{o(k)} algorithm for Clique: the reduction of Chen et al. runs from Clique to SAT",
    UNCH,
    "VW and Zamir (6 Nov 2026) refute the k-Clique Hypothesis (n^{omega k/3 - o(1)}, VW ICM 2018 Hypothesis 6), a different and stronger statement about polynomial savings; their saving is a constant fraction of the exponent, far from n^{o(k)}; they distil their decomposition lemma from the OpenAI ETH manuscript \"with a publicly available AI model's assistance\"",
    "Under FPT != W[1] only the weaker statement \"no f(k) n^{O(1)} algorithm\" survives; Molter (arXiv 2611.26080) surveys what FPT != W[1] recovers [abstract read].")

row("E11", "Dominating Set parameterized by k",
    "No f(k) n^{o(k)} time algorithm",
    'LMS 2011, Theorem 5.3: "Assuming ETH, there is no f(k) n^{o(k)} time algorithm for Dominating Set." (proof from Multicolored Clique). Patrascu and Williams 2010, Theorem 2.2 (Chen et al. [6], Theorem 5.4): "k-Dominating Set is not in f(k) n^{o(k)} time, for any function f, unless FPT = W[1]."',
    "ETH", "ETH",
    LMS + " [PDF read]; Patrascu and Williams, SODA 2010 [PDF read]; Chen et al. 2006 [Crossref metadata]",
    "[V]",
    "n^{k + o(1)} (Eisenbrand and Grandoni 2004, as cited by Patrascu and Williams 2010: \"k-Dominating Set problem on n node graphs can be solved in n^{k+o(1)} time [17]\")",
    FO + ". The sharper bound n^{k - o(1)} under the CNF-SAT hypothesis (S13) is unaffected",
    UNCH, "none",
    "Patrascu and Williams note that the ETH-based n^{o(k)} bound \"does not say anything a priori about the complexity of CNF-SAT\"; the two bounds have different anchors and different fates.")

row("E12", "Binary CSP(G) for a class G of graphs of unbounded treewidth",
    "No f(G) ||I||^{o(tw(G)/log tw(G))} time algorithm",
    'Marx 2010, Theorem 1.3: "If there is a class G of graphs with unbounded treewidth, an algorithm A, and a function f such that A correctly decides every binary CSP instance and the running time is f(G) ||I||^{o(tw(G)/log tw(G))} for binary CSP(G) instances I with primal graph G in G, then the Exponential Time Hypothesis (ETH) fails." Marx states ETH as "there is no 2^{o(n)}-time algorithm for n-variable 3SAT" and adds "This assumption is stronger than FPT != W[1]."',
    "ETH (Theorem 4.1 of Marx: IPZ sparsification, m-clause 3SAT)", "ETH",
    "Marx, Can you beat treewidth?, Theory of Computing 6 (2010) 85-112 [PDF read; Crossref metadata]",
    "[V]",
    "||I||^{O(tw(G))} by dynamic programming on a tree decomposition",
    FO, UNCH, "none",
    "Marx's Conjecture 1.4 (removing the log factor) is also left without its usual hypothesis.")

row("E13", "d-SUM on N numbers of O(d lg N) bits",
    "No N^{o(d)} time algorithm",
    'Patrascu and Williams 2010, Corollary 5.1: "Let d < N^{0.99}. If d-SUM over N numbers of O(d lg N) bits can be solved in N^{o(d)} time, then 3-SAT on n variables can be solved in 2^{o(n)} time."',
    "ETH (Theorem 5.1 reduces k-SAT to d-SUM through the Sparsification Lemma)", "ETH",
    "Patrascu, Williams, On the possibility of faster SAT algorithms, SODA 2010, 1065-1075 [PDF read; Crossref metadata]",
    "[V]",
    "O(N^{d/2} / polylog N) meet in the middle (as stated by Patrascu and Williams 2010)",
    FO + ". The 3-SAT algorithms say nothing about d-SUM: the reduction runs from SAT to d-SUM",
    UNCH,
    "The k-SUM Hypothesis (n^{ceil(k/2) - o(1)}; ABHS 2022, Conjecture 2) is a different statement; Chan, Itakura, Ma and Yu (arXiv 2610.42012, v2 of 14 November 2026) give a randomized O(n^{ceil(k/2) - eps_k}) algorithm for integer k-SUM for every odd constant k, 'disproving the k-SUM Hypothesis for all odd k' [abstract read; paper not read]",
    "")

row("E14", "Counting perfect matchings in bipartite graphs with v vertices and O(v) edges",
    "No deterministic 2^{o(v)} time algorithm",
    'OpenAI 2026, Section 1.1.2: "The counting Exponential Time Hypothesis (#ETH) asserted that exactly counting the satisfying assignments of a 3-CNF requires 2^{Omega(n)} deterministic time [DHM+14, Section 1]. Under #ETH, Curticapean [Cur18] rules out deterministic 2^{o(v)}-time algorithms for counting perfect matchings even in unweighted bipartite graphs with v vertices and O(v) edges."',
    "#ETH", "#ETH",
    "Curticapean 2018, as cited and described by OpenAI 2026 [preprint read]; Dell, Husfeldt, Marx, Taslaman, Wahlen, ACM Trans. Algorithms 10 (2014) [Crossref metadata]",
    "[S] via OpenAI 2026",
    "O*(2^v) (Ryser type inclusion-exclusion)",
    FC + ": OpenAI 2026, Corollary 1.3 counts perfect matchings in 2^{o(v+e)} time (2^{o(v)} on sparse graphs); Anthropic 2026, Corollary 6: \"the counting version #ETH of ETH [DHMTW14, p. 21:5] is false\"",
    UNCH, "none",
    "#ETH is refuted by both claims since both algorithms count.")

row("E15", "Clique: FPT approximation with ratio o(OPT); Label Cover and dense CSP inapproximability",
    "No FPT algorithm approximating Clique within o(OPT) (Chalermsook et al. 2020, Corollaries 5.3 and 5.6, as cited by OpenAI)",
    'OpenAI 2026, Section 1.1.1: "The Gap Exponential Time Hypothesis (Gap-ETH) strengthens ETH by postulating constants epsilon, delta > 0 for which no O(2^{delta n})-time algorithm can distinguish a satisfiable 3-CNF from one in which every assignment violates at least a epsilon fraction of the clauses, even when m = O(n) [Din16, MR17]." and "It also rules out nontrivial fixed-parameter approximations for Clique and Dominating Set."',
    "Gap-ETH", "Gap-ETH",
    "Chalermsook et al. 2020 and Dinur 2016, Manurangsi and Raghavendra 2017, as cited by OpenAI 2026 [preprint read]",
    "[S] via OpenAI 2026; [I] for the Anthropic side",
    "trivial",
    "FALLS, CONCLUSION OPEN. OpenAI 2026: \"Theorem 1.1 refutes ETH, SETH, Gap-ETH, and NSETH\"; an exact deterministic decision algorithm solves the gap promise problem, so the Anthropic algorithm refutes Gap-ETH as well [I]",
    UNCH, "none",
    "Gap-ETH is implied by ETH plus a PCP; here it falls directly, by exact decision.")

# ---------------------------------------------------------------------------
# Part S. Bounds whose stated hypothesis is SETH (k-SAT form, CNF-SAT form) or OV
# ---------------------------------------------------------------------------
row("S01", "Orthogonal Vectors (two lists of N Boolean vectors in d dimensions)",
    "No N^{2 - epsilon} poly(d) time algorithm; k-OV: no N^{k - epsilon} poly(d)",
    'Williams 2005, Theorem 5.1: "Let f be time constructible. If the cooperative subset query problem with d = |U| and k = max{|D1|, |D2|} is solvable in O~(f(d) k^{2-epsilon}) time, then CNF-SAT is in O~(f(m) 2^{(1-epsilon/2)n}) time, where m is the number of clauses and n is the number of variables." followed by "the cooperative subset query problem is equivalent to the following linear algebra problem ... Orthogonal Vectors Problem". VW ICM 2018, Theorem 3.1 ([157]): "If k-OV on sets with N vectors from {0,1}^m can be solved in N^{k-epsilon} poly(m) time for any epsilon > 0, then CNF-SAT on n variables and m clauses can be solved in 2^{(1-epsilon\')n} poly(m) time for some epsilon\' > 0 and SETH is false."',
    "CNF-SAT of unbounded clause width (the hypothesis that CNF-SAT has no 2^{(1-epsilon)n} poly(m) algorithm). Williams never names SETH; VW ICM names it.",
    "CNF-SAT",
    "Williams, A new algorithm for optimal 2-constraint satisfaction and its implications, Theoret. Comput. Sci. 348 (2005) 357-365 [author PDF read; Crossref metadata]; Vassilevska Williams, ICM 2018 survey [PDF read]",
    "[V]",
    "n^{2 - 1/O(log c)} for d = c log n (Abboud, Williams, Yu, SODA 2015; deterministic: Chan and Williams, SODA 2016) [Crossref metadata; not re-read]",
    SU + ". Anthropic 2026: \"Theorem 1 does not refute the Orthogonal Vectors hypothesis, which SETH implies\"; OpenAI 2026: \"Theorem 1.1 gives a running-time guarantee for each fixed clause width k, while this hypothesis allows the width to grow with n\"; VW ICM 2018: \"even if SETH turns out to be false, the k-OV Hypothesis might still hold\"",
    UNCH, "none",
    "OV is the hinge of the ledger: every S-row below passes through it or through CNF-SAT directly. Both bounds (2^{O_k(.)} and 2^{O(k^2 ...)}) lose their saving once k grows like log n.")

row("S02", "Edit distance of two strings of length n",
    "No O(n^{2 - delta}) time algorithm",
    'Backurs and Indyk, arXiv 1412.0348v4 (STOC 2015; SIAM J. Comput. 47 (2018) 1087-1097), abstract: "if the edit distance can be computed in time O(n^{2-delta}) for some constant delta > 0, then the satisfiability of conjunctive normal form formulas with N variables and M clauses can be solved in time M^{O(1)} 2^{(1-epsilon)N} for a constant epsilon > 0. The latter result would violate the Strong Exponential Time Hypothesis (SETH), introduced in [IP01, IPZ01], which postulates that such algorithms do not exist."',
    "CNF-SAT of unbounded width, through Orthogonal Vectors (the proved implication has CNF-SAT in its conclusion)", "SETH (named) / CNF-SAT and OV (used)",
    "Backurs, Indyk [arXiv PDF read; Crossref metadata for STOC 2015, pp. 51-58, and SIAM J. Comput. 2018]",
    "[V]",
    "O(n^2 / log^2 n) for constant alphabets (Masek and Paterson, J. Comput. System Sci. 20 (1980)); O(n^2 log log n / log^2 n) otherwise (as reported in VW ICM 2018) [S]",
    RE, UNCH, "none",
    "The theorem's conclusion is literally a CNF-SAT algorithm; only the one-word label SETH refers to the k-SAT form. Abboud, Backurs, Vassilevska Williams 2015, Theorem 5, re-derive the bound from Most-Orthogonal Vectors explicitly.")

row("S03", "Longest Common Subsequence and Dynamic Time Warping (two sequences, constant alphabet)",
    "No O(n^{2 - epsilon}) time algorithm; k-LCS: no O(n^{k - epsilon})",
    'Abboud, Backurs, Vassilevska Williams, arXiv 1501.07053 (FOCS 2015, 59-78): "an O(n^{2-epsilon}) time algorithm, for some epsilon > 0, for computing the LCS or the DTWD of two sequences of length n over a constant size alphabet, refutes the popular Strong Exponential Time Hypothesis (SETH)". Section 1: "We will base our results on the following conjecture, which is possibly more plausible than SETH: it is known to be implied by SETH, yet might still be true even if SETH turns out to be false." Conjecture 1 (Most-Orthogonal Vectors): "Given two sets of n vectors A, B in {0,1}^d and an integer r >= 0, there is no epsilon > 0 and an algorithm that can decide if there is a pair of vectors a in A, b in B such that sum_i a_i b_i <= r, in O(n^{2-epsilon} poly(d)) time."',
    "Most-Orthogonal Vectors (Conjecture 1), implied by CNF-SAT through Lemma 1 (MAX-CNF-SAT)", "OV (stated and used)",
    "Abboud, Backurs, Vassilevska Williams [arXiv PDF read; Crossref metadata]",
    "[V]",
    "O(n^2 / log^2 n) for constant alphabets (Masek and Paterson 1980) [S via VW ICM 2018]",
    SU + " (the authors anticipated the case: the conjecture \"might still be true even if SETH turns out to be false\")",
    UNCH, "none",
    "The k-LCS bound n^{k - epsilon} is stated \"under SETH\"; which form its proof needs was not checked [I].")

row("S04", "Edit distance with arbitrary fixed operation costs on binary strings; DTW on one-dimensional curves; longest palindromic and tandem subsequence",
    "No O(n^{2 - epsilon}) time algorithm (for every non-trivial cost choice)",
    'Bringmann and Kunnemann, arXiv 1502.01063 (FOCS 2015, 79-97): "Hypothesis SETH: For no epsilon > 0, k-SAT can be solved in time O(2^{(1-epsilon)N}) for all k >= 3." Theorem 1.2: "Otherwise, Edit(c_del-x, c_del-y, c_match, c_subst) on binary strings has no O(n^{2-epsilon}) algorithm for any epsilon > 0, unless SETH fails." Section 2: "Orthogonal Vectors Hypothesis (OVH): For no epsilon > 0 there is an algorithm for OV, restricted to n = m, that runs in time O(n^{2-epsilon} poly(d))." "It is well-known that SETH implies OVH [23]."',
    "OVH and the unbalanced UOVH, both implied by CNF-SAT", "SETH (named) / OV (used)",
    "Bringmann, Kunnemann [arXiv PDF read; Crossref metadata]",
    "[V]",
    "O(n^2 / log^2 n) type bounds (Masek and Paterson 1980) [S]",
    RE, UNCH, "none", "The paper proves its hardness \"by a reduction from Orthogonal Vectors\" (Section 3).")

row("S05", "Frechet distance of two polygonal curves (continuous or discrete); 1.001-approximation; c-packed curves",
    "No O(n^{2 - delta}) time algorithm; no O((nm)^{1 - delta}) 1.001-approximation",
    'Bringmann, arXiv 1404.1448 (FOCS 2014, 661-670), abstract: "we assume the Strong Exponential Time Hypothesis or, more precisely, that there is no O*((2-delta)^N) algorithm for CNF-SAT for any delta > 0." Theorem 1.1: "There is no O(n^{2-delta}) algorithm for the (continuous or discrete) Frechet distance for any delta > 0, unless SETH fails." Section 1: "in Theorems 1.1, 1.3, and 1.4 we could replace the assumption \'unless SETH fails\' by the weaker assumption \'unless OrthogHypothesis fails\'."',
    "CNF-SAT of unbounded width (what Bringmann calls SETH\'), through OrthogHypothesis", "CNF-SAT / OV",
    "Bringmann [arXiv PDF read; Crossref metadata]",
    "[V]",
    "O(n^2 (log log n)^2) on a word RAM; O(n^2 sqrt(log n) (log log n)^{3/2}) on a pointer machine (Buchin, Buchin, Meulemans, Mulzer, Discrete Comput. Geom. 58 (2017)) [arXiv abstract read; Crossref metadata]",
    SU + " (the stated hypothesis is already the CNF-SAT form; OpenAI 2026, Section 1.1.3, lists Frechet among the bounds that \"also follow from the hypothesis that unrestricted CNF-SAT admits no 2^{(1-epsilon)n} poly(n,m)-time algorithm\")",
    UNCH, "none", "")

row("S06", "Diameter of sparse undirected unweighted graphs: (3/2 - epsilon)-approximation",
    "No O(m^{2 - epsilon}) time (3/2 - epsilon)-approximation",
    'Roditty and Vassilevska Williams, STOC 2013, 515-524, Theorem 4: "Suppose there is a constant epsilon > 0 so that there is a (3/2 - epsilon)-approximation algorithm for the diameter in m-edge undirected unweighted graphs that runs in O(m^{2-epsilon}) time for every m. Then, SAT for CNF formulas on n variables can be solved in O((2-delta)^n) time for some constant delta > 0." Hypothesis 1 ([23, 24]): "SETH: s_infinity = 1."',
    "CNF-SAT of unbounded width (the conclusion of Theorem 4), through OV (VW ICM 2018, Theorem 3.2)", "CNF-SAT / OV",
    "Roditty, Vassilevska Williams [author PDF read; Crossref metadata]",
    "[V]",
    "O~(m sqrt n) expected time 3/2-approximation (Roditty and Vassilevska Williams 2013, Theorem 1) [V]",
    SU + " (OpenAI 2026, Section 1.1.3, lists graph diameter approximation among the bounds that follow from the unrestricted CNF-SAT hypothesis)",
    UNCH, "none",
    "The paper states SETH as s_infinity = 1 and proves a theorem about CNF-SAT; the two are not the same hypothesis, as Cygan et al. 2016 observe (S12).")

row("S07", "Diameter 3/2-approximation; eccentricities; S-T Diameter (sparse graphs)",
    "No O(n^{3/2 - epsilon}) time (8/5 - delta)-approximation of Diameter; related tradeoffs under k-OV",
    'Backurs, Roditty, Segal, Vassilevska Williams, Wein, arXiv 1808.08494 (STOC 2018, 267-280), Theorem 1: "Under SETH, no O(n^{3/2-epsilon}) time algorithm for epsilon > 0 can output a 8/5 - delta approximation for delta > 0 for the Diameter of an undirected unweighted sparse graph." SETH as stated: "for every epsilon > 0 there is a K such that K-SAT on N variables cannot be solved in 2^{(1-epsilon)N} poly N time"; "This also motivates the following k-OV Conjectures (implied by SETH) for all constants k >= 2".',
    "3-OV (Theorem 18 reduces 3-OV to Diameter); k-OV is implied by CNF-SAT by Williams's reduction (VW ICM 2018, Theorem 3.1)", "SETH (named, k-SAT form) / k-OV (used)",
    "Backurs, Roditty, Segal, Vassilevska Williams, Wein [arXiv PDF read; Crossref metadata]",
    "[V]",
    "O~(m^{3/2}) 3/2-approximation (Roditty and Vassilevska Williams 2013; Chechik et al. 2014, as cited) [V]",
    RE, UNCH, "none", "")

row("S08", "Regular expression matching and membership for homogeneous patterns of depth 2 and 3",
    "No O((mn)^{1 - epsilon}) time algorithm for the hard types (dichotomy)",
    'Backurs and Indyk, arXiv 1511.07070 (FOCS 2016, 457-466): the hard types "cannot be solved in strongly sub-quadratic time assuming the Strong Exponential Time Hypothesis (SETH)"; Section 2: "This was shown in [Wil05] for the balanced case M = N, and extended to the unbalanced case in [BK15]. Therefore, in this paper we show that a problem is SETH-hard by reducing unbalanced OVP to it."',
    "Unbalanced OV, implied by CNF-SAT", "SETH (named) / OV (used)",
    "Backurs, Indyk [arXiv PDF read; Crossref metadata]",
    "[V]",
    "O(nm) classical; polylogarithmic savings (Bille and Farach-Colton, Theoret. Comput. Sci. 409 (2008)) [Crossref metadata; bound not re-read]",
    RE, UNCH, "none", "")

row("S09", "Bichromatic Hamming closest pair; batch Hamming nearest neighbours in dimension c log n",
    "No 2^{o(d)} n^{2 - epsilon} time algorithm for all constant c",
    'Alman and Williams, arXiv 1507.05106 (FOCS 2015, 136-150), Theorem 1.4: "Suppose there is epsilon > 0 such that for all constant c, BICHROMATIC HAMMING CLOSEST PAIR can be solved in 2^{o(d)} n^{2-epsilon} time on a set of n points in {0,1}^{c log n}. Then the Strong Exponential Time Hypothesis is false." Section 4.2: "The Strong Exponential Time Hypothesis (SETH) states that there is no universal delta < 1 such that for all c, CNF-SAT with n variables and cn clauses can be solved in O(2^{delta n}) time."',
    "CNF-SAT of unbounded width and linear clause density, through OV (\"The proof is actually a reduction from the (harder-looking) ORTHOGONAL VECTORS problem\")", "CNF-SAT / OV",
    "Alman, Williams [arXiv PDF read; Crossref metadata via query]",
    "[V]",
    "n^{2 - 1/O(c log^2 c)} randomized (Alman and Williams 2015, Theorem 1.3) [V]",
    SU + " (the paper's own definition of SETH is the CNF-SAT form)",
    UNCH, "none",
    "A case where the word SETH names the unbounded-width hypothesis; the word is the same as in S04, the object is not.")

row("S10", "Dynamic problems: subgraph connectivity (SubConn, SubUnion), reachability counts, largest SCC size under updates",
    "Any algorithm with polynomial preprocessing needs essentially linear update or query time",
    'Abboud and Vassilevska Williams, arXiv 1402.0054 (FOCS 2014, 434-443), Conjecture 3: "(Strong Exponential Time Hypothesis (SETH)). For every epsilon > 0, there exists a k, such that SAT on k-CNF formulas on n variables cannot be solved in O(2^{(1-epsilon)n}) time." Section 2: "unless the SETH (Conjecture 3) is false, any algorithm for ConnSub with arbitrary polynomial preprocessing time, must either have essentially linear update time or essentially linear query time."',
    "OV or CNF-SAT, through a split-and-list reduction [I: Section 7 of the paper was not read]", "SETH (named, k-SAT form) / OV [I]",
    "Abboud, Vassilevska Williams [arXiv PDF read, Sections 1-2; Crossref metadata]",
    "[V] statement; [I] hypothesis used",
    "Trivial recomputation in O(m) per update or query",
    RE + " [I]", UNCH, "none",
    "The same paper carries 3SUM-based (T02) and APSP-based (A02) rows with different fates.")

row("S11", "Subset Sum (n numbers, target T); k-Sum pseudo-polynomial",
    "No O(T^{1 - epsilon} 2^{delta n}) algorithm for some delta > 0; k-Sum not in O(T^{1 - epsilon} n^{delta k})",
    'Abboud, Bringmann, Hermelin, Shabtay, arXiv 1704.04546v3 (SODA 2019, 41-57; ACM Trans. Algorithms 18 (2022)), Theorem 1: "Assuming SETH, for any epsilon > 0 there exists a delta > 0 such that Subset Sum is not in time O(T^{1-epsilon} 2^{delta n}), and k-Sum is not in time O(T^{1-epsilon} n^{delta k})." Conjecture 1: "For any epsilon > 0 there exists k >= 3 such that k-SAT on n variables cannot be solved in time O(2^{(1-epsilon)n})."',
    "k-SAT SETH, genuinely: the reduction starts from a k-CNF for a fixed k and applies the Sparsification Lemma (their Lemma 1)", "SETH (k-SAT form, used)",
    "Abboud, Bringmann, Hermelin, Shabtay [arXiv PDF read; Crossref metadata for both versions]",
    "[V]",
    "O*(2^{n/2}) (Horowitz and Sahni, J. ACM 21 (1974)) [Crossref metadata]; O~(n + T) pseudo-polynomial (Bringmann, SODA 2017, as cited by ABHS) [S]",
    FO + ". The proof cannot be re-anchored to OV as written: sparsification needs fixed width. The alternative anchor, the Set Cover Conjecture (Cygan et al. 2016, Theorem 1.2 (iv)), is itself claimed refuted (S15), so the bound is doubly without support",
    UNCH, "Set Cover Conjecture claimed refuted for every fixed width (Chen, Mao, Zhang, arXiv 2612.05587, 3 Dec 2026)",
    "The clearest example in the ledger of a bound whose stated and used hypotheses coincide and both fall.")

row("S12", "Hitting Set, Set Splitting, NAE-SAT, series-parallel circuit satisfiability (sets or clauses of size at most k)",
    "No O(2^{epsilon n}) algorithm for any epsilon < 1 (for large enough k)",
    'Cygan, Dell, Lokshtanov, Marx, Nederlof, Okamoto, Paturi, Saurabh, Wahlstrom, arXiv 1112.2275 (ACM Trans. Algorithms 12 (2016), Article 41), Theorem 1.1: "Each of the following statements is equivalent to SETH: (i) for all epsilon < 1 there is k such that k-CNF-Sat ... cannot be computed in time O(2^{epsilon n}). (ii) ... k-Hitting Set ... (iii) ... k-Set Splitting ... (iv) ... k-NAE-Sat ... (v) ... VSP-Circuit-SAT_c". Section 2: "We formally define the Strong Exponential Time Hypothesis (SETH) as the assertion that lim_{k -> infinity} sigma(k-CNF-Sat/n) = 1."',
    "k-SAT SETH, both ways (equivalence)", "SETH (k-SAT form, used)",
    "Cygan et al. [arXiv PDF read; Crossref metadata]",
    "[V]",
    "O*(2^n) exhaustive search",
    FC + " for bounded set size, by the equivalence: if s_k = 0 for every k (Anthropic 2026, Corollary 5), statement (i) fails, hence (ii) to (v) fail, and OpenAI 2026, Section 1.1.3, derives subexponential time for Set Splitting with sets of size at most k from [CDL+16, Observation 3.6]. For unbounded set sizes nothing follows: Cygan et al. remark that \"it is consistent with current knowledge that SETH fails and yet CNF-Sat (without restriction on the clause width) does not have 2^{epsilon n} poly(m)-algorithms for any epsilon < 1\"",
    UNCH, "none",
    "The paper is the clearest source on the difference between the k-SAT form of SETH and the CNF-SAT hypothesis; it states that SETH implies the latter and that the converse is unknown.")

row("S13", "k-Dominating Set (k >= 3) on n-vertex graphs",
    "No O(n^{k - epsilon}) time algorithm",
    'Patrascu and Williams, SODA 2010, Hypothesis 1: "There exist k >= 3 and epsilon in (0, k) such that k-Dominating Set is in O(n^{k-epsilon}) time." Theorem 2.1: "Hypothesis 1 implies that CNF-SAT has an improved algorithm." where an improved algorithm is one "running in O*(2^{delta t}) time for a constant delta < 1".',
    "CNF-SAT of unbounded width (named explicitly; no appeal to SETH)", "CNF-SAT",
    "Patrascu, Williams [PDF read; Crossref metadata]",
    "[V]",
    "n^{k + o(1)} (Eisenbrand and Grandoni, Theoret. Comput. Sci. 326 (2004), as cited by Patrascu and Williams) [S]",
    SU, UNCH, "none",
    "Compare E11: the ETH-based n^{o(k)} bound for the same problem falls while this sharper CNF-SAT-based bound stands.")

row("S14", "Independent Set, Dominating Set, Max Cut, Odd Cycle Transversal, q-Coloring, Partition Into Triangles on graphs of treewidth tw",
    "No (2 - epsilon)^{tw}, (3 - epsilon)^{tw}, (2 - epsilon)^{tw}, (3 - epsilon)^{tw}, (q - epsilon)^{tw}, (2 - epsilon)^{tw} |V|^{O(1)} algorithms respectively",
    'Lokshtanov, Marx, Saurabh, arXiv 1007.5450 (SODA 2011, 777-789; ACM Trans. Algorithms 14 (2018), Article 13), abstract: "We prove the results under the Strong Exponential Time Hypothesis of Impagliazzo and Paturi. In particular, assuming that SAT cannot be solved in (2 - epsilon)^n m^{O(1)} time, we show that for any epsilon > 0; INDEPENDENT SET cannot be solved in (2 - epsilon)^{tw(G)} |V(G)|^{O(1)} time, DOMINATING SET cannot be solved in (3 - epsilon)^{tw(G)} |V(G)|^{O(1)} time, ..." Theorem 1: "If INDEPENDENT SET can be solved in O*((2-epsilon)^{tw(G)}) for some epsilon > 0 then SAT can be solved in O*((2-delta)^n) time for some delta > 0."',
    "CNF-SAT of unbounded width (the reductions start from an arbitrary CNF formula)", "SETH (named) / CNF-SAT (used)",
    "Lokshtanov, Marx, Saurabh [arXiv PDF read; Crossref metadata for both versions]",
    "[V]",
    "2^{tw}, 3^{tw}, 2^{tw}, 3^{tw}, q^{tw}, 2^{tw} times |V|^{O(1)} (the algorithms the paper calls \"probably optimal\")",
    SU + " (OpenAI 2026, Section 1.1.3, states that the treewidth dependence of Independent Set and Dominating Set \"also follow from the hypothesis that unrestricted CNF-SAT admits no 2^{(1-epsilon)n} poly(n, m)-time algorithm\")",
    UNCH, "none", "")

row("S15", "Steiner Tree (2^t), Connected Vertex Cover (2^t), Set Partitioning (2^n), Subset Sum pseudo-polynomial (t); parity of Set Cover",
    "No 2^{epsilon t} poly(n), 2^{epsilon t} poly(n), 2^{epsilon n} poly(m), t^{epsilon} poly(n) algorithms for epsilon < 1",
    'Cygan et al. 2016, Theorem 1.2: "Assume that, for all epsilon < 1, there is a k such that Set Cover with sets of size at most k cannot be computed in time 2^{epsilon n} poly(m). Then, for all epsilon < 1, we have: (i) Steiner Tree cannot be computed in time 2^{epsilon t} poly(n), (ii) Connected Vertex Cover cannot be computed in time 2^{epsilon t} poly(n), (iii) Set Partitioning cannot be computed in time 2^{epsilon n} poly(m), and (iv) Subset Sum cannot be computed in time t^{epsilon} poly(n)." Theorem 1.3: parity versions equivalent to parity-SETH.',
    "Set Cover Conjecture (SeCoCo); for the parity results, parity-SETH (k-SAT form)", "SeCoCo (independent of ETH as far as known) / parity-SETH",
    "Cygan et al. [arXiv PDF read; Crossref metadata]; Chen, Mao, Zhang, arXiv 2612.05587 [PDF read]",
    "[V]",
    "2^t poly, 2^t poly, 2^n poly, O(t poly(n)) (the algorithms the conjecture would make optimal)",
    "NOT APPLICABLE for Theorem 1.2 (SeCoCo is not known to follow from SETH; Cygan et al. conjecture the implication). FALLS, CONCLUSION CONTRADICTED for the parity results of Theorem 1.3 with bounded k: the counting algorithms refute parity-SETH",
    UNCH,
    "Set Cover Conjecture claimed refuted for every fixed width: Chen, Mao, Zhang (3 Dec 2026), Corollary 1.4: \"The Set Cover Conjecture (Conjecture 1.1) is false, already for deterministic algorithms\"; their Theorem 2.1 rests on the sparse 3-SAT theorem of OpenAI and Anthropic; AI statement attributes the technical details to \"GPT Astra Ultra\"; Log-SeCoCo left open",
    "Trust propagation: a human-authored refutation of a third hypothesis that cites the two unreviewed ETH claims as a theorem.")

# ---------------------------------------------------------------------------
# Part O. Hitting Set hypothesis
# ---------------------------------------------------------------------------
row("O01", "Radius of sparse graphs",
    "No n^{2 - o(1)} time algorithm",
    'VW ICM 2018, Hypothesis 5 (HS Hypothesis [14]): "No randomized algorithm can solve HS on n vectors in {0,1}^d in n^{2-epsilon} poly(d) time for epsilon > 0." and "[14] are able to reduce it [to] Radius, so that Radius on sparse graphs requires n^{2-o(1)} time under the HS Hypothesis." "The HS Hypothesis implies the OV Hypothesis [14, 17], but the reverse is not known to be true."',
    "Hitting Set (HS) Hypothesis", "HS (not known to follow from SETH)",
    "Abboud, Vassilevska Williams, Wang, SODA 2016, 377-391 [Crossref metadata; not read]; statement via VW ICM 2018 [PDF read]",
    "[S]",
    "O~(mn) by APSP-type computation",
    NA, UNCH, "none",
    "HS was introduced because SETH is not known to imply it; the ETH claims are irrelevant to it by design.")

# ---------------------------------------------------------------------------
# Part T. 3SUM-based bounds
# ---------------------------------------------------------------------------
ALMAN = ("3SUM and APSP hypotheses claimed refuted: Alman and Vassilevska Williams, arXiv 2610.06783 (5 Oct 2026): deterministic O(n^{1.9992}) for 3SUM and O(n^{2.9995}) for APSP; the paper states that \"Claude, an AI model developed by Anthropic, discovered the algorithm that refutes the 3SUM, APSP, and Exact Triangle hypotheses\" and that Claude \"verified this paper's main results using the Lean 4 proof assistant\"; Lean project anthropics/formal-math/3sum-apsp (commit e1a4e65081, 6 Oct 2026; CI run 26 success) states Theorem_22_3SUM (exponent 1.9992), Theorem_22_APSP and Theorem_22_MinPlus (2.99942) and Theorem_19 (Exact Triangle, 3 - 0.0017) for programs of a word RAM")

row("T01", "Colinearity (3 points on a line), Point on 3 Lines, Separator, Strips Cover Box, Triangles Cover Triangle, planar motion planning and the other 3SUM-hard geometric problems",
    "No O(n^{2 - epsilon}) time algorithm",
    'VW ICM 2018, Hypothesis 2 (3-SUM Hypothesis): "3-SUM on n integers in {-n^4, ..., n^4} cannot be solved in O(n^{2-epsilon}) time for any epsilon > 0 by a randomized algorithm." "The hypothesis was introduced by Gajentaan and Overmars [87, 88] who used it to show that many problems in computational geometry require quadratic time, assuming that 3-SUM does."',
    "3SUM Hypothesis", "3SUM (independent of ETH as far as known)",
    "Gajentaan, Overmars, On a class of O(n^2) problems in computational geometry, Comput. Geom. 5 (1995) 165-185 [Crossref metadata; not read]; list and statement via VW ICM 2018 [PDF read]",
    "[S]",
    "O(n^2) (sorting or duality); for 3SUM itself O(n^2 (log log n)^2 / log n) randomized (Gronlund and Pettie, FOCS 2014 / J. ACM 65 (2018)) [arXiv PDF read]",
    NA + ". VW ICM 2018: \"There are no known reductions between CNF-SAT, APSP and 3-SUM: they are potentially unrelated.\"",
    UNCH, ALMAN,
    "If the Alman and Vassilevska Williams claim holds, these bounds lose their hypothesis; their conclusions stay open because the reductions run from 3SUM to the geometric problem.")

row("T02", "Set Disjointness data structures, triangle listing, dynamic maximum matching, dynamic subgraph connectivity and st-reachability tradeoffs",
    "Space-time and preprocessing-update-query tradeoff lower bounds of the form t_p + N^{2-alpha} t_q = Omega(N^{2 - alpha/(2-alpha) - o(1)}) and triangle listing in Omega(m^{1 - o(1)}) or Omega(min{m^{3/2 - o(1)}, t (m / t^{2/3})^{1 - o(1)}})",
    'Kopelowitz, Pettie, Porat, arXiv 1407.6756 (SODA 2016, 1272-1287): "The modern 3SUM Conjecture is that the time complexity of the problem is Omega(n^{2-o(1)}), even in expectation." Theorem 1.7: "Assume the 3SUM conjecture. For any 0 < alpha < 1, any data structure for SetDisjointness has t_p + N^{2-alpha} t_q = Omega(N^{2 - alpha/(2-alpha) - o(1)})." Theorem 1.10 (triangle listing). Abboud and Vassilevska Williams 2014, Conjecture 1 (No truly subquadratic 3SUM) and the SubConn, st-Reach tradeoffs under it.',
    "3SUM Hypothesis (Patrascu 2010 framework: 3SUM to Convolution3SUM to SetDisjointness)", "3SUM",
    "Kopelowitz, Pettie, Porat [arXiv PDF read; Crossref metadata]; Abboud, Vassilevska Williams 2014 [arXiv PDF read]; Patrascu, STOC 2010, 603-610 [Crossref metadata; not read]",
    "[V] KPP and AV14; [S] Patrascu",
    "Trivial bounds; see the papers",
    NA, UNCH, ALMAN,
    "Same fate as T01 under the 3SUM event.")

row("T03", "Zero-weight (Exact) Triangle; Zero-Weight k-Clique",
    "No n^{3 - epsilon} time algorithm (under 3SUM and under APSP)",
    'VW ICM 2018: "3-Clique requires n^{3-o(1)} under both the 3-SUM and the APSP Hypotheses, whereas Min-Weight 3-Clique is equivalent to APSP which is not known to be related to 3-SUM". Gronlund and Pettie 2014: "By invoking the Williams-Williams reduction [38], our ZeroTriangle algorithms give subquadratic bounds on the complexity of Convolution3SUM."',
    "3SUM and APSP (reductions of Vassilevska Williams and Williams 2010/2013)", "3SUM / APSP",
    "Vassilevska Williams, Williams, Finding, minimizing, and counting weighted subgraphs, SIAM J. Comput. 42 (2013) [not read; cited through VW ICM 2018 and Gronlund and Pettie 2014, both PDFs read]",
    "[S]",
    "O(n^3 (log log n)^2 / log n) deterministic, O(n^3 log log n / log n) randomized (Gronlund and Pettie 2014, Theorem 1.3) [V]",
    NA, UNCH,
    ALMAN + "; Alman and Vassilevska Williams refute the Exact Triangle hypothesis directly (Theorem 19, Lean: Theorem_19) and the Zero-Weight k-Clique hypotheses (Corollary 39, Lean: Corollary_39_ZeroWeight)",
    "Here the 2026 event contradicts the conclusion itself, if it holds: the claimed algorithm is for Exact Triangle.")

# ---------------------------------------------------------------------------
# Part A. APSP-based bounds
# ---------------------------------------------------------------------------
row("A01", "The APSP equivalence class: (min,+) matrix product, negative triangle, minimum weight triangle and cycle, replacement paths, second shortest path, metricity, verifying a distance matrix; radius, median, betweenness centrality",
    "No n^{3 - epsilon} time algorithm for any member (all are subcubic-equivalent to APSP)",
    'Williams 2014 (arXiv 1312.6680), Corollary 1.1: "It follows from the reductions of [VW10] (and folklore) that: The following problems are all solvable in n^3 / 2^{Omega((log n)^{1/2})} time on the real RAM. Metricity ... Minimum weight triangle ..." VW ICM 2018, Hypothesis 3 (APSP Hypothesis): "No randomized algorithm can solve APSP in O(n^{3-epsilon}) time for epsilon > 0 on n node graphs with edge weights in {-n^c, ..., n^c} and no negative cycles for large enough c."',
    "APSP Hypothesis", "APSP (independent of ETH as far as known)",
    "Vassilevska Williams, Williams, Subcubic equivalences between path, matrix, and triangle problems, J. ACM 65 (2018), Article 27 [Crossref metadata; not read]; Abboud, Grandoni, Vassilevska Williams, SODA 2015, 1681-1697 / ACM Trans. Algorithms 19 (2023) [Crossref metadata; not read]; statements via Williams 2014 and VW ICM 2018 [PDFs read]",
    "[S]",
    "n^3 / 2^{Omega(sqrt(log n))} (Williams, STOC 2014 / SIAM J. Comput. 47 (2018), Theorem 1.1) [arXiv PDF read]",
    NA + ". VW ICM 2018: CNF-SAT, APSP and 3-SUM \"are potentially unrelated\"",
    UNCH,
    ALMAN + ". Because the class is defined by equivalences, a truly subcubic APSP algorithm transfers to every member: the conclusion of each bound is contradicted if the claim holds",
    "The equivalence class behaves the opposite way from T01: a positive result for the base problem propagates to all members.")

row("A02", "Incremental or decremental single-source shortest paths; dynamic APSP-type problems",
    "No algorithm with preprocessing O(n^{3 - epsilon}), update O(n^{2 - epsilon}) and query O(n^{1 - epsilon}) (Roditty and Zwick, as stated by Abboud and Vassilevska Williams)",
    'Abboud and Vassilevska Williams 2014, Conjecture 2: "(No truly subcubic APSP). There is a constant c, such that in the Word RAM model with words of O(log n) bits, any algorithm requires n^{3-o(1)} time in expectation to compute the distances between every pair of vertices in an n node graph with edge weights in {1, ..., n^c}." Section 2: "Roditty and Zwick [79] showed that any decremental or incremental algorithm for SSSP in n-node graphs with preprocessing time O(n^{3-epsilon}), and update time O(n^{2-epsilon}) and query time O(n^{1-epsilon}) for any epsilon > 0 implies a truly subcubic time algorithm for APSP."',
    "APSP Hypothesis", "APSP",
    "Abboud, Vassilevska Williams 2014 [arXiv PDF read]; Roditty, Zwick, ACM Trans. Algorithms 8 (2012) [Crossref metadata; not read]",
    "[V] statement in AV14; [S] original",
    "Trivial recomputation",
    NA, UNCH, ALMAN + ". These bounds lose their hypothesis; the conclusions stay open (the reductions run from APSP to the dynamic problem)", "")

# ---------------------------------------------------------------------------
# Part K. k-Clique and hyperclique hypotheses
# ---------------------------------------------------------------------------
row("K01", "Context-free grammar recognition (constant-size grammar), RNA folding, Dyck edit distance",
    "No O(n^{omega - epsilon}) time algorithm (Valiant's parser optimal); combinatorial O(n^{3 - epsilon}) excluded",
    'Abboud, Backurs, Vassilevska Williams, arXiv 1504.01431 (FOCS 2015, 98-117; SIAM J. Comput. 47 (2018) 2527-2555), Theorem 1: "There is context-free grammar G_C of constant size such that if we can determine if a string of length n can be obtained from G_C in T(n) time, then k-Clique on n node graphs can be solved in O(T(n^{k/3+1})) time, for any k >= 3." k-Clique Hypothesis as stated by VW and Zamir 2026: "in the word-RAM model with O(log n) bit words, for k divisible by 3, k-clique detection in n node graphs requires n^{omega k/3 - o(1)} time."',
    "k-Clique Hypothesis", "k-Clique (independent of ETH)",
    "Abboud, Backurs, Vassilevska Williams [arXiv PDF read; Crossref metadata for both versions]",
    "[V]",
    "O(n^omega) Valiant's parser; O(n^{omega k/3}) for k-Clique (Nesetril and Poljak 1985)",
    NA + ". The paper itself explains why SETH is not the right anchor: \"basing such lower bounds on SETH would imply that faster matrix multiplication algorithms refute SETH\"",
    UNCH,
    "k-Clique Hypothesis refuted: Vassilevska Williams and Zamir, arXiv 2611.09764 (6 Nov 2026), Theorem 1.1: k-Clique in O(n^{(omega - delta) k / 3}) for every k >= K_0, \"regardless of the value of the matrix multiplication constant\"; human-authored, decomposition lemma distilled from the OpenAI ETH manuscript with AI assistance",
    "The bound loses its hypothesis; CFG recognition stays at n^omega since the reduction runs from Clique to CFG.")

row("K02", "Shortest cycle and shortest paths bounds in sparse graphs under the hyperclique hypothesis; database joins",
    "Tight sparse-graph bounds under the k-Hyperclique Hypothesis (Lincoln, Vassilevska Williams, Williams 2018)",
    'Alman, Li, Pant, Pratt, Williams, arXiv 2611.05082, Hypothesis 1 (k-Hyperclique Hypothesis): "For every k >= 4, there is no epsilon > 0 such that k-hypercliques in (k-1)-uniform hypergraphs can be detected in O(n^{k-epsilon}) time." Hypothesis 2 (Max-k-SAT Hypothesis): "For every k >= 3, there is no epsilon > 0 such that Max-kSAT on n variables can be solved in O(2^{(1-epsilon)n}) time."',
    "k-Hyperclique Hypothesis; also implied by the Max-k-SAT Hypothesis (Williams 2005; Lincoln, VW, Williams 2018)", "Hyperclique / Max-k-SAT",
    "Lincoln, Vassilevska Williams, Williams, Tight hardness for shortest cycles and paths in sparse graphs, SODA 2018, 1236-1252 [Crossref metadata; not read]; hypotheses quoted from Alman et al. 2026 [arXiv PDF read]",
    "[S]",
    "n^{k} brute force for hypercliques; Alman et al. 2026 claim O(n^{k - epsilon_k}) with epsilon_k = 2^{-Theta(2^k)}",
    NA + " as far as ETH is concerned. The Max-k-SAT Hypothesis is a strengthening of k-SAT SETH and falls with it",
    UNCH,
    "Hyperclique hypothesis refuted: Alman, Li, Pant, Pratt, Williams (3 Nov 2026), Theorem 1; corollary: Max-kSAT in 2^{(1-epsilon)n} poly for every k",
    "")

# ---------------------------------------------------------------------------
# Part N. NSETH
# ---------------------------------------------------------------------------
row("N01", "Non-reducibility: no deterministic fine-grained reduction from CNF-SAT or OV to 3SUM or APSP",
    "A barrier, not a running-time bound: under NSETH such reductions cannot exist",
    'VW ICM 2018, Hypothesis 10 (NSETH): "Refuting unsatisfiable k-CNF formulas on n variables requires nondeterministic 2^{n-o(n)} time for unbounded k." "Assuming NSETH, [53] prove that there can be no deterministic reduction from OV to 3-SUM or APSP." OpenAI 2026: "The Nondeterministic Strong Exponential Time Hypothesis (NSETH) asserts that, for every epsilon > 0, some fixed k admits no nondeterministic 2^{(1-epsilon)n} (n+m)^{O(1)}-time algorithm for deciding whether a k-CNF is unsatisfiable".',
    "NSETH (k-SAT form)", "NSETH",
    "Carmosino, Gao, Impagliazzo, Mihajlin, Paturi, Schneider, ITCS 2016, 261-270 [Crossref metadata; not read]; statements via VW ICM 2018 and OpenAI 2026 [PDFs read]",
    "[S]",
    "not applicable",
    "FALLS (the barrier is removed): OpenAI 2026, \"Theorem 1.1 refutes ETH, SETH, Gap-ETH, and NSETH\", since a deterministic algorithm decides unsatisfiability; the Anthropic algorithm has the same consequence [I]. Nothing positive follows: the absence of a barrier is not a reduction",
    UNCH, ALMAN + " (the two hypotheses the barrier protected are themselves claimed refuted, by other means)",
    "A refuted barrier is the one kind of row whose fall is good news for the field.")


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------
def write_outputs():
    os.makedirs(DATA, exist_ok=True)
    with io.open(os.path.join(DATA, "ledger.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        for r in R:
            w.writerow(r)

    def outcome_class(s):
        for key in ("FALLS, CONCLUSION CONTRADICTED", "FALLS, CONCLUSION OPEN", "SURVIVES RE-ANCHORED",
                    "SURVIVES", "NOT APPLICABLE", "FALLS as stated", "FALLS (the barrier"):
            if s.startswith(key):
                return key
        return "other"

    cls = Counter(outcome_class(r["if_refutation_stands"]) for r in R)
    grades = Counter()
    for r in R:
        g = r["grade"]
        if g.startswith("[V]"):
            grades["V"] += 1
        elif g.startswith("[S]"):
            grades["S"] += 1
        if "[I]" in g:
            grades["I (inference present)"] += 1
    hyp = Counter(r["hyp_class"].split(" (")[0] for r in R)

    with io.open(os.path.join(DATA, "summary.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["kind", "key", "rows"])
        for k, v in sorted(cls.items()):
            w.writerow(["outcome_if_refutation_stands", k, v])
        for k, v in sorted(grades.items()):
            w.writerow(["grade", k, v])
        for k, v in sorted(hyp.items()):
            w.writerow(["hypothesis_class", k, v])
        w.writerow(["total", "rows", len(R)])

    lines = []
    lines.append("# Ledger: conditional lower bounds of fine-grained and parameterized complexity after the 2026 ETH claims\n")
    lines.append("Generated by `code/build_ledger.py` from the same row list as `ledger.csv`. Column meanings and the outcome vocabulary are in `schema.md`. Snapshot of 13 December 2026. Text in quotation marks in the column `hypothesis_stated` is quoted from the source named in `source`; where the source was not read, the cell names the secondary source whose words are quoted. Grades: [V] primary source read; [S] secondary source named; [I] inference of the auditor.\n")
    lines.append("## Counts\n")
    lines.append("| Outcome if the refutation of ETH stands | Rows |\n|---|---|")
    for k, v in sorted(cls.items()):
        lines.append(f"| {k} | {v} |")
    lines.append("")
    lines.append("| Grade | Rows |\n|---|---|")
    for k, v in sorted(grades.items()):
        lines.append(f"| {k} | {v} |")
    lines.append("")
    lines.append(f"Total rows: {len(R)}.\n")
    lines.append("## Rows\n")
    lines.append("| " + " | ".join(COLS) + " |")
    lines.append("|" + "---|" * len(COLS))
    for r in R:
        cells = [str(r[c]).replace("|", "/").replace("\n", " ") for c in COLS]
        lines.append("| " + " | ".join(cells) + " |")
    with io.open(os.path.join(DATA, "ledger.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"{len(R)} rows written to {DATA}")
    print("outcomes:", dict(cls))
    print("grades:", dict(grades))
    print("hypothesis classes:", dict(hyp))


if __name__ == "__main__":
    write_outputs()
