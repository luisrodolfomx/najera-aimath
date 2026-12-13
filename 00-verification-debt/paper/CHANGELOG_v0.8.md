# Changelog v0.7 to v0.8 (rigor pass, 13 December 2026)

Scope: a rigor pass on `paper/main.md`. Structure, findings and tone of v0.7 are kept; every number was re-checked against `data/processed/`; new analyses were added where the data support them. No change to `src/build_dataset.py` or `src/make_figures.py`; no new figures.

## New analysis code and data products

- Added `src/citation_audit.py` (standard library). Audits the internal-citation parser against the LaTeX sources of the sparse clone at commit `0a7d702b`: source coverage per manuscript, a fixed random sample of 30 edges (seed 20261213) with bibliography-entry check and body-citation check where the body is shipped, and a corpus-wide search for internal references that carry no `OAI:` key. Writes `data/processed/citation_audit.json` and `data/processed/edges_augmented.csv` (598 baseline edges plus 21 URL-only edges, with a `detector` column).
- Added `src/robustness.py` (numpy, scipy). Reads only the released tables; asserts that it reproduces the released exposure distribution (197 / 323 / 227, max 21) before running. Computes: exposure under three formalization indicators; exposure with strongly connected components collapsed; two permutation null models (unrestricted and within wave, 10,000 draws each) for three statistics; percentile bootstrap intervals (10,000 resamples) for mean ancestors per wave and Wilson intervals for shares; Spearman, Mann-Whitney and Fisher tests of the association between citation and formalization; three logistic regressions by Newton-Raphson; sensitivity of all wave statistics to the augmented edge set; time order of edges. Writes `data/processed/robustness.json`.

## Structural changes to the article

- Section 2 renamed "Background and related work"; Section 2.3 rewritten as "Citation cascades, error propagation and verification debt" with four literatures (citation networks as traces; error propagation and retraction; technical debt; credit and complementary assets).
- New Section 3.2 "Formal definitions": manuscript set and status, stem and successor map, the exact extraction rule (regular expression, resolution, exclusions), the provenance graph, ancestors and descendants, the formalization indicators, the exposure formula, waves, coverage at three units with formulas, hubs and cycles.
- New Section 3.3 "Audit of the citation parser" with Table 2 (source coverage, precision sample, recall probe, time order).
- New Section 3.4 "Robustness and inference procedures" describing every test and its parameters.
- Old Section 3.3 "Limitations" removed; its content moved to the new Section 6 "Threats to validity" (construct, internal, external, reliability).
- New Section 4.4 "Two cases of trust propagation beyond the corpus" (family 142; Theorem D.1 of the ETH manuscript).
- New Section 5 "Robustness and sensitivity" with five subsections and Tables 7 to 11.
- Discussion renumbered to Section 7; new Section 7.2 "Cascades, distortions and the economics of checking"; Sections 7.3 and 7.4 now open by labelling their content as implications; Section 7.5 adds a weighted-exposure extension.
- Conclusion renumbered to Section 8 and revised to state which claim was weakened.
- Tables renumbered: old Table 2 to 5 are now Tables 3 to 6. Figure numbering unchanged (1 to 5); captions of Figures 2, 3 and 5 extended with pointers to the robustness results.

## New tables

- Table 2. Audit of the citation parser.
- Table 7. Coverage and exposure under three formalization indicators.
- Table 8. Sensitivity of exposure to citation cycles and to the parser's recall.
- Table 9. Permutation tests on the placement of formalization status.
- Table 10. Formalization status by hub membership (Fisher exact tests).
- Table 11. Logistic regressions of formalization status.
- Table 4 (waves) now carries Wilson 95 percent intervals for shares and bootstrap 95 percent intervals for mean dependencies, a footnote on the R4 parser artefact, and a note on the one manuscript not assigned to a wave.
- Table 3 (corpus) adds: families with a Lean page but no catalogued manuscript (108); manuscripts in a family with at least one catalogued manuscript (308, 41.2 percent); 619 edges under the augmented graph; cited-at-least-once count, never-cited count and maximum in-degree; cycle membership (152 manuscripts) and mixed-status cycles (16).
- Table 5 (headline results) adds Theorem D.1 to the ETH row and the augmented-graph values to the exotic four-spheres row.

## Claims weakened, corrected or removed

