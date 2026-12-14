# Schema of `ledger.csv` and `ledger.md`

Snapshot date: 13 December 2026. One row per conditional lower bound, or per family of bounds proved together in one source. The CSV is UTF-8, comma separated, every field quoted. The Markdown table is generated from the same row list by `code/build_ledger.py`; the CSV is the file of record. `summary.csv` holds the counts by outcome, grade and hypothesis class.

## Columns

| Column | Content |
|---|---|
| `id` | `Enn` bounds whose stated hypothesis is ETH, #ETH or Gap-ETH; `Snn` bounds whose stated hypothesis is SETH in either form, or OV; `Onn` Hitting Set hypothesis; `Tnn` 3SUM; `Ann` APSP; `Knn` k-Clique and hyperclique; `Nnn` NSETH. Stable across versions. |
| `problem` | The problem or family of problems. |
| `bound` | The conditional lower bound as the source states it, in our words where the source's wording is long. |
| `hypothesis_stated` | The hypothesis exactly as the source states it, in quotation marks, with the theorem number. When the primary source was not read the cell names the secondary source whose words are quoted. |
| `hypothesis_used` | The weakest hypothesis the proof needs, as far as we could determine from the proof or from the authors' own remarks. This is the column that decides the fate of the row. `[I]` marks our inference. |
| `hyp_class` | One of: `ETH`, `#ETH`, `Gap-ETH`, `SETH (k-SAT form, used)`, `SETH (named) / CNF-SAT (used)`, `SETH (named) / OV (used)`, `CNF-SAT`, `CNF-SAT / OV`, `OV`, `HS`, `3SUM`, `APSP`, `3SUM / APSP`, `k-Clique`, `Hyperclique / Max-k-SAT`, `SeCoCo`, `NSETH`. |
| `source` | The reference, and how we verified it: `[PDF read]` means we read the text; `[Crossref metadata]` means the DOI record was fetched and matched (title, authors, venue, pages); `[not read]` means the text was not consulted. |
| `grade` | `[V]` the hypothesis cell quotes a primary source we read; `[S]` it quotes a secondary source, named; `[I]` an inference is present (the cell says where). |
| `best_unconditional` | The fastest algorithm we know without any hypothesis, with its source and verification status. None of the bounds in the ledger is unconditional. |
| `if_refutation_stands` | The fate of the row if the 2026 refutation of ETH holds. Vocabulary below. |
| `if_refutation_falls` | The fate of the row if both 2026 refutations of ETH fall. Always "unchanged" for the ETH question; rows with other 2026 events keep those events. |
| `other_2026_events` | Claims from October to December 2026 that bear on the row's hypothesis by another route (3SUM, APSP, k-Clique, hyperclique, Set Cover Conjecture). |
| `notes` | Misleading cases, double vacuity, trust propagation. Where a fact comes from a secondary source only, the note names it and says what was read. |

## Outcome vocabulary (column `if_refutation_stands`)

| Code | Meaning |
|---|---|
| `FALLS, CONCLUSION CONTRADICTED` | The hypothesis of the row is refuted by the claims, and the claimed algorithms also achieve the running time the bound excluded. The bound is false if the claims hold. |
| `FALLS, CONCLUSION OPEN` | The hypothesis is refuted; the bound loses its support; nothing is known about the excluded running time. The implication "hypothesis implies bound" is vacuously true. |
| `FALLS as stated; re-proposed as a base hypothesis` | The hypothesis is refuted; the excluded running time has been proposed as a hypothesis in its own right (k x k Clique). |
| `FALLS (the barrier is removed)` | The row is a non-reducibility result; its hypothesis is refuted; no reduction follows. |
| `SURVIVES RE-ANCHORED` | The statement names SETH in its k-SAT form, which the claims refute, and the proof uses the unbounded-width CNF-SAT hypothesis or Orthogonal Vectors, which the claims leave open. The theorem is true under the hypothesis the proof uses, without changing a line. |
| `SURVIVES` | The hypothesis as the source states it is already the CNF-SAT or OV form. |
| `NOT APPLICABLE` | The hypothesis is not known to be implied by ETH or SETH (3SUM, APSP, HS, k-Clique, hyperclique, SeCoCo). The ETH claims change nothing; the column `other_2026_events` may. |

## The two forms of SETH

The Strong Exponential Time Hypothesis is stated in the literature in two inequivalent ways. The k-SAT form (Impagliazzo and Paturi 2001, open problem; named by Calabro, Impagliazzo and Paturi 2009): s_infinity = lim_k s_k = 1, that is, for every epsilon > 0 there is k such that k-SAT has no 2^{(1-epsilon)n} algorithm. The CNF-SAT form: CNF-SAT with unbounded clause width and poly(n) clauses has no 2^{(1-epsilon)n} poly(m) algorithm. The k-SAT form implies the CNF-SAT form; Cygan et al. (2016) record that the converse is unknown. The 2026 claims give s_k = 0 for every fixed k, which refutes the k-SAT form and says nothing about the CNF-SAT form, because the exponents of both claimed bounds grow with k (O_k in OpenAI; k^2 in Anthropic). Williams (2005) derives the Orthogonal Vectors hypothesis from the CNF-SAT form. The column `hypothesis_used` records which form each proof needs.

## What the ledger does not say

A row marked `SURVIVES` or `SURVIVES RE-ANCHORED` is still conditional; nothing in this ledger is a theorem. A row marked `FALLS, CONCLUSION OPEN` is not a refutation of the bound. The ledger records provenance of hypotheses; it proves nothing about running times.

## Provenance of the row set

Rows E01 to E15 follow the survey of Lokshtanov, Marx and Saurabh (2011), Marx (2010), Patrascu and Williams (2010) and the consequences sections of the two 2026 manuscripts. Rows S01 to S15 follow the SETH-side literature read for this article (Williams 2005; Roditty and Vassilevska Williams 2013; Backurs and Indyk 2015, 2016; Abboud, Backurs and Vassilevska Williams 2015; Bringmann 2014; Bringmann and Kunnemann 2015; Alman and Williams 2015; Abboud and Vassilevska Williams 2014; Abboud, Bringmann, Hermelin and Shabtay 2019; Cygan et al. 2016; Lokshtanov, Marx and Saurabh 2011 SODA; Backurs et al. 2018). Rows O01, T01 to T03, A01, A02, K01, K02 and N01 follow the ICM 2018 survey of Vassilevska Williams and the sources it names, with the 2026 preprints of Alman and Vassilevska Williams, Vassilevska Williams and Zamir, Alman et al., and Chen, Mao and Zhang.
