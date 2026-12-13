# Schema of `ledger.csv` and `ledger.md`

Snapshot date: 13 December 2026. One row per audited result or software routine. The CSV is UTF-8, comma separated, every field quoted. The Markdown table is generated from the same row list by `build_ledger.py`; the CSV is the file of record.

## Columns

| Column | Content |
|---|---|
| `id` | `Lnn` for theorems and algorithms, `Snn` for software routines. Stable across versions of the ledger. |
| `result` | The statement as we understand it, in our words, with theorem or proposition numbers where known. |
| `reference` | Authors, title, venue, year, pages. Hyphens are used in page ranges. For software: the documentation page and the date read. |
| `hypothesis_quoted` | The hypothesis exactly as the primary source states it, in quotation marks. When we did not read the primary source the cell begins with `[S]` and names the secondary source whose words are quoted. Where no words could be quoted the cell says so. |
| `family` | The smallest family of L-functions whose Riemann hypothesis the proof uses, as far as we could determine: `Riemann zeta (RH)`, `Dirichlet`, `Dedekind abelian`, `Dedekind general`, `Hecke finite order`, `Artin`, `Kummer` (Dedekind zeta functions of fields Q(zeta_n, a^(1/n)) and their relatives), or `not determined`. A parenthesis names the characters or fields involved. `[I]` marks a family we inferred from the shape of the argument. |
| `coverage` | One of the four coverage codes below, or `U`. |
| `lean_artefact` | The Lean declaration that would discharge the hypothesis, with repository and status. Downstream formalizations of the result itself are listed after "downstream". `none` when no artefact exists. |
| `grade` | Epistemic grade of our audit of the hypothesis cell: `[V]` we read the primary source; `[S]` we read a secondary source and name it; `[I]` the family or coverage is our inference. A row may carry two grades, one for the statement and one for the family. |
| `software` | Routines or libraries whose correctness or running-time analysis depends on the row. "None documented" means we found no software that states the dependence. |
| `assuming_rh` | The slug of the matching entry in `RiskAverseTech/assuming-rh` (data/theorems/<slug>.yaml), with its hypothesis code, status and review state as of our download of 13 December 2026, or "none found". |
| `notes` | Misleading cases, split uses, fidelity gaps, items to verify. `[to verify]` marks a fact taken from a secondary source or from memory that was not checked against a primary source in this version of the ledger. |

## The four coverage codes

| Code | Name | Meaning on 13 December 2026 |
|---|---|---|
| `A` | certified | The hypothesis is the Riemann hypothesis or the Riemann hypothesis for Dirichlet L-functions of every modulus and character. Discharged by `riemannHypothesis` and `LFunction_eq_zero_re` in `leanprover-community/riemann-hypothesis` (Alpöge with Claude, 20 November 2026). The Lean FRO and the Mathlib Initiative certified statement and proof of the Riemann hypothesis on 21 November 2026. The Dirichlet part rests on the independent replays of Sutherland and Rubinstein and on a second comparison against the `formal-conjectures` statement; the catalogue `assuming-rh` notes that this part "has less checking behind it than the Riemann Hypothesis itself". |
| `O` | OpenAI claim with Lean | The hypothesis is the Riemann hypothesis for a Dedekind zeta function, a finite-order Hecke L-function or an Artin L-function. The only artefacts are the declarations `OAI.NumberTheory.ERH.extended_riemann_hypothesis`, `OAI.NumberTheory.ExtendedRiemannHypothesis.exists_heckeLFunction` and `exists_artinLFunction` of `openai/math` (12 December 2026). The catalogue `formalization.yaml` v0.4 lists them as proved against the comparator configurations `ExtendedRiemannHypothesis.json` and `HeckeArtin.json`; its review block reads `status: unchecked`, `method: agent`. No human has reviewed the proofs or the fidelity of the statements. The Hecke and Artin statements are existential (an L-function exists with the stated Euler factors and no zero off the line); the Artin statement does not exclude poles on the critical line. |
| `X` | OpenAI claim without Lean | A manuscript of `openai/math` claims the result or its analytic input and no Lean development exists for it (`lean_doc` 0 in the formalization catalogue). Used for families 142 and 029 of the corpus. |
| `N` | none | No artefact of 2026 covers the hypothesis, or the family of L-functions could not be determined from the sources we could read. |

`U` is not a coverage code. It marks a software routine that uses no Riemann-type hypothesis and is listed so that the reader can see which parts of a library are already unconditional.

## How to read a row with a special case

Several theorems are stated for a general field and reduce to Dirichlet L-functions in a special case (Lagarias and Odlyzko for abelian extensions of Q; Bach and Sorenson with base field Q; Wesolowski with K = Q; the residue step of `bnfinit` for abelian K). The `coverage` column carries the code of the statement as the source states it. The special case and its code are written in `notes` or in `lean_artefact`. Where the special case is a different theorem number in the same paper, it has its own row (L06 and L07; L09 and L10; L26 and L27).

## What the ledger does not say

A code `A` says that the hypothesis of the row is a theorem, if the certified archive is accepted. It does not say that the result has been formalized, unless a downstream artefact is named. It says nothing about running time: removing a hypothesis changes certainty and not speed. A code `O` says that a claimed Lean proof exists; it says nothing about its correctness or about the fidelity of its statement.

## Provenance of the row set

Rows L01 to L30 are the twenty-five results of the audit memo `analysis/antecedentes/01_which_grh_ledger.md` of 13 December 2026, with three papers split into two rows each (Bach and Sorenson 1996; Shoup 1992; Wesolowski 2018). Rows L31 to L37 come from `analysis/retos/01_prediccion_primos.md`, section 3. Rows L38 to L40 come from `analysis/antecedentes/10_familia_142_factorizacion_determinista.md`. Rows L41 and L42 come from `analysis/antecedentes/02_corolarios_incondicionales.md`. Rows S01 to S09 come from the software section of the first memo and from the pari-users thread of 6 December 2026.