- Abstract and Section 4.3: "the most depended-upon manuscripts in the corpus are unverified" is replaced. The data support only: the most-cited October manuscripts are unverified; across the corpus in-degree and formalization status are uncorrelated (Spearman rho = 0.048, p = 0.19; within R1 rho = -0.004); manuscripts with at least ten descendants are formalized more often than the rest (71 percent against 24 percent, Fisher p = 1.4 x 10^-8); in a logistic regression, release wave and family size carry the association and in-degree has a positive coefficient (odds ratio 1.55, p = 0.022) that loses significance within R1.
- Section 4.5: "the cascade would have touched a tenth of the corpus" corrected to "27 manuscripts, 3.6 percent of the current corpus" (maximum descendants of any unformalized manuscript is 27).
- Table 4 and Section 4.1: the R4 row ("0 percent citing the corpus, 0.0 dependencies") is flagged as a parser artefact; the six R4 manuscripts cite one another by URL without an `OAI:` key; corrected values (100 percent citing, mean 5.0, exposure 5 for the five unformalized manuscripts) are given in Tables 4, 5 and 8.
- Section 4.1: the "learned after the October withdrawals" reading is kept as "consistent with" and paired with the alternative reading the data cannot exclude.
- Section 7.1: "Compounding is the property that should concern research managers most" and "produces, over time, a literature whose correctness is a single correlated bet" are relabelled as the author's judgement and as an implication of the structure, with the observation that the one observed failure was corrected.
- Section 7.3 and 7.4: every recommendation is introduced as an implication, not a finding; "recommendations" replaced by "implications"; "could require" replaces "should require".
- Causal wording replaced by associative wording throughout: "because a kernel-checked proof is self-contained" (now "the convention reflects that"); "which is why the Lean FRO ... could certify" (now a sequence of facts); "which is why within days a market ... appeared" (now "and within days ... appeared"); "is explained by the corpus's central hub" (now "runs through"); "earned its place ... because it turned" (now "became a working concept once it was treated as").
- Section 7.1 adds that the 61 formalized manuscripts citing unformalized ancestors are fewer than the within-wave null expects (90), so the earlier sentence "Understanding ... still inherits the debt" is kept with that qualification.

## New findings reported (all computed; values in `robustness.json` and `citation_audit.json`)

- Parser audit: 63 current manuscripts (all R1) without LaTeX; 512 with bibliography only; 172 with body shipped; 168 of 598 edges have a body-shipped source; 617 keyed bibliography entries give 598 distinct edges; 0 dangling keys; sample precision 30 of 30 at bibliography level, 7 of 8 cited in the body where readable, all 7 with pin-cites; 21 URL-only edges, all within family 381 (R4); 346 same-date, 205 earlier-dated and 47 later-dated edges.
- Denominators: phi (197, 26.4 percent) gives 227 manuscripts with exposure 2 or more; phi_3 (308, 41.2 percent) gives 184; phi_2 (510, 68.3 percent) gives 103; mean exposure among unverified 2.20 to 2.26 under all three.
- Cycles: 59 components, 152 manuscripts, 16 with mixed status; collapsing changes 82 exposures, exposure 2 or more falls from 227 to 177, mean among unformalized from 2.24 to 1.96.
- Permutation tests: unrestricted null, mean exposure 1.651 vs 1.742 (z = -1.09, p = 0.28), S2 227 vs 223.4 (p = 0.63), S3 61 vs 80.0 (z = -2.94, p = 0.0035); within-wave null, mean exposure 1.651 vs 1.438 (z = 4.34, p = 0.0001), S2 227 vs 217.2 (z = 1.44, p = 0.16), S3 61 vs 90.2 (z = -4.76, p = 0.0001). Interpreted as clustering of verification status along dependency chains, with family-level formalization decisions as a sufficient (untested) mechanism.
- Bootstrap: mean ancestors R1 1.27 (1.10 to 1.45), R3 14.8 (8.4 to 19.0), R5 27.4 (25.8 to 28.8), all citing 4.0 (3.4 to 4.7).
- New cases: family 142 (exposure 6, five unformalized ancestors, zero descendants, cited by two human preprints as unverified); Theorem D.1 (unformalized theorem of a formalized manuscript with 19 corpus descendants including every December headline, used as a hypothesis by a human ECDLP preprint and a factoring preprint).

## References added

Akshima et al. (2026) [ePrint identifier to verify]; Azoulay, Bonatti and Krieger (2017); Fang, Steen and Casadevall (2012); Furman, Jensen and Murray (2012); Garfield (1955); Greenberg (2009); Imran (2026) [quotations to verify]; Ioannidis (2005); Lu, Jin, Uzzi and Jones (2013); Merton (1968); Moravcsik and Murugesan (1975); Nissen, Magidson, Gross and Bergstrom (2016); OpenAI (2026e, 2026f); Price (1965, 1976); Shunia (2026) [title to verify]; Simkin and Roychowdhury (2003); Spaenlehauer (2026) [quotations to verify].

## Items marked [to verify]

- Exact wording of the trust statements quoted indirectly from Imran (arXiv 2608.30340 v2) and Spaenlehauer (arXiv 2610.32508); the paragraph paraphrases them and flags the quotations.
- IACR ePrint identifier 2026/3187 for Akshima et al. (the ePrint page could not be fetched; the GitHub version 1.0 was read).
- Title of Shunia's Hexagon preprint 2610.00711.

## Style

- No em-dash anywhere; en-dashes kept only inside compound names (Mumford–Tate, Zilber–Pink, Kahn–Kalai, Navier–Stokes, Cook–Levin, Gross–Kuz'min, human–AI in a cited title) and in page ranges of references; date and number ranges written with "to".
- No "not X but Y", "rather than", "instead of" or "as opposed to" constructions.
- Author lines, AI declaration, biography, acknowledgements and data availability kept; data availability lists the new scripts and files.
